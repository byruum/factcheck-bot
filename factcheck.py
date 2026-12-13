import os, requests, textwrap, io, re, subprocess
from datetime import datetime, timezone
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

# Trending keywords in Kenya right now - add/remove as you want
TRENDING_QUERIES = [
    "Kenya trending",
    "Nairobi breaking news",
    "Ruto Kenya",
    "Kenya politics today",
    "Kenya sports",
    "Kenya entertainment",
]

BANNED = ["facebook", "instagram", "twitter", "x.com", "youtube", "tiktok", "linkedin", "reddit", "whatsapp"]

def get_news():
    items = []
    ns = {"media": "http://search.yahoo.com/mrss/"}
    for q in TRENDING_QUERIES:
        # order by date = most recent first
        url = f"https://news.google.com/rss/search?q={requests.utils.quote(q)}&hl=en-KE&gl=KE&ceid=KE:en&orderby=date"
        try:
            r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
            root = ET.fromstring(r.content)
            for item in root.findall(".//item"):
                title = item.findtext("title") or ""
                source = item.findtext("source") or ""
                desc = item.findtext("description") or ""
                pub = item.findtext("pubDate") or ""

                if any(b in source.lower() for b in BANNED):
                    continue
                if " - " in title:
                    title = title.rsplit(" - ", 1)[0]

                img_url = ""
                video_url = ""
                for m in item.findall("media:content", ns):
                    mtype = (m.get("type") or "").lower()
                    murl = m.get("url") or ""
                    if "video" in mtype and murl and not video_url:
                        video_url = murl
                    if "image" in mtype and murl and not img_url:
                        img_url = murl
                if not img_url:
                    t = item.find("media:thumbnail", ns)
                    if t is not None and t.get("url"):
                        img_url = t.get("url")
                if not video_url:
                    vfound = re.findall(r'(https?://[^\s"\']+\.mp4[^\s"\']*)', desc)
                    if vfound:
                        video_url = vfound[0]

                if len(title) > 20:
                    items.append({
                        "title": title.strip(),
                        "source": source,
                        "img": img_url,
                        "video": video_url,
                        "pubDate": pub,
                        "query": q
                    })
        except Exception as e:
            print(f"RSS fail {q}: {e}")

    # Dedupe by title
    seen = set(); uniq = []
    for it in items:
        k = it["title"].lower()[:60]
        if k not in seen:
            seen.add(k); uniq.append(it)

    # TRENDING LOGIC: videos first + most recent first
    # Videos = trending clips, Photos = fallback
    uniq.sort(key=lambda x: (1 if x["video"] else 0), reverse=True)
    return uniq

# ===== YOUR KDAILY LOGO WATERMARK - STAYS ON WHOLE VIDEO =====
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def make_kdaily_watermark():
    wm = Image.new("RGBA", (1080, 140), (0,0,0,0))
    d = ImageDraw.Draw(wm)
    d.rectangle([0, 0, 1080, 110], fill=(0,0,0,150))
    d.rectangle([0, 110, 1080, 115], fill=(200,0,0,255))
    f1 = ImageFont.truetype(FONT_BOLD, 52)
    f2 = ImageFont.truetype(FONT_BOLD, 30)
    d.text((30, 25), "KDAILY", fill=(255,210,0,255), font=f1)
    d.text((250, 30), "NEWS", fill=(255,255,255,255), font=f1)
    d.text((620, 35), "TRENDING | KENYA", fill=(255,255,255,255), font=f2)
    wm.save("kdaily_watermark.png")
    return "kdaily_watermark.png"

def add_kdaily_to_video(input_video, output_video):
    wm = make_kdaily_watermark()
    cmd = [
        "ffmpeg", "-y",
        "-i", input_video,
        "-i", wm,
        "-filter_complex", "[0:v]scale=1080:1080:force_original_aspect_ratio=decrease,pad=1080:1080:(ow-iw)/2:(oh-ih)/2[base];[base][1:v]overlay=0:0:shortest=1",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-c:a", "aac", "-shortest",
        output_video
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0 and os.path.exists(output_video)

# ===== MAIN: POST TOP 1 TRENDING CLIP =====
items = get_news()
if not items:
    print("No news found")
    exit(0)

# Take the most recent trending item that HAS a video
data = next((x for x in items if x["video"]), items[0])
claim = data["title"]
source = data["source"] or "Kenya News"
print(f"TRENDING | {claim} | SOURCE: {source} | VIDEO: {bool(data.get('video'))}")

caption = f"""{claim}

Source: {source}
Follow KDaily News for trending clips in Kenya.

#KDailyNews #Kenya #Nairobi #Trending #BreakingNews #KenyaTrending"""

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets")
    exit(0)

video_file = None
if data.get("video"):
    try:
        vr = requests.get(data["video"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
        with open("news_video.mp4", "wb") as vf:
            vf.write(vr.content)
        if os.path.getsize("news_video.mp4") > 100000:
            if add_kdaily_to_video("news_video.mp4", "news_video_kdaily.mp4"):
                video_file = "news_video_kdaily.mp4"
            else:
                video_file = "news_video.mp4"
    except Exception as e:
        print(f"Video fail: {e}")

if video_file:
    with open(video_file, "rb") as f:
        r = requests.post(
            f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/videos",
            files={"file": f},
            data={"description": caption, "access_token": FB_TOKEN, "title": claim[:80]},
            timeout=180
        )
    print("FB VIDEO:", r.status_code, r.text[:500])
else:
    print("No video clip found, skipping - will try next trending item next run")
