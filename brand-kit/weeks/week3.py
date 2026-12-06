"""
Week 3 (Dec 7 - Dec 13 2026). Built by the Sunday review task, Dec 6.

Run from the repo root:   python3 brand-kit/weeks/week3.py

What is new this week:
  - COVER ROTATION (Sharon's rule, Dec 2). Week 2 ended on ink, so the ten covers
    run bur, ivory, ink, bur, ivory, ink, bur, ivory, ink, bur (bur x4, ivory x3,
    ink x3). Slides 2+ alternate the other two colours via slide_palettes().
  - Post 8 is last week's Saturday-midday Fourth Wing list, which the robot never
    posted (GitHub's midday schedule did not fire on Sat Dec 5). Re-rendered with
    the new cover colour.
  - Narrator content: first post built from the Audible Shelf.
  - The two stories are comment bait; the other eight are carousels.

Every book/narrator below was checked live on Dec 6 against the Book Shelf and
Audible Shelf databases: rating as stated, f:false. Leigh Rivers' Edge of
Darkness (r6 but f:true) is deliberately absent.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from render import *  # noqa: F401,F403

OUT = 'out/week3'
LAST_COVER = 'ink'          # w2-10
N_POSTS = 10
COVERS = cover_palettes(LAST_COVER, N_POSTS)
P = {}


def carousel(n, slides, syms=None):
    """slides: list of callables f(pal) -> inner html. Slide 1 = cover colour."""
    pals = slide_palettes(COVERS[n - 1], len(slides))
    for i, (f, pal) in enumerate(zip(slides, pals)):
        key = f'{n}{"abcdefgh"[i]}'
        P[key] = (pal, FEED, f(pal), {'sym': 150} if i == 0 and (syms is None or syms) else {})


# ---------------------------------------------------------------------------
# 1 - MON DEC 7, evening, carousel. Non-book. "slow burn romance".
#     Payoff: Edging my way through the week.
# ---------------------------------------------------------------------------
carousel(1, [
    lambda p: kicker('slow burn romance', p) + head('Four signs', p, 104)
        + ital('it is personally<br>attacking you.', p, 78) + rule() + small('swipe', p, 28),
    lambda p: kicker('nº 1', p) + ital('You have yelled at<br>a fictional man.<br>By name.', p, 80),
    lambda p: kicker('nº 2', p) + ital('They finally touch<br>hands. You need<br>to lie down.', p, 78),
    lambda p: kicker('nº 3', p) + ital('You are rationing<br>the last ten chapters.<br>On purpose.', p, 76),
    lambda p: kicker('nº 4', p) + ital('You told your friends<br>it is "a lot of looking."<br>It is everything.', p, 72),
    lambda p: kicker('for the slow burn survivors', p) + ital('Edging my way<br>through the week.', p, 100) + rule(),
])

# ---------------------------------------------------------------------------
# 2 - TUE DEC 8, MIDDAY, carousel. Audible Shelf. "best romance audiobook
#     narrators". All four named six-star narrators are r:6 live; Christian
#     Gilliland is unrated (r:0) so he is a clearly separate "also" slide, in her
#     own words. About the performance, never the person.
#     Payoff: Don't stop.
# ---------------------------------------------------------------------------
carousel(2, [
    lambda p: kicker('best romance audiobook narrators', p) + head('Five voices', p, 100)
        + ital('that ruined every<br>other audiobook.', p, 76) + rule() + small('swipe', p, 28),
    lambda p: kicker('nº 1', p) + head('Teddy<br>Hamilton', p, 90) + rule()
        + ital('I have listened to<br>a lot of his books.<br>He is spectacular.', p, 62),
    lambda p: kicker('nº 2', p) + head('Connor<br>Crais', p, 92) + rule()
        + ital('Wrote his own book<br>and narrated it himself.<br>Amazing both ways.', p, 60),
    lambda p: kicker('nº 3 · 4 · 5', p) + head('Sean Masters<br>Sebastian York<br>Aiden Snow', p, 58) + rule()
        + ital('Six stars each.<br>No notes. Just ruined.', p, 66),
    lambda p: kicker('and one more', p) + head('Christian<br>Gilliland', p, 80) + rule()
        + ital('A deep voice that commands,<br>and still feels like<br>a warm blanket.', p, 56),
    lambda p: kicker('what I say to every one of them', p) + ital("Don't stop.", p, 140) + rule(),
])

# ---------------------------------------------------------------------------
# 3 - TUE DEC 8, evening, STORY. Comment bait, no slogan.
# ---------------------------------------------------------------------------
P['3'] = (COVERS[2], STORY, kicker('dark romance trope', COVERS[2]) + head('Pick one', COVERS[2], 110)
          + ital('Enemies to lovers<br>or forced proximity.', COVERS[2], 80) + rule()
          + small('reply 1 or 2.<br>there is a wrong answer.', COVERS[2], 32), {'sym': 230})

# ---------------------------------------------------------------------------
# 4 - WED DEC 9, evening, carousel. Non-book. "possessive book boyfriends".
#     Payoff: Leave marks, not texts.
# ---------------------------------------------------------------------------
carousel(4, [
    lambda p: kicker('possessive book boyfriends', p) + head('Four red flags', p, 72)
        + ital('you would absolutely<br>marry.', p, 80) + rule() + small('swipe', p, 28),
    lambda p: kicker('nº 1', p) + ital('He knows where<br>you are. He did not<br>ask. He is calm.', p, 78),
    lambda p: kicker('nº 2', p) + ital('He says "mine"<br>like it is a<br>complete sentence.', p, 80),
    lambda p: kicker('nº 3', p) + ital('He has opinions<br>about who sits<br>next to you.', p, 80),
    lambda p: kicker('nº 4', p) + ital('He does not text<br>"thinking of you."<br>He turns up.', p, 80),
    lambda p: kicker('the only love language I read in', p) + ital('Leave marks,<br>not texts.', p, 108) + rule(),
])

# ---------------------------------------------------------------------------
# 5 - THU DEC 10, MIDDAY, carousel. MM romance, the open door (Heated Rivalry
#     search window). Kiss the Villain r6; Him r5; To Catch a Firefly r5.
#     Honest frame from the authors doc. No plot claims.
#     Tag @author.rinakent (TikTok) / @author_rina (Instagram).
#     Payoff: Two is better than one.
# ---------------------------------------------------------------------------
carousel(5, [
    lambda p: kicker('mm romance books', p) + head('Three', p, 120)
        + ital('for everyone who<br>finished Heated Rivalry<br>and needs more.', p, 66) + rule() + small('swipe', p, 28),
    lambda p: kicker('nº 1', p) + head('Kiss the<br>Villain', p, 88) + small('Rina Kent', p, 30) + rule()
        + ital('Six stars. The one<br>that got me first.', p, 64),
    lambda p: kicker('nº 2', p) + head('Him', p, 130) + small('Sarina Bowen &amp; Elle Kennedy', p, 26) + rule()
        + ital('Five stars. A sports<br>romance I would<br>hand over again.', p, 62),
    lambda p: kicker('nº 3', p) + head('To Catch<br>a Firefly', p, 84) + small('Emmy Sanders', p, 30) + rule()
        + ital('Five stars. The other<br>one I will<br>vouch for.', p, 62),
    lambda p: kicker('honest disclaimer', p)
        + ital('I mostly read<br>dark romance.<br>These are the MM books<br>that got me.', p, 64),
    lambda p: kicker('the math on all three', p) + ital('Two is better<br>than one.', p, 108) + rule(),
])

# ---------------------------------------------------------------------------
# 6 - THU DEC 10, evening, STORY. Comment bait.
# ---------------------------------------------------------------------------
P['6'] = (COVERS[5], STORY, kicker('dark romance', COVERS[5]) + head('The one', COVERS[5], 110)
          + ital('you reread every<br>single year.', COVERS[5], 88) + rule()
          + small('reply with the title.', COVERS[5], 34), {'sym': 230})

# ---------------------------------------------------------------------------
# 7 - FRI DEC 11, evening, carousel. Audible Shelf: Bourbon and Lies (Victoria
#     Wilder), 5 stars, narrated by Connor Crais & Samantha Brentmoor.
#     Every plot line is from HER note, setup only, no twists.
#     Tag @ms_brentmoor (narrator; same handle on TikTok and Instagram).
#     Payoff: Not my first rodeo.
# ---------------------------------------------------------------------------
carousel(7, [
    lambda p: kicker('western romance audiobook', p) + head('Bourbon<br>and Lies', p, 96)
        + small('Victoria Wilder', p, 30) + rule()
        + ital('Witness protection.<br>A Kentucky ranch.<br>The Foxx brothers.', p, 58),
    lambda p: kicker('nº 1 · the setup', p) + ital('Laney is in witness<br>protection. A US marshal<br>drops her at the ranch.', p, 64),
    lambda p: kicker('nº 2 · the brother', p) + ital('Grant swore off<br>women after losing<br>his girlfriend.', p, 72),
    lambda p: kicker('nº 3 · the voices', p) + head('Two narrators', p, 66) + rule()
        + ital('Connor Crais and<br>Samantha Brentmoor.', p, 64)
        + small('her voice: beautiful,<br>easy on the ears', p, 28),
    lambda p: kicker('nº 4 · the verdict', p) + head('Five stars.', p, 100) + rule()
        + ital('It ends happy.<br>You are welcome.', p, 76),
    lambda p: kicker('for the cowboy romance reader', p) + ital('Not my<br>first rodeo.', p, 112) + rule(),
])

# ---------------------------------------------------------------------------
# 8 - SAT DEC 12, MIDDAY, carousel. RE-RUN of week 2's post 8 (Fourth Wing list),
#     which never posted. Same words, new cover colour. LIST post only.
#     TikTok: @carissabroadbent @ravenkennedybooks @calliehartauthor @rachelgilligbooks.
#     Instagram: nobody yet (handles still needed).
#     Payoff: Built for endurance.
# ---------------------------------------------------------------------------
carousel(8, [
    lambda p: kicker('what to read after fourth wing', p) + head('Four series', p, 104)
        + ital('that earned my<br>rarest rating.', p, 78) + rule() + small('from 240+ books · swipe', p, 28),
    lambda p: kicker('nº 1', p) + head('Crowns of<br>Nyaxia', p, 86) + small('Carissa Broadbent', p, 28) + rule()
        + ital('Six stars. The first<br>one I recommend<br>out loud.', p, 62),
    lambda p: kicker('nº 2', p) + head('The Plated<br>Prisoner', p, 84) + small('Raven Kennedy', p, 28) + rule()
        + ital('Six stars, and I was<br>unbearable the<br>whole way through.', p, 60),
    lambda p: kicker('nº 3', p) + head('Quicksilver', p, 92) + small('Callie Hart', p, 28) + rule()
        + ital('Six stars. Book one<br>and it already<br>owns me.', p, 62),
    lambda p: kicker('nº 4', p) + head('The Shepherd<br>King', p, 80) + small('Rachel Gillig', p, 28) + rule()
        + ital('Six stars. A duology,<br>so there is<br>no waiting.', p, 62),
    lambda p: kicker('for a series that asks a lot of you', p) + ital('Built for<br>endurance.', p, 112) + rule(),
])

# ---------------------------------------------------------------------------
# 9 - SAT DEC 12, evening, carousel. Non-book. "book boyfriend".
#     Payoff: No batteries required.
# ---------------------------------------------------------------------------
carousel(9, [
    lambda p: kicker('book boyfriend', p) + head('Real life', p, 110)
        + ital('has some<br>explaining to do.', p, 82) + rule() + small('swipe', p, 28),
    lambda p: kicker('nº 1', p) + ital('He says "we need<br>to talk." It is<br>about the dishwasher.', p, 72),
    lambda p: kicker('nº 2', p) + ital('He texts "k."<br>Yours wrote<br>a vow.', p, 84),
    lambda p: kicker('nº 3', p) + ital('He cannot find the<br>parking space. Yours<br>commands an army.', p, 70),
    lambda p: kicker('nº 4', p) + ital('You have standards now.<br>It is entirely the<br>library\'s fault.', p, 70),
    lambda p: kicker('the one on the page', p) + ital('No batteries<br>required.', p, 108) + rule(),
])

# ---------------------------------------------------------------------------
# 10 - SUN DEC 13, evening, carousel. Dark military lane: "after K.M. Moronova".
#      Four more military books, all r:5 live, f:false. Rating-only lines, no
#      plot claims. Lexie Axelson tagged (@authorlexieaxelson TikTok /
#      @lexieaxelson Instagram) for Scarred Executioners.
#      Payoff: Eyes down, chin up.
# ---------------------------------------------------------------------------
carousel(10, [
    lambda p: kicker('dark military romance', p) + head('After K.M.<br>Moronova', p, 92)
        + ital('four more that<br>got five stars.', p, 76) + rule() + small('swipe', p, 28),
    lambda p: kicker('nº 1', p) + head('Scarred<br>Executioners', p, 76) + small('Lexie Axelson', p, 28) + rule()
        + ital('Two books in, two five<br>stars. Waiting on three.', p, 60),
    lambda p: kicker('nº 2', p) + head('Under His<br>Command', p, 84) + small('Rhea Harp', p, 28) + rule()
        + ital('Five stars. Another one<br>I will lend and<br>never see again.', p, 60),
    lambda p: kicker('nº 3', p) + head('Elite Forces', p, 88) + small('Hilary Storm', p, 28) + rule()
        + ital('Five stars. My military<br>shelf is a section now.<br>Yes, I built it.', p, 58),
    lambda p: kicker('nº 4', p) + head('What I Should<br>Have Done', p, 74) + small('R.L. Atkinson', p, 28) + rule()
        + ital('Five stars. Do not<br>make me explain<br>myself.', p, 62),
    lambda p: kicker('for the military shelf', p) + ital('Eyes down,<br>chin up.', p, 112) + rule(),
])


POSTS = {}
for k in P:
    n = ''.join(ch for ch in k if ch.isdigit())
    POSTS.setdefault(n, []).append(k)
for n in POSTS:
    POSTS[n].sort()

META = {
    '1': 'MON DEC 7 · EVENING', '2': 'TUE DEC 8 · MIDDAY', '3': 'TUE DEC 8 · EVENING · STORY',
    '4': 'WED DEC 9 · EVENING', '5': 'THU DEC 10 · MIDDAY', '6': 'THU DEC 10 · EVENING · STORY',
    '7': 'FRI DEC 11 · EVENING', '8': 'SAT DEC 12 · MIDDAY', '9': 'SAT DEC 12 · EVENING',
    '10': 'SUN DEC 13 · EVENING',
}

if __name__ == '__main__':
    print('cover sequence:', COVERS)
    for a, b in zip(COVERS, COVERS[1:]):
        assert a != b, 'two consecutive covers match'
    assert COVERS[0] != LAST_COVER
    from collections import Counter
    print(Counter(COVERS))
    for n, keys in POSTS.items():
        assert P[keys[0]][0] == COVERS[int(n) - 1]
    build(P, outdir=OUT)
    os.makedirs(OUT, exist_ok=True)
    for n, keys in POSTS.items():
        sheet(keys, f'{OUT}/sheet-{int(n):02d}.png', outdir=OUT, cols=min(len(keys), 6), tile=300, label=False)
    print('done ->', OUT)
