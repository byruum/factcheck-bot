import os, requests
from datetime import datetime, timedelta

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

WEEKS = {
1: [
"""Do you know you can post on Facebook even when you are sleeping.

It is called autoposting.

You write posts on Sunday.

Facebook posts them for you all week.

Be honest.

How many days did your page go silent last week because you were busy.

Tell me the number.""",
"""Many people think autoposting means a robot will reply to comments for you.

It does not.

Autoposting only posts.

You still have to reply yourself.

If you schedule a post and someone comments, who should reply.

You or the robot.""",
"""How autoposting really works.

You write posts on Sunday.

You schedule them in Meta Business Suite.

Facebook posts them daily.

No app.

No paying anyone.

What is stopping you from trying it.

Is it that you do not know how, or you do not believe it works.""",
"""I used to wait until I felt motivated to post.

That is why my page died.

Now I post on schedule, even when I do not feel like it.

Do you post when you feel like it, or do you have a fixed time.

What time do you normally post.""",
"""3 ways people kill their page with autoposting.

First, they use fake Play Store apps that ask for password.

Then the page gets stolen.

Second, they post 20 times a day.

Facebook thinks it is spam.

Third, they schedule and disappear.

They never reply to comments.

Which one have you seen someone do.""",
"""Someone told me autoposting will make Facebook reduce your reach.

That is not true.

What reduces reach is posting boring content and never replying.

Have you ever posted something and got zero likes.

What did you post.""",
"""Best time to autopost in Kenya.

Morning 7am to 8am.

Lunch 1pm to 2pm.

Evening 7pm to 9pm.

I use 8am and 7pm.

That is when people are on their phones.

What time is it right now on your phone when you see this.

Drop the time and where you are.""",
"""If you post only once a day, Facebook forgets you fast.

If you post twice, morning and evening, you stay on peoples feed.

How many times do you think a small page should post in a day.

Once.

Twice.

Or three times.""",
"""Free tools for autoposting.

Meta Business Suite is free.

It is official and safest.

Buffer has a free plan.

Someone in Nairobi was charging 2000 shillings to teach this.

You just got it free.

If someone charged you before, how much did they ask.""",
"""Do not pay anyone to autopost for you.

You can do it yourself in 10 minutes.

The real money is not in autoposting.

The real money is in what you post.

What do you post about on your page.

Your business.

Your church.

Your content.""",
"""My weekly system.

Sunday I write posts and schedule all.

Monday to Saturday I only reply to comments.

Sunday I repeat.

I do not post when I feel like it.

I post when my followers are online.

What is your biggest problem with posting.

Is it no ideas.

No time.

Or fear people will laugh.""",
"""Saturday is when most pages go quiet.

That is your chance.

While others are resting, your scheduled post is still working.

Do you think Saturday is a good day to post or a bad day.

Why.""",
"""This whole week I posted twice every day without stress.

That is the power of autoposting.

I wrote everything on Sunday.

Which post this week helped you most.

Monday.

Tuesday.

Wednesday.

Thursday.

Friday.

Or Saturday.""",
"""Next week we go deeper.

Coding.

Web development.

And money ideas.

If you could learn only one skill in 2026 that can pay you, which one would you pick.

Building websites.

Coding.

Or selling digital products.

Tell me why you need the money."""
],
2: [
"""What is coding in simple language.

Coding is giving your phone instructions.

When you click Like on Facebook, someone wrote code that says turn it blue and add 1.

That is it.

You can learn it.

Have you ever tried to learn coding before.

What stopped you.""",
"""You do not need a laptop to start learning coding.

You can start on your phone.

Use SoloLearn.

Use Mimo.

Use W3Schools.

30 minutes per day is enough.

Are you learning on phone or laptop.""",
"""HTML is the body of a website.

CSS is the clothes.

JavaScript is the brain.

If you learn HTML and CSS, you can already build a simple website.

Which one do you want me to teach first.

HTML or CSS.""",
"""Many people think coding is only for smart people.

That is a lie.

Coding is for patient people.

You fail.

You try again.

You fail again.

Then it works.

How many times have you given up on something because it was hard at first.""",
"""Python is the easiest language to start with.

It reads like English.

Print hello is just print hello.

No big grammar.

Would you like me to post one small Python lesson tomorrow.

Say yes if you want it.""",
"""Do not learn 5 languages at once.

Pick one.

Learn it well.

Then move to the next.

If you had to pick one language for 2026, Python or JavaScript.

Which one and why.""",
"""Coding is not about memorizing.

It is about solving problems.

Google is allowed.

Even experts google every day.

Did you know that.

What did you think coders do when they get stuck.""",
"""What can you build after 1 month of coding.

A simple personal website.

A calculator app.

A to do list.

Small things.

But real things.

Which of those 3 would you build first.""",
"""Your first code should be ugly.

My first website was ugly.

It had no color.

It had no style.

But it worked.

And that feeling made me continue.

Show me your first code if you have one.

Even if it is ugly.""",
"""How much time do you need to learn coding.

Not 8 hours a day.

30 minutes a day.

Every day.

For 90 days.

Can you give 30 minutes a day for 90 days.

Be honest.""",
"""Coding jobs do not ask for your degree first.

They ask for what you built.

Show them 3 small projects.

That is your CV.

Do you have even one project you built.

Tell me about it.""",
"""Stop watching 100 coding tutorials.

Watch one.

Then build one thing.

Then watch the next.

Tutorials without practice is wasting time.

How many tutorials have you watched without building anything.""",
"""This week we learned coding basics.

Next week we learn web development.

Building real websites people can pay for.

What is one website you wish existed in Kenya.

Tell me the idea.""",
"""If coding could pay your rent in 6 months, would you stay consistent.

Or would you quit in week 2.

Be honest.

What makes you quit things early."""
],
3: [
"""A website has 3 parts.

That is all.

HTML is structure.

CSS is beauty.

JavaScript is movement.

If you learn HTML and CSS, you can build a website and charge for it.

Which part scares you most.""",
"""What does a business in Nairobi need on a website.

Their name.

What they sell.

Their location.

Their WhatsApp number.

That is it.

No need for big things.

Which shop near you has no website yet.""",
"""How much can you charge for a simple website in Kenya.

Simple business website.

5000 to 15000.

Church or school website.

10000 to 30000.

Online shop.

20000 and above.

If someone asked you to build a website today, would you say yes or not yet.""",
"""Do not build a website for free for everyone.

Build one free for your portfolio.

Then charge the next person.

Free for everyone means you will burn out.

Have you ever worked for free and regretted it.""",
"""What is a domain name.

It is your address on the internet.

Like www dot yourshop dot com.

It costs about 1000 to 1500 per year.

What name would you give your website if you had one today.""",
"""What is hosting.

It is rent for your website to live on the internet.

You can start with free hosting.

Netlify.

Vercel.

GitHub Pages.

All free.

Did you know free hosting exists.""",
"""A good website loads fast.

If it takes more than 3 seconds, people leave.

Big photos make it slow.

Compress your photos before you upload.

Have you ever left a website because it was too slow.""",
"""Your website does not need to be perfect.

It needs to be clear.

Who are you.

What do you sell.

How can they reach you.

That is enough.

What is the most confusing website you have ever seen.""",
"""How to get your first website client.

Go to a shop with no website.

Show them a demo on your phone.

Say I can make this for your shop.

Ask for 5000.

Who is the first shop you would approach.""",
"""WordPress or coding from scratch.

WordPress is faster for clients.

Coding from scratch gives you more control.

For beginners, start with WordPress.

Then learn coding later.

Which one would you start with.""",
"""Every website needs WhatsApp button.

Kenyans do not like forms.

They like WhatsApp.

Add a green WhatsApp button.

Your sales will go up.

Do you prefer to WhatsApp a seller or fill a form.""",
"""Do not copy another website fully.

Take inspiration.

Then make your own version.

Copying gets you in trouble.

And clients will know.

Have you ever seen two shops with the same website.""",
"""This week we learned web development.

Next week we learn money ideas.

How to turn these skills into cash.

What is one skill you have now that you have never charged for.""",
"""If you built a website for a church in your area, what would you put on it.

Service times.

Location.

Pastor message.

Or giving number.

Tell me."""
],
4: [
"""Do not start business with money.

Start with a skill.

One skill gives you many ways to earn.

If you learn to build websites, you can build for shops.

You can build for churches.

You can sell templates online.

One skill.

Three incomes.

Which one would you try first.""",
"""5 digital ideas with zero capital.

One, build simple websites.

Two, manage Facebook pages for shops.

Three, write captions for businesses.

Four, design simple posters on Canva.

Five, teach what you learn online.

Which of these 5 can you start this week.""",
"""People pay for solutions, not for skills.

Do not say I know HTML.

Say I can make your shop get more customers on WhatsApp.

That is what they pay for.

What problem can you solve for a shop near you.""",
"""Stop waiting for capital.

Capital is not your problem.

Customers are your problem.

If you have 3 customers, capital will follow.

How many customers do you have right now.

Be honest.""",
"""How to price your work.

Do not charge by hours.

Charge by value.

If your website brings a shop 10 customers, it is worth more than 5000.

What is the lowest price you have ever charged for your work.

Did you regret it.""",
"""Your first client is not on the internet.

Your first client is near you.

Your church.

Your school.

Your estate shop.

Go and talk to them.

Who is the closest person who can pay you this week.""",
"""Money idea: Facebook page management.

Many shops have a page but never post.

Offer to post for them twice a day.

Charge 3000 per month per shop.

3 shops is 9000 per month.

Would you do this job.

Why or why not.""",
"""Money idea: Sell what you learn.

You learn autoposting today.

You teach it tomorrow.

You charge for a class on Saturday.

That is how teachers make money.

What did you learn this month that you can teach someone else.""",
"""Do not spend your first profit on clothes.

Spend it on learning.

Buy data.

Buy a course.

Buy a domain.

Your future self will thank you.

What did you spend your last profit on.""",
"""Rich mindset: Learn a skill first, money follows.

Broke mindset: Wait for money first, then learn.

Which mindset have you been using this year.

Tell me one example.""",
"""How to get paid on M-Pesa for digital work.

Use Till.

Use Paybill.

Or just send invoice on WhatsApp.

Do not make it hard for clients to pay you.

How do you currently get paid.""",
"""Side hustle is not shameful.

Your salary pays bills.

Your side hustle builds freedom.

Keep your job.

Build your skill at night.

Do you have a job and a side hustle.

What is your side hustle.""",
"""This week we learned money ideas.

Next week we learn how to grow your page.

So more people see your work.

What is one money idea from this week you will try.

Tell me the exact day you will start.""",
"""If I gave you 5000 shillings today to start a digital business, what would you do with it.

Buy data.

Buy domain.

Or buy food.

Be honest."""
],
5: [
"""Growing a page is not about luck.

It is about consistency.

Post twice a day.

Reply to every comment.

Do it for 90 days.

How many days have you been consistent so far.""",
"""Facebook pushes posts with comments, not likes.

Likes are cheap.

Comments are gold.

Ask questions that need a long answer.

What is the last post you commented on.

Why did you comment.""",
"""Share your post to 3 groups after posting.

Not 30 groups.

3 groups.

Relevant groups.

Spam gets you banned.

Which groups do you share to.""",
"""Your bio is your shop window.

Do not write just my name.

Write what you do.

Write who you help.

Write how to reach you.

What does your bio say right now.""",
"""Use your real face or your work.

People trust faces.

People trust results.

Show your work.

Show your client websites.

Show your progress.

Do you show your face on your page or hide.""",
"""Collaboration beats competition.

Find a page like yours.

Do a live together.

Share each others posts.

Both pages grow.

Who would you like to collaborate with.""",
"""Do not buy followers.

Bought followers never comment.

Never buy.

Facebook will kill your reach.

Have you ever bought followers.

What happened after.""",
"""One viral post does not make you rich.

100 good posts make you trusted.

Trust makes you money.

Are you chasing viral or chasing trust.

Be honest.""",
"""Reply to comments in the first hour.

Facebook sees activity.

It pushes your post to more people.

I reply to every comment myself.

How fast do you reply to comments on your page.""",
"""Ask your followers to share.

Do not be shy.

Say if this helped you, share it to one person.

One share brings 10 new eyes.

When was the last time you shared a post that helped you.""",
"""Your page needs a series.

Not random posts.

Week 1 autoposting.

Week 2 coding.

Week 3 websites.

People follow series.

What series should I do next.""",
"""Check your insights every Sunday.

Which post got most comments.

Do more of that.

Which post got zero.

Stop doing that.

Do you check your insights.""",
"""5 weeks ago you started learning with me.

Autoposting.

Coding.

Web development.

Money ideas.

Growing your page.

Which week changed you most.

Tell me one thing you did differently because of this page.""",
"""This is week 5.

We are not stopping.

Next month we go to Level 2.

Building real projects and getting real clients.

If you are still here after 5 weeks, comment I AM STILL HERE.

I want to count my real followers."""
],
}

if not FB_TOKEN or not FB_PAGE_ID:
    print("Missing FB secrets")
    exit(0)

HOURS = [5, 16]
count = 0

for week_num in [1, 2, 3, 4, 5]:
    texts = WEEKS[week_num]
    for i, text in enumerate(texts):
        day_in_week = i // 2
        hour = HOURS[i % 2]
        total_days = (week_num - 1) * 7 + day_in_week + 1
        publish_time = datetime.now() + timedelta(days=total_days)
        publish_time = publish_time.replace(hour=hour, minute=0, second=0, microsecond=0)
        unix_time = int(publish_time.timestamp())

        r = requests.post(
            f"https://graph.facebook.com/v19.0/{FB_PAGE_ID}/feed",
            data={
                "message": text,
                "access_token": FB_TOKEN,
                "published": False,
                "scheduled_publish_time": unix_time
            },
            timeout=60
        )
        count += 1
        print(f"Week {week_num} Post {i+1} for {publish_time}: {r.status_code} {r.text[:200]}")

print(f"DONE - All {count} posts scheduled for 5 weeks, 2 per day!")
