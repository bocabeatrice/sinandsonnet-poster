"""
Week 5 (Dec 21 - Dec 27 2026). Built by the Sunday review task, Dec 20.

Run from the repo root:   python3 brand-kit/weeks/week5.py

- Covers continue from ivory (w4-7): ink, bur, ivory, ink, bur, ivory, ink.
- 5 trope/humour/seasonal posts, 2 book posts. Slide counts 6,6,7,4,5,6,5. No hook repeated.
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

# 2 - TUE DEC 22 (bur). WRONG ANSWERS ONLY. Sharon Dec 21: darker and more vulgar, keep "Make me."
carousel(2, [
    cover('wrong answers only', 'What does<br>he do for<br>a living?', 'dark romance edition.<br>the darker the better.', 100, 60),
    line('nº 1', 'Consultant.<br>Nobody asks<br>for what.<br>Nobody who asked<br>is still breathing.', 74),
    line('nº 2', 'Owns a gym.<br>Never lifts.<br>Except you.<br>Onto the counter.', 82),
    line('nº 3', 'Surgeon.<br>Knows every nerve<br>in your body.<br>Hits them<br>on purpose.', 76),
    line('nº 4', 'Funeral director.<br>Good with his hands.<br>Better at<br>keeping secrets.', 76),
    payoff('what she says when he gives an order', 'Make me.', 150),
])

# 3 - WED DEC 23 (ivory). Sharon Dec 21: replaced the gifts post. Seasonal scene (grandma post won wk 4).
carousel(3, [
    cover('dark romance book boyfriend · christmas', 'He is meeting<br>your family<br>tonight.', 'this will be a problem.', 88, 76),
    line('to your dad', '"Respectfully, sir.<br>She is mine now."', 84),
    line('to your ex, also at dinner', 'Your ex left early.<br>Nobody saw<br>him leave.', 84),
    line('under the table', 'His hand.<br>Your thigh.<br>Grandma asking<br>about the pie.', 84),
    line('when your mom asks how you met', '"Fate."<br>It was<br>surveillance.', 92),
    line('on the way to the car', '"You were so good<br>tonight.<br>Now be bad<br>for me."', 80),
    payoff('family christmas, survived', 'Safe word:<br>none.', 130),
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
