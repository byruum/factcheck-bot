import os, requests, textwrap, io, re, subprocess
from datetime import datetime, timezone
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

TRUSTED = ["citizen", "nation", "ntv", "ktn", "capital", "standard", "tuko", "kbc", "the star", "pulselive", "k24", "business daily", "business", "daily nation", "east african", "the eastafrican", "kahawa", "mpasho", "kenyans", "citizen digital"]
BANNED = ["facebook", "instagram", "twitter", "x.com", "youtube", "tiktok", "linkedin", "reddit", "whatsapp"]

def get_news():
    urls = [
        "https://news.google.com/rss/search?q=Kenya&hl=en-KE&gl=KE&ceid=KE:en",
        "https://news.google.com/rss/search?q=Nairobi&hl=en-KE&gl=KE&ceid=KE:en",
        "https://news.google.com/rss/search?q=Ruto%20Kenya&hl=en-KE&gl=KE&ceid=KE:en",
    ]
    items = []
    ns = {"media": "http://search.yahoo.com/mrss/"}
    for url in urls:
        try:
            r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
            root = ET.fromstring(r.content)
            for item in root.findall(".//item"):
                title = item.findtext("title") or ""
                source = item.findtext("source") or ""
                desc = item.findtext("description") or ""
                if any(b in source.lower() for b in BANNED):
                    continue
                if any(b in title.lower() for b in ["facebook", "instagram"]):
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
                if not img_url:
                    enc = item.find("enclosure")
                    if enc is not None and enc.get("url"):
                        etype = (enc.get("type") or "").lower()
                        if "video" in etype:
                            video_url = enc.get("url")
                        elif "image" in etype:
                            img_url = enc.get("url")
                if not img_url:
                    found = re.findall(r'img[^>]+src="([^"]+)"', desc)
                    if found:
                        img_url = found[0]
                if not video_url:
                    vfound = re.findall(r'(https?://[^\s"\']+\.mp4[^\s"\']*)', desc)
                    if vfound:
                        video_url = vfound[0]
                if len(title) > 20:
                    items.append({"title": title.strip(), "source": source, "img": img_url, "video": video_url})
        except Exception as e:
            print(f"RSS fail: {e}")
    seen=set(); uniq=[]
    for it in items:
        k=it["title"].lower()[:60]
        if k not in seen:
            seen.add(k); uniq.append(it)
    return uniq

FALLBACK = [{"title": "President Ruto says 75pc of Turkana oil revenue will go to National Government, 20pc Turkana County and 5pc local communities", "source": "Citizen", "img": "", "video": ""}]
items = get_news() or FALLBACK
day = datetime.now(timezone.utc).timetuple().tm_yday
data = items[day % len(items)]
claim = data["title"]
source = data["source"] or "Kenya News"
print(f"NEWS | {claim} | SOURCE: {source} | PHOTO: {bool(data.get('img'))} | VIDEO: {bool(data.get('video'))}")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "DejaVuSans-Bold.ttf"; FONT_REG = "DejaVuSans.ttf"

font_top = ImageFont.truetype(FONT_BOLD, 48)
font_title = ImageFont.truetype(FONT_BOLD, 46)
font_sub = ImageFont.truetype(FONT_REG, 30)
font_date = ImageFont.truetype(FONT_BOLD, 26)
font_logo = ImageFont.truetype(FONT_BOLD, 52)
font_small = ImageFont.truetype(FONT_REG, 28)

W, H = 1080, 1080
YELLOW = (255, 210, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK = (12, 12, 12)
RED = (200, 0, 0)

def make_short_title(text):
    text = text.upper()
    if "OIL" in text and ("REVENUE" in text or "TURKANA" in text):
        return "HOW OIL MONEY WILL BE SHARED"
    if "RUTO" in text and "FLAG" in text:
        return "RUTO FLAGS OFF TURKANA OIL"
    words = text.split()
    return " ".join(words[:5])

def draw_ntv_footer(draw, y_base):
    draw.rectangle([0, H-110, W, H], fill=BLACK)
    draw.rectangle([0, H-114, W, H-110], fill=RED)
    date_str = datetime.now().strftime("%B %d, %Y").upper()
    draw.text((40, H-85), date_str, fill=YELLOW, font=font_date)
    draw.text((40, H-50), "Follow @KDailyNews", fill=WHITE, font=font_small)
    draw.text((850, H-95), "KDAILY", fill=YELLOW, font=font_logo)
    draw.text((850, H-45), "NEWS", fill=WHITE, font=font_small)

# ===== NEW: MAKE KDAILY WATERMARK FOR VIDEO (MONETIZATION) =====
def make_kdaily_watermark():
    # Transparent image 1080x120 with KDAILY on top
    wm = Image.new("RGBA", (1080, 140), (0,0,0,0))
    d = ImageDraw.Draw(wm)
    # Black semi-transparent bar on top
    d.rectangle([0, 0, 1080, 110], fill=(0,0,0,140))
    # Red line under bar
    d.rectangle([0, 110, 1080, 115], fill=(200,0,0,255))
    try:
        f1 = ImageFont.truetype(FONT_BOLD, 52)
        f2 = ImageFont.truetype(FONT_BOLD, 32)
    except:
        f1 = font_logo; f2 = font_small
    d.text((30, 25), "KDAILY", fill=(255,210,0,255), font=f1)
    d.text((250, 30), "NEWS", fill=(255,255,255,255), font=f1)
    d.text((650, 35), "BREAKING NEWS | KENYA", fill=(255,255,255,255), font=f2)
    wm.save("kdaily_watermark.png")
    return "kdaily_watermark.png"

def add_kdaily_to_video(input_video, output_video):
    # Uses ffmpeg to burn KDAILY watermark on TOP of video - whole video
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
    if result.returncode == 0 and os.path.exists(output_video):
        print("KDAILY watermark added to video - MONETIZATION READY")
        return True
    else:
        print(f"ffmpeg watermark fail: {result.stderr[-500:]}")
        return False

# ===== PHOTO IMAGE - SAME AS BEFORE =====
has_photo = False
bg = None
if data.get("img"):
    try:
        rr = requests.get(data["img"], timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        bg = Image.open(io.BytesIO(rr.content)).convert("RGB")
        if bg.size[0] > 200 and bg.size[1] > 200:
            has_photo = True
    except Exception as e:
        print(f"Photo fail: {e}")

short_title = make_short_title(claim)

if has_photo:
    w0, h0 = bg.size
    scale = max(W/w0, H/h0)
    bg = bg.resize((int(w0*scale), int(h0*scale)))
    left = (bg.size[0]-W)//2; top = (bg.size[1]-H)//2
    bg = bg.crop((left, top, left+W, top+H))
    overlay = Image.new("RGBA", (W, H), (0,0,0,0))
    od = ImageDraw.Draw(overlay)
    for y in range(500, H):
        alpha = int((y-500)/580*235)
        od.line([(0,y),(W,y)], fill=(0,0,0,alpha))
    bg = Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(bg)
    draw.text((40, 30), "NEWS", fill=WHITE, font=font_top)
    draw.text((40, 85), "UPDATE", fill=WHITE, font=font_top)
    y = 680
    draw.rectangle([40, y, 55, y+130], fill=YELLOW)
    title_lines = textwrap.wrap(short_title, width=24)
    for line in title_lines[:2]:
        draw.text((70, y), line, fill=YELLOW, font=font_title)
        y += 52
    y += 8
    sub_lines = textwrap.wrap(claim, width=52)
    for line in sub_lines[:3]:
        draw.text((40, y), line, fill=WHITE, font=font_sub)
        y += 38
    draw_ntv_footer(draw, y)
    bg.save("factcheck.png")
else:
    img = Image.new("RGB", (W, H), DARK)
    draw = ImageDraw.Draw(img)
    draw.text((40, 30), "NEWS", fill=WHITE, font=font_top)
    draw.text((40, 85), "UPDATE", fill=WHITE, font=font_top)
    draw.text((40, 260), "BREAKING NEWS  |  KENYA", fill=YELLOW, font=font_date)
    y = 330
    draw.rectangle([40, y, 55, y+130], fill=YELLOW)
    title_lines = textwrap.wrap(short_title, width=24)
    for line in title_lines[:2]:
        draw.text((70, y), line, fill=YELLOW, font=font_title)
        y += 52
    y += 20
    sub_lines = textwrap.wrap(claim, width=52)
    for line in sub_lines[:4]:
        draw.text((40, y), line, fill=WHITE, font=font_sub)
        y += 38
    draw_ntv_footer(draw, y)
    img.save("factcheck.png")

print("Saved factcheck.png")
caption = f"""{claim}

Follow KDaily News for more updates.

#KDailyNews #Kenya #Nairobi #BreakingNews"""

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets")
    exit(0)

# ===== POST: VIDEO FIRST WITH KDAILY ON TOP, THEN PHOTO =====
video_file = None
if data.get("video"):
    try:
        print(f"Downloading video: {data['video']}")
        vr = requests.get(data["video"], timeout=60, headers={"User-Agent": "Mozilla/5.0"})
        with open("news_video.mp4", "wb") as vf:
            vf.write(vr.content)
        if os.path.getsize("news_video.mp4") > 100000:
            # ADD KDAILY WATERMARK ON TOP - FOR MONETIZATION
            if add_kdaily_to_video("news_video.mp4", "news_video_kdaily.mp4"):
                video_file = "news_video_kdaily.mp4"
            else:
                video_file = "news_video.mp4"  # fallback: post original if ffmpeg fails
            print(f"Video ready: {video_file}")
    except Exception as e:
        print(f"Video fail: {e}")

if video_file:
    with open(video_file, "rb") as f:
        r = requests.post(
            f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/videos",
            files={"file": f},
            data={"description": caption, "access_token": FB_TOKEN, "title": short_title},
            timeout=180
        )
    print("FB VIDEO:", r.status_code, r.text[:500])
else:
    with open("factcheck.png", "rb") as f:
        r = requests.post(f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/photos", files={"source": f}, data={"caption": caption, "access_token": FB_TOKEN}, timeout=60)
    print("FB PHOTO:", r.status_code, r.text[:400])
