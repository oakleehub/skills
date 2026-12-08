---
name: newsletter-digest
description: Reads the newsletters sitting in the user's email inbox and turns them into one short digest, with what each one said, the few things worth knowing across all of them, which ones are worth opening in full, and links back to the originals. It can also email the digest to the user as a designed newsletter in their own name and colors, once or every week. Use this whenever someone asks to catch up on their newsletters, summarize or round up their newsletters, wants a weekly digest of their subscriptions, wants their newsletters emailed to them as one digest, says their inbox is full of unread newsletters, or asks "what did my newsletters say this week," even if they don't use the word "digest."
---

# Newsletter Digest

People subscribe to more newsletters than they can read. This skill reads the ones in their inbox and gives them back as one digest they can get through in a few minutes, with a way back to anything worth reading in full.

## What you need

An email connector: Gmail, or Outlook through Microsoft 365. If neither is connected, tell the person plainly that you need access to their email for this, and that they can connect Gmail or Outlook from Claude's connectors. Then stop. Don't ask them to paste emails in one at a time; that isn't the experience this skill is meant to give.

## Step 1: Settle the time window

Default to the past 7 days. If the person names a window ("since Monday," "this month"), use theirs. Don't ask unless what they said is unclear.

## Step 2: Find the newsletters

Search the inbox for that window. In Gmail, a good starting search is:

`newer_than:7d (unsubscribe OR "view in browser" OR "view online") -in:sent -in:chats`

Then look at what came back and keep only real newsletters. A newsletter is something the person subscribed to that has editorial content: a writer's letter, a news roundup, an industry briefing, a company's content newsletter. Clues: it was sent through Substack, beehiiv, Ghost, Kit, Mailchimp or a similar service; it arrives on a schedule; it reads like an article rather than a transaction.

Leave out receipts, shipping notices, bills, password resets, calendar invites, sales and coupon blasts, and anything personal or from a person writing to them directly. When unsure, leave it out and list it under "Skipped." A digest that wrongly includes someone's bank alert feels invasive; a digest that misses one promo email doesn't matter.

If more than 25 newsletters turn up, cover the 25 most recent and list the rest by name at the end, and offer to do the rest.

## Step 3: Read them

Open each newsletter and read the whole thing, not just the preview. If one newsletter sent several issues in the window, treat them together.

## Step 4: Write the digest

Use this shape:

**Your newsletters, [date range]**
[How many newsletters, from how many senders.]

**Worth knowing this week**
Three to five things that matter most across everything they read. One or two sentences each, naming which newsletter it came from. If several newsletters covered the same story, say so; that overlap is useful to the reader.

**Newsletter by newsletter**
For each one:
- **[Newsletter name]** (from [writer or publication], [day received])
  Two or three short bullets on what it said. Then a link to the original: the "view in browser" link from the email if there is one, otherwise a link to the message in their inbox.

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

Put the digest into the JSON format described at the top of `assets/build_email.py`, set `look.digest_name` and `look.accent`, and run:

`python assets/build_email.py digest.json > digest.html`

It produces email-safe HTML (tables and inline styles, which is what email apps can display). If you can't run code, write the HTML yourself in the same structure: a colored band at the top, the digest name large, a shaded "Worth knowing" box with numbered items, then each newsletter with a link, then "Worth opening in full," "Skipped" and a short footer.

### Sending it

Send it with the email connector to the person's own address only, never to anyone else unless they name the person themselves. Put the HTML in the HTML body and one plain sentence in the plain-text body. Subject: "[digest name] · [date range]". Then tell them it's on its way.

### Every week

After the first emailed digest, offer once: "Want this every Sunday morning?" If they say yes and you can create scheduled tasks, set one up for the day and time they want, with a prompt like: "Run my newsletter digest for the past 7 days and email it to me in my usual look." If you can't schedule tasks here, tell them they can ask for it each week, or set up a recurring task in Claude's Scheduled section if their app has one.

## How to write it

- Plain language. Write like a friend telling them what was in the mail, not like a press summary.
- Put things in your own words. Short quotes are fine when a writer's exact phrase matters, but don't reproduce paragraphs. The digest helps people decide what to read; it shouldn't replace the writers' work.
- Keep each writer's point accurate, including the opinions. If a newsletter argues something, say it argues it; don't present opinion as fact, and don't add your own take on it.
- Keep it short enough to read on a phone. If the person asks for more detail on one newsletter, give it then.

## Leave the inbox as you found it

Reading is all this skill does to the inbox. Don't mark anything read, archive, label, delete, unsubscribe or reply unless the person asks for that in so many words. The only thing it ever sends is the digest itself, to the person's own address, when they ask for it. Nothing goes anywhere else.

If they ask to unsubscribe from something, help with that as a separate step after the digest.
