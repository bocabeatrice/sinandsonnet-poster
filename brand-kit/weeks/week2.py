"""
Week 2 (Nov 30 - Dec 6 2026). Built by the Sunday review task, Nov 29.

Run from the repo root:   python3 brand-kit/weeks/week2.py

What changed from week 1, and why:
  - Week 1 had ZERO book content and zero real search phrases in on-screen
    text. Search is ~35% of views for an established account and the OCR
    layer is the strongest indexing surface a photo post has. Every slide 1
    here now carries a phrase a person actually types, and the caption
    repeats it as its first line.
  - Five of ten posts are book content off her live shelf (week 1: none).
    Titles and author names ARE the search terms.
  - Stories cut from 3-of-7 to 2-of-10. An IG story reaches followers only;
    with a new account that is close to zero discovery.
  - Every carousel slide 1 is an implied list or a confession. No brand
    announcements: "chapter one is coming" earned announcement numbers.
  - Four different confirmed authors tagged across the week (Tue, Thu, Fri,
    Sun) so no one gets tagged twice.

Every book below was checked live against the Book Shelf database on Nov 29:
rating 6 ("desert island") and f:false ("she remembers it"). Leigh Rivers'
Edge of Darkness is 6 stars but flagged f:true, so it is deliberately absent.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from render import *  # noqa: F401,F403

OUT = 'out/week2'
P = {}

# ---------------------------------------------------------------------------
# 1 - MON NOV 30, evening, feed carousel.
#     Non-book. Implied-list hook, viewer's life, impulse-buy confession.
#     Payoff: Impulsive. ("I make bad decisions" moved to Wed at Sharon's request)
# ---------------------------------------------------------------------------
P['1a'] = ('ink', FEED, kicker('dark romance reader problems', 'ink')
           + head('Four signs', 'ink', 104)
           + ital('you are dangerous<br>left alone in<br>a bookstore.', 'ink', 70)
           + rule() + small('swipe', 'ink', 28), {'sym': 150})
P['1b'] = ('ivory', FEED, kicker('nº 1', 'ivory')
           + ital('You walk in for<br>one book. You leave<br>with seven.', 'ivory', 80), {})
P['1c'] = ('bur', FEED, kicker('nº 2', 'bur')
           + ital('You have a favorite<br>shelf in a shop you<br>do not work at.', 'bur', 76), {})
P['1d'] = ('ink', FEED, kicker('nº 3', 'ink')
           + ital('You start reading<br>in the aisle. Coat<br>still on.', 'ink', 80), {})
P['1e'] = ('ivory', FEED, kicker('nº 4', 'ivory')
           + ital('You have bought a<br>book you already<br>own. On purpose.', 'ivory', 78), {})
P['1f'] = ('bur', FEED, kicker('and we would do it again', 'bur')
           + ital('Impulsive.', 'bur', 150) + rule(), {})

# ---------------------------------------------------------------------------
# 2 - TUE DEC 1, MIDDAY, feed carousel. Book content, signature lane.
#     All four verified r:6, f:false. Tag @k.m.moronova (TikTok + Instagram
#     are the same handle for her, confirmed).
#     Payoff: Takes direction well. (Yes, Sir. already used in week 1)
# ---------------------------------------------------------------------------
P['2a'] = ('ink', FEED, kicker('dark military romance', 'ink')
           + head('Four books', 'ink', 108)
           + ital('for anyone who says<br>they do not read<br>military.', 'ink', 68)
           + rule() + small('swipe', 'ink', 28), {'sym': 150})
P['2b'] = ('ivory', FEED, kicker('nº 1', 'ivory') + head('Bulletproof', 'ivory', 84)
           + small('K.M. Moronova', 'ivory', 30) + rule()
           + ital('I would give up<br>remembering it just<br>to read it again.', 'ivory', 60), {})
P['2c'] = ('bur', FEED, kicker('nº 2', 'bur') + head('Dark Forces', 'bur', 84)
           + small('K.M. Moronova', 'bur', 30) + rule()
           + ital('Same author.<br>Yes, that is<br>the point.', 'bur', 66), {})
P['2d'] = ('ink', FEED, kicker('nº 3', 'ink') + head('Leave Me<br>Behind', 'ink', 86)
           + small('K.M. Moronova', 'ink', 30) + rule()
           + ital('Three for three.<br>First in line,<br>every time.', 'ink', 66), {})
P['2e'] = ('ivory', FEED, kicker('nº 4', 'ivory') + head('Mariposa', 'ivory', 94)
           + small('Lexie Axelson', 'ivory', 30) + rule()
           + ital('Also goes in the<br>hand-over pile.<br>No questions asked.', 'ivory', 62), {})
P['2f'] = ('bur', FEED, kicker('the hero in all four', 'bur')
           + ital('Takes<br>direction well.', 'bur', 112) + rule(), {})

# ---------------------------------------------------------------------------
# 3 - TUE DEC 1, evening, story. Comment bait, no slogan (footer carries the
#     brand). Search phrase sits on the image for the TikTok version.
# ---------------------------------------------------------------------------
P['3'] = ('bur', STORY, kicker('dark romance', 'bur') + head('The book', 'bur', 100)
          + ital("you would never let<br>your mother see.", 'bur', 88) + rule()
          + small('reply with the title.<br>we will not tell her.', 'bur', 32), {'sym': 230})

# ---------------------------------------------------------------------------
# 4 - WED DEC 2, evening, feed carousel. Non-book: archetypes only, no named
#     characters, so nothing is asserted about any book.
#     "morally grey book boyfriends" is a top search phrase.
#     Payoff: I make bad decisions. (Sharon's pick; no therapy jokes)
# ---------------------------------------------------------------------------
P['4a'] = ('ink', FEED, kicker('morally grey book boyfriends', 'ink')
           + head('Ranked by', 'ink', 98)
           + ital('how unhinged<br>you like him.', 'ink', 82)
           + rule() + small('swipe · then defend your tier', 'ink', 28), {'sym': 150})
P['4b'] = ('ivory', FEED, kicker('tier one', 'ivory') + head('Mildly<br>unhinged', 'ivory', 84)
           + rule() + ital('Jealous. Broods.<br>Leaves a note<br>instead of a threat.', 'ivory', 62), {})
P['4c'] = ('bur', FEED, kicker('tier two', 'bur') + head('Committed', 'bur', 92)
           + rule() + ital('Knows your coffee<br>order. Your schedule.<br>Your blood type.', 'bur', 62), {})
P['4d'] = ('ink', FEED, kicker('tier three', 'ink') + head('Fully<br>unhinged', 'ink', 92)
           + rule() + ital("Burned his ex's<br>house down. Was<br>very calm about it.", 'ink', 62), {})
P['4e'] = ('ivory', FEED, kicker('tier four', 'ivory') + head('Beyond saving', 'ivory', 80)
           + rule() + ital('Has a plan. You are<br>in the plan. You<br>are fine with this.', 'ivory', 62), {})
P['4f'] = ('bur', FEED, kicker('and we choose him anyway', 'bur')
           + ital('I make<br>bad decisions.', 'bur', 108) + rule(), {})

# ---------------------------------------------------------------------------
# 5 - THU DEC 3, MIDDAY, feed carousel. Her own words about Hello Stranger,
#     paced across slides. Zero plot detail: the escalation IS the open loop.
#     Verified r:6, f:false. Tag @jadewestauthor (same both platforms).
#     Payoff: Don't handle with care.
# ---------------------------------------------------------------------------
P['5a'] = ('ink', FEED, kicker('dark romance that wrecked me', 'ink')
           + head('Hello<br>Stranger', 'ink', 104) + small('Jade West', 'ink', 30) + rule()
           + ital('let me tell you what<br>it did to my heart.', 'ink', 62), {})
P['5b'] = ('ivory', FEED, ital('It destroyed<br>my heart.', 'ivory', 104), {})
P['5c'] = ('bur', FEED, ital('Then it threw<br>my heart out.', 'bur', 100), {})
P['5d'] = ('ink', FEED, ital('Then it called<br>the crows.', 'ink', 104), {})
P['5e'] = ('ivory', FEED, kicker('and still', 'ivory') + head('Six stars.', 'ivory', 104)
           + rule() + ital('I would hand it<br>to you anyway.', 'ivory', 76), {})
P['5f'] = ('bur', FEED, kicker('for books like this one', 'bur')
           + ital("Don't handle<br>with care.", 'bur', 104) + rule(), {})

# ---------------------------------------------------------------------------
# 6 - THU DEC 3, evening, story. Builds the Narrator Shelf while it posts.
#     "best romance audiobook narrators" is a real, low-competition search.
# ---------------------------------------------------------------------------
P['6'] = ('ink', STORY, kicker('best romance audiobook narrators', 'ink')
          + head('My pick', 'ink', 100)
          + ital('Connor<br>Crais.', 'ink', 112) + rule()
          + small('who is yours?<br>reply with the name.', 'ink', 34), {'sym': 230})

# ---------------------------------------------------------------------------
# 7 - FRI DEC 4, evening, feed carousel. Author spotlight list. Every claim
#     here is a rating count off the live database, not a plot detail.
#     Tag @authorrubymdarling (same both platforms).
#     Payoff: Five stars, would ride again.
# ---------------------------------------------------------------------------
P['7a'] = ('ink', FEED, kicker('dark romance authors who never miss', 'ink')
           + head('Four of them', 'ink', 94)
           + ital('every book on my shelf,<br>five stars or higher.', 'ink', 66)
           + rule() + small('swipe', 'ink', 28), {'sym': 150})
P['7b'] = ('ivory', FEED, kicker('nº 1', 'ivory') + head('K.M.<br>Moronova', 'ivory', 88)
           + rule() + ital('Three books.<br>Three six-star<br>ratings.', 'ivory', 70), {})
P['7c'] = ('bur', FEED, kicker('nº 2', 'bur') + head('Ruby M.<br>Darling', 'bur', 88)
           + rule() + ital('Three books.<br>All three got<br>six stars.', 'bur', 70), {})
P['7d'] = ('ink', FEED, kicker('nº 3', 'ink') + head('Rina Kent', 'ink', 98)
           + rule() + ital('Five of hers on<br>my shelf. Not one<br>of them a miss.', 'ink', 66), {})
P['7e'] = ('ivory', FEED, kicker('nº 4', 'ivory') + head('Penelope<br>Douglas', 'ivory', 88)
           + rule() + ital('Credence got my<br>sixth star. Three<br>of hers on my shelf.', 'ivory', 62), {})
P['7f'] = ('bur', FEED, kicker('for the shelf that never misses', 'bur')
           + ital('Five stars,<br>would ride again.', 'bur', 96) + rule(), {})

# ---------------------------------------------------------------------------
# 8 - SAT DEC 5, MIDDAY, feed carousel. "what to read after fourth wing" is
#     one of the highest-volume searches in the whole genre. Fourth Wing is
#     r:6 on her shelf, so the premise is honest.
#     Fantasy is her weakest-recall tier, so this is a LIST post only:
#     title, author, rating, one honest line. No plot claims.
#     No author tag: none of these four is confirmed in the authors doc yet.
#     Payoff: Built for endurance.
# ---------------------------------------------------------------------------
P['8a'] = ('ink', FEED, kicker('what to read after fourth wing', 'ink')
           + head('Four series', 'ink', 104)
           + ital('that earned my<br>rarest rating.', 'ink', 78)
           + rule() + small('from 240+ books · swipe', 'ink', 28), {'sym': 150})
P['8b'] = ('ivory', FEED, kicker('nº 1', 'ivory') + head('Crowns of<br>Nyaxia', 'ivory', 86)
           + small('Carissa Broadbent', 'ivory', 28) + rule()
           + ital('Six stars. The first<br>one I recommend<br>out loud.', 'ivory', 62), {})
P['8c'] = ('bur', FEED, kicker('nº 2', 'bur') + head('The Plated<br>Prisoner', 'bur', 84)
           + small('Raven Kennedy', 'bur', 28) + rule()
           + ital('Six stars, and I was<br>unbearable the<br>whole way through.', 'bur', 60), {})
P['8d'] = ('ink', FEED, kicker('nº 3', 'ink') + head('Quicksilver', 'ink', 92)
           + small('Callie Hart', 'ink', 28) + rule()
           + ital('Six stars. Book one<br>and it already<br>owns me.', 'ink', 62), {})
P['8e'] = ('ivory', FEED, kicker('nº 4', 'ivory') + head('The Shepherd<br>King', 'ivory', 80)
           + small('Rachel Gillig', 'ivory', 28) + rule()
           + ital('Six stars. A duology,<br>so there is<br>no waiting.', 'ivory', 62), {})
P['8f'] = ('bur', FEED, kicker('for a series that asks a lot of you', 'bur')
           + ital('Built for<br>endurance.', 'bur', 112) + rule(), {})

# ---------------------------------------------------------------------------
# 9 - SAT DEC 5, evening, feed carousel. Non-book. The slogan is literally
#     level five, so the merch IS the punchline rather than an add-on.
#     Payoff: I have no safe word.
# ---------------------------------------------------------------------------
P['9a'] = ('ink', FEED, kicker('spicy book recommendations', 'ink')
           + head('Five spice', 'ink', 102)
           + ital('levels, ranked by<br>where you can<br>actually read them.', 'ink', 70)
           + rule() + small('swipe · find your level', 'ink', 28), {'sym': 150})
P['9b'] = ('ivory', FEED, kicker('level one', 'ivory') + head('The school run', 'ivory', 70)
           + rule() + ital('Closed door.<br>Nobody is in danger.', 'ivory', 72), {})
P['9c'] = ('bur', FEED, kicker('level two', 'bur') + head('The café', 'bur', 96)
           + rule() + ital('One scene. You will<br>tilt the screen.', 'bur', 72), {})
P['9d'] = ('ink', FEED, kicker('level three', 'ink') + head('Home only', 'ink', 94)
           + rule() + ital('You have started<br>checking who<br>is behind you.', 'ink', 68), {})
P['9e'] = ('ivory', FEED, kicker('level four', 'ivory') + head('Lights off', 'ivory', 96)
           + rule() + ital('Kindle brightness<br>at four percent.', 'ivory', 72), {})
P['9f'] = ('bur', FEED, kicker('level five', 'bur') + head('No witnesses', 'bur', 78)
           + rule() + ital('I have no<br>safe word.', 'bur', 108), {})

# ---------------------------------------------------------------------------
# 10 - SUN DEC 6, evening, feed carousel. The desert-island format, named in
#      her own line. All four verified r:6, f:false, across four sub-genres.
#      Tag @authorkatestewart (same both platforms).
#      Payoff: Morally inflexible. (F*ck off, I'm reading was used in week 1)
# ---------------------------------------------------------------------------
P['10a'] = ('ink', FEED, kicker('dark romance · desert island', 'ink')
            + head('I would give up', 'ink', 72)
            + ital('remembering these<br>just to read<br>them again.', 'ink', 76)
            + rule() + small('four of them · swipe', 'ink', 28), {'sym': 150})
P['10b'] = ('ivory', FEED, kicker('nº 1', 'ivory') + head('The<br>Ravenhood', 'ivory', 86)
            + small('Kate Stewart', 'ivory', 30) + rule()
            + ital('Six stars for all three.<br>A complete trilogy,<br>so go.', 'ivory', 58), {})
P['10c'] = ('bur', FEED, kicker('nº 2', 'bur') + head('Losers', 'bur', 110)
            + small('Harley Laroux', 'bur', 30) + rule()
            + ital('Six stars. Parts one<br>and two and I still<br>wanted more.', 'bur', 60), {})
P['10d'] = ('ink', FEED, kicker('nº 3', 'ink') + head('WITSEC', 'ink', 110)
            + small('Ashley N. Rostek', 'ink', 30) + rule()
            + ital('Six stars across four<br>books. That does<br>not happen.', 'ink', 60), {})
P['10e'] = ('ivory', FEED, kicker('nº 4', 'ivory') + head('Red Rabbit', 'ivory', 96)
            + small('Devyn Rivers', 'ivory', 30) + rule()
            + ital('Six stars. Only forty<br>on my whole shelf<br>have ever got one.', 'ivory', 58), {})
P['10f'] = ('bur', FEED, kicker('my position on these four', 'bur')
            + ital('Morally<br>inflexible.', 'bur', 112) + rule(), {})


POSTS = {
    '1': ['1a', '1b', '1c', '1d', '1e', '1f'],
    '2': ['2a', '2b', '2c', '2d', '2e', '2f'],
    '3': ['3'],
    '4': ['4a', '4b', '4c', '4d', '4e', '4f'],
    '5': ['5a', '5b', '5c', '5d', '5e', '5f'],
    '6': ['6'],
    '7': ['7a', '7b', '7c', '7d', '7e', '7f'],
    '8': ['8a', '8b', '8c', '8d', '8e', '8f'],
    '9': ['9a', '9b', '9c', '9d', '9e', '9f'],
    '10': ['10a', '10b', '10c', '10d', '10e', '10f'],
}

META = {
    '1': ('01-mon-evening',  'POST 1 of 10', 'MONDAY, NOV 30  ·  EVENING (about 7:15pm)'),
    '2': ('02-tue-midday',   'POST 2 of 10', 'TUESDAY, DEC 1  ·  MIDDAY (about 12:30pm)'),
    '3': ('03-tue-evening',  'POST 3 of 10', 'TUESDAY, DEC 1  ·  EVENING (about 7:15pm)  ·  STORY'),
    '4': ('04-wed-evening',  'POST 4 of 10', 'WEDNESDAY, DEC 2  ·  EVENING (about 7:15pm)'),
    '5': ('05-thu-midday',   'POST 5 of 10', 'THURSDAY, DEC 3  ·  MIDDAY (about 12:30pm)'),
    '6': ('06-thu-evening',  'POST 6 of 10', 'THURSDAY, DEC 3  ·  EVENING (about 7:15pm)  ·  STORY'),
    '7': ('07-fri-evening',  'POST 7 of 10', 'FRIDAY, DEC 4  ·  EVENING (about 7:15pm)'),
    '8': ('08-sat-midday',   'POST 8 of 10', 'SATURDAY, DEC 5  ·  MIDDAY (about 12:30pm)'),
    '9': ('09-sat-evening',  'POST 9 of 10', 'SATURDAY, DEC 5  ·  EVENING (about 7:15pm)'),
    '10': ('10-sun-evening', 'POST 10 of 10', 'SUNDAY, DEC 6  ·  EVENING (about 7:15pm)'),
}


def post_sheet(pid):
    """ONE sheet per post, day + time written on the sheet itself."""
    from PIL import Image, ImageDraw, ImageFont
    slug, n, when = META[pid]
    keys = POSTS[pid]
    tile = 330 if len(keys) > 1 else 520
    cols = min(len(keys), 6)
    tmp = f'{OUT}/_tmp-{slug}.png'
    sheet(keys, tmp, outdir=OUT, cols=cols, tile=tile, label=False)
    body = Image.open(tmp)
    fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
    fr = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 26)
    W = max(body.width, 1100)
    canvas = Image.new('RGB', (W, body.height + 120), '#17151A')
    d = ImageDraw.Draw(canvas)
    d.text((28, 22), n, fill='#D4687C', font=fb)
    d.text((28, 68), when, fill='#F4EEE4', font=fr)
    canvas.paste(body, ((W - body.width) // 2, 120))
    out = f'{OUT}/post-{slug}.png'
    canvas.save(out)
    os.remove(tmp)
    return out


if __name__ == '__main__':
    build(P, outdir=OUT)
    for pid in POSTS:
        print(post_sheet(pid))
    print('done ->', OUT)
