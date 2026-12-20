"""
Week 5 (Dec 21 - Dec 27 2026). Built by the Sunday review task, Dec 20.

Run from the repo root:   python3 brand-kit/weeks/week5.py

- Covers continue from ivory (w4-7): ink, bur, ivory, ink, bur, ivory, ink.
- 5 trope/humour/seasonal posts, 2 book posts. Slide counts 6,5,7,4,5,6,5. No hook repeated.
- Trends: Christmas week, year-end awards season, 2027 reading-challenge season.
- Books checked on live shelf Dec 20: Elite Forces r5, Kiss of the Basilisk r6, The Bonds That Tie r6 (all f:false).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from render import *  # noqa: F401,F403

OUT = 'out/week5'
LAST_COVER = 'ivory'        # w4-7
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



def said(k, say, means, s=70):
    return lambda p: kicker(k, p) + ital(say, p, s) + rule() + small(means, p, 34)

# 1 - MON DEC 21 (ink). DICTIONARY vol. 3, POV hook.
carousel(1, [
    cover('dark romance dictionary · vol. 3', 'POV: your aunt<br>asks what<br>"open door"<br>means', 'answer honestly.', 72, 76),
    item('term nº 1', 'Slow burn', 'Four hundred pages<br>of foreplay.<br>Nobody is<br>complaining.', 92, 66),
    item('term nº 2', 'Open door', 'Nothing happens<br>behind a closed door.<br>You get a front<br>row seat.', 92, 62),
    item('term nº 3', 'Morally grey', 'He has a body count<br>and a soft spot.<br>You are<br>the soft spot.', 84, 62),
    item('term nº 4', 'Touch her<br>and die', 'Said with a knife.<br>Heard as a<br>marriage proposal.', 88, 66),
    payoff('the book boyfriend, defined', 'No batteries<br>required.', 108),
])

# 2 - TUE DEC 22 (bur). WRONG ANSWERS ONLY.
carousel(2, [
    cover('wrong answers only', 'What does<br>he do for<br>a living?', 'dark romance hero edition.', 100, 62),
    line('nº 1', 'Consultant.<br>Nobody asks<br>for what.', 90),
    line('nº 2', 'Owns a gym.<br>Has never lifted.<br>Except you.', 84),
    line('nº 3', 'Surgeon.<br>Steady hands.<br>Unsteady<br>intentions.', 84),
    payoff('what she says when he gives an order', 'Make me.', 150),
])

# 3 - WED DEC 23 (ivory). CHRISTMAS GIFTS.
carousel(3, [
    cover('dark romance christmas gifts', 'What did<br>he wrap<br>for you?', 'do not shake it.', 100, 82),
    item('gift nº 1', 'A red ribbon', 'Not for the box.<br>He has plans.<br>Detailed ones.', 96, 66),
    item('gift nº 2', 'A key', 'To a house you<br>have never seen.<br>And cannot leave.', 120, 66),
    item('gift nº 3', 'A necklace', 'With a tracker.<br>"For safety."', 100, 72),
    item('gift nº 4', 'A dress', 'In your size.<br>He never<br>asked your size.', 120, 66),
    item('gift nº 5', 'Himself', 'Wrapped. Kneeling.<br>Already forgiven.', 120, 66),
    payoff('my thank-you note', 'Undress<br>to impress.', 124),
])

# 4 - THU DEC 24 (ink). CHRISTMAS EVE, question-led book post. Elite Forces r5 f:false.
carousel(4, [
    cover('dark military romance · christmas eve', 'Christmas Eve<br>plan: one<br>blanket, one<br>military romance', 'no interruptions.', 66, 76),
    book('mine tonight', 'Elite Forces', 'Hilary Storm', 'Five stars.<br>Do not text me.', 98, 66),
    line('your turn', 'Tell me yours.<br>I will be<br>up late too.', 88),
    lambda p: kicker('christmas eve, sorted', p) + ital('Hardcover,<br>soft limits.', p, 118) + rule(),
])

# 5 - FRI DEC 25 (bur). DEAR SANTA.
carousel(5, [
    cover('romance reader christmas', 'Dear Santa,<br>I have been<br>good.', 'that is the problem.', 96, 78),
    line('nº 1 · not on my list', 'Socks.<br>A candle that<br>smells like "cozy."<br>Again.', 82),
    line('nº 2 · on my list', 'A man who says<br>"good girl"<br>and means<br>every word.', 82),
    line('nº 3 · on my list', 'A free weekend.<br>A locked door.<br>Nobody<br>needs me.', 84),
    payoff('merry christmas', "Wake up,<br>it's time<br>to sin.", 110),
])

# 6 - SAT DEC 26 (ivory). AWARDS.
carousel(6, [
    cover('dark romance awards · 2026', 'The awards<br>forgot a<br>category', 'so we made them.', 96, 76),
    item('category nº 1', 'Best<br>grovel', 'He was wrong.<br>He knew it.<br>On his knees<br>by chapter thirty.', 100, 64),
    item('category nº 2', 'Most likely<br>to go to prison<br>for her', 'Winner:<br>all of them.', 72, 80),
    item('category nº 3', 'Best use of<br>"good girl"', 'Nominees:<br>every book<br>on my shelf.', 76, 70),
    item('category nº 4', 'Most unhinged<br>hero', 'Winner declined<br>to attend.<br>He was busy<br>watching you.', 82, 62),
    payoff('and the winner is', 'Not a snack.<br>A full<br>f*cking meal.', 100),
])

# 7 - SUN DEC 27 (ink). WHY CHOOSE, two six-star books (Basilisk, Bonds That Tie).
carousel(7, [
    cover('why choose romance books', 'One man<br>is cute.', 'here are the books<br>that gave me more.', 112, 66),
    book('six stars · monster why choose', 'Kiss of the<br>Basilisk', 'Lindsay Straube', 'More than one man.<br>Zero regrets.', 88, 66),
    book('six stars · paranormal why choose', 'The Bonds<br>That Tie', 'J Bree', 'Six stars.<br>Same math.', 90, 76),
    line('your turn', 'Name yours.<br>I am adding<br>it to the pile.', 88),
    payoff('the math', 'Two is better<br>than one.', 112),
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
