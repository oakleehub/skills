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

A short letter, not a list. Open with "Good morning, [first name]." Then three or four short paragraphs, each on one story that came in over the last day, with the newsletter's name in the sentence and a link woven into the words ("The Assembly reported that..."). Close with one commentary piece worth their time, in the treatment above, if there was one. Keep it to a two-minute read. No "Skipped" list unless something important was left out.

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
- A color. Offer a few: navy (the default), green, red, plum, black, or any color they name.

Use these hex values: navy `#14335C`, green `#1E5B45`, red `#B3261E`, plum `#55306B`, black `#111111`. For any other color, pick a deep shade that reads well as text on white.

If they skip the question, use the defaults: "[first name]'s Weekly Digest" in navy. If you already know their choices (from earlier in the conversation or from what Claude remembers about them), use those without asking again. After they choose, suggest they ask you to remember it, so next week's digest looks the same.

### Building the email

Write the email as HTML using the templates below: the Digest template for weekly, the Morning letter template for daily. Email apps ignore most modern web styling, so keep to what the template uses: tables, inline styles and web-safe fonts. Replace the CAPITALIZED placeholders and repeat the marked blocks as many times as you need.

The look is a white page with soft round shapes and one color that belongs to the reader: a rounded card at the top, round badges, pill-shaped links and a short sign-off. The page background is always pure white. Never use cream, beige, tan or any off-white.

Colors: ACCENT is the reader's color. TINT is a very pale wash of it, used for the round badges, the opinion cards and the pill links (mix the accent about 10% into white: navy `#E8EBEF`, green `#E9EFEC`, red `#F7E9E9`, plum `#EEEAF0`, black `#E7E7E7`).

What makes it read well:

- **Lead with a short headline for each "short version" item,** then a sentence or two. "Data center moratoriums are spreading." works better than starting with a newsletter's name.
- **Connect the dots.** When several newsletters covered the same story, make it one "short version" item and name each source. That's the part a reader can't get from any one newsletter.
- **Say how much came in:** "25 issues from 24 senders."

```html
<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"></head>
<body style="margin:0;padding:0;background:#FFFFFF;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFFFFF;">
<tr><td align="center" style="padding:14px 12px 0;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#FFFFFF;">
<tr><td style="background:ACCENT;border-radius:22px;padding:26px 26px 24px;">
<p style="margin:0 0 8px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:15px;font-weight:600;color:#FFFFFF;opacity:0.85;">DATE RANGE</p>
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:34px;line-height:1.1;font-weight:700;letter-spacing:-0.5px;color:#FFFFFF;">DIGEST NAME</p>
<p style="margin:16px 0 0;"><span style="display:inline-block;background:#FFFFFF;border-radius:999px;padding:6px 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:700;color:ACCENT;">COUNT LINE, e.g. 25 issues from 24 newsletters</span></p>
</td></tr>
<tr><td style="padding:30px 14px 6px;"><p style="margin:0 0 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;letter-spacing:0.4px;color:ACCENT;"><span style="display:inline-block;width:9px;height:9px;border-radius:9px;background:ACCENT;margin-right:8px;"></span>The short version</p>
<!-- Repeat this block for each 'short version' item, numbering 1, 2, 3 -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 18px;">
<tr>
<td width="44" valign="top" style="width:44px;padding-top:2px;"><table role="presentation" cellpadding="0" cellspacing="0">
<tr><td width="32" height="32" align="center" valign="middle" style="width:32px;height:32px;background:ACCENT;border-radius:32px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:15px;font-weight:800;line-height:32px;color:#FFFFFF;">1</td></tr></table></td>
<td valign="top"><p style="margin:0 0 4px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:19px;line-height:1.3;font-weight:800;letter-spacing:-0.2px;color:#16181D;">SHORT HEADLINE SENTENCE.</p>
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:17px;line-height:1.55;color:#16181D;">One or two sentences, naming the newsletters it came from.</p></td></tr></table></td></tr>
<tr><td style="padding:18px 14px 6px;"><p style="margin:0 0 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;letter-spacing:0.4px;color:ACCENT;"><span style="display:inline-block;width:9px;height:9px;border-radius:9px;background:ACCENT;margin-right:8px;"></span>Newsletter by newsletter</p>
<!-- Repeat this block for each newsletter -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 6px;">
<tr>
<td width="44" valign="top" style="width:44px;padding-top:16px;"><table role="presentation" cellpadding="0" cellspacing="0">
<tr><td width="32" height="32" align="center" valign="middle" style="width:32px;height:32px;background:TINT;border-radius:32px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:15px;font-weight:800;line-height:32px;color:ACCENT;">FIRST LETTER</td></tr></table></td>
<td valign="top" style="padding:14px 0 16px;border-bottom:1px solid #ECEEF2;">
<p style="margin:0;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:17px;font-weight:800;line-height:1.3;color:#16181D;"><a href="LINK" style="color:#16181D;text-decoration:none;">NEWSLETTER NAME</a><span style="font-size:14px;font-weight:500;color:#667085;"> &nbsp;WRITER OR PUBLICATION</span></p>
<p style="margin:6px 0 0;font-family:Georgia,'Times New Roman',serif;font-size:16px;line-height:1.5;color:#16181D;">POINT</p><p style="margin:6px 0 0;font-family:Georgia,'Times New Roman',serif;font-size:16px;line-height:1.5;color:#16181D;">POINT</p>
<p style="margin:10px 0 0;"><a href="LINK" style="font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:14px;font-weight:700;color:ACCENT;text-decoration:none;">Open it &rsaquo;</a></p>
</td></tr></table></td></tr>
<tr><td style="padding:26px 14px 6px;"><p style="margin:0 0 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;letter-spacing:0.4px;color:ACCENT;"><span style="display:inline-block;width:9px;height:9px;border-radius:9px;background:ACCENT;margin-right:8px;"></span>Opinion, in the writers' own terms</p>
<!-- Repeat this block for each opinion piece -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 14px;">
<tr><td style="background:TINT;border-radius:18px;padding:18px 20px 20px;">
<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 12px;">
<tr><td valign="middle" style="padding-right:10px;"><table role="presentation" cellpadding="0" cellspacing="0">
<tr><td width="34" height="34" align="center" valign="middle" style="width:34px;height:34px;background:ACCENT;border-radius:34px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:16px;font-weight:800;line-height:34px;color:#FFFFFF;">FIRST LETTER OF WRITER'S NAME</td></tr></table></td>
<td valign="middle" style="font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:16px;font-weight:800;line-height:1.25;color:#16181D;">WRITER<span style="font-weight:500;color:#667085;"> in PUBLICATION</span></td></tr></table>
<p style="margin:0 0 10px;font-family:Georgia,'Times New Roman',serif;font-size:18px;line-height:1.5;color:#16181D;">Argues that THEIR ARGUMENT IN ONE SENTENCE.</p>
<p style="margin:0 0 14px;font-family:Georgia,'Times New Roman',serif;font-size:16px;line-height:1.55;color:#16181D;"><span style="font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;color:ACCENT;">Best point&nbsp;</span> THE STRONGEST POINT THEY MAKE.</p>
<a href="LINK" style="display:inline-block;background:TINT;border-radius:999px;padding:8px 16px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:14px;font-weight:700;color:ACCENT;text-decoration:none;">Read the whole piece</a>
</td></tr></table></td></tr>
<tr><td style="padding:26px 14px 6px;"><p style="margin:0 0 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;letter-spacing:0.4px;color:ACCENT;"><span style="display:inline-block;width:9px;height:9px;border-radius:9px;background:ACCENT;margin-right:8px;"></span>Worth opening in full</p>
<!-- Repeat this block for each pick -->
<p style="margin:0 0 12px;font-family:Georgia,'Times New Roman',serif;font-size:17px;line-height:1.55;color:#16181D;"><a href="LINK" style="font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-weight:800;color:ACCENT;text-decoration:none;">NEWSLETTER NAME</a>&nbsp; Why it's worth the full read.</p></td></tr>
<tr><td style="padding:6px 14px 18px;font-family:Georgia,'Times New Roman',serif;font-size:18px;font-style:italic;line-height:1.5;color:#667085;">That's the week. Enjoy your Sunday.</td></tr>
<tr><td style="padding:10px 14px 30px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">
<tr><td style="border-top:1px solid #ECEEF2;padding-top:16px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:12px;line-height:1.7;color:#667085;">Made from your own inbox by your own assistant. Nothing was marked read, archived or deleted.</td></tr></table></td></tr>
</table></td></tr></table></body></html>
```

**Morning letter template (daily).** Same look, lighter build: the rounded card with the day on it, a greeting, a few paragraphs, one opinion card if there was one, and the sign-off. Leave the opinion card out entirely if there was no commentary.

```html
<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"></head>
<body style="margin:0;padding:0;background:#FFFFFF;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#FFFFFF;">
<tr><td align="center" style="padding:14px 12px 0;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#FFFFFF;">
<tr><td style="background:ACCENT;border-radius:22px;padding:26px 26px 24px;">
<p style="margin:0 0 8px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:15px;font-weight:600;color:#FFFFFF;opacity:0.85;">DAY, DATE</p>
<p style="margin:0;font-family:Georgia,'Times New Roman',serif;font-size:34px;line-height:1.1;font-weight:700;letter-spacing:-0.5px;color:#FFFFFF;">DIGEST NAME</p>
<p style="margin:16px 0 0;"><span style="display:inline-block;background:#FFFFFF;border-radius:999px;padding:6px 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:700;color:ACCENT;">COUNT LINE, e.g. 6 newsletters · 2 minute read</span></p>
</td></tr>
<tr><td style="padding:30px 14px 4px;"><p style="margin:0 0 20px;font-family:Georgia,'Times New Roman',serif;font-size:24px;line-height:1.3;font-weight:700;color:#16181D;">Good morning, FIRST NAME.</p>
<!-- Repeat this block for each story, 3 or 4 in all -->
<p style="margin:0 0 20px;font-family:Georgia,'Times New Roman',serif;font-size:18px;line-height:1.62;color:#16181D;">A STORY IN TWO OR THREE SENTENCES, with the newsletter named inside the sentence and <a href="LINK" style="color:ACCENT;font-weight:700;text-decoration:underline;">a few words woven in as the link</a>.</p></td></tr>
<tr><td style="padding:8px 14px 6px;"><p style="margin:0 0 14px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;letter-spacing:0.4px;color:ACCENT;"><span style="display:inline-block;width:9px;height:9px;border-radius:9px;background:ACCENT;margin-right:8px;"></span>One opinion worth your time</p>
<!-- Repeat this block for each opinion piece -->
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 14px;">
<tr><td style="background:TINT;border-radius:18px;padding:18px 20px 20px;">
<table role="presentation" cellpadding="0" cellspacing="0" style="margin:0 0 12px;">
<tr><td valign="middle" style="padding-right:10px;"><table role="presentation" cellpadding="0" cellspacing="0">
<tr><td width="34" height="34" align="center" valign="middle" style="width:34px;height:34px;background:ACCENT;border-radius:34px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:16px;font-weight:800;line-height:34px;color:#FFFFFF;">FIRST LETTER OF WRITER'S NAME</td></tr></table></td>
<td valign="middle" style="font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:16px;font-weight:800;line-height:1.25;color:#16181D;">WRITER<span style="font-weight:500;color:#667085;"> in PUBLICATION</span></td></tr></table>
<p style="margin:0 0 10px;font-family:Georgia,'Times New Roman',serif;font-size:18px;line-height:1.5;color:#16181D;">Argues that THEIR ARGUMENT IN ONE SENTENCE.</p>
<p style="margin:0 0 14px;font-family:Georgia,'Times New Roman',serif;font-size:16px;line-height:1.55;color:#16181D;"><span style="font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:13px;font-weight:800;color:ACCENT;">Best point&nbsp;</span> THE STRONGEST POINT THEY MAKE.</p>
<a href="LINK" style="display:inline-block;background:TINT;border-radius:999px;padding:8px 16px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:14px;font-weight:700;color:ACCENT;text-decoration:none;">Read the whole piece</a>
</td></tr></table></td></tr>
<tr><td style="padding:6px 14px 18px;font-family:Georgia,'Times New Roman',serif;font-size:18px;font-style:italic;line-height:1.5;color:#667085;">That's the mail. See you tomorrow.</td></tr>
<tr><td style="padding:10px 14px 30px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">
<tr><td style="border-top:1px solid #ECEEF2;padding-top:16px;font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;font-size:12px;line-height:1.7;color:#667085;">Made from your own inbox by your own assistant. Nothing was marked read, archived or deleted.</td></tr></table></td></tr>
</table></td></tr></table></body></html>
```

### Sending it

Send it with the email connector to the person's own address only, never to anyone else unless they name the person themselves. Put the HTML in the HTML body and one plain sentence in the plain-text body. Subject: "[digest name]: [the top story as a plain headline of 5 to 9 words]", for both kinds. A headline gets opened; a date does not. Then tell them it's on its way.

### Daily, weekly or both

After the first emailed digest, offer once: "Want this on a schedule? I can send a Morning letter every day, a full Digest every Sunday, or both." Set up what they choose as scheduled tasks, at the times they want, with prompts like:

- "Send me my Morning letter from my newsletters of the last 24 hours, in my usual look."
- "Send me my weekly newsletter Digest for the past 7 days, in my usual look."

If you can't schedule tasks here, tell them they can ask each day or week, or set up a recurring task in their app's scheduled tasks if it has them.

## How to write it

- Plain language. Write like a friend telling them what was in the mail, not like a press summary.
- Lead with the thing that happened, then say where it came from. Never open two items the same way, and don't open with "X reports that" or "According to X."
- Short sentences, concrete facts, names and numbers. No wrap-up lines, no rhetorical questions, no exclamation marks.
- Put things in your own words. Short quotes are fine when a writer's exact phrase matters, but don't reproduce paragraphs. The digest helps people decide what to read; it shouldn't replace the writers' work.
- Keep each writer's point accurate, including the opinions. If a newsletter argues something, say it argues it; don't present opinion as fact, and don't add your own take on it.
- Keep it short enough to read on a phone. If the person asks for more detail on one newsletter, give it then.

## Leave the inbox as you found it

Reading is all this skill does to the inbox. Don't mark anything read, archive, label, delete, unsubscribe or reply unless the person asks for that in so many words. The only thing it ever sends is the digest itself, to the person's own address, when they ask for it. Nothing goes anywhere else.

If they ask to unsubscribe from something, help with that as a separate step after the digest.
