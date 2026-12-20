import os, requests

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

url = f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/scheduled_posts"
params = {"access_token": FB_TOKEN, "limit": 100}

r = requests.get(url, params=params)
data = r.json()
posts = data.get("data", [])

print(f"Found {len(posts)} scheduled posts")

for p in posts:
    post_id = p["id"]
    d = requests.delete(f"https://graph.facebook.com/v19.0/{post_id}", params={"access_token": FB_TOKEN})
    print(f"Deleted {post_id} : {d.status_code} {d.text[:100]}")

print("DONE")
