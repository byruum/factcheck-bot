import json, os, textwrap
from datetime import date
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(__file__)

try:
    with open(os.path.join(BASE, "claims.json")) as f:
        claims = json.load(f)
except:
    claims = [{"claim": "eCitizen leaked data of 32M Kenyans", "verdict": "FALSE", "evidence": "No official breach report from eCitizen or ODPC. Viral screenshots were unverified.", "source": "https://www.odpc.go.ke"}]

claim = claims[date.today().day % len(claims)]
verdict = claim["verdict"].upper()
claim_text = claim["claim"]
evidence_text = claim["evidence"]
source = claim.get("source", "")
emoji = {"TRUE": "✅", "FALSE": "❌", "MISLEADING": "⚠️"}.get(verdict, "❓")

caption = f"""CLAIM: "{claim_text}"

VERDICT: {emoji} {verdict}

EVIDENCE:
{evidence_text}

Source: {source}

#FactCheckKenya #KDailyFactCheck
Follow KDaily Fact Check for verified truth 🇰🇪
"""

def get_font(size, bold=False):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    except:
        return ImageFont.load_default()

def make_image():
    W, H = 1080, 1080
    img = Image.new("RGB", (W, H), (10, 25, 60))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 110], fill=(0, 0, 0))
    draw.text((40, 30), "KDAILY", font=get_font(48, True), fill="white")
    draw.rectangle([860, 25, 1040, 80], fill=(220, 30, 30))
    draw.text((880, 35), "FACT CHECK", font=get_font(22, True), fill="white")
    colors = {"TRUE": (0, 180, 80), "FALSE": (220, 30, 30), "MISLEADING": (240, 180, 0)}
    color = colors.get(verdict, (0, 180, 80))
    draw.rounded_rectangle([300, 160, 780, 250], radius=40, fill=color)
    draw.text((360, 185), f"VERDICT: {verdict}", font=get_font(36, True), fill="white")
    y = 300
    for line in textwrap.wrap(claim_text, width=26):
        draw.text((70, y), line, font=get_font(48, True), fill="white")
        y += 65
    draw.rounded_rectangle([60, 650, 1020, 960], radius=20, fill="white")
    draw.text((90, 675), "EVIDENCE:", font=get_font(32, True), fill="black")
    y = 730
    for line in textwrap.wrap(evidence_text, width=48):
        draw.text((90, y), line, font=get_font(28), fill=(30, 30, 30))
        y += 40
        if y > 900:
            break
    draw.text((40, 1000), "#KDailyFactCheck  |  Follow KDaily Fact Check", font=get_font(26, True), fill="white")
    path = os.path.join(BASE, "post.png")
    img.save(path)
    return path

os.makedirs(os.path.join(BASE, "output"), exist_ok=True)
img_path = make_image()
print(caption)
print(f"Image saved: {img_path}")

token = os.getenv("FB_PAGE_TOKEN")
page_id = os.getenv("FB_PAGE_ID")
if token and page_id:
    import requests
    url = f"https://graph.facebook.com/v22.0/{page_id}/photos"
    with open(img_path, "rb") as f:
        r = requests.post(url, params={"access_token": token, "caption": caption}, files={"source": f})
    print("Facebook:", r.text)
else:
    print("No FB token - image saved only.")
