"""
Build the marketing pack for "The Art of Shot Stopping", the Kelowna City FC x SET GK holiday
goalkeeper camp (Dec 28 to 30, 2026), presented by StixAnalytix.

Output:
  C:\\Users\\joshu\\OneDrive\\KCITY FC\\03 - Sponsorship\\Prospects\\SET GK\\
    KCITY FC - The Art of Shot Stopping - Camp Marketing Pack - 2026-11-10.docx

Contents
  1. Camp description, what keepers should expect, and the Yann Fillion bio (forwardable to
     KCITY FC and SET GK as the agreed copy)
  2. Club email to parents
  3. Five Instagram posts
  4. Five Facebook posts
  5. Gaps to fill before anything is published

Facts supplied by Joshua, 10 Nov 2026: name, dates and times (Dec 28 to 30, 4:00 to 7:00 pm,
9 hours), price ($499 + GST; $449 + GST before Nov 30), two pairs of gloves per keeper worth
over $225, Yann Fillion runs the three days, StixAnalytix presenting.
Yann's bio is his own wording, supplied to Joshua on 10 Nov 2026, lightly adapted per channel.
"""

from __future__ import annotations

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from jirah_docx import new_genesis_doc, title, subtitle, section, subsection, body, bullet, make_table  # type: ignore  # noqa: E402

OUT_DIR = Path(r"C:\Users\joshu\OneDrive\KCITY FC\03 - Sponsorship\Prospects\SET GK")
OUT = OUT_DIR / "KCITY FC - The Art of Shot Stopping - Camp Marketing Pack - 2026-11-10.docx"
if "NEW - JIRAH MASTER" in str(OUT):
    raise RuntimeError("legacy path segment")


def quote(doc, text):
    """Paste-ready block: left-aligned, no justification, each line its own paragraph."""
    for line in text.strip("\n").split("\n"):
        body(doc, line if line.strip() else "", justify=False)


DESCRIPTION = """The Art of Shot Stopping
A three-day goalkeeper camp with professional goalkeeper Yann Fillion
December 28 to 30, 2026  |  4:00 to 7:00 pm  |  The Football Factory, Kelowna
Presented by StixAnalytix, in partnership with SET Goalkeeping

Shot stopping is the part of goalkeeping everyone sees and almost nobody is taught properly. Set position. The first step. Reading the striker's hips before the ball leaves the foot. Getting the hands to the right height, and getting the body behind them. Deciding in a quarter of a second whether to hold, parry, or push wide. Then getting up and doing it again.

Over three evenings between Christmas and New Year, Kelowna City FC keepers will work on exactly that, with a professional goalkeeper on the pitch beside them. Nine hours of training across three days, in a small group, in our indoor home at The Football Factory.

What keepers should expect

Day one is the foundation: set position, footwork into the save, catching at head height and above, and low dives with the correct hand shape. Day two is reactions and repositioning: second saves, recovery footwork, and dealing with shots through traffic. Day three is live shot stopping under pressure, where everything from the first two days gets tested against strikers, then a closing session on what each keeper takes home to work on.

Every session is on their feet and hands-on. Keepers will be diving from the first ten minutes. Expect to be tired, expect to be muddy indoors somehow, and expect to leave with two or three things you did not know about your own game.

Every keeper receives two pairs of SET Goalkeeping gloves, a retail value of over $225, so there is a fresh pair for the camp and one to start the spring season.

Your coach for the three days

Yann Fillion is a goalkeeper from Ottawa and co-owner of SETGK Canada. He came through the Montreal Impact Academy and has played professionally since 2015, with clubs in Canada, Switzerland, Sweden, Norway, Finland, Malta and the United States. He has played close to 200 professional games, almost 100 of them in top-flight leagues in Finland, Canada and Malta, and currently plays for the Richmond Kickers in USL League One. He holds a UEFA goalkeeper coaching licence and enjoys passing on what he has learned to young keepers. Yann joins the camp as guest coach and will be on the pitch for all three sessions, alongside Kelowna City FC's goalkeeper coaching staff.

Who it is for

Kelowna City FC goalkeepers, and keepers from other clubs who want three days of specialist work over the holidays. Group size is kept small so every keeper gets individual attention.

Cost

$499 plus GST, including both pairs of gloves and nine hours of coaching.
Register before November 30 and the price is $449 plus GST.

Registration opens now through Kelowna City FC."""


EMAIL = """Subject: The Art of Shot Stopping: a 3-day keeper camp with a pro, Dec 28 to 30

Hello Kelowna City FC families,

Between Christmas and New Year, we are running something we have wanted to do for a long time: a three-day goalkeeper camp led by a professional goalkeeper, here at The Football Factory.

The Art of Shot Stopping runs December 28 to 30, 4:00 to 7:00 pm each day. That is nine hours of specialist goalkeeper training in a small group, with Yann Fillion on the pitch for all three sessions.

Yann is a goalkeeper from Ottawa and co-owner of SETGK Canada. He came through the Montreal Impact Academy and has played professionally since 2015 in Canada, Switzerland, Sweden, Norway, Finland, Malta and the United States: close to 200 professional games, almost 100 of them in top-flight leagues. He currently plays for the Richmond Kickers in USL League One, holds a UEFA goalkeeper coaching licence, and is joining us as guest coach for all three days.

What your keeper will work on

Day one: set position, footwork into the save, catching at head height, and low dives with the correct hand shape.
Day two: reactions, second saves, recovery footwork, and shots through traffic.
Day three: live shot stopping under pressure, and a closing session on what each keeper takes home to work on.

Every session is hands-on from the first ten minutes.

What is included

Nine hours of coaching over three days, led by Yann with our own goalkeeper coaching staff alongside him.
Two pairs of SET Goalkeeping gloves for every keeper, a retail value of over $225. One pair for the camp, one for spring.

Cost and registration

$499 plus GST. Register before November 30 and it is $449 plus GST.

Spots are limited so that every keeper gets real attention. Registration is open now through our PowerUp page.

The camp is presented by StixAnalytix, the goalkeeper video analysis partner our keepers already work with this season, in partnership with SET Goalkeeping.

If you have a keeper in another club who would love this, please pass it on. The camp is open to goalkeepers from any club.

Questions? Reply to this email or reach me at partners@kelownacityfc.com.

See you on the pitch,
Joshua Marshall
Head Goalkeeper Coach and Director of Partnerships
Kelowna City FC"""


INSTAGRAM = [
    ("1. Announcement", """THE ART OF SHOT STOPPING

A 3-day goalkeeper camp with a pro. Dec 28 to 30, 4 to 7 pm, The Football Factory.

Nine hours of training. Two pairs of SET GK gloves for every keeper (over $225 value). Professional goalkeeper Yann Fillion on the pitch all three days.

$499 + GST. Register before Nov 30 and it is $449 + GST.

Link in bio. Spots are limited.

Presented by @stixanalytix in partnership with @setgk

#KCITYFC #goalkeeper #goalkeepertraining #kelowna #shotstopping #gkunion"""),
    ("2. Meet the coach", """Meet your coach for three days.

Yann Fillion. Ottawa born. Montreal Impact Academy. Pro since 2015 across Canada, Switzerland, Sweden, Norway, Finland, Malta and the US. Close to 200 pro games. Now with the Richmond Kickers in USL League One. UEFA goalkeeper coaching licence.

Co-owner of SETGK Canada, and our guest coach for The Art of Shot Stopping, Dec 28 to 30.

Nine hours with a pro, in a small group, at The Football Factory.

Link in bio.

#KCITYFC #goalkeeper #yannfillion #setgk #kelowna"""),
    ("3. What you will work on", """What happens in nine hours of shot stopping?

Day 1: set position, footwork into the save, catching at head height, low dives with the right hand shape.
Day 2: reactions, second saves, recovery footwork, shots through traffic.
Day 3: live shot stopping under pressure, then what you take home to work on.

Keepers are diving from the first ten minutes.

The Art of Shot Stopping. Dec 28 to 30. Link in bio.

#KCITYFC #goalkeepertraining #shotstopping #kelowna"""),
    ("4. The gloves", """Two pairs of gloves. Every keeper. Included.

SET Goalkeeping is kitting out every keeper at The Art of Shot Stopping with two pairs of gloves, a retail value of over $225. One pair for the camp. One pair for spring.

Add nine hours with a professional goalkeeper and it is $499 + GST, or $449 + GST before Nov 30.

Dec 28 to 30. The Football Factory. Link in bio.

#KCITYFC #setgk #goalkeepergloves #kelowna #goalkeeper"""),
    ("5. Early bird deadline", """Early-bird closes November 30.

The Art of Shot Stopping, Dec 28 to 30, is $449 + GST until Sunday. After that it is $499 + GST.

Same camp either way: nine hours with pro goalkeeper Yann Fillion (Richmond Kickers), two pairs of SET GK gloves, small group, The Football Factory.

Link in bio. Open to keepers from any club.

#KCITYFC #goalkeeper #kelowna #gkcamp"""),
]


FACEBOOK = [
    ("1. Announcement", """The Art of Shot Stopping: a three-day goalkeeper camp with a professional keeper

Kelowna City FC is running a goalkeeper camp between Christmas and New Year, and we have a professional on the pitch to lead it.

The Art of Shot Stopping runs December 28 to 30, 4:00 to 7:00 pm each day, at The Football Factory. Nine hours of specialist goalkeeper training in a small group, with guest coach Yann Fillion, a professional goalkeeper with the Richmond Kickers in USL League One, co-owner of SETGK Canada, and holder of a UEFA goalkeeper coaching licence.

Every keeper receives two pairs of SET Goalkeeping gloves, a retail value of over $225.

$499 plus GST. Register before November 30 and it is $449 plus GST. Open to goalkeepers from any club.

Presented by StixAnalytix, in partnership with SET Goalkeeping.

Register through our PowerUp page. Spots are limited."""),
    ("2. Meet the coach", """Who is coaching The Art of Shot Stopping?

Yann Fillion is a goalkeeper from Ottawa and co-owner of SETGK Canada. He came through the Montreal Impact Academy and has played professionally since 2015, with clubs in Canada, Switzerland, Sweden, Norway, Finland, Malta and the United States. That is close to 200 professional games, almost 100 of them in top-flight leagues in Finland, Canada and Malta. He currently plays for the Richmond Kickers in USL League One.

He also holds a UEFA goalkeeper coaching licence and enjoys passing on what he has learned to young keepers. He is spending three evenings in Kelowna this December as guest coach, with Kelowna City FC's goalkeeper staff alongside him.

The Art of Shot Stopping. December 28 to 30, 4:00 to 7:00 pm, The Football Factory. $499 plus GST, or $449 plus GST before November 30."""),
    ("3. What keepers will work on", """Nine hours. Three evenings. One thing done properly.

Shot stopping is the part of goalkeeping everyone sees and almost nobody is taught step by step. That is what The Art of Shot Stopping is for.

Day one is the foundation: set position, footwork into the save, catching at head height and above, and low dives with the correct hand shape.

Day two is reactions and repositioning: second saves, recovery footwork, and dealing with shots through traffic.

Day three is live shot stopping under pressure, where everything from the first two days gets tested against strikers, then a closing session on what each keeper takes home to work on.

Every session is hands-on from the first ten minutes. Keepers will be tired, and they will leave with two or three things they did not know about their own game.

December 28 to 30, 4:00 to 7:00 pm, The Football Factory. Guest coach: professional goalkeeper Yann Fillion. Register through our PowerUp page."""),
    ("4. The gloves", """Two pairs of gloves for every keeper, included.

SET Goalkeeping is partnering with us on The Art of Shot Stopping, and every registered keeper receives two pairs of SET GK gloves, a retail value of over $225. One pair to train in over the three days, one pair to start the spring season.

Put that beside nine hours of coaching from a professional goalkeeper and the camp is $499 plus GST, or $449 plus GST if you register before November 30.

December 28 to 30, 4:00 to 7:00 pm, The Football Factory. Open to goalkeepers from any club. Spots are limited so every keeper gets real attention."""),
    ("5. Early bird deadline", """Early-bird pricing for The Art of Shot Stopping ends Sunday, November 30.

Until then the camp is $449 plus GST. From December 1 it is $499 plus GST.

What you get either way: nine hours of goalkeeper training over three evenings (December 28 to 30, 4:00 to 7:00 pm), with guest coach Yann Fillion of the Richmond Kickers, in a small group at The Football Factory, with two pairs of SET Goalkeeping gloves for every keeper.

Presented by StixAnalytix in partnership with SET Goalkeeping. Open to keepers from any club. Register through our PowerUp page."""),
]


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = new_genesis_doc(footer=False)
    title(doc, "THE ART OF SHOT STOPPING")
    subtitle(doc, "Camp marketing pack  |  Kelowna City FC x SET Goalkeeping  |  presented by StixAnalytix  |  November 10, 2026")

    section(doc, "How to use this pack")
    bullet(doc, "**Section 1** is the agreed camp copy. Forward it to Kelowna City FC (Michele for PowerUp and the newsletter) and to Yann at SET GK so both sides work from one description.")
    bullet(doc, "**Section 2** is the club email. Send from partners@kelownacityfc.com or hand to Michele for the club list.")
    bullet(doc, "**Sections 3 and 4** are five posts each for Instagram and Facebook, in the order to run them: announcement, coach, content, gloves, deadline. Suggested cadence: Nov 12, 14, 18, 22, 28.")
    bullet(doc, "**Section 5** lists what must be confirmed before anything is published. Read it first.")

    # 1
    section(doc, "1. Camp copy (for Kelowna City FC and SET GK)")
    quote(doc, DESCRIPTION)

    # 2
    section(doc, "2. Club email")
    quote(doc, EMAIL)

    # 3
    section(doc, "3. Instagram (five posts)")
    body(doc, "Each post pairs with one image: 1 a camp graphic with dates and price; 2 a photo of Yann in kit (ask SET GK for an approved image); 3 a training photo from Keepers Lab; 4 the gloves; 5 the camp graphic with the deadline. Keep the first line short; Instagram truncates after two lines.", justify=False)
    for label, text in INSTAGRAM:
        subsection(doc, label)
        quote(doc, text)

    # 4
    section(doc, "4. Facebook (five posts)")
    body(doc, "Same images as Instagram. Facebook posts link directly to the registration page rather than 'link in bio'.", justify=False)
    for label, text in FACEBOOK:
        subsection(doc, label)
        quote(doc, text)

    # 5
    section(doc, "5. Confirm before publishing")
    make_table(doc, ["Item", "Status", "Who"], [
        ["Venue: The Football Factory is assumed. Confirm the indoor pitch is booked Dec 28 to 30, 4:00 to 7:00 pm.", "Assumed", "Michele"],
        ["Registration link: the copy says 'through our PowerUp page'. Create the item in PowerUp and add the link to the email, the Facebook posts and the Instagram bio.", "Not yet created", "Michele"],
        ["Age range: the copy says 'Kelowna City FC goalkeepers and keepers from other clubs'. Decide whether to state an age band (for example U9 to U17) and add it.", "Open", "Joshua / Ezra"],
        ["Capacity: 'spots are limited' is used throughout. Set the cap (10 to 12 was the viable number SET GK gave) and decide whether to publish it.", "Open", "Joshua / Yann"],
        ["Yann's bio: his own wording (10 Nov 2026), lightly adapted per channel. Send him Section 1 and the Instagram and Facebook coach posts to approve the adaptations.", "Adapted; approval needed", "Yann"],
        ["Yann's image: request an approved photo and SET GK logo files for the graphics.", "Requested Nov 4", "Yann"],
        ["Glove value: 'over $225' is Joshua's figure. Confirm SET GK is happy with it in public copy.", "To confirm", "Yann"],
        ["Presenting sponsor line: 'Presented by StixAnalytix, in partnership with SET Goalkeeping'. Confirm the wording and logo placement with Ezra and Crystal before the first post, given Joshua's declared interest.", "To confirm", "Ezra / Crystal"],
        ["Instagram handles: @stixanalytix and @setgk are assumed. Check both exist before tagging.", "To check", "Joshua"],
        ["Second coach: Harry Butler (UBC Okanagan) was mentioned as a possible camp coach. Not in the copy. Add only if confirmed.", "Not included", "Yann"],
        ["GST: prices are shown plus GST throughout. Confirm PowerUp is set to add it rather than include it.", "To confirm", "Crystal"],
    ], col_widths_in=[4.2, 1.2, 1.2])

    doc.save(str(OUT))
    print("wrote", OUT)


if __name__ == "__main__":
    build()
