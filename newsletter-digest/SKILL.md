---
name: newsletter-digest
description: Reads the newsletters sitting in the user's email inbox and turns them into one short digest, with what each one said, the few things worth knowing across all of them, which ones are worth opening in full, and links back to the originals. It can also email the digest to the user as a designed newsletter in their own name and colors, once or every week. Use this whenever someone asks to catch up on their newsletters, summarize or round up their newsletters, wants a weekly digest of their subscriptions, wants their newsletters emailed to them as one digest, says their inbox is full of unread newsletters, or asks "what did my newsletters say this week," even if they don't use the word "digest."
---

# Newsletter Digest

People subscribe to more newsletters than they can read. This skill reads the ones in their inbox and gives them back as one digest they can get through in a few minutes, with a way back to anything worth reading in full.

## What you need

An email connector: Gmail, or Outlook through Microsoft 365. If neither is connected, tell the person plainly that you need access to their email for this, and that they can connect Gmail or Outlook from Claude's connectors. Then stop. Don't ask them to paste emails in one at a time; that isn't the experience this skill is meant to give.

## Step 1: Daily or weekly

There are two kinds of digest:

- **Daily: the Morning letter.** The last 24 hours, written as a short, warm letter.
- **Weekly: the Digest.** The past 7 days, as a full, scannable roundup.

Default to weekly unless the person says "today," "this morning," "daily" or similar. If they name a window ("since Monday," "this month"), use theirs, in the Digest format. Don't ask unless what they said is unclear. Someone can have both, a Morning letter every day and a Digest every Sunday.

## Step 2: Find the newsletters

Search the inbox for that window. In Gmail, a good starting search is:

`newer_than:7d (unsubscribe OR "view in browser" OR "view online") -in:sent -in:chats`

For a Morning letter, use `newer_than:1d` instead.

Then look at what came back and keep only real newsletters. A newsletter is something the person subscribed to that has editorial content: a writer's letter, a news roundup, an industry briefing, a company's content newsletter. Clues: it was sent through Substack, beehiiv, Ghost, Kit, Mailchimp or a similar service; it arrives on a schedule; it reads like an article rather than a transaction.

Leave out receipts, shipping notices, bills, password resets, calendar invites, sales and coupon blasts, and anything personal or from a person writing to them directly. When unsure, leave it out and list it under "Skipped." A digest that wrongly includes someone's bank alert feels invasive; a digest that misses one promo email doesn't matter.

If more than 25 newsletters turn up, cover the 25 most recent and list the rest by name at the end, and offer to do the rest.

## Step 3: Read them

Open each newsletter and read the whole thing, not just the preview. If one newsletter sent several issues in the window, treat them together.

## Step 4: Write it

First, sort what you read into **news** (reporting, roundups, announcements) and **commentary** (essays, op-eds, columns, someone arguing a view). Commentary is a writer's own thinking, and a summary can easily flatten it, so it gets its own treatment in both formats:

- Name the writer and say what they argue, in one sentence, as theirs: "Peggy Noonan argues the party has lost its sense of humor."
- Give the strongest point they make for it.
- Don't grade the argument or add your own view. If the email only carried a teaser, say so and link to the full piece.

### The Morning letter (daily)

A short letter, not a list. Open with "Good morning, [first name]!" Then three or four short paragraphs, each on one story that came in over the last day, with the newsletter's name in the sentence and a link woven into the words ("The Assembly reported that..."). Close with one commentary piece worth their time, in the treatment above, if there was one. Keep it to a two-minute read. No "Skipped" list unless something important was left out.

### The Digest (weekly)

Use this shape:

**Your newsletters, [date range]**
[How many newsletters, from how many senders.]

**Worth knowing this week**
Three to five things that matter most across everything they read. One or two sentences each, naming which newsletter it came from. If several newsletters covered the same story, say so; that overlap is useful to the reader.

**Newsletter by newsletter**
For each one:
- **[Newsletter name]** (from [writer or publication], [day received])
  Two or three short bullets on what it said. Then a link to the original: the "view in browser" link from the email if there is one, otherwise a link to the message in their inbox.

**Commentary worth your time**
Each opinion piece or essay from the week, in the treatment above: writer, their argument, their best point, link. Leave these out of "Newsletter by newsletter" so nothing appears twice.

**Worth opening in full**
One to three picks, each with a sentence on why: a long piece that a summary can't do justice to, something that bears on their work, a chart or image the summary can't carry.

**Skipped**
Names of anything you found but left out, so they can check your call.

## Step 5: Show it, or send it

By default, give the digest right here in the chat.

If the person asks to have it emailed ("send it to me," "email me my digest"), or this is a scheduled weekly run, send it as a designed email instead. That's the version people tend to love, because it arrives looking like a newsletter that's theirs.

### Their look

The email carries the person's own name and colors. The first time they ask for the email, ask once, in one short message:

- What to call it. Suggest "[their first name]'s Weekly Digest," or let them name it ("The Sunday Briefing").
- A color. Offer a few: brick red (the default), navy, forest green, plum, or any color they name.

Use these hex values: brick red `#C0392B`, navy `#1F3A5F`, forest green `#2E5E4E`, plum `#5B3A6B`. For any other color, pick a deep shade that reads well as text on white.

If they skip the question, use the defaults: "[first name]'s Weekly Digest" in brick red. If you already know their choices (from earlier in the conversation or from what Claude remembers about them), use those without asking again. After they choose, suggest they ask you to remember it, so next week's digest looks the same.

### Building the email

Write the email as HTML using the templates below: the Digest template for weekly, the Morning letter template for daily. Email apps ignore most modern web styling, so keep to what the template uses: tables, inline styles and web-safe fonts. Replace the CAPITALIZED placeholders and repeat the marked blocks as many times as you need.

Colors: ACCENT is the reader's color. TINT is a very light version of it for the "Worth knowing" box (mix the accent about 8% into white: brick red `#F7ECEA`, navy `#E9EDF2`, forest green `#EAF0ED`, plum `#EFEAF1`).

What makes it read well:

- **Lead with a bold headline for each "Worth knowing" item,** then a sentence or two. "Data center moratoriums are spreading." works better than starting with a newsletter's name.
- **Connect the dots.** When several newsletters covered the same story, make it one "Worth knowing" item and name each source. That's the part a reader can't get from any one newsletter.
- **Say how much came in:** "25 issues from 24 senders."

```html
<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;padding:0;background:#F4F2EE;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#FFFFFF;">

<!-- Header band -->
<tr><td style="background:ACCENT;padding:32px 32px 28px;">
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:34px;line-height:1.15;font-weight:700;color:#FFFFFF;">DIGEST NAME</p>
<p style="margin:10px 0 0;font-family:Helvetica,Arial,sans-serif;font-size:16px;color:#FFFFFF;">DATE RANGE</p>
</td></tr>

<tr><td style="padding:24px 32px 0;font-family:Helvetica,Arial,sans-serif;font-size:16px;color:#4B5563;">COUNT LINE, e.g. 25 issues from 24 newsletter senders.</td></tr>

<!-- Worth knowing -->
<tr><td style="padding:20px 32px 8px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:TINT;"><tr><td style="padding:22px 24px 10px;">
<p style="margin:0 0 14px;font-family:Georgia,'Times New Roman',serif;font-size:24px;font-weight:700;color:ACCENT;">Worth knowing this week</p>
<!-- Repeat for each item, numbering 1, 2, 3 -->
<p style="margin:0 0 14px;font-family:Helvetica,Arial,sans-serif;font-size:15px;line-height:1.55;color:#1F2937;"><strong>1.&nbsp; BOLD HEADLINE.</strong> One or two sentences, naming the newsletters it came from.</p>
<!-- End repeat -->
</td></tr></table>
</td></tr>

<!-- Newsletter by newsletter -->
<tr><td style="padding:24px 32px 0;">
<p style="margin:0 0 4px;font-family:Georgia,'Times New Roman',serif;font-size:24px;font-weight:700;color:ACCENT;">Newsletter by newsletter</p>
<!-- Repeat for each newsletter -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td style="padding:18px 0;border-bottom:1px solid #E5E7EB;">
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:19px;font-weight:700;color:#111827;">NEWSLETTER NAME</p>
<p style="margin:2px 0 8px;font-family:Helvetica,Arial,sans-serif;font-size:13px;color:#6B7280;">WRITER OR PUBLICATION &middot; DAY</p>
<ul style="margin:0 0 8px;padding-left:20px;font-family:Helvetica,Arial,sans-serif;font-size:15px;line-height:1.5;color:#1F2937;"><li style="margin:0 0 4px;">POINT</li><li style="margin:0 0 4px;">POINT</li></ul>
<a href="LINK" style="font-family:Helvetica,Arial,sans-serif;font-size:14px;font-weight:700;color:ACCENT;text-decoration:none;">Open the original &rarr;</a>
</td></tr></table>
<!-- End repeat -->
</td></tr>

<!-- Commentary worth your time -->
<tr><td style="padding:24px 32px 0;">
<p style="margin:0 0 12px;font-family:Georgia,'Times New Roman',serif;font-size:24px;font-weight:700;color:ACCENT;">Commentary worth your time</p>
<!-- Repeat for each opinion piece -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-left:3px solid ACCENT;margin:0 0 16px;"><tr><td style="padding:2px 0 2px 16px;">
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:18px;font-weight:700;color:#111827;">WRITER, in PUBLICATION</p>
<p style="margin:6px 0 0;font-family:Georgia,'Times New Roman',serif;font-size:16px;line-height:1.5;font-style:italic;color:#1F2937;">Argues THEIR ARGUMENT IN ONE SENTENCE.</p>
<p style="margin:6px 0 8px;font-family:Helvetica,Arial,sans-serif;font-size:15px;line-height:1.5;color:#1F2937;"><strong>Best point:</strong> THE STRONGEST POINT THEY MAKE.</p>
<a href="LINK" style="font-family:Helvetica,Arial,sans-serif;font-size:14px;font-weight:700;color:ACCENT;text-decoration:none;">Read the full piece &rarr;</a>
</td></tr></table>
<!-- End repeat -->
</td></tr>

<!-- Worth opening in full -->
<tr><td style="padding:24px 32px 8px;">
<p style="margin:0 0 12px;font-family:Georgia,'Times New Roman',serif;font-size:24px;font-weight:700;color:ACCENT;">Worth opening in full</p>
<!-- Repeat for each pick -->
<p style="margin:0 0 12px;font-family:Helvetica,Arial,sans-serif;font-size:15px;line-height:1.5;color:#1F2937;"><a href="LINK" style="font-weight:700;color:ACCENT;text-decoration:none;">NEWSLETTER NAME</a> &mdash; why it's worth the full read.</p>
<!-- End repeat -->
</td></tr>

<tr><td style="padding:8px 32px 24px;font-family:Helvetica,Arial,sans-serif;font-size:13px;line-height:1.5;color:#6B7280;"><strong style="color:#1F2937;">Skipped:</strong> WHAT YOU LEFT OUT.</td></tr>

<tr><td style="padding:16px 32px;background:TINT;font-family:Helvetica,Arial,sans-serif;font-size:12px;line-height:1.5;color:#6B7280;">Made from your own inbox by your own assistant. Nothing was marked read, archived or deleted.</td></tr>

</table></td></tr></table>
</body></html>
```

**Morning letter template (daily).** Same colors, lighter build: a header band, a greeting, a few paragraphs and one commentary pick.

```html
<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;padding:0;background:#F4F2EE;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#F4F2EE;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#FFFFFF;">
<tr><td style="background:ACCENT;padding:26px 32px 22px;">
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:28px;line-height:1.2;font-weight:700;color:#FFFFFF;">DIGEST NAME</p>
<p style="margin:8px 0 0;font-family:Helvetica,Arial,sans-serif;font-size:15px;color:#FFFFFF;">Morning letter &middot; DAY, DATE</p>
</td></tr>
<tr><td style="padding:28px 32px 8px;font-family:Georgia,'Times New Roman',serif;font-size:18px;line-height:1.65;color:#1F2937;">
<p style="margin:0 0 18px;">Good morning, FIRST NAME!</p>
<!-- Repeat: one paragraph per story, 3 or 4 total -->
<p style="margin:0 0 18px;">A STORY IN TWO OR THREE SENTENCES, naming the newsletter, with <a href="LINK" style="color:ACCENT;">a link woven into the words</a>.</p>
<!-- End repeat -->
</td></tr>
<!-- One commentary pick, if there was one -->
<tr><td style="padding:0 32px 24px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:TINT;"><tr><td style="padding:18px 20px;font-family:Georgia,'Times New Roman',serif;font-size:16px;line-height:1.55;color:#1F2937;">
<p style="margin:0 0 6px;font-family:Helvetica,Arial,sans-serif;font-size:12px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:ACCENT;">Worth your time</p>
<p style="margin:0;"><strong>WRITER</strong> argues THEIR ARGUMENT. Best point: THE STRONGEST POINT. <a href="LINK" style="color:ACCENT;font-weight:700;">Read it &rarr;</a></p>
</td></tr></table>
</td></tr>
<tr><td style="padding:14px 32px;background:TINT;font-family:Helvetica,Arial,sans-serif;font-size:12px;line-height:1.5;color:#6B7280;">Made from your own inbox by your own assistant. Nothing was marked read, archived or deleted.</td></tr>
</table></td></tr></table>
</body></html>
```

### Sending it

Send it with the email connector to the person's own address only, never to anyone else unless they name the person themselves. Put the HTML in the HTML body and one plain sentence in the plain-text body. Subject: "[digest name] · [date range]" for a Digest, or "[digest name] · Morning letter, [day]" for a Morning letter. Then tell them it's on its way.

### Daily, weekly or both

After the first emailed digest, offer once: "Want this on a schedule? I can send a Morning letter every day, a full Digest every Sunday, or both." Set up what they choose as scheduled tasks, at the times they want, with prompts like:

- "Send me my Morning letter from my newsletters of the last 24 hours, in my usual look."
- "Send me my weekly newsletter Digest for the past 7 days, in my usual look."

If you can't schedule tasks here, tell them they can ask each day or week, or set up a recurring task in their app's scheduled tasks if it has them.

## How to write it

- Plain language. Write like a friend telling them what was in the mail, not like a press summary.
- Put things in your own words. Short quotes are fine when a writer's exact phrase matters, but don't reproduce paragraphs. The digest helps people decide what to read; it shouldn't replace the writers' work.
- Keep each writer's point accurate, including the opinions. If a newsletter argues something, say it argues it; don't present opinion as fact, and don't add your own take on it.
- Keep it short enough to read on a phone. If the person asks for more detail on one newsletter, give it then.

## Leave the inbox as you found it

Reading is all this skill does to the inbox. Don't mark anything read, archive, label, delete, unsubscribe or reply unless the person asks for that in so many words. The only thing it ever sends is the digest itself, to the person's own address, when they ask for it. Nothing goes anywhere else.

If they ask to unsubscribe from something, help with that as a separate step after the digest.
