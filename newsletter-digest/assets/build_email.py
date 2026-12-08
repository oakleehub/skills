"""Build the Newsletter Digest email as email-safe HTML.

Usage: python build_email.py digest.json > digest.html

digest.json holds the reader's look and the digest's content:

{
  "look": {
    "digest_name": "Russell's Weekly Digest",
    "accent": "#C0392B",
    "ink": "#1F2A24",
    "paper": "#FAF7F2",
    "highlight": "#F3EDE3"
  },
  "date_range": "Dec 1 to Dec 7, 2026",
  "count_line": "6 newsletters from 6 senders",
  "worth_knowing": [{"text": "...", "source": "The Assembly"}],
  "newsletters": [{"name": "...", "from": "...", "day": "Mon, Dec 7",
                   "bullets": ["..."], "link": "https://..."}],
  "open_in_full": [{"name": "...", "why": "...", "link": "https://..."}],
  "skipped": "Job alerts, store promotions, ..."
}

Every color in "look" is optional; missing ones fall back to the default look.
Email clients ignore most modern CSS, so this uses tables and inline styles only.
"""
import html
import json
import sys

DEFAULT_LOOK = {
    "digest_name": "Your Weekly Digest",
    "accent": "#C0392B",
    "ink": "#1F2A24",
    "paper": "#FAF7F2",
    "highlight": "#F3EDE3",
}

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def esc(text):
    return html.escape(str(text), quote=True)


def build(d):
    look = {**DEFAULT_LOOK, **d.get("look", {})}
    a, ink, paper, hl = look["accent"], look["ink"], look["paper"], look["highlight"]
    muted = "#6B7280"

    def label(text):
        return (f'<p style="margin:0 0 12px;font-family:{SANS};font-size:12px;'
                f'font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:{a};">'
                f'{esc(text)}</p>')

    worth = "".join(
        f'<tr><td style="padding:0 0 14px;vertical-align:top;width:28px;font-family:{SERIF};'
        f'font-size:20px;font-weight:700;color:{a};">{i}</td>'
        f'<td style="padding:0 0 14px;font-family:{SANS};font-size:16px;line-height:1.5;color:{ink};">'
        f'{esc(w["text"])} <span style="color:{muted};font-size:13px;">({esc(w["source"])})</span></td></tr>'
        for i, w in enumerate(d["worth_knowing"], 1))

    letters = ""
    for n in d["newsletters"]:
        bullets = "".join(
            f'<li style="margin:0 0 6px;">{esc(b)}</li>' for b in n["bullets"])
        letters += (
            f'<tr><td style="padding:20px 0;border-top:1px solid #E5E0D8;">'
            f'<p style="margin:0;font-family:{SERIF};font-size:20px;font-weight:700;color:{ink};">{esc(n["name"])}</p>'
            f'<p style="margin:2px 0 10px;font-family:{SANS};font-size:13px;color:{muted};">'
            f'{esc(n["from"])} &middot; {esc(n["day"])}</p>'
            f'<ul style="margin:0 0 10px;padding-left:20px;font-family:{SANS};font-size:15px;line-height:1.5;color:{ink};">{bullets}</ul>'
            f'<a href="{esc(n["link"])}" style="font-family:{SANS};font-size:14px;font-weight:600;color:{a};text-decoration:none;">'
            f'Open the original &rarr;</a></td></tr>')

    picks = "".join(
        f'<tr><td style="padding:0 0 14px;font-family:{SANS};font-size:15px;line-height:1.5;color:{ink};">'
        f'<a href="{esc(p["link"])}" style="font-weight:700;color:{a};text-decoration:none;">{esc(p["name"])}</a>'
        f' &mdash; {esc(p["why"])}</td></tr>'
        for p in d["open_in_full"])

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(look["digest_name"])}</title></head>
<body style="margin:0;padding:0;background:{paper};">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{paper};">
<tr><td align="center" style="padding:24px 12px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#FFFFFF;border-radius:10px;overflow:hidden;">

<tr><td style="background:{a};height:6px;font-size:0;line-height:0;">&nbsp;</td></tr>
<tr><td style="padding:32px 32px 8px;">
<p style="margin:0;font-family:{SERIF};font-size:32px;line-height:1.15;font-weight:700;color:{ink};">{esc(look["digest_name"])}</p>
<p style="margin:8px 0 0;font-family:{SANS};font-size:14px;color:{muted};">{esc(d["date_range"])} &middot; {esc(d["count_line"])}</p>
</td></tr>

<tr><td style="padding:24px 32px 8px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{hl};border-left:4px solid {a};border-radius:6px;">
<tr><td style="padding:22px 22px 8px;">{label("Worth knowing this week")}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{worth}</table>
</td></tr></table>
</td></tr>

<tr><td style="padding:24px 32px 0;">{label("Newsletter by newsletter")}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{letters}</table>
</td></tr>

<tr><td style="padding:12px 32px 8px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border-top:3px solid {a};">
<tr><td style="padding:20px 0 6px;">{label("Worth opening in full")}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{picks}</table>
</td></tr></table>
</td></tr>

<tr><td style="padding:8px 32px 28px;">
<p style="margin:0;font-family:{SANS};font-size:13px;line-height:1.5;color:{muted};">
<strong style="color:{ink};">Skipped:</strong> {esc(d["skipped"])}</p>
</td></tr>

<tr><td style="padding:16px 32px;background:{hl};">
<p style="margin:0;font-family:{SANS};font-size:12px;line-height:1.5;color:{muted};">
Made by your own Claude from your own inbox. Nothing was marked read, archived or deleted.</p>
</td></tr>

</table></td></tr></table>
</body></html>"""


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        print(build(json.load(f)))
