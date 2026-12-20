import os, requests
from datetime import datetime, timedelta

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

# 14 POSTS - 2 PER DAY - NO AI SIGNS, NO EMOJIS
POSTS = [
    # MONDAY
    {"day": 0, "hour": 5, "text": """Do you know you can post on Facebook even when you are sleeping.

It is called autoposting.

You write posts on Sunday, Facebook posts them for you all week.

Be honest. How many days did your page go silent last week because you were busy. Tell me the number. Mine was 3 days before I learned this."""},
    {"day": 0, "hour": 16, "text": """Many people think autoposting means a robot will reply to comments for you. It does not.

Autoposting only posts. You still have to reply yourself.

If you schedule a post and someone comments, who should reply. You or the robot. Tell me what you think."""},

    # TUESDAY
    {"day": 1, "hour": 5, "text": """How autoposting really works.

You write 7 posts on Sunday. You schedule them in Meta Business Suite. Facebook posts them daily.

No app. No paying anyone.

What is stopping you from trying it. Is it that you do not know how, or you do not believe it works. Tell me which one."""},
    {"day": 1, "hour": 16, "text": """I used to wait until I felt motivated to post. That is why my page died.

Now I post on schedule, even when I do not feel like it.

Do you post when you feel like it, or do you have a fixed time. What time do you normally post."""},

    # WEDNESDAY
    {"day": 2, "hour": 5, "text": """3 ways people kill their page with autoposting.

First, they use fake Play Store apps that ask for password, then the page gets stolen. Second, they post 20 times a day, Facebook thinks it is spam. Third, they schedule and disappear, they never reply to comments.

Which one have you seen someone do. Just tell us what happened, no need to mention names."""},
    {"day": 2, "hour": 16, "text": """Someone told me autoposting will make Facebook reduce your reach. That is not true.

What reduces reach is posting boring content and never replying.

Have you ever posted something and got zero likes. What did you post. Let us learn from it."""},

    # THURSDAY
    {"day": 3, "hour": 5, "text": """Best time to autopost in Kenya.

Morning 7am to 8am. Lunch 1pm to 2pm. Evening 7pm to 9pm.

I use 8am and 7pm because that is when people are on their phones.

Quick test. What time is it right now on your phone when you see this. Drop the time and where you are. Eldoret, Nairobi, Kisumu, Mombasa."""},
    {"day": 3, "hour": 16, "text": """If you post only once a day, Facebook forgets you fast. If you post twice, morning and evening, you stay on peoples feed.

How many times do you think a small page should post in a day. Once, twice, or three times. Defend your answer."""},

    # FRIDAY
    {"day": 4, "hour": 5, "text": """Free tools for autoposting.

Meta Business Suite is free, official and safest. Buffer has a free plan.

Someone in Eldoret was charging 2000 shillings to teach this. You just got it free.

If someone charged you before to teach you Facebook scheduling, how much did they ask. I want to hear the craziest price."""},
    {"day": 4, "hour": 16, "text": """Do not pay anyone to autopost for you. You can do it yourself in 10 minutes.

The real money is not in autoposting. The real money is in what you post.

What do you post about on your page. Your business, your church, your content. Tell me, maybe I will follow you."""},

    # SATURDAY
    {"day": 5, "hour": 5, "text": """My weekly system.

Sunday I write posts and schedule all. Monday to Saturday I only reply to comments. Sunday I repeat.

I do not post when I feel like it. I post when my followers are online.

What is your biggest problem with posting. Is it no ideas, no time, or fear people will laugh. Pick one and explain in one line."""},
    {"day": 5, "hour": 16, "text": """Saturday is when most pages go quiet. That is your chance.

While others are resting, your scheduled post is still working.

Do you think Saturday is a good day to post or a bad day. Why."""},

    # SUNDAY
    {"day": 6, "hour": 5, "text": """This whole week I posted twice every day without stress. That is the power of autoposting.

I wrote everything on Sunday.

If you followed this week, you saw it work live. Which post this week helped you most. Monday, Tuesday, Wednesday, Thursday, Friday or Saturday."""},
    {"day": 6, "hour": 16, "text": """Next week we go deeper. Coding, web development and money ideas.

If you could learn only one skill in 2026 that can pay you, building websites, coding, or selling digital products, which one would you pick and why. Do not just say the name, tell me why you need the money."""},
]

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets - set FB_PAGE_TOKEN and FB_PAGE_ID")
    exit(0)

for i, post in enumerate(POSTS):
    publish_time = datetime.now() + timedelta(days=post["day"]+1)
    publish_time = publish_time.replace(hour=post["hour"], minute=0, second=0, microsecond=0)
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
    print(f"Post {i+1} scheduled for {publish_time}: {r.status_code} {r.text[:300]}")

print("DONE - All 14 posts scheduled, 2 per day!")
