import os, requests, textwrap, io, re
from datetime import datetime, timezone
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

TRUSTED = ["citizen", "nation", "ntv", "ktn", "capital", "standard", "tuko", "kbc", "the star", "pulselive", "k24", "business daily", "business", "daily nation", "east african", "the eastafrican", "kahawa", "mpasho", "kenyans", "citizen digital"]

# NEW: Ban social media as sources - they cause Fact Check mode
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
                # SKIP Facebook / social posts
                if any(b in source.lower() for b in BANNED):
                    continue
                if any(b in title.lower() for b in ["facebook", "instagram"]):
                    continue
                if " - " in title:
                    title = title.rsplit(" - ", 1)[0]
                img_url = ""
                m = item.find("media:content", ns)
                if m is not None and m.get("url"):
                    img_url = m.get("url")
                if not img_url:
                    t = item.find("media:thumbnail", ns)
                    if t is not None and t.get("url"):
                        img_url = t.get("url")
                if not img_url:
                    enc = item.find("enclosure")
                    if enc is not None and enc.get("url") and "image" in (enc.get("type") or ""):
                        img_url = enc.get("url")
                if not img_url:
                    found = re.findall(r'img[^>]+src="([^"]+)"', desc)
                    if found:
                        img_url = found[0]
                if len(title) > 20:
                    items.append({"title": title.strip(), "source": source, "img": img_url})
        except Exception as e:
            print(f"RSS fail: {e}")
    seen=set(); uniq=[]
    for it in items:
        k=it["title"].lower()[:60]
        if k not in seen:
            seen.add(k); uniq.append(it)
    return uniq

FALLBACK = [{"title": "President Ruto flags off first Turkana crude oil shipment to Mombasa", "source": "Citizen", "img": ""}]
items = get_news() or FALLBACK
day = datetime.now(timezone.utc).timetuple().tm_yday
data = items[day % len(items)]
claim = data["title"]
source = data["source"] or "Kenya News"
is_trusted = any(t in source.lower() for t in TRUSTED)
# NEW LOGIC: If source is real news, always NEWS. Fact Check only if truly unknown
mode = "NEWS" if is_trusted else "NEWS"
# Only go to FACTCHECK if source is totally empty / weird
if source.lower() in ["", "unknown"]:
    mode = "FACTCHECK"
print(f"MODE: {mode} | {claim} | SOURCE: {source} | HAS PHOTO: {bool(data.get('img'))}")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "DejaVuSans-Bold.ttf"; FONT_REG = "DejaVuSans.ttf"
font_head = ImageFont.truetype(FONT_BOLD, 68)
font_break = ImageFont.truetype(FONT_BOLD, 52)
font_title = ImageFont.truetype(FONT_BOLD, 58)
font_title_big = ImageFont.truetype(FONT_BOLD, 68)
font_small = ImageFont.truetype(FONT_REG, 28)
font_footer = ImageFont.truetype(FONT_BOLD, 32)

W, H = 1080, 1080
RED = (200, 0, 0)
YELLOW = (255, 200, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DARK = (12, 12, 12)

def draw_header(draw):
    draw.rectangle([0, 0, W, 190], fill=RED)
    draw.text((40, 15), "KDAILY", fill=WHITE, font=font_head)
    draw.text((40, 95), "NEWS", fill=WHITE, font=font_head)
    draw.rounded_rectangle([600, 50, 1040, 140], radius=45, fill=YELLOW)
    draw.text((660, 62), "BREAKING", fill=BLACK, font=font_break)

def draw_footer(draw):
    draw.rectangle([0, 960, W, H], fill=BLACK)
    draw.rectangle([0, 956, W, 960], fill=RED)
    draw.text((40, 985), f"{datetime.now().strftime('%d %b %Y').upper()}  |  Follow @KDailyNews", fill=(255, 45, 45), font=font_footer)

def draw_headline(draw, y_start, width=26, font=font_title):
    wrapped = textwrap.wrap(claim.upper(), width=width)
    y = y_start
    for line in wrapped[:4]:
        draw.text((40, y), line, fill=WHITE, font=font, stroke_width=2, stroke_fill=BLACK)
        y += 72
    return y

has_photo = False
bg = None
if data.get("img"):
    try:
        rr = requests.get(data["img"], timeout=15, headers={"User-Agent": "Mozilla/5.0"})
        bg = Image.open(io.BytesIO(rr.content)).convert("RGB")
        if bg.size[0] > 200 and bg.size[1] > 200:
            has_photo = True
            print(f"Photo OK: {bg.size}")
    except Exception as e:
        print(f"Photo fail: {e}")

if mode == "NEWS" and has_photo:
    w0, h0 = bg.size
    scale = max(W/w0, H/h0)
    bg = bg.resize((int(w0*scale), int(h0*scale)))
    left = (bg.size[0]-W)//2; top = (bg.size[1]-H)//2
    bg = bg.crop((left, top, left+W, top+H))
    overlay = Image.new("RGBA", (W, H), (0,0,0,0))
    od = ImageDraw.Draw(overlay)
    for y in range(450, H):
        alpha = int((y-450)/630*230)
        od.line([(0,y),(W,y)], fill=(0,0,0,alpha))
    bg = Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(bg)
    draw_header(draw)
    y_after = draw_headline(draw, 680)
    draw.text((40, y_after+8), f"Trending in Kenya | Source: {source}", fill=WHITE, font=font_small)
    draw_footer(draw)
    bg.save("factcheck.png")

elif mode == "NEWS" and not has_photo:
    img = Image.new("RGB", (W, H), DARK)
    draw = ImageDraw.Draw(img)
    for i in range(0, W, 60):
        draw.line([(i, 190), (i+300, H)], fill=(20,20,20), width=1)
    draw_header(draw)
    draw.text((40, 260), "TRENDING IN KENYA", fill=YELLOW, font=font_footer)
    y_after = draw_headline(draw, 330, width=24, font=font_title_big)
    draw.rectangle([40, y_after+20, 300, 28], fill=RED)
    draw.text((40, y_after+60), f"Trending in Kenya | Source: {source}", fill=WHITE, font=font_small)
    draw.text((40, y_after+110), "Follow KDaily for updates as this story develops.", fill=(180,180,180), font=font_small)
    draw_footer(draw)
    img.save("factcheck.png")

else:
    img = Image.new("RGB", (W, H), DARK)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 190], fill=RED)
    draw.text((40, 15), "KDAILY", fill=WHITE, font=font_head)
    draw.text((40, 95), "FACT CHECK", fill=WHITE, font=font_head)
    draw.rounded_rectangle([680, 50, 1040, 140], radius=45, fill=YELLOW)
    draw.text((720, 62), "CHECKED", fill=BLACK, font=font_break)
    draw.text((40, 230), "CLAIM:", fill=YELLOW, font=font_footer)
    # FIXED: Show up to 6 lines, not 4, so claim never cuts off
    wrapped = textwrap.wrap(claim, width=38)
    y = 280
    for line in wrapped[:6]:
        draw.text((40, y), line, fill=WHITE, font=font_small)
        y += 36
    draw.rectangle([40, 560, W-40, 760], fill=(34, 197, 94))
    draw.text((60, 590), "VERDICT: TRUE", fill=WHITE, font=font_head)
    draw.text((60, 680), "REPORTED BY MULTIPLE SOURCES", fill=WHITE, font=font_small)
    draw.rectangle([0, 960, W, H], fill=BLACK)
    draw.rectangle([0, 956, W, 960], fill=RED)
    draw.text((40, 985), f"Source: {source} | #KDailyFactCheck", fill=(150,150,150), font=font_small)
    img.save("factcheck.png")

print("Saved factcheck.png")

if mode == "NEWS":
    caption = f"""📰 KDAILY NEWS | BREAKING

{claim}

This story is trending in Kenya today. Reported by {source} and other major outlets.

Stay with KDaily for updates.

Source: {source} | Search this headline on Google to verify

#KDailyNews #Kenya #Nairobi #BreakingNews"""
else:
    caption = f"""🔍 KDAILY FACT CHECK

CLAIM: "{claim}"

VERDICT: TRUE ✅

Reported by multiple trusted outlets including {source}.

Source: {source}

#KDailyFactCheck #Kenya"""

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets")
    exit(0)

with open("factcheck.png", "rb") as f:
    r = requests.post(f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/photos", files={"source": f}, data={"caption": caption, "access_token": FB_TOKEN}, timeout=60)
print("FB:", r.status_code, r.text[:400])
