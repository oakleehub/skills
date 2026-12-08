---
name: newsletter-digest
description: Reads the newsletters sitting in the user's email inbox and turns them into one short digest, with what each one said, the few things worth knowing across all of them, which ones are worth opening in full, and links back to the originals. Use this whenever someone asks to catch up on their newsletters, summarize or round up their newsletters, wants a weekly digest of their subscriptions, says their inbox is full of unread newsletters, or asks "what did my newsletters say this week," even if they don't use the word "digest."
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

## How to write it

- Plain language. Write like a friend telling them what was in the mail, not like a press summary.
- Put things in your own words. Short quotes are fine when a writer's exact phrase matters, but don't reproduce paragraphs. The digest helps people decide what to read; it shouldn't replace the writers' work.
- Keep each writer's point accurate, including the opinions. If a newsletter argues something, say it argues it; don't present opinion as fact, and don't add your own take on it.
- Keep it short enough to read on a phone. If the person asks for more detail on one newsletter, give it then.

## Leave the inbox as you found it

This skill only reads. Don't mark anything read, archive, label, delete, unsubscribe or reply unless the person asks for that in so many words. Their email stays in their Claude conversation; nothing goes anywhere else.

If they ask to unsubscribe from something, or to do this every week, help with that as a separate step after the digest.
