import json, os, random
from datetime import date

# Load claims
try:
    with open("claims.json") as f:
        claims = json.load(f)
except:
    claims = [{"claim": "eCitizen leaked data of 32M Kenyans", "verdict": "FALSE", "evidence": "No official breach report from eCitizen or ODPC. Viral screenshots were unverified.", "source": "https://www.odpc.go.ke"}]

# Pick today's claim
claim = claims[date.today().day % len(claims)]
verdict = claim["verdict"]

emoji = {"TRUE": "✅", "FALSE": "❌", "MISLEADING": "⚠️"}.get(verdict, "❓")

post = f"""CLAIM: "{claim['claim']}"

VERDICT: {emoji} {verdict}

EVIDENCE:
{claim['evidence']}

Source: {claim['source']}

#FactCheckKenya #KDailyFactCheck
Follow KDaily Fact Check for verified truth 🇰🇪
"""

os.makedirs("output", exist_ok=True)
with open(f"output/post-{date.today()}.txt", "w") as f:
    f.write(post)

print("--- DRAFT READY ---")
print(post)
print("-------------------")

# Post to Facebook if token exists
token = os.getenv("FB_PAGE_TOKEN")
page_id = os.getenv("FB_PAGE_ID")
if token and page_id:
    import requests
    r = requests.post(f"https://graph.facebook.com/v18.0/{page_id}/feed", data={"message": post, "access_token": token})
    print("Facebook:", r.text)
else:
    print("No FB token - draft saved only. Approve manually.")
