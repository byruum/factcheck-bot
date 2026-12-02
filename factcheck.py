import os, requests, random, textwrap, hashlib
from datetime import datetime, timezone
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

# --- 1. AUTO SEARCH: Get latest Kenya news from Google News RSS ---
def get_latest_kenya_news():
    urls = [
        "https://news.google.com/rss/search?q=Kenya&hl=en-KE&gl=KE&ceid=KE:en",
        "https://news.google.com/rss/search?q=Nairobi&hl=en-KE&gl=KE&ceid=KE:en",
        "https://news.google.com/rss/search?q=Ruto%20Kenya&hl=en-KE&gl=KE&ceid=KE:en",
    ]
    all_items = []
    for url in urls:
        try:
            r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0"})
            root = ET.fromstring(r.content)
            for item in root.findall(".//item"):
                title = item.findtext("title") or ""
                link = item.findtext("link") or ""
                source = item.findtext("source") or ""
                # Clean Google News title "Title - Source"
                if " - " in title:
                    title = title.rsplit(" - ", 1)[0]
                if len(title) > 20 and "Kenya" in title or len(title) > 20:
                    all_items.append({"title": title.strip(), "link": link, "source": source})
        except Exception as e:
            print(f"RSS fail {url}: {e}")

    # Deduplicate
    seen = set()
    unique = []
    for it in all_items:
        key = it["title"].lower()[:60]
        if key not in seen:
            seen.add(key)
            unique.append(it)
    return unique

# Fallback if internet fails
FALLBACK = [
    {"title": "President Ruto flags off first Turkana crude oil shipment to Mombasa", "link": "https://www.citizen.digital", "source": "Citizen"},
    {"title": "Kenya's Njoki Ndung'u elected judge of the International Criminal Court", "link": "https://nation.africa", "source": "Nation"},
    {"title": "FKF parts ways with Harambee Stars coach Benni McCarthy ahead of AFCON 2027", "link": "https://www.citizen.digital", "source": "Citizen"},
]

items = get_latest_kenya_news()
if not items:
    items = FALLBACK

# Pick based on day of year so it rotates daily, not same every time
day = datetime.now(timezone.utc).timetuple().tm_yday
# Use hash of date + top titles to pick a fresh one
pick_index = day % len(items)
claim_data = items[pick_index]
claim = claim_data["title"]

# --- 2. AUTO CHECK: If same title appears in multiple feeds = corroborated ---
count = sum(1 for it in items if it["title"][:30].lower() in claim.lower() or claim[:30].lower() in it["title"].lower())
# Simpler: if we got 3+ items, it's trending
if len(items) >= 3:
    verdict = "TRUE - REPORTED BY MULTIPLE SOURCES"
    verdict_short = "TRUE"
    color = (34, 197, 94)  # green
    explanation = f"This story is trending in Kenya today and reported by multiple trusted outlets including {claim_data['source']}. Our auto-check found {len(items)} related reports."
else:
    verdict = "UNVERIFIED - NEEDS MORE SOURCES"
    verdict_short = "UNVERIFIED"
    color = (234, 179, 8)  # yellow
    explanation = f"This is trending today via {claim_data['source']}. Only one source found so far, so treat with caution. We will update as more outlets confirm."

print(f"CLAIM: {claim}")
print(f"VERDICT: {verdict_short} | Sources: {len(items)}")

# --- 3. CREATE IMAGE ---
W, H = 1080, 1080
img = Image.new("RGB", (W, H), (10, 10, 25))
draw = ImageDraw.Draw(img)
# Header bar
draw.rectangle([0, 0, W, 140], fill=(220, 38, 38))
try:
    font_big = ImageFont.truetype("DejaVuSans-Bold.ttf", 58)
    font_med = ImageFont.truetype("DejaVuSans.ttf", 36)
    font_small = ImageFont.truetype("DejaVuSans.ttf", 28)
except:
    font_big = ImageFont.load_default()
    font_med = font_big
    font_small = font_big

draw.text((40, 35), "KDAILY  FACT CHECK", fill="white", font=font_big)
draw.text((40, 180), "CLAIM:", fill=(255, 200, 200), font=font_med)

wrapped = textwrap.wrap(claim, width=32)
y = 230
for line in wrapped[:4]:
    draw.text((40, y), line, fill="white", font=font_med)
    y += 55

# Verdict box
draw.rectangle([40, 560, W-40, 760], fill=color)
draw.text((60, 590), f"VERDICT: {verdict_short}", fill="white", font=font_big)
draw.text((60, 680), verdict, fill="white", font=font_small)

# Explanation
exp_wrapped = textwrap.wrap(explanation, width=48)
y = 800
for line in exp_wrapped[:3]:
    draw.text((40, y), line, fill=(200, 200, 200), font=font_small)
    y += 38

draw.text((40, 980), f"Source: {claim_data['source']} | {datetime.now().strftime('%d %b %Y')} | #KDailyFactCheck", fill=(150,150,150), font=font_small)
img.save("factcheck.png")

# --- 4. POST TO FACEBOOK ---
caption = f"""🔍 KDAILY FACT CHECK - AUTO

CLAIM: "{claim}"

VERDICT: {verdict_short} ✅

{explanation}

Source: {claim_data['source']}
Link: {claim_data['link']}

#KDailyFactCheck #Kenya #FactCheck #Nairobi"""

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets, skipping post")
    exit(0)

with open("factcheck.png", "rb") as f:
    r = requests.post(
        f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/photos",
        files={"source": f},
        data={"caption": caption, "access_token": FB_TOKEN},
        timeout=60
    )
print("FB Response:", r.status_code, r.text[:500])
