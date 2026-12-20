# Newsletter Digest

**Too many newsletters, not enough time?** This free add-on for Claude or ChatGPT reads the newsletters in your inbox and gives you one short digest:

- the few things worth knowing this week
- two or three lines on each newsletter, with a link back to the original
- what the columnists and essayists are arguing, credited to them, with their best point
- which ones are worth opening in full

**Follow a story across issues**

Ask “What changed since last week?” or “Where do the writers disagree?” When earlier issues are available, the digest compares dated accounts and links back to them. It can flag a detail that only one of the reviewed publications mentioned.

Choose a one-minute, three-minute or seven-minute read. It works through busy weeks in batches of 25 and tells you when it could only read part of the mail.

**More ways to use it**

- **A watch list.** Tell it a few names, places or topics ("my county, my boss, the data center bill") and it flags them whenever they show up.
- **Dates to know.** Deadlines, hearings and events pulled out of the week's newsletters.
- **One thing I didn't expect.** The one item that cut against everything else.
- **Quiet and unread.** Which newsletters went quiet and, on request, which issues remain marked unread.
- **No inbox needed.** Don't want to connect your email? Paste in newsletters or links and get the same digest.
- **Listen to it.** Say "read me my digest" for a version made to be heard.

Want it in your inbox instead? Ask for it by email, and it arrives as a designed newsletter with your own name and colors, like "Jim's Sunday Briefing." Get a short **Morning letter** every day, a full **Digest** every week, or both.

It only reads your email. It never deletes, archives, unsubscribes or replies to anything, and the only email it sends is your digest, to you.

## [⬇ Download Newsletter Digest](https://github.com/oakleehub/skills/raw/main/newsletter-digest.zip)

It downloads as a zip file. Double-click it to unzip, and you'll get a folder called **newsletter-digest**.

---

## Add it to Claude

You'll need a Claude account and a computer for setup.

1. In Claude's sidebar, choose **Plugins**.
2. Choose **Add** at the top right and upload the **newsletter-digest** folder (or the zip, if it asks for one).

   <img src="images/claude-plugins-add.png" alt="Claude's Plugins page with the Add button at top right" width="560">

3. Connect your email: still in **Plugins**, open the **Connectors** tab and add **Gmail** (or **Outlook**).
4. Start a new chat and type: **Catch me up on my newsletters from this week.** Or: **Email me my newsletter digest.**

If Claude doesn't seem to use it, go to **Settings** and make sure **Code execution and file creation** is turned on.

## Add it to ChatGPT

1. Go to **chatgpt.com/skills** (or open **Customize** from ChatGPT's sidebar and choose **Skills**).
2. Choose **Add**, then **Upload from your computer**, and pick the **newsletter-digest** folder.

   <img src="images/chatgpt-skills-upload.png" alt="ChatGPT's Skills page with Add open, showing Upload from your computer" width="420">

3. Connect your email: in **Customize**, open **Plugins** and click **+** next to **Gmail** (or **Outlook Email**).

   <img src="images/chatgpt-connect-gmail.png" alt="ChatGPT's Plugins page with the plus button next to Gmail" width="460">

4. Start a new chat and type: **Catch me up on my newsletters from this week.** Or: **Email me my newsletter digest.**

## Get it emailed to you, every week

Works in Claude and ChatGPT:

1. Type: **Email me my newsletter digest.**
2. It asks what to call your digest and what color you'd like. Pick anything, like "The Sunday Briefing" in navy, or just say "you pick."
3. Check your inbox. Your digest arrives as a designed newsletter that's all yours.
4. When it offers a schedule, pick a **Morning letter** every day (the last 24 hours, written like a short letter), a full **Digest** every Sunday, or both. Change the day or time to whatever you like.
5. Say **"remember my digest name and color"** so every week looks the same.

Everything runs in your own Claude or ChatGPT account. Nothing goes through anyone else's server.

## Don't want to install anything?

Copy everything in the box below, paste it into a chat with Claude or ChatGPT (your email still has to be connected), and send it. You'll get the same digest, just for that one chat.

```
Read the newsletters in my email inbox from the past 7 days and give me one short digest.

Only include real newsletters I subscribed to. Skip receipts, bills, shipping notices, sales emails, password resets and anything personal.

Give me:
1. Worth knowing this week: the 3 to 5 most important things across all of them, and which newsletter each came from.
2. Newsletter by newsletter: 2 or 3 short bullets on each, with a link to the original.
3. Worth opening in full: 1 to 3 picks, and why.
4. Skipped: anything you found but left out.

Write it in plain language, in your own words, short enough to read on my phone. Don't mark anything as read, archive, delete or unsubscribe from anything.
```

---

## Questions

**Is my email private?** Your email stays between you and your own Claude or ChatGPT account. Nothing is sent to me or anyone else.

**Can I change how the digest looks?** Yes. Just tell Claude or ChatGPT what you want, like "put the business newsletters first," or "only cover this month."

**How do I set up a watch list?** Type something like "Watch for anything about Wake County, Duke Energy and the school board," then say "remember my watch list."

**Do I have to connect my email?** No. Paste newsletters or links into the chat and ask for a digest. Connecting your email is what lets it find them for you and send the digest every week.

**Other things to try:** "Group it by topic." "Read me my digest." "Show me before you send it." "Which newsletters do I never open?"

---

Made by **Russell Peck**. I write Closer to Home, a weekly letter about decisions made close to home and what they mean, and I run [Oaklee Strategies](https://oakleestrategies.com).

Newsletter Digest is open source under the [MIT license](LICENSE). Use it, share it and change it freely; just keep the credit line. It is not affiliated with Anthropic or OpenAI.
