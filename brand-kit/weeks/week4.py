"""
Week 4 (Dec 14 - Dec 20 2026). Built by the Sunday review task, Dec 13.

Run from the repo root:   python3 brand-kit/weeks/week4.py

- Covers continue from bur (w3-10): ivory, ink, bur, ivory, ink, bur, ivory, ink, bur, ivory.
- 7 humour/trend posts, 3 book posts. Slide counts 4-7. No hook repeated.
- Trend posts: Goodreads Choice Awards (Dec 3: no dark romance category exists;
  Threshing Day won Best Romantasy), year-end reading wrap, Christmas.
- Books checked on the live shelf Dec 13 (all r:6, f:false): Crowns of Nyaxia,
  Quicksilver, The Plated Prisoner, Credence, Legacy of Gods, Speak/Stutter, Scream.
  Fantasy is the weak-recall tier: list only, no plot claims.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from render import *  # noqa: F401,F403

OUT = 'out/week4'
LAST_COVER = 'bur'          # w3-10
N_POSTS = 7
COVERS = cover_palettes(LAST_COVER, N_POSTS)
P = {}


def carousel(n, slides):
    pals = slide_palettes(COVERS[n - 1], len(slides))
    for i, (f, pal) in enumerate(zip(slides, pals)):
        P[f'{n}{"abcdefgh"[i]}'] = (pal, FEED, f(pal), {'sym': 150} if i == 0 else {})


def cover(k, h, i, hs=92, its=70, sw='swipe'):
    return lambda p: kicker(k, p) + head(h, p, hs) + ital(i, p, its) + rule() + small(sw, p, 28)


def item(k, h, i, hs=84, its=66):
    return lambda p: kicker(k, p) + head(h, p, hs) + rule() + ital(i, p, its)


def line(k, i, s=78):
    return lambda p: kicker(k, p) + ital(i, p, s)


def book(k, title, sub, i, hs=82, its=62):
    return lambda p: kicker(k, p) + head(title, p, hs) + small(sub, p, 28) + rule() + ital(i, p, its)


def payoff(k, i, s=108):
    return lambda p: kicker(k, p) + ital(i, p, s) + rule()


# Sharon, Dec 13: ONE post a day (no midday, no stories), cover colour changes every
# day bur -> ivory -> ink -> bur. Lean into the vulgar / insinuating posts: week 3's
# red flags (819 TikTok views) and dictionary (487) beat everything else.

# 1 - MON DEC 14. FORBIDDEN ROMANCE, ranked (Sharon's request, Dec 13). Counts down 4 -> 1.
#     (The Goodreads "they forgot a category" post is saved for later.)
carousel(1, [
    cover('forbidden romance tropes', 'Forbidden,<br>ranked', 'by how fast it would<br>ruin Christmas dinner.', 100, 66),
    item("nº 4 · brother's best friend", "Brother's<br>best friend", 'He was told<br>"not her."<br>He took it as a dare.', 78, 68),
    item("nº 3 · dad's best friend", "Dad's<br>best friend", 'He calls your dad<br>by his first name.<br>And you "sweetheart."', 84, 66),
    item('nº 2 · stepbrother', 'Stepbrother', 'Same last name.<br>Separate bedrooms.<br>Allegedly.', 84, 72),
    item('nº 1 · stepdad', 'Stepdad', 'Ranked number one.<br>Do not tell<br>my mother.', 96, 72),
    payoff('house rules, forbidden edition', 'Strict rules,<br>loose morals.', 100),
])

# 2 - TUE DEC 15. DARK ROMANCE DICTIONARY, vol. 2.
carousel(2, [
    cover('dark romance dictionary · vol. 2', 'Words your<br>mother should<br>not google', 'defined.', 74, 96),
    item('term nº 1', 'Grovel', 'The part where he<br>finally gets on<br>his knees.', 100, 70),
    item('term nº 2', 'Forced<br>proximity', 'One bed.<br>One cabin.<br>Zero self control.', 82, 74),
    item('term nº 3', 'Praise kink', 'Two words and<br>a grown woman<br>forgets her PIN.', 82, 72),
    item('term nº 4', 'Size<br>difference', 'She needs a step<br>stool to kiss him.<br>He prefers kneeling.', 92, 66),
    payoff('how a proper grovel starts', 'Kneel<br>for me.', 136),
])

# 3 - WED DEC 16. RED FLAGS, PART TWO (part one = 819 TikTok views, the week's best).
carousel(3, [
    cover('possessive book boyfriends', 'Red flags,<br>part two', 'you asked<br>for more.', 100, 82),
    line('nº 1', 'He tells you<br>to count.<br>Out loud.', 88),
    line('nº 2', 'He holds<br>the door.<br>And your wrists.', 88),
    line('nº 3', 'He learned your<br>schedule before<br>your name.', 80),
    line('nº 4', 'He keeps the ribbon<br>from your hair<br>in his pocket.<br>Every day.', 70),
    line('nº 5', 'He apologizes<br>with his mouth.<br>Not with words.', 80),
    payoff('my answer to every one of them', 'Green<br>light only.', 120),
])

# 4 - THU DEC 17. ONE BOOK, question-led. Credence r6 (f:false). No plot claims.
carousel(4, [
    cover('desert island dark romance', 'Which book<br>would you pay<br>to read for the<br>first time again?', 'mine next.', 58, 80),
    book('mine', 'Credence', 'Penelope Douglas', 'Six stars. I would<br>give up the memory<br>just to get it back.', 96, 60),
    line('your turn', 'Tell me yours.<br>I am adding it<br>to my list.', 88),
    lambda p: kicker('for after a book like that', p) + ital('Aftercare<br>provider.', p, 112) + rule()
        + small('applications open', p, 30),
])


# 5 - FRI DEC 18. SEASONAL: Christmas dinner.
def said(k, say, means, s=70):
    return lambda p: kicker(k, p) + ital(say, p, s) + rule() + small(means, p, 34)


carousel(5, [
    lambda p: kicker('christmas with a romance reader', p) + head('"So what<br>are you<br>reading?"', p, 92)
        + ital('grandma, at dinner.', p, 66) + rule() + small('swipe', p, 28),
    said('what I say', '"A love story."', 'what I mean: he kidnapped her first.', 90),
    said('what I say next', '"It has a military<br>setting."', 'what I mean: he said "eyes on me"<br>and I had to sit down.', 72),
    said('what I say after that', '"The characters<br>communicate<br>really well."', 'what I mean: he talks. during.', 78),
    payoff('what I want to say', "F*ck off,<br>I'm reading.", 108),
])

# 6 - SAT DEC 19. BOOK POST. Ruby M. Darling: three books, all 6 stars.
carousel(6, [
    cover('dark college romance books', 'Six stars.<br>Then six<br>stars again.', 'one author did<br>this to me.', 86, 72),
    book('the duet', 'Speak &amp;<br>Stutter', 'Rayne-Moore University · Ruby M. Darling', 'Both books.<br>Six stars each.', 90, 68),
    book('and then', 'Scream', 'Duchess &amp; Devils · Ruby M. Darling', 'Six stars. Book one<br>of a new duet.', 104, 62),
    payoff('how I like my dark romance', "Don't ask<br>nicely.", 120),
])

# 7 - SUN DEC 20. SEASONAL: naughty list.
carousel(7, [
    cover('romance reader naughty list', 'Santa has<br>seen your<br>Kindle', 'it is not<br>looking good.', 92, 78),
    line('offense nº 1', 'You highlighted<br>that part.<br>In two colors.', 82),
    line('offense nº 2', 'You told people<br>you read it<br>for the plot.', 82),
    line('offense nº 3', 'You read the<br>spicy chapter<br>twice. Out loud.', 82),
    line('offense nº 4', 'Your type is<br>a man who<br>should be<br>in prison.', 86),
    payoff('the verdict', 'Nº 1<br>Brat.', 160),
])

POSTS = {}
for k in P:
    POSTS.setdefault(''.join(c for c in k if c.isdigit()), []).append(k)

if __name__ == '__main__':
    print('cover sequence:', COVERS)
    for a, b in zip(COVERS, COVERS[1:]):
        assert a != b
    assert COVERS[0] != LAST_COVER
    for n, keys in POSTS.items():
        assert P[keys[0]][0] == COVERS[int(n) - 1]
    build(P, outdir=OUT)
    for n, keys in POSTS.items():
        sheet(keys, f'{OUT}/sheet-{int(n):02d}.png', outdir=OUT, cols=len(keys), tile=300, label=False)
    print({n: len(v) for n, v in POSTS.items()})
