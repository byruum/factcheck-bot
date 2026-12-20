import os, requests
from datetime import datetime, timedelta

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

POSTS = [
    {
        "day": 0,
        "text": """Do you know you can post on Facebook even when you are sleeping.

It is called autoposting.

You write 7 posts on Sunday, Facebook posts them for you all week.

Be honest. How many days did your page go silent last week because you were busy. Tell me the number. Mine was 3 days before I learned this.

DailyDigital Autoposting LearnWithMe"""
    },
    {
        "day": 1,
        "text": """How autoposting really works.

You write 7 posts on Sunday. You schedule them in Meta Business Suite. Facebook posts them daily at 7pm.

No app. No paying anyone.

What is stopping you from trying it. Is it that you do not know how, or you do not believe it works. Tell me which one."""
    },
    {
        "day": 2,
        "text": """3 ways people kill their page with autoposting.

First, they use fake Play Store apps that ask for password, then the page gets stolen. Second, they post 20 times a day, Facebook thinks it is spam. Third, they schedule and disappear, they never reply to comments.

Which one have you seen someone do. Just tell us what happened, no need to mention names."""
    },
    {
        "day": 3,
        "text": """Best time to autopost in Kenya.

Morning 7am to 8am. Lunch 1pm to 2pm. Evening 7pm to 9pm.

I use 7pm because that is when people are on their phones after work.

Quick test. What time is it right now on your phone when you see this. Drop the time and where you are. Eldoret, Nairobi, Kisumu, Mombasa. Let us see who is online."""
    },
    {
        "day": 4,
        "text": """Free tools for autoposting.

Meta Business Suite is free, official and safest. Buffer has a free plan.

Someone in Eldoret was charging 2000 shillings to teach this. You just got it free.

If someone charged you before to teach you Facebook scheduling, how much did they ask. I want to hear the craziest price."""
    },
    {
        "day": 5,
        "text": """My weekly system.

Sunday I write 7 posts and schedule all. Monday to Saturday I only reply to comments. Sunday I repeat.

I do not post when I feel like it. I post when my followers are online.

What is your biggest problem with posting. Is it no ideas, no time, or fear people will laugh. Pick one and explain in one line."""
    },
    {
        "day": 6,
        "text": """This whole week I posted every day without stress. That is the power of autoposting.

Next week we go deeper. Coding, web development and money ideas.

If you could learn only one skill in 2026 that can pay you, building websites, coding, or selling digital products, which one would you pick and why. Do not just say the name, tell me why you need the money."""
    },
]

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets - set FB_PAGE_TOKEN and FB_PAGE_ID")
    exit(0)

for post in POSTS:
    publish_time = datetime.now() + timedelta(days=post["day"]+1)
    publish_time = publish_time.replace(hour=16, minute=0, second=0, microsecond=0)
    unix_time = int(publish_time.timestamp())

    r = requests.post(
        f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/feed",
        data={
            "message": post["text"],
            "access_token": FB_TOKEN,
            "published": False,
            "scheduled_publish_time": unix_time
        },
        timeout=60
    )
    print(f"Day {post['day']+1} scheduled for {publish_time}: {r.status_code} {r.text[:300]}")

print("DONE - All 7 autoposting posts scheduled!")
