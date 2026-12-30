"""
Week 6 (Dec 28 - Jan 3 2027). Built by the Sunday review task, Dec 27.

Run from the repo root:   python3 brand-kit/weeks/week5.py

- Covers continue from ink (w5-7): bur, ivory, ink, bur, ivory, ink, bur.
- 5 trope/humour/seasonal posts, 2 book posts (Legacy of Gods r6, Him r5). Slide counts 5,6,7,4,5,6,5. No hook repeated.
- Trends: book-world (isekai) romance, New Year reading goals, hockey/MM romance, Jan 2027 releases.
- Books checked on live shelf Dec 27: Legacy of Gods r6, Him r5 (both f:false).
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from render import *  # noqa: F401,F403

OUT = 'out/week6'
LAST_COVER = 'ink'          # w5-7
N_POSTS = 7
COVERS = cover_palettes(LAST_COVER, N_POSTS)
# Approved late (Dec 29, after Mon/Tue windows passed): posting order is w6-3 (Dec 30) ... w6-7 (Jan 3), then w6-1 (Jan 4), w6-2 (Jan 5).
# Covers follow the daily cycle from ink (w5-7): bur, ivory, ink, bur, ivory, ink, bur in posting order.
_c = dict(zip([3, 4, 5, 6, 7, 1, 2], cover_palettes(LAST_COVER, N_POSTS)))
COVERS = [_c[n] for n in range(1, N_POSTS + 1)]
POST_ORDER = [3, 4, 5, 6, 7, 1, 2]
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


def pick(k, a, b, s=66):
    return lambda p: kicker(k, p) + ital(a, p, s) + small('or', p, 34) + ital(b, p, s)

# 1 - MON DEC 28 (bur). ISEKAI / book-world trend, POV hook.
carousel(1, [
    cover('isekai romance · dark romance', 'POV: you wake up<br>inside your favorite<br>dark romance', 'you have until<br>chapter three.', 72, 72),
    line('nº 1', 'Good news:<br>he is exactly<br>how you pictured him.<br>Bad news:<br>so are the locks.', 76),
    line('nº 2', 'You know the plot.<br>You know the twist.<br>You know exactly<br>which chapter<br>is the spicy one.', 72),
    line('nº 3', 'The villain is real.<br>The hero is real.<br>Your boundaries<br>are fiction.', 80),
    payoff('chapter four', 'Strict rules,<br>loose morals.', 104),
])

# 2 - TUE DEC 29 (ivory). DICTIONARY vol. 4, callout hook.
carousel(2, [
    cover('dark romance dictionary · vol. 4', 'Words that<br>mean something<br>else when<br>we say them', 'the group chat<br>already knows.', 84, 72),
    item('term nº 1', 'Enemies<br>to lovers', 'He hates you.<br>He also knows<br>your coffee order<br>and your<br>shoe size.', 88, 60),
    item('term nº 2', 'Third-act<br>breakup', 'Two hundred pages<br>of bliss. Then he<br>does something<br>stupid. You are<br>not okay.', 88, 58),
    item('term nº 3', 'Age gap', 'He has a mortgage.<br>You have a<br>library card.<br>Both of you<br>have a problem.', 104, 58),
    item('term nº 4', 'Spice level', '"Mild" means<br>his hand<br>left your waist.<br>"Scorching" means<br>call in sick.', 92, 60),
    payoff('vol. 4, defined', "Don't ask<br>nicely.", 118),
])

# 3 - WED DEC 30 (ink). PICK ONE, 7 slides.
carousel(3, [
    cover('this or that · book boyfriend edition', 'Pick one.', 'dark romance edition.<br>no wrong answers.<br>some very wrong ones.', 128, 62),
    pick('nº 1', 'He says "mine."', 'He says nothing<br>and is already<br>in your kitchen.', 78),
    pick('nº 2', 'Says your name<br>like a prayer.', 'Growls it<br>like a warning.', 78),
    pick('nº 3', 'Bites where<br>everyone can see.', 'Bites where<br>only you know.', 78),
    pick('nº 4', 'He kneels<br>and begs.', 'He kneels<br>and does not<br>ask permission.', 78),
    pick('nº 5', 'One man.<br>Fully unhinged.', 'Three men.<br>Fully unhinged.', 78),
    payoff('you picked. he noticed.', 'Green light<br>only.', 118),
])

# 4 - THU DEC 31 (bur). NEW YEAR'S EVE, confession + question-led book. Legacy of Gods r6 f:false.
carousel(4, [
    cover('new year\'s eve · first book of 2027', 'Confession:<br>my first book<br>of 2027 is<br>already picked', 'what is yours?', 78, 80),
    book('mine · six stars', 'Legacy<br>of Gods', 'Rina Kent', 'Six stars.<br>Starting it<br>before midnight.', 108, 62),
    line('your turn', 'Tell me yours.<br>No judgment.<br>Some judgment.', 88),
    payoff('new year, same me', 'Lick, sip,<br>regret.', 122),
])

# 5 - FRI JAN 1 (ivory). RESOLUTIONS, list confession.
carousel(5, [
    cover('reading goals 2027 · romance reader edition', 'Resolutions<br>I will break<br>by January 4th', 'swipe for the damage.', 88, 72),
    line('nº 1', 'Read 100 books.<br>Eighty of them<br>will be<br>the same author.<br>I regret nothing.', 74),
    line('nº 2', 'Get more flexible.<br>Strictly<br>for research.', 88),
    line('nº 3', 'Stop saying<br>"one more chapter."<br>It is 3am.<br>He has not even<br>touched her yet.', 72),
    payoff('resolution nº 4', 'Undress<br>to impress.', 120),
])

# 6 - SAT JAN 2 (ink). HOCKEY MM, callout + question-led book. Him r5 f:false. No plot claims.
carousel(6, [
    cover('mm hockey romance books', 'Need a hockey<br>romance with<br>two men and<br>zero chill?', 'tell me yours.<br>mine is below.', 74, 68),
    book('five stars · mine', 'Him', 'Sarina Bowen &amp; Elle Kennedy', 'Five stars.<br>Rink rules apply.', 160, 66),
    line('nº 2', 'The penalty box<br>was never<br>the punishment.', 90),
    line('nº 3', 'Ice is cold.<br>The tension<br>is not.', 100),
    line('your turn', 'Name the hockey<br>romance that<br>ruined you.<br>I am reading<br>it next.', 78),
    payoff('on the ice', 'Slippery<br>when wet.', 120),
])

# 7 - SUN JAN 3 (bur). TEXTS FROM THE HERO, tease.
carousel(7, [
    cover('texts from a dark romance hero · 3:07am', 'New text from<br>"do not answer"', 'you answered.', 92, 80),
    said('him · 3:07am', '"Where are you?"<br>"Bookstore."<br>"Which aisle?"', 'you did not tell him the aisle.', 74),
    said('him · 3:09am', '"Why are you reading<br>about men like me?"', 'it is fiction, you said.<br>"Not for long."', 70),
    said('him · 3:12am', '"Wear the red one."<br>"What red one?"', '"The one I already<br>bought you."', 74),
    payoff('him · 3:15am', 'Kneel<br>for me.', 130),
])

POSTS = {}
for k in P:
    POSTS.setdefault(''.join(c for c in k if c.isdigit()), []).append(k)

if __name__ == '__main__':
    print('cover sequence:', COVERS)
    order = [COVERS[n - 1] for n in POST_ORDER]
    for a, b in zip(order, order[1:]):
        assert a != b
    assert order[0] != LAST_COVER
    for n, keys in POSTS.items():
        assert P[keys[0]][0] == COVERS[int(n) - 1]
    build(P, outdir=OUT)
    for n, keys in POSTS.items():
        sheet(keys, f'{OUT}/sheet-{int(n):02d}.png', outdir=OUT, cols=len(keys), tile=300, label=False)
    print({n: len(v) for n, v in POSTS.items()})
