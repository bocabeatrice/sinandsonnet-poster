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
N_POSTS = 10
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


# 1 - MON DEC 14, evening. TREND: Goodreads Choice has no dark romance category.
carousel(1, [
    cover('goodreads choice awards 2026', 'They forgot<br>a category', 'dark romance.<br>so we did it.', 82, 76),
    item('award nº 1', 'Best<br>villain', 'He did it all<br>for her. She did<br>not ask.', 96, 70),
    item('award nº 2', 'Best<br>grovel', 'On both knees.<br>For one hundred<br>pages. Minimum.', 96, 70),
    item('award nº 3', 'Best use of<br>"mine"', 'Said once.<br>Quietly. We<br>all felt it.', 80, 74),
    item('award nº 4', 'Worst choice<br>we supported', 'She went back.<br>We cheered.', 68, 78),
    payoff('lifetime achievement: book boyfriends', 'No batteries<br>required.', 104),
])

# 2 - TUE DEC 15, MIDDAY. BOOK POST. TREND: Threshing Day won Best Romantasy.
carousel(2, [
    cover('romantasy recommendations', 'Threshing<br>Day won.<br>Now what?', 'my six star<br>fantasy romance.', 92, 68),
    book('nº 1', 'Crowns of<br>Nyaxia', 'Carissa Broadbent', 'Six stars.<br>No hesitation.', 86, 68),
    book('nº 2', 'Quicksilver', 'Callie Hart', 'Six stars. If you<br>need somewhere to<br>go next, go here.', 74, 62),
    book('nº 3', 'The Plated<br>Prisoner', 'Raven Kennedy', 'Six stars. A rare<br>one for me.', 82, 66),
    payoff('how I like my six star series', 'Hardcover,<br>soft limits.', 108),
])

# 3 - TUE DEC 15, evening. DARK ROMANCE DICTIONARY, vol. 2.
carousel(3, [
    cover('dark romance dictionary · vol. 2', 'Words your<br>mother should<br>not google', 'defined.', 74, 96),
    item('term nº 1', 'Grovel', 'The part where<br>he finally suffers.<br>We take notes.', 100, 68),
    item('term nº 2', 'Forced<br>proximity', 'One bed.<br>One cabin.<br>Zero self control.', 82, 74),
    item('term nº 3', 'Praise kink', 'Two words and<br>a grown woman<br>forgets her PIN.', 82, 72),
    item('term nº 4', 'He falls<br>first', 'And harder.<br>And makes it<br>everyone\'s problem.', 92, 68),
    payoff('how a proper grovel starts', 'Kneel<br>for me.', 136),
])

# 4 - WED DEC 16, evening. POV.
carousel(4, [
    cover('every romance reader', 'POV: you said<br>"one more<br>chapter"', 'it was 11pm.', 72, 92),
    line('1:07am', 'He is about to<br>find out she lied.<br>I cannot possibly<br>leave now.', 72),
    line('3:40am', 'Reading on the<br>floor because<br>the charger<br>is short.', 80),
    line('6:00am · the alarm', '"Time to<br>get up."', 110),
    payoff('me, to the alarm', 'Make me.', 140),
])

# 5 - THU DEC 17, MIDDAY. BOOK POST, question-led. Credence r6, Legacy of Gods r6.
carousel(5, [
    cover('desert island dark romance', 'Which book<br>would you pay<br>to read for the<br>first time again?', 'mine next.', 58, 80),
    book('mine · nº 1', 'Credence', 'Penelope Douglas', 'Six stars. I would<br>give up the memory<br>just to get it back.', 96, 60),
    book('mine · nº 2', 'Legacy<br>of Gods', 'Rina Kent', 'Six stars. Wipe my<br>memory and hand me<br>book one.', 90, 60),
    lambda p: kicker('for after a book like that', p) + ital('Aftercare<br>provider.', p, 112) + rule()
        + small('applications open', p, 30),
])

# 6 - THU DEC 17, evening, STORY. Comment bait.
P['6'] = (COVERS[5], STORY, kicker('dark romance · pick one', COVERS[5]) + head('Mask or<br>uniform?', COVERS[5], 108)
          + ital('choose carefully.<br>he is waiting.', COVERS[5], 84) + rule()
          + small('reply with one word.', COVERS[5], 34), {'sym': 230})

# 7 - FRI DEC 18, evening. SEASONAL: year-end reading wrap.
carousel(7, [
    cover('romance reader year in review', 'Your 2026<br>Reading<br>Wrapped', 'be honest.', 96, 92),
    line('your top genre', '"Dark."<br>Followed closely<br>by "darker."', 88),
    line('hours of sleep lost', 'All of<br>them.', 130),
    line('men you forgave', 'Every one.<br>Including him<br>with the knife.', 84),
    line('money saved on books', 'None. You bought<br>the special<br>edition too.', 76),
    line('your most used sentence', '"Do not talk to me,<br>I am at the<br>good part."', 72),
    payoff('2026, summed up', 'A throbbing<br>good time.', 104),
])

# 8 - SAT DEC 19, MIDDAY. BOOK POST. Ruby M. Darling: three books, all 6 stars.
carousel(8, [
    cover('dark college romance books', 'Six stars.<br>Then six<br>stars again.', 'one author did<br>this to me.', 86, 72),
    book('the duet', 'Speak &amp;<br>Stutter', 'Rayne-Moore University · Ruby M. Darling', 'Both books.<br>Six stars each.', 90, 68),
    book('and then', 'Scream', 'Duchess &amp; Devils · Ruby M. Darling', 'Six stars. Book one<br>of a new duet.', 104, 62),
    payoff('how I like my dark romance', "Don't ask<br>nicely.", 120),
])

# 9 - SAT DEC 19, evening. SEASONAL: Christmas dinner.
def said(k, say, means, s=70):
    return lambda p: kicker(k, p) + ital(say, p, s) + rule() + small(means, p, 34)


carousel(9, [
    lambda p: kicker('christmas with a romance reader', p) + head('"So what<br>are you<br>reading?"', p, 92)
        + ital('grandma, at dinner.', p, 66) + rule() + small('swipe', p, 28),
    said('what I say', '"A love story."', 'what I mean: he kidnapped her first.', 90),
    said('what I say next', '"It has a military<br>setting."', 'what I mean: he said "eyes on me"<br>and I had to sit down.', 72),
    said('what I say after that', '"The characters<br>communicate<br>really well."', 'what I mean: he talks. during.', 78),
    payoff('what I want to say', "F*ck off,<br>I'm reading.", 108),
])

# 10 - SUN DEC 20, evening. SEASONAL: naughty list.
carousel(10, [
    cover('romance reader naughty list', 'Santa has<br>seen your<br>Kindle', 'it is not<br>looking good.', 92, 78),
    line('offense nº 1', 'You highlighted<br>that part.<br>In two colors.', 82),
    line('offense nº 2', 'You told people<br>you read it<br>for the plot.', 82),
    line('offense nº 3', 'You annotate<br>the spicy ones<br>with tabs.', 82),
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
