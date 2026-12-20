import os, requests
from datetime import datetime, timedelta

FB_TOKEN = os.environ.get("FB_PAGE_TOKEN")
FB_PAGE_ID = os.environ.get("FB_PAGE_ID")

WEEKS = {
1: [
"""Most pages do not die because the owner is lazy. They die because the owner has to decide every day what to post. Decision is what kills you. Not laziness.

I use a simple system. Sunday I write 14 posts. I put them in a calendar. Morning post teaches. Evening post asks a question. Morning post builds trust. Evening post gets comments. That is the pattern.

The trap is this. If you schedule and disappear, Facebook will still post for you, but nobody will trust you. You must reply in the first hour. That first hour tells Facebook your post is alive.

If you are sharp, copy the pattern. Teach in the morning. Ask at night.
If you are slow, do only this today. Write 2 posts. Schedule them for tomorrow. Nothing else.
If you are Gen Z and you hate boring pages, this is why your page feels dead. You post when you feel like it. The algorithm does not work on feelings. It works on pattern.

What part is killing your page. Is it ideas, time, or you never reply.""",
"""Many people think autoposting means a robot will reply for you. That is false. Autoposting only puts the post out. Replying is still your job.

Think of it like a shop. Autoposting opens the shop in the morning. You still have to serve the customer when they enter. If you open the shop and go to sleep, customers will leave and never come back.

I learned this the hard way. I scheduled 7 posts. I got comments. I ignored them for 2 days. Facebook stopped showing my next posts. Not because autoposting is bad. Because I was absent.

If you are sharp, set a rule. Reply within 60 minutes.
If you are slow, reply to only 3 comments per post. That is enough to start.
If you are Gen Z, treat comments like DMs. People comment because they want to be seen. If you ignore them, they will follow someone who sees them.

Do you reply to comments, or do you post and disappear. Be honest.""",
"""How autoposting really works behind the scenes. You write the post. You pick a time. Facebook stores it. At that time Facebook publishes it as if you pressed post yourself.

There is no magic app. There is no secret hack. Meta Business Suite does this for free. It is official. It is safe.

The real skill is not scheduling. The real skill is writing 14 posts that are not boring. Anyone can schedule. Few people can write something worth reading.

Here is my test. Before I schedule a post, I ask 3 questions. Does it teach one thing. Does it use a real example. Does it make the reader want to reply. If the answer is no to any of them, I rewrite it.

If you are sharp, use that 3 question test on your next post.
If you are slow, write one post today and test it with those 3 questions.
If you are Gen Z, do not post just to post. One strong post beats 10 empty posts.

What is stopping you. You do not know how to schedule, or you do not know what to write.""",
"""I used to wait until I felt motivated to post. That is why my page died for 3 weeks. Motivation is not a system. Motivation comes and goes. A calendar does not.

Here is what changed my page. I fixed my posting time. 8am and 7pm. Every day. No debate. No feeling check. I write on Sunday. I schedule. Then I live my life.

People started to expect my posts. At 8am they knew a lesson was coming. At 7pm they knew a question was coming. Expectation builds habit. Habit builds trust.

If you are sharp, fix your time today and never change it for 30 days.
If you are slow, pick only one time. 7pm only. Do that for 2 weeks.
If you are Gen Z, you already know this from TikTok. Creators who post at the same time grow faster. Facebook is the same.

Do you post when you feel like it, or do you have a fixed time. What is your time.""",
"""3 ways people kill their page with autoposting. I have seen all 3 in Nairobi.

First, they download a fake app from Play Store that asks for their Facebook password. The page gets stolen in one night. Never give your password to any app. Use only Meta Business Suite.

Second, they post 20 times a day. Facebook thinks it is spam. Your reach drops to zero. Two posts a day is enough. Quality beats quantity.

Third, they schedule and disappear. They never reply. They never read comments. Followers feel ignored. They unfollow quietly.

If you are sharp, audit your page today. Which of the 3 are you doing.
If you are slow, fix only one. Stop using any third party app.
If you are Gen Z, you know fake apps. If an app asks for your password, it is a trap. No real tool asks for it.

Which one have you seen someone do. Tell the story without naming the person.""",
"""Someone told me autoposting will reduce your reach. That is not true. What reduces reach is boring content plus zero replies.

Facebook measures one thing. Did people stop, read, and talk. If people stop and talk, Facebook shows it to more people. If people scroll past, Facebook hides it.

So the problem is not the tool. The problem is the post. A post that says good morning everyone will get zero comments. A post that says I lost 5000 shillings because I trusted a fake app will get 50 comments. Same tool. Different story.

If you are sharp, study your last 10 posts. Which one got most comments. Do more of that type.
If you are slow, stop posting good morning. Post one real mistake you made. People love real stories.
If you are Gen Z, you already scroll past boring posts. Your followers do the same to you. Make them stop.

Have you ever posted something and got zero likes. What did you post. Paste the idea here.""",
"""Best time to post in Kenya is not a secret. It is about human behaviour.

Morning 7am to 8am. People are in matatu. They are on their phones. They are not working yet.
Lunch 1pm to 2pm. People are eating. They are scrolling.
Evening 7pm to 9pm. People are home. They are tired. They want stories.

I use 8am and 7pm. Morning I teach. Evening I ask. That balance works.

But here is the deeper point. Time only works if the content is good. A bad post at 7pm will still fail. A good post at 10am will still win. Time helps good content. It cannot save bad content.

If you are sharp, test 8am and 7pm for 14 days and check insights.
If you are slow, pick 7pm only for now.
If you are Gen Z, check your own habit. What time are you most on your phone. That is when your followers are also online.

What time is it on your phone right now. Drop the time and your town.""",
"""If you post once a day, Facebook forgets you fast. If you post twice, morning and evening, you stay on the feed. This is not about spamming. It is about presence.

Think of a shop in town. If the shop opens once a week, people forget it exists. If it opens every day, people remember it. Facebook is the same. Your page is a shop. Open it twice a day.

But twice a day does not mean twice the noise. It means one lesson and one conversation. Lesson builds authority. Conversation builds community. You need both.

If you are sharp, plan your week like this. 7 lessons. 7 questions. That is 14 posts.
If you are slow, plan only 2 days. 2 lessons. 2 questions. Then repeat.
If you are Gen Z, you know consistency wins on TikTok. Same rule here. The algorithm rewards people who show up.

How many times do you think a small page should post in a day. Once, twice, or three times. Why.""",
"""Free tools for autoposting. Meta Business Suite is free. It is official and safest. Buffer has a free plan. That is enough to start.

Someone in Nairobi was charging 2000 shillings to teach this. You just got it free. The information is not the problem. The execution is the problem.

Many people pay for knowledge, then never use it. They buy a course. They watch it. They do nothing. Knowledge without action is entertainment.

If you are sharp, do not buy another course this month. Use what you already know. Schedule 14 posts this Sunday.
If you are slow, learn only Meta Business Suite today. Open it. Click create post. Click schedule. That is your lesson.
If you are Gen Z, you have YouTube, TikTok, and free tools. You do not lack information. You lack a deadline. Set your deadline to Sunday.

If someone charged you before to teach autoposting, how much did they ask. And did you actually use it.""",
"""Do not pay anyone to autopost for you. You can do it yourself in 10 minutes. The real money is not in autoposting. The real money is in what you post.

Autoposting is like buying a matatu. The matatu is not the business. The route and the customers are the business. Anyone can buy the tool. Few people can build the route.

So ask yourself. What is your route. What do you post about. Who do you help. If you cannot answer that, autoposting will not help you. It will only help you post confusion faster.

If you are sharp, write your topic in one sentence. I help this person solve this problem.
If you are slow, pick one topic for this month. Only one.
If you are Gen Z, pick the topic you already talk about for free with friends. That is your content. You already love it.

What do you post about. Your business, your church, or your content. Define it in one sentence.""",
"""My weekly system is simple. Sunday I write and schedule all. Monday to Saturday I only reply to comments. Sunday I repeat.

This system works because it separates two jobs. Writing is creative work. Replying is social work. When you mix them, you get tired. When you separate them, you get clear.

Sunday I think. Weekdays I talk. That is it.

Most people fail because they try to write and reply and sell and learn all in one day. They burn out by Wednesday. Then the page goes silent on Thursday.

If you are sharp, protect your Sunday. 2 hours. Phone on silent. Write 14 posts.
If you are slow, protect 30 minutes on Sunday. Write 2 posts only.
If you are Gen Z, batching is your friend. You already batch TikTok videos. Do the same for Facebook.

What is your biggest problem with posting. Is it no ideas, no time, or fear people will laugh.""",
"""Saturday is when most pages go quiet. That is your chance. While others are resting, your scheduled post is still working.

People think Saturday is a bad day to post because people are out. That is wrong. People are out, but they are on their phones in matatu, in salon, in church break, in market queue. They are scrolling more, not less.

The pages that grow fastest are the pages that post when others rest. Consistency on Saturday tells Facebook you are serious.

If you are sharp, schedule your strongest story for Saturday evening. That is when people have time to read long posts.
If you are slow, schedule one simple question for Saturday. Nothing heavy.
If you are Gen Z, Saturday is content day. People want stories, not lessons. Tell a real story on Saturday.

Do you think Saturday is a good day to post or a bad day. Why do you think so.""",
"""This whole week I posted twice every day without stress. That is the power of autoposting. I wrote everything on Sunday.

But the lesson is deeper. Stress does not come from posting. Stress comes from not having a plan. When you have a plan, posting feels easy. When you have no plan, even one post feels heavy.

So if posting feels heavy for you, you do not need motivation. You need a plan. Write the plan on Sunday. Follow it in the week.

If you are sharp, review your week. Which post got most comments. Do more of that next week.
If you are slow, pick one post from this week that you liked. Rewrite it better for next week.
If you are Gen Z, save the posts that helped you. Do not just like and scroll. Save them and study why they worked.

Which post this week helped you most. Monday, Tuesday, Wednesday, Thursday, Friday, or Saturday.""",
"""Next week we go deeper. Coding. Web development. And money ideas.

But before we go there, decide. If you could learn only one skill in 2026 that can pay you, which one would you pick. Building websites. Coding. Or selling digital products.

Do not pick all three. Pick one. Focus is what makes money. People who chase three skills at once end up with zero.

If you pick websites, you will learn how to build for shops and churches.
If you pick coding, you will learn how to think and build apps.
If you pick digital products, you will learn how to package what you know and sell it.

If you are sharp, pick one and tell me your 90 day plan.
If you are slow, pick one and tell me your first small step for tomorrow.
If you are Gen Z, pick the one you would do even if nobody paid you at first. That is the one you will not quit.

Tell me your pick and why you need the money."""
],
2: [
"""What is coding in simple language. Coding is giving your phone instructions that it must follow exactly.

When you click Like on Facebook, someone wrote code that says turn the button blue and add 1 to the count. That is it. No magic.

The reason coding feels hard is because we think we must be perfect. You do not. You must be clear. A computer does what you say, not what you mean. If you say the wrong thing, it does the wrong thing perfectly.

If you are sharp, learn to think in steps. Break every task into 3 steps. Input, process, output.
If you are slow, start with one instruction. Print your name. That is coding. Celebrate it.
If you are Gen Z, you already give instructions every day. When you tell someone how to get to your estate, you are coding with words. Coding is the same, but for a phone.

Have you ever tried to learn coding before. What stopped you.""",
"""You do not need a laptop to start learning coding. You can start on your phone.

Use SoloLearn. Use Mimo. Use W3Schools. 30 minutes per day is enough. But 30 minutes of building beats 3 hours of watching.

Here is the mistake most beginners make. They watch 10 videos and build zero things. Watching feels like learning. It is not. Building is learning.

So your rule should be this. For every 10 minutes you watch, spend 10 minutes building. Watch one lesson. Build one small thing. Then watch the next.

If you are sharp, build a small calculator on your phone this week.
If you are slow, build only one button that says hello when you click it.
If you are Gen Z, you learn faster by doing. Do not collect tutorials like clothes. Use one and build.

Are you learning on phone or laptop. And what did you build last.""",
"""HTML is the body of a website. CSS is the clothes. JavaScript is the brain.

If you learn HTML and CSS, you can already build a simple website. You do not need to know everything to start earning. You need to know enough to solve one problem.

A shop does not need a complex app. It needs a page that says who we are, what we sell, where we are, and how to WhatsApp us. That is HTML and CSS. That is enough to charge 5000.

If you are sharp, learn HTML this week and build a one page site for a real shop near you.
If you are slow, learn only 5 tags this week. Heading, paragraph, link, image, button. Those 5 build 80 percent of a simple site.
If you are Gen Z, think of HTML like bones, CSS like outfit. You already know how to style. Now learn to style a website.

Which one do you want me to teach first. HTML or CSS. And why.""",
"""Many people think coding is only for smart people. That is a lie. Coding is for patient people.

You will fail. You will try again. You will fail again. Then it will work. That cycle is normal. Even senior developers google errors every day. The difference is they do not quit at the first error.

The error is not your enemy. The error is your teacher. It tells you exactly where you are wrong. Read it slowly. It is not insulting you. It is guiding you.

If you are sharp, when you get an error, read it out loud. Most errors tell you the line number.
If you are slow, copy the error and search it. Someone else has had the same error. You are not alone.
If you are Gen Z, treat debugging like a game. Each error is a level. You do not quit a game at level 1. You try again.

How many times have you given up on something because it was hard at first. What was it.""",
"""Python is the easiest language to start with. It reads like English. Print hello is just print hello. No big grammar.

But easy does not mean useless. Python powers Instagram, YouTube, and many AI tools. Easy to learn, powerful to use.

The key is to learn Python by solving real problems. Do not memorize syntax. Build a program that calculates your daily profit. Build a program that checks if a number is even. Build a program that greets your name.

If you are sharp, build a program that calculates M-Pesa charges for a shop today.
If you are slow, write only 3 lines today. Print your name, your age, your town.
If you are Gen Z, Python is the language behind AI. If you want to understand AI, start here.

Would you like me to post one small Python lesson tomorrow. Say yes if you want it, and tell me what you want to build.""",
"""Do not learn 5 languages at once. Pick one. Learn it well. Then move to the next.

This is the biggest trap. Beginners learn Python on Monday, JavaScript on Tuesday, HTML on Wednesday. By Sunday they are confused and they quit. They think coding is hard. No. Their method is wrong.

Depth beats breadth. One language learned deeply is better than 5 languages learned shallowly. Employers do not pay for how many languages you started. They pay for what you finished.

If you are sharp, commit to Python for 90 days. No switching.
If you are slow, commit to HTML for 30 days. Master it.
If you are Gen Z, you love options. But options kill progress. Kill your options. Pick one.

If you had to pick one language for 2026, Python or JavaScript. Which one and why.""",
"""Coding is not about memorizing. It is about solving problems. Google is allowed. Even experts google every day.

I want to kill this myth. Coders do not memorize everything. They know how to search, how to read errors, how to test small pieces. That is the real skill.

When you get stuck, do this. First, read the error. Second, test a small part. Third, search the exact error. Fourth, ask someone with your code and your error. Do not say my code is not working. Show the code. Show the error.

If you are sharp, practice debugging daily. Break your code on purpose and fix it.
If you are slow, learn to copy an error and search it. That alone will make you faster than 50 percent of beginners.
If you are Gen Z, you already google everything else. Google your code errors too. It is not cheating. It is the job.

What did you think coders do when they get stuck. Did you know they google too.""",
"""What can you build after 1 month of coding. A simple personal website. A calculator app. A to do list. Small things. But real things.

Do not underestimate small things. A calculator app proves you understand logic. A to do list proves you understand data. A personal website proves you can show your work. Those 3 are enough to get your first client.

The mistake is waiting until you can build Facebook. You will never start. Start with small. Finish small. Then build bigger.

If you are sharp, build all 3 in 30 days. One per 10 days.
If you are slow, build only one. A personal website with your name, your skill, and your WhatsApp.
If you are Gen Z, post your builds. Do not hide them because they are small. Small builds show growth. People respect growth.

Which of those 3 would you build first. Calculator, to do list, or personal website.""",
"""Your first code should be ugly. My first website was ugly. It had no color. It had no style. But it worked. And that feeling made me continue.

Perfection kills beginners. They want their first project to look like Safaricom website. It will not. It should not. Your first project should work, not shine.

Ugly but working beats beautiful but broken. You can add beauty later. First make it work. Then make it beautiful. Then make it fast. That is the order.

If you are sharp, ship your ugly project this week. Show it.
If you are slow, accept ugly. Ugly is proof you started.
If you are Gen Z, you post imperfect TikToks and they still blow up. Do the same with code. Post the ugly version. Improve in public.

Show me your first code if you have one. Even if it is ugly. I will not laugh. I will help.""",
"""How much time do you need to learn coding. Not 8 hours a day. 30 minutes a day. Every day. For 90 days.

Consistency beats intensity. 30 minutes every day for 90 days is 45 hours of real practice. 8 hours in one day and zero for 2 weeks is zero progress. Your brain learns by repetition, not by pain.

Make it easy. Same time. Same place. Phone on silent. One lesson. One build. Then stop. Do not burn out.

If you are sharp, do 1 hour a day and build a project every weekend.
If you are slow, do 15 minutes a day. 15 minutes done daily beats 2 hours done once.
If you are Gen Z, attach coding to something you already do. After dinner, code for 30 minutes. Make it a habit, not a punishment.

Can you give 30 minutes a day for 90 days. Be honest. What time will you do it.""",
"""Coding jobs do not ask for your degree first. They ask for what you built. Show them 3 small projects. That is your CV.

In Kenya, many people have certificates but no proof. A certificate says you watched. A project says you built. Clients trust proof.

Build 3 projects. Put them on GitHub. Put the link in your bio. When a client asks what can you do, send the link. Let the work talk.

If you are sharp, build 3 projects that solve real problems for real shops.
If you are slow, build 1 project and make it very clean. One clean project beats 3 messy ones.
If you are Gen Z, your portfolio is your Instagram for code. Post your progress. People hire people they have seen grow.

Do you have even one project you built. Tell me about it. What does it do.""",
"""Stop watching 100 coding tutorials. Watch one. Then build one thing. Then watch the next. Tutorials without practice is wasting time.

This is called tutorial hell. You feel busy. You feel smart. But you cannot build anything alone. Because you never practiced alone.

The cure is simple. After every tutorial, close the video. Build the same thing without looking. If you cannot, you did not learn it. Watch again. Build again. Repeat until you can.

If you are sharp, set a rule. No new tutorial until you build the last one alone.
If you are slow, watch one tutorial per week. Build it 3 times that week.
If you are Gen Z, you binge watch series. Do not binge watch tutorials. Binge build.

How many tutorials have you watched without building anything. Count them honestly.""",
"""This week we learned coding basics. Next week we learn web development. Building real websites people can pay for.

But before we move, think. Coding is not just for jobs. Coding is for solving problems in your area. A website for a church. A system for a shop. An app for a school. All start with the basics we learned this week.

If you skip basics, you will struggle later. Basics are boring, but basics are the foundation. A house with weak foundation falls.

If you are sharp, teach one person what you learned this week. Teaching will show you what you really know.
If you are slow, review your notes. Write down 3 things you learned.
If you are Gen Z, make a video explaining one coding idea in your own words. That video will teach others and prove you understood.

What is one website you wish existed in Kenya. Tell me the idea. Be specific.""",
"""If coding could pay your rent in 6 months, would you stay consistent. Or would you quit in week 2. Be honest. What makes you quit things early.

Most people quit not because it is hard. They quit because they do not see quick results. Coding does not pay in week 2. It pays in month 4, 5, 6. The gap between effort and reward is where most people die.

The people who win are the people who can work without applause. They code when nobody likes. They build when nobody claps. Then one day, someone pays. And everyone thinks it was overnight.

If you are sharp, make a 6 month plan and do not check results daily.
If you are slow, focus on this week only. Do not think about 6 months. Think about today.
If you are Gen Z, you are used to instant likes. Coding is slow likes. Can you handle slow.

What makes you quit things early. Name it."""
],
3: [
"""A website has 3 parts. That is all. HTML is structure. CSS is beauty. JavaScript is movement.

If you learn HTML and CSS, you can build a website and charge for it. You do not need to be an expert. You need to be useful.

A client does not care about your code. A client cares about their customers. Can customers find them. Can customers WhatsApp them. Can customers trust them. If your website does that, you are valuable.

If you are sharp, learn the 3 parts and build a demo site for a real business this week.
If you are slow, learn only HTML and CSS. Ignore JavaScript for now. HTML plus CSS is enough for a simple site.
If you are Gen Z, think of it like this. HTML is the skeleton. CSS is the outfit and makeup. JavaScript is the dance. You need skeleton and outfit before you dance.

Which part scares you most. HTML, CSS, or JavaScript.""",
"""What does a business in Nairobi need on a website. Their name. What they sell. Their location. Their WhatsApp number. That is it. No need for big things.

Many beginners build complex websites with 20 pages. Clients get confused. Customers get confused. Everyone leaves.

Simple wins. One page. Clear headline. Clear offer. Clear button to WhatsApp. That page will sell more than a complex site.

If you are sharp, build a one page site that sells in 5 seconds. If a stranger cannot understand it in 5 seconds, it is too complex.
If you are slow, build a site with only 4 sections. Name, what we sell, where we are, WhatsApp button.
If you are Gen Z, you know people do not read. They scan. Make your site scannable. Big text. Big button. Short sentences.

Which shop near you has no website yet. Name the type of shop.""",
"""How much can you charge for a simple website in Kenya. Simple business website. 5000 to 15000. Church or school website. 10000 to 30000. Online shop. 20000 and above.

Pricing is not about hours. Pricing is about value. If your website brings a shop 10 new customers per month, each customer spending 1000, that is 10000 per month. Charging 5000 for that is cheap.

Do not charge 500 because you are scared. Cheap price attracts cheap clients who will stress you. Fair price attracts serious clients who respect you.

If you are sharp, start at 10000 and show proof. Show a demo.
If you are slow, start at 5000 for your first client only. Then raise to 10000 for the second.
If you are Gen Z, do not work for exposure. Exposure does not pay rent. Charge. Even small money is better than free.

If someone asked you to build a website today, would you say yes or not yet. What would you charge.""",
"""Do not build a website for free for everyone. Build one free for your portfolio. Then charge the next person. Free for everyone means you will burn out.

Here is the rule. One free project to learn. One free project to show. After that, you charge. If someone says do it for exposure, say no. Exposure is not a currency.

I have seen talented people in Nairobi build 10 free sites and then quit because they are tired and broke. Do not be that person.

If you are sharp, make your free project your best project. Use it to get paid clients.
If you are slow, do one free project for your church or your family shop. Then stop free work.
If you are Gen Z, your time is money. Even your friends should pay something. If they cannot pay money, they can pay with a testimonial video and referrals.

Have you ever worked for free and regretted it. What happened.""",
"""What is a domain name. It is your address on the internet. Like www dot yourshop dot com. It costs about 1000 to 1500 per year.

A domain makes you look serious. A free link like yourshop dot free site dot com looks temporary. Clients trust a real domain.

Choose a name that is short, easy to say, easy to spell. If you have to spell it 3 times on phone, it is a bad name.

If you are sharp, buy your domain today and keep it for 2 years. It is an asset.
If you are slow, write down 5 name ideas today. Pick one tomorrow.
If you are Gen Z, your domain is your brand. Make it match your Instagram name so people find you easily.

What name would you give your website if you had one today.""",
"""What is hosting. It is rent for your website to live on the internet. You can start with free hosting. Netlify. Vercel. GitHub Pages. All free.

You do not need to pay for hosting to start. Free hosting is enough for a simple site. When you get paying clients, you can move to paid hosting.

The lesson here is start with what you have. Do not wait for money to start. Start free. Earn. Then upgrade.

If you are sharp, deploy your first site on Netlify today. It takes 5 minutes.
If you are slow, learn what hosting means today. Tomorrow learn how to deploy.
If you are Gen Z, you already use free apps. Use free hosting the same way. Free is not shameful. Free is smart when you are starting.

Did you know free hosting exists. Which one will you try.""",
"""A good website loads fast. If it takes more than 3 seconds, people leave. Big photos make it slow. Compress your photos before you upload.

In Kenya, many people use cheap phones and slow data. If your site is heavy, they will leave before it loads. You are not building for WiFi in Westlands. You are building for data in Kayole, in Eldoret, in Kisumu.

So use small images. Use simple design. Use less. Less is faster. Faster is money.

If you are sharp, test your site on a cheap phone with data, not WiFi.
If you are slow, compress every photo before you upload. That one habit will make you better than many developers.
If you are Gen Z, you hate slow apps. Your visitors hate slow sites too. Respect their data.

Have you ever left a website because it was too slow. What was it.""",
"""Your website does not need to be perfect. It needs to be clear. Who are you. What do you sell. How can they reach you. That is enough.

Clarity beats beauty. A beautiful site that confuses people will not sell. A simple site that is clear will sell.

When a visitor lands, they ask 3 questions in 3 seconds. What is this. Is it for me. What should I do next. If your site answers those 3, you win.

If you are sharp, put your WhatsApp button at the top, middle, and bottom. Make it impossible to miss.
If you are slow, write your homepage in 3 sentences. Who you are. What you sell. How to reach you.
If you are Gen Z, you scan fast. Your visitors scan fast too. Make the important thing big and obvious.

What is the most confusing website you have ever seen. What made it confusing.""",
"""How to get your first website client. Go to a shop with no website. Show them a demo on your phone. Say I can make this for your shop. Ask for 5000.

Do not send cold DMs with long paragraphs. Go in person. People trust faces. People trust demos. Show, do not tell.

Make a demo for a real shop before you approach them. Use their name. Use their products. Use their photos. When they see their own shop on a website, they feel it. They want it.

If you are sharp, make 3 demos this week for 3 shops. Approach all 3.
If you are slow, make 1 demo for 1 shop. Approach that one shop.
If you are Gen Z, record a 30 second video of the demo. Send it on WhatsApp. Video sells better than text.

Who is the first shop you would approach. Name the type.""",
"""WordPress or coding from scratch. WordPress is faster for clients. Coding from scratch gives you more control. For beginners, start with WordPress. Then learn coding later.

This is not a war. It is a tool choice. If a client wants a site in 2 days, use WordPress. If a client wants a custom system, code it. A good developer knows both.

But do not hide behind WordPress forever. Learn code too. Code gives you power. WordPress gives you speed. You need both.

If you are sharp, learn both. Use WordPress for money now. Learn code for power later.
If you are slow, start with WordPress. It will give you confidence and cash.
If you are Gen Z, you want fast results. WordPress is fast. Use it to get your first clients, then learn code to charge more.

Which one would you start with. WordPress or code. Why.""",
"""Every website needs WhatsApp button. Kenyans do not like forms. They like WhatsApp. Add a green WhatsApp button. Your sales will go up.

Forms feel cold. WhatsApp feels human. People want to ask questions. They want to negotiate. They want to hear a voice. A form cannot do that. WhatsApp can.

Put the button where people can see it. Top of page. After every product. At the bottom. Do not hide it.

If you are sharp, add a pre written message. Hello, I saw your website and I want to buy. That makes it easy for the customer.
If you are slow, add just one WhatsApp button on your homepage. That is enough.
If you are Gen Z, you already buy through WhatsApp. Your customers are the same. Meet them where they are.

Do you prefer to WhatsApp a seller or fill a form. Why.""",
"""Do not copy another website fully. Take inspiration. Then make your own version. Copying gets you in trouble. And clients will know.

Inspiration means you see a good layout and you learn from it. Copying means you steal text, photos, and design. The first makes you better. The second makes you a thief.

Clients can tell. They have seen the original. When they see your copy, they lose trust. Trust is your business.

If you are sharp, study 5 good sites and combine the best ideas into your own style.
If you are slow, copy the structure, not the words. Write your own words.
If you are Gen Z, you value originality. Be original. Your style is your brand.

Have you ever seen two shops with the same website. What did you think.""",
"""This week we learned web development. Next week we learn money ideas. How to turn these skills into cash.

Web development without money thinking is just a hobby. You must learn to sell. Selling is not begging. Selling is solving. If your website solves a problem, you deserve to be paid.

So think now. What skill do you have now that you have never charged for. Maybe you can design. Maybe you can write. Maybe you can build. That skill is money waiting.

If you are sharp, list 3 skills you have and price each one today.
If you are slow, pick one skill and tell one person you can do it for them this week.
If you are Gen Z, you already have skills you do for free. Start charging for one of them. Small money first.

What is one skill you have now that you have never charged for.""",
"""If you built a website for a church in your area, what would you put on it. Service times. Location. Pastor message. Or giving number.

A church website is not about beauty. It is about helping members and visitors. A visitor wants to know when is service, where is it, what should I wear, can I watch online. A member wants to know announcements, giving, and events.

So build for those two people. Visitor and member. Not for the pastor alone.

If you are sharp, build a demo church site this week and show it to your pastor.
If you are slow, write down the 5 pages a church needs. Home, About, Services, Sermons, Contact.
If you are Gen Z, add livestream and WhatsApp for prayer requests. Young people will use it.

Tell me. What would you put on a church website first."""
],
4: [
"""Do not start business with money. Start with a skill. One skill gives you many ways to earn.

If you learn to build websites, you can build for shops. You can build for churches. You can sell templates online. One skill. Three incomes.

Money without skill disappears. Skill without money can create money. That is why skill comes first.

If you are sharp, turn one skill into 3 offers. Build for shops, manage pages, teach beginners.
If you are slow, turn one skill into one offer. Build simple sites for shops only.
If you are Gen Z, you do not need capital. You need a skill people will pay for. Learn it, show it, sell it.

Which one would you try first. Build for shops, build for churches, or sell templates.""",
"""5 digital ideas with zero capital. One, build simple websites. Two, manage Facebook pages for shops. Three, write captions for businesses. Four, design simple posters on Canva. Five, teach what you learn online.

All 5 need zero money. All 5 need one thing. Proof. Show one example. One poster. One caption. One website. People pay for proof, not promises.

Pick one and do it this week. Do not pick all 5. Focus wins.

If you are sharp, do 2 ideas at once. Websites plus page management. They work together.
If you are slow, pick the easiest one. Design posters on Canva. It is fast to learn.
If you are Gen Z, pick teaching. Teach what you just learned on TikTok. You will learn faster by teaching.

Which of these 5 can you start this week. Name it and your first step.""",
"""People pay for solutions, not for skills. Do not say I know HTML. Say I can make your shop get more customers on WhatsApp. That is what they pay for.

A shop owner does not care about HTML. He cares about customers. He cares about sales. He cares about his phone ringing. Talk about his problem, not your skill.

So change your pitch. Instead of I know coding, say I can make a page that brings you customers while you sleep. That is a solution. That is what gets paid.

If you are sharp, write your pitch in one sentence. I help this person get this result.
If you are slow, practice your pitch on one shop owner this week.
If you are Gen Z, you know how to sell on TikTok. Use the same energy. Show the result, not the tool.

What problem can you solve for a shop near you.""",
"""Stop waiting for capital. Capital is not your problem. Customers are your problem. If you have 3 customers, capital will follow.

Many people say if I had 100k I would start. That is a lie they tell themselves. If you give them 100k today, they will spend it and still have zero customers. Because they never learned to find customers.

Customers are the real capital. Find 3 people who will pay you. Serve them well. They will bring 3 more. That is how businesses grow.

If you are sharp, find 3 customers this month. Not 100. Just 3.
If you are slow, find 1 customer this month. Serve that one well.
If you are Gen Z, you already have followers. Your first customers are in your followers. Ask them.

How many customers do you have right now. Be honest.""",
"""How to price your work. Do not charge by hours. Charge by value. If your website brings a shop 10 customers, it is worth more than 5000.

Hourly pricing punishes you for being fast. If you build a site in 2 hours, you get paid for 2 hours. If you build it in 10 hours, you get paid more. That is backwards. Fast and good should earn more, not less.

Value pricing says this. If my work brings you 20000 per month, charging 10000 is fair. You win. Client wins.

If you are sharp, price by result. Ask the client what is one customer worth to you.
If you are slow, start with fixed price. 5000 for a simple site. No hourly math.
If you are Gen Z, do not charge 500 because you are scared. Cheap price makes people think your work is cheap.

What is the lowest price you have ever charged for your work. Did you regret it.""",
"""Your first client is not on the internet. Your first client is near you. Your church. Your school. Your estate shop. Go and talk to them.

People chase clients online while ignoring the shop next door. The shop next door already knows you. They trust you. They can pay you in M-Pesa today. No need for PayPal. No need for Zoom.

Walk to that shop. Show a demo on your phone. Talk like a human. Close the deal.

If you are sharp, list 10 nearby businesses and visit 2 per day.
If you are slow, visit 1 shop this week. Just one.
If you are Gen Z, use your local network. Your church, your school, your estate. Your first client is already watching you.

Who is the closest person who can pay you this week. Name the business type.""",
"""Money idea: Facebook page management. Many shops have a page but never post. Offer to post for them twice a day. Charge 3000 per month per shop. 3 shops is 9000 per month.

This is real work. You already learned autoposting. You already learned what to post. Now sell that skill to shops that are too busy to post.

You write 14 posts on Sunday. You schedule them. You reply to comments. The shop owner pays you monthly. That is a business.

If you are sharp, manage 5 shops and earn 15000 per month.
If you are slow, manage 1 shop for 3000. Learn the system.
If you are Gen Z, this is perfect for you. You already live on Facebook. Turn your scrolling into money.

Would you do this job. Why or why not.""",
"""Money idea: Sell what you learn. You learn autoposting today. You teach it tomorrow. You charge for a class on Saturday. That is how teachers make money.

You do not need to be an expert to teach. You need to be one step ahead. If you learned autoposting this week, you can teach someone who knows zero. That is value.

Make a simple class. 1 hour. On WhatsApp or in person. Charge 500. Teach 10 people. That is 5000. You learned for free. You taught for money.

If you are sharp, create a course and sell it online. Record once. Sell many times.
If you are slow, teach one friend this week for free. Then teach the next person for money.
If you are Gen Z, you already teach on TikTok for free. Package that teaching and charge for the deep version.

What did you learn this month that you can teach someone else.""",
"""Do not spend your first profit on clothes. Spend it on learning. Buy data. Buy a course. Buy a domain. Your future self will thank you.

First profit is a test. If you spend it on showing off, you will stay broke. If you invest it in learning, you will earn more next month.

I am not saying never enjoy. Enjoy small. Invest big. Your future self is watching what you do with your first 5000.

If you are sharp, invest 80 percent of your first profit. Spend 20 percent.
If you are slow, invest in data and one domain. That is enough.
If you are Gen Z, you love drip. But drip without income is stress. Build income first. Drip will follow.

What did you spend your last profit on. Be honest.""",
"""Rich mindset: Learn a skill first, money follows. Broke mindset: Wait for money first, then learn. Which mindset have you been using this year.

Rich mindset says I will learn, I will build, I will show proof, money will come. Broke mindset says I cannot start because I have no money, no laptop, no support. One mindset creates action. The other creates excuses.

You do not need permission to start. You need a decision to start.

If you are sharp, audit your mindset today. Are you waiting or building.
If you are slow, change one thought. Instead of I cannot, say I will learn one small thing today.
If you are Gen Z, you see rich people online and think they started rich. Most started with a skill and a phone. Same as you.

Tell me one example of each mindset in your life this year.""",
"""How to get paid on M-Pesa for digital work. Use Till. Use Paybill. Or just send invoice on WhatsApp. Do not make it hard for clients to pay you.

Clients will not chase you to pay you. If paying is hard, they will forget. Make it easy. Send your Till number. Send your phone number. Send a simple message. This is the amount. This is my number. Thank you.

Professional does not mean complex. Professional means clear and easy.

If you are sharp, create a Till and put it on all your invoices.
If you are slow, use your personal number for now. Upgrade to Till later.
If you are Gen Z, you already use M-Pesa daily. Use the same system for business. Do not make it complicated.

How do you currently get paid. Cash, M-Pesa, or Till.""",
"""Side hustle is not shameful. Your salary pays bills. Your side hustle builds freedom. Keep your job. Build your skill at night.

Many people quit their job to hustle and then suffer. Do not do that. Keep your job for stability. Build your hustle for freedom. When your hustle pays more than your job for 3 months straight, then you can think about quitting.

Your job is your investor. It funds your data, your domain, your learning. Respect it.

If you are sharp, use your job to fund your business. Save 20 percent of salary for your hustle.
If you are slow, build 30 minutes at night after work. No pressure.
If you are Gen Z, you can have a job and a hustle and content. All three. It is hard, but it is possible.

Do you have a job and a side hustle. What is your side hustle.""",
"""This week we learned money ideas. Next week we learn how to grow your page. So more people see your work.

Money ideas without audience will not sell. You need people to see your work. That is why next week matters. We will learn how to grow.

But before we move, decide. What is one money idea from this week you will try. Tell me the exact day you will start. Not someday. A day. Monday, Tuesday, or Saturday.

A goal without a date is a wish.

If you are sharp, start tomorrow. Pick one idea and do the first step.
If you are slow, start on Saturday. You have time to plan.
If you are Gen Z, post your start date publicly. Public promise makes you do it.

Tell me the exact day you will start. And what you will do that day.""",
"""If I gave you 5000 shillings today to start a digital business, what would you do with it. Buy data. Buy domain. Or buy food. Be honest.

There is no wrong answer. If you are hungry, food is correct. But if you are not hungry, data and domain are better. Because data gives you learning. Domain gives you a home online. Food gives you one day. Learning gives you many days.

This question tests your priorities. Your priorities decide your future.

If you are sharp, split it. 2000 data, 1500 domain, 1500 save for ads.
If you are slow, buy data and learn for 30 days. That is the best investment.
If you are Gen Z, be real. Would you buy drip or data. Your answer shows where you are.

Be honest. What would you do with 5000 today."""
],
5: [
"""Growing a page is not about luck. It is about consistency. Post twice a day. Reply to every comment. Do it for 90 days.

Luck is when a post blows up once. Consistency is when your page grows every week. Luck you cannot control. Consistency you can.

90 days feels long. But 90 days will pass anyway. You can spend them growing, or you can spend them scrolling. Same 90 days. Different result.

If you are sharp, track your growth weekly. Followers, comments, shares. What is growing, do more.
If you are slow, do not think about 90 days. Think about today. Post today. Reply today.
If you are Gen Z, you want fast growth. Fast growth comes from slow consistency. I know it sounds boring. But it is true.

How many days have you been consistent so far. Count them.""",
"""Facebook pushes posts with comments, not likes. Likes are cheap. Comments are gold. Ask questions that need a long answer.

A like takes 1 second. A comment takes 30 seconds. Facebook knows this. So Facebook rewards posts that make people talk.

So stop asking questions that can be answered with yes or no. Ask questions that need a story. Instead of do you like coding, ask what was your first coding mistake and how did you fix it. The second one gets stories.

If you are sharp, end every post with a question that needs a story.
If you are slow, end every post with one question. Any question is better than no question.
If you are Gen Z, you comment when a post feels personal. Make your posts feel personal. Share a real mistake.

What is the last post you commented on. Why did you comment.""",
"""Share your post to 3 groups after posting. Not 30 groups. 3 groups. Relevant groups. Spam gets you banned.

Sharing to 30 groups in 5 minutes looks like a robot. Facebook will punish you. Sharing to 3 groups with a real caption looks like a human sharing value.

Pick groups where your people already are. If you post about coding, share to coding groups. If you post about business, share to business groups. Relevance beats quantity.

If you are sharp, share to 3 groups and reply to comments in those groups too.
If you are slow, share to 1 group only. Do it well.
If you are Gen Z, you hate spam. Your audience hates spam too. Do not be the spam you hate.

Which groups do you share to. Name them.""",
"""Your bio is your shop window. Do not write just my name. Write what you do. Write who you help. Write how to reach you.

When someone visits your page, they decide in 3 seconds if they will follow. Your bio decides that. If your bio is empty, they leave. If your bio is clear, they follow.

Good bio formula. I help this person do this. DM me or WhatsApp me here. That is it.

If you are sharp, rewrite your bio today using that formula.
If you are slow, add one line to your bio today. What you do.
If you are Gen Z, your bio is your brand. Make it clear, not mysterious. Mystery does not get followers. Clarity does.

What does your bio say right now. Paste it here and I will help you fix it.""",
"""Use your real face or your work. People trust faces. People trust results. Show your work. Show your client websites. Show your progress.

People do not follow logos. People follow people. A logo cannot tell a story. A face can. A result can.

You do not need to be beautiful. You need to be real. Show your face. Show your screen. Show your work. Show your mistakes. That builds trust faster than any logo.

If you are sharp, post a photo of you working this week. Not posing. Working.
If you are slow, post a screenshot of your work. No face needed. Work is proof.
If you are Gen Z, you already post your face. Post your work face. The face that is building something.

Do you show your face on your page or hide. Why.""",
"""Collaboration beats competition. Find a page like yours. Do a live together. Share each others posts. Both pages grow.

Many people see other pages as enemies. That is small thinking. If you both have 1000 followers, and you collaborate, you both get exposed to 1000 new people. Both win.

Find someone who is at your level, not far above you. Grow together. Help each other.

If you are sharp, DM one creator today and propose a collab.
If you are slow, comment on one creator page genuinely for 7 days. Then DM.
If you are Gen Z, collabs are normal on TikTok. Do the same on Facebook. Duet, live, share.

Who would you like to collaborate with. Tag them or describe their page.""",
"""Do not buy followers. Bought followers never comment. Never buy. Facebook will kill your reach.

Bought followers are dead numbers. They do not like. They do not comment. They do not buy. Facebook sees your posts get zero engagement and stops showing them to real people. You paid to kill your own page.

Real growth is slow. But real followers buy, comment, and share. 100 real followers beat 10000 fake followers.

If you are sharp, delete fake followers if you bought them before. Clean your page.
If you are slow, do not buy. Even if someone promises you 5000 followers for 1000 shillings. Say no.
If you are Gen Z, you know fake followers are obvious. People check comments. If you have 10k followers and 2 comments, everyone knows they are fake.

Have you ever bought followers. What happened after.""",
"""One viral post does not make you rich. 100 good posts make you trusted. Trust makes you money. Are you chasing viral or chasing trust. Be honest.

Viral is exciting. Trust is boring. But viral pays once. Trust pays every month. A viral creator gets famous for a day. A trusted creator gets clients for years.

So build trust. Post useful things. Reply. Show proof. Keep promises. That is trust.

If you are sharp, aim for trust. Track how many people DM you for help. That is trust.
If you are slow, aim for one trusted follower per week. One person who trusts you is enough to start.
If you are Gen Z, you chase viral. I understand. But chase trust too. Viral plus trust is a career. Viral alone is a moment.

Are you chasing viral or chasing trust. Be honest.""",
"""Reply to comments in the first hour. Facebook sees activity. It pushes your post to more people. I reply to every comment myself.

The first hour is the test. If your post gets comments fast, Facebook thinks it is interesting. It shows it to more people. If it gets zero comments in the first hour, Facebook thinks it is boring. It hides it.

So after you post, stay online for 1 hour. Reply. Ask follow up questions. Keep the conversation alive.

If you are sharp, set an alarm for your posting time and stay for 60 minutes.
If you are slow, stay for 15 minutes. Reply to 3 comments.
If you are Gen Z, you are already online. Use that hour to talk, not just scroll.

How fast do you reply to comments on your page. Minutes, hours, or days.""",
"""Ask your followers to share. Do not be shy. Say if this helped you, share it to one person. One share brings 10 new eyes.

Many creators are shy to ask. They think asking is begging. It is not. If your post helped someone, asking them to share is helping others. You are giving them a way to help their friend.

Add one line at the end. If this helped you, share it to one person who needs it. That line alone can double your reach.

If you are sharp, add a share ask to every post for 14 days and check insights.
If you are slow, add it to one post this week.
If you are Gen Z, you share posts you love without being asked. Your followers will do the same if you ask clearly.

When was the last time you shared a post that helped you. What was it about.""",
"""Your page needs a series. Not random posts. Week 1 autoposting. Week 2 coding. Week 3 websites. People follow series.

Random posts make people confused. Series makes people curious. They want to know what comes next. They come back tomorrow.

Think of a TV series. You watch episode 1, you want episode 2. Your page should be the same. Week 1, Week 2, Week 3. Each week builds on the last.

If you are sharp, plan your next series now. 4 weeks. One topic.
If you are slow, plan a 7 day series. 7 posts. One small topic.
If you are Gen Z, you binge series. Make your page bingeable. Make people want to scroll your old posts.

What series should I do next. Give me the topic.""",
"""Check your insights every Sunday. Which post got most comments. Do more of that. Which post got zero. Stop doing that.

Insights are your teacher. They tell you what your people love. If you ignore insights, you are guessing. If you read insights, you are learning.

Sunday is review day. Open Insights. Look at top 3 posts. Ask why they worked. Was it the story. Was it the question. Was it the time. Do more of what worked.

If you are sharp, make a simple table. Post, comments, shares. Track it weekly.
If you are slow, check only one number. Which post got most comments. Do more of that type.
If you are Gen Z, you check TikTok analytics. Do the same for Facebook. Data is not boring. Data is power.

Do you check your insights. Yes or no.""",
"""5 weeks ago you started learning with me. Autoposting. Coding. Web development. Money ideas. Growing your page.

Which week changed you most. Tell me one thing you did differently because of this page.

This is not just a question. It is a test. If you did nothing differently, then you only consumed. Consumption without action is entertainment. Action is what changes your life.

So think. Did you schedule a post. Did you write code. Did you build a site. Did you talk to a shop. Did you check your insights. One action counts.

If you are sharp, tell me your result. Numbers. What did you build, what did you earn.
If you are slow, tell me your one small action. Even one counts.
If you are Gen Z, tell me your glow up. What did you start that you had not started before.

Which week changed you most.""",
"""This is week 5. We are not stopping. Next month we go to Level 2. Building real projects and getting real clients.

Level 1 was learning. Level 2 is building. We will build real websites for real shops. We will get real clients. We will show real proof. No more theory. Only work.

If you are still here after 5 weeks, you are not a normal follower. You are a real one. Normal followers quit in week 2. Real ones stay.

If you are sharp, get ready to build. Have your laptop or phone ready.
If you are slow, you are still welcome. Level 2 will go step by step.
If you are Gen Z, Level 2 is where we make content from real builds. Real builds get real views.

If you are still here after 5 weeks, comment I AM STILL HERE. I want to count my real followers."""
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
