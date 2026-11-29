"""
Build the three KCITY FC partner emails (Ezra, Crystal, Michele) as one editable .docx.

Output: C:\\Users\\joshu\\OneDrive\\KCITY FC\\03 - Sponsorship\\2026-11 Partnerships Plan\\
        KCITY FC - Partner Emails (Ezra, Crystal, Michele) - 2026-11-04.docx

The same text is placed in Joshua's Outlook Drafts folder by the session that ran this
(see the conversation of 4 Nov 2026); this file is the editable record.
"""

from __future__ import annotations

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from jirah_docx import new_genesis_doc, title, subtitle, section, subsection, body, bullet  # type: ignore  # noqa: E402

OUT_DIR = Path(r"C:\Users\joshu\OneDrive\KCITY FC\03 - Sponsorship\2026-11 Partnerships Plan")
if "NEW - JIRAH MASTER" in str(OUT_DIR):
    raise RuntimeError("legacy path segment")

EMAILS = {
    "ezra": {
        "to": "ezra@kelownacityfc.com",
        "subject": "AJ intro, the Vantage West numbers, and two quick yes/no's",
        "paras": [
            "Ezra,",
            "Steven's hand-off is done and I'm working the sponsor list in the order we agreed: Vantage West, Discovery Glass, then Volkswagen, with the smaller renewals alongside. Three things from you, all short.",
        ],
        "bullets": [
            "**The AJ intro.** Could you make the warm introduction this week? A two-liner is plenty: that I've taken over partnerships from Steven, that I'd like 45 minutes with him to walk through the 2027 Admiral kit and where Vantage West sits on it, and that you'll stay out of the money conversation. I'll take it from there.",
            "**The numbers.** I plan to open at $15,000 for the 2027 title position (the Platinum+ tier on our site), hold $12,500 as the current rate, and treat $10,000 as the floor for the front of the jersey. If AJ wants off the shirt, I'll offer Platinum at $5,000 (signage, newsletter, social, no jersey) as the graceful step-down. If you want a different floor, tell me before I'm in the room.",
            "**Volkswagen.** If AJ steps back, Turner Volkswagen is the natural next jersey conversation given the watch-party partnership. Are you fine with me approaching them, and do you know who at the dealership approved the watch parties?",
        ],
        "close": [
            "One FYI: the SET GK marketing ask goes to Yann this week. I'll bring the camp back to you and Crystal for a go or no-go before the end of November so we keep the January window. The four decisions in my October 14 memo are still the gate.",
            "Happy to cover all of this in five minutes on our next call if that's easier than email.",
            "Joshua",
        ],
    },
    "crystal": {
        "to": "finance@kelownacityfc.com",
        "subject": "Sponsorship: five things I need from you before the AJ meeting",
        "paras": [
            "Hi Crystal,",
            "Thanks for the sponsor sheet; I went through it line by line this morning. Five things I need from you, in priority order. None of them are long.",
        ],
        "bullets": [
            "**Gary, before I do anything.** Ezra asked that any Discovery Glass conversation run through you first. Can we take 15 minutes this week so I understand where the relationship stands and what the right 2027 ask is? The sheet shows $15,000 cash for 2026 (bus, marketing, coaching kits, reserve) plus the in-kind, and a pitched $10,000 to $15,000 toward coach licensing. I'd like to know which of those you want me to carry.",
            "**Vantage West 2026.** The sheet shows Payment Received: No on the $12,500. Was it invoiced and paid? I need to know before I sit down with AJ.",
            "**Brand-colour mock-ups.** Could you send me the colour mock-ups you've done, and tell me which colourway is locked? I'd also like to ask Brad at Blue Mountain for jersey mock-ups with the Vantage West logo on the 2027 Admiral kit, unless you'd rather make that ask.",
            "**Contacts you hold.** The sheet is missing these: Wiltech (name, email, and the invoice date so I can set the renewal), Fix Auto (the contact the sheet says was emailed to me; I don't have it), Sunset Ranch Jeff (same), Turner Volkswagen (whoever approved the watch parties), and whether Kelowna Sand & Gravel is closed or just lapsed. If Steven's contacts came to you in the hand-off (Sunbelt's Marcus, Joe & Sons, Precision Greens, Pakwaan, OK Civil's email), I'll take those too; otherwise I'll go to Steven.",
            "**Creative Trophies.** The sheet says 'awaiting level of sponsorship.' I've attached a needs chart (immediate, annual, full club) with proposed terms: preferred vendor, naming the Factory trophy case for them, and a perks-page listing. I'd like your and Ezra's approval before I talk to Jess, because the fall league awards have to be in hand by Tuesday, December 8, which means ordering around November 17.",
        ],
        "close": [
            "FYI: the SET GK marketing ask goes to Yann this week. The camp go/no-go comes back to you and Ezra before the end of November, with the four October 14 decisions.",
            "Thanks,",
            "Joshua",
        ],
    },
    "michele": {
        "to": "admin@kelownacityfc.com",
        "subject": "Numbers I need for the sponsorship asset inventory",
        "paras": [
            "Hi Michele,",
            "I'm building an inventory of everything the club can offer a sponsor, with the audience numbers behind each asset, so that our package prices rest on data rather than guesswork. You hold most of the numbers. Could you send what you have by the end of next week? Rough is fine; I'll flag anything estimated.",
        ],
        "bullets": [
            "**Registration.** Registered players for 2026/27 by program (U3 to U6, U7 to U10, U11+, adult), and the number of teams.",
            "**Newsletter.** List size, how many sends a month, and the average open rate from PowerUp.",
            "**Social and web.** Instagram is at 1,728 followers as of today. Facebook followers, YouTube subscribers, podcast listens, and website visitors a month if you can pull them.",
            "**The Football Factory.** The weekly schedule, your best estimate of visits per week (players plus parents), and the events hosted there this year.",
            "**Events.** The 2027 calendar with last year's attendance where you have it: Candy Cane Cup, KCITY Cup, the watch parties (how many held, roughly how many came), camps, Keepers Lab, Level Up.",
            "**Kit.** The 2027 Admiral order by program, especially the competitive jersey count.",
            "**Fall league awards.** The age groups and team count for Winter League Segment 1, so I can order awards by about November 17 for December 8.",
            "**Two contacts.** Who at Turner Volkswagen approved the watch-party partnership, and an email for Evan Stait at Hub International.",
        ],
        "close": [
            "Thank you. This also feeds the renewal conversations with Vantage West and Discovery Glass, so the sooner the better.",
            "Joshua",
        ],
    },
}


def email_html(e):
    parts = [f"<p>{p}</p>" for p in e["paras"]]
    items = "".join(f"<li>{b.replace('**', '<strong>', 1).replace('**', '</strong>', 1)}</li>" for b in e["bullets"])
    parts.append(f"<ul>{items}</ul>")
    parts += [f"<p>{p}</p>" for p in e["close"]]
    return "".join(parts)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = new_genesis_doc(footer=False)
    title(doc, "PARTNER EMAILS")
    subtitle(doc, "Ezra, Crystal, Michele  |  drafts for Joshua to send  |  November 4, 2026")
    for key, label in (("ezra", "1. Ezra Cremers"), ("crystal", "2. Crystal Cremers"), ("michele", "3. Michele Dakin")):
        e = EMAILS[key]
        section(doc, label)
        bullet(doc, f"**To:** {e['to']}")
        bullet(doc, f"**Subject:** {e['subject']}")
        subsection(doc, "Body")
        for p in e["paras"]:
            body(doc, p, justify=False)
        for b in e["bullets"]:
            bullet(doc, b)
        for p in e["close"]:
            body(doc, p, justify=False)
    section(doc, "Notes")
    bullet(doc, "Crystal's email references the Creative Trophies needs chart: attach 'KCITY FC - Creative Trophies Needs Chart.xlsx' from this folder.")
    bullet(doc, "Ezra prefers a call to a long email. His draft is deliberately short; the rest can go on the biweekly.")
    bullet(doc, "The same three drafts sit in the Outlook Drafts folder, created 4 Nov 2026.")
    p = OUT_DIR / "KCITY FC - Partner Emails (Ezra, Crystal, Michele) - 2026-11-04.docx"
    doc.save(str(p))
    print("wrote", p)


if __name__ == "__main__":
    main()
