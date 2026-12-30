# Sin & Sonnet brand kit — weekly mock-up template

Everything needed to render Sin & Sonnet social posts that match the existing
look. Self-contained: fonts and artwork are in this folder, nothing to download
or install. Used by the weekly Sunday scheduled task.

## Make a week

```bash
git clone https://github.com/bocabeatrice/sinandsonnet-poster.git
cd sinandsonnet-poster
cp brand-kit/weeks/week1.py brand-kit/weeks/week2.py   # then edit the posts
python3 brand-kit/weeks/week2.py
```

Renders go to `out/week2/`, plus `preview-*.png` contact sheets to send Sharon.

`brand-kit/weeks/week1.py` is the worked example — read it first. Running it
reproduces week 1 byte-for-byte, so it doubles as a self-test.

## Writing a post

Each entry is `key: (palette, size, inner_html, opts)`.

```python
P['2a'] = ('bur', FEED,
           kicker('rule nº 1','bur') + head('Book','bur',110) + ital('boyfriends.','bur',120),
           {'sym': 170})
```

- **palette** — `'ink'` (near-black), `'ivory'` (cream), `'bur'` (deep burgundy).
  Alternate them across a carousel; don't run two of the same back to back.
- **★ Content balance (Sharon's rule, Dec 6 2026, standing).** About 7 of 10 posts are
  tropes, genre terms, funny or slightly vulgar comments and open questions (Dark
  Romance Dictionary, wrong answers only, red flags, this-or-that). About 3 are book
  posts, featuring only 1-3 titles each, so her shelf lasts. Question-led book posts
  ("tell me yours, here are mine") count as interactive. Every caption ends on a
  specific, easy-to-answer question. Name favourite CHARACTERS only from her own
  words (never from Claude's memory of a book).
- **★ Vary slide counts (Sharon's rule, Dec 6 2026, standing).** Not every carousel
  at 6. Mix 4, 5, 6 and 7 across the week; no padding, no cutting the payoff.
- **★ Vary the hooks (Sharon's rule, Dec 6 2026, standing).** Week 2 and the first
  Week 3 draft opened almost every post with a number ("Four signs", "Four books",
  "Four of them"). Never use a "Four/Five/Three ___" first slide more than once a
  week, and never open two posts the same way. Rotate formats: POV, a question to the
  viewer ("Finished Heated Rivalry?"), a confession ("Red flags I would marry
  immediately"), a callout, a gap/tease, a single-title spotlight. The list can still
  run inside the post as nº 1, 2, 3; the hook just shouldn't announce a count. Check
  all ten slide 1s side by side before showing her.
- **★ Cover color rotation (Sharon's rule, Dec 2 2026).** Slide 1 of every post is
  its cover on TikTok, so covers must NOT all be black (Mon-Wed of week 2 were).
  Rotate the cover **ink → bur → ivory → ink…**, one step per post in posting
  order (stories and single images count), continuing from the last cover of the
  previous week. Rules: no two consecutive posts share a cover color (so two
  posts on one day differ too); over a week each color gets used about equally
  (~3-4 each). Use `cover_palettes(LAST_COVER, n_posts)` and `slide_palettes(cover, n_slides)`
  from render.py, then build the slides' text with those palettes. Slides 2+ of a
  carousel alternate the other two colors. Keep the "Last cover" line below
  updated every week.
  **★ Sharon, Dec 13: ONE post a day, evening only, no midday, no stories. The cover changes every day bur -> ivory -> ink -> bur.**
  **Last cover used: ink (w5-7, Sun Dec 27). Week 6 (mock-ups built Dec 27, `weeks/week6.py`, not yet approved/queued) runs bur, ivory, ink, bur, ivory, ink, bur (w6-7, Sun Jan 3), so week 7 Monday starts on ivory.**
- **size** — `FEED` (1080×1350, grid and carousels) or `STORY` (1080×1920,
  stories and reels).
- **opts** — `{'sym': 170}` puts the ribbon-S mark at the top (170 for feed,
  230 for story). `{'footer': False}` drops the bottom lockup; rarely wanted.

Text pieces, in the order they normally stack:

| piece | what it is |
|---|---|
| `kicker(t, pal)` | small spaced label above the headline |
| `head(t, pal, size)` | Montserrat ExtraLight uppercase headline |
| `ital(t, pal, size)` | Cormorant italic accent line, in the accent colour |
| `rule()` | gold hairline divider |
| `small(t, pal, size)` | Jost caption / call-to-action |
| `numeral(n, pal)` | big italic number, for vote and listicle slides |

Use `<br>` for line breaks and `&amp;` for an ampersand inside text.

## Naming

`'3a'`, `'3b'`, `'3c'` are slides of carousel 3, in order. A plain `'4'` is a
single image. Keep the numbers in posting order across the week.

## Rules that don't change

- **NEVER put product-spec copy on a slide.** No "slogan on the back", no "our
  name small on the front", no "on the back · sin & sonnet", no wording that
  explains where the printing sits or what the garment is. A post is not a
  product listing; spec details belong on the Shopify or Etsy page. Let the
  slogan land on its own — `foot()` already carries the wordmark and handle.
  If a teaser needs a closing line, "coming soon" is enough. Sharon's rule,
  Nov 25, after it slipped into three posts.
- Logo lockup, `@sinandsonnet`, and the gold hairline sit at the bottom of every
  post — that's what `foot()` does automatically. Leave it on.
- Burgundy `&` always larger than SIN and SONNET.
- Tagline is *well read · barely behaved* — lowercase, middle dot, never a hyphen.
- No script or handwritten fonts, no Bodoni. See the Brand Bible for the
  rejected list.
- Slogans live on the **back** of garments; fronts get the small monogram. That
  is a production fact for Printful — never something a post says out loud.
  The mock-ups here are social posts, not garment art; don't mix the two up.
- **Editing a queued post means editing every copy of it:** the feed PNG in
  `media/`, the TikTok PNG in `tiktok/week<n>/`, and the caption in
  `queue.json`. Change one and the others go out wrong.

**Don't restyle the template.** Colours, fonts and layout are the brand. If a
week needs a format this template can't do, build it and flag it to Sharon
rather than quietly changing the look.

## What performed (keep this updated each week)

- **Week 1 (Nov 23–29):** the 5-slide "House rules" carousel got ~925 TikTok
  views; single images got ~150–180. Carousels win by a wide margin — favour
  multi-slide posts, and put the hook on slide 1.
- **Week 1, the deeper read (added Nov 29):** the format helped, but the
  *hook* did the work. "HOUSE RULES" implies a list, so the brain has to
  swipe; "Chapter one is coming" is an announcement and earned announcement
  numbers. Week 1 also carried **zero book content and zero real search
  phrases in on-screen text** — the OCR layer is the strongest indexing
  surface a photo post has, and it went unused all week. Three of seven
  posts were stories, which on Instagram reach existing followers only.
  Week 2 is the test of all three fixes: a search phrase on every slide 1
  and repeated as the caption's first line, five of ten posts built from
  the live shelf, and stories cut to two of ten.
- **Week 2 (Nov 30 – Dec 6), approved and queued Nov 29:** ten posts, three
  of them midday. Payoff slogans used, so later weeks don't repeat them:
  Impulsive · Takes direction well · I make bad decisions · Don't handle
  with care · Five stars, would ride again · Built for endurance · I have no
  safe word · Morally inflexible. TikTok versions (1080x1920) are made by
  `weeks/week2_tiktok.py` and live in `tiktok/week2/`.
- **Week 2 results (TikTok views, Sharon, Dec 6):** Mon 427 · Tue 401 · Wed 369 ·
  Thu 259 · Fri 116 · Sat 372 · Sun 129 (Sunday only hours old). Every carousel
  beat week 1's single images (150-180) but none reached House rules (925).
  Reader's-life hooks won (Mon four signs, Wed tier ranking); the author-name
  list lost (Fri 116): strangers don't know the names yet.
- **Week 2 delivery note (Dec 6):** Saturday's midday post (w2-8, Fourth Wing list)
  never posted: GitHub's scheduled midday run did not fire on Dec 5 (no run between
  11:52 and 22:42 UTC). Every other week-2 post went out. Re-planned as w3-8 with a
  new cover colour. GitHub cron can skip runs, so check the log each Sunday.
- **Week 3 (Dec 7-13), approved and queued Dec 6:** `weeks/week3.py`. Covers
  bur/ivory/ink/bur/ivory/ink/bur/ivory/ink/bur. Payoff slogans planned: Edging my way
  through the week · Don't stop. · Leave marks, not texts · Two is better than one ·
  Not my first rodeo · Built for endurance (re-run) · Ride or die. Mostly ride. · Eyes
  down, chin up. First narrator post and first audiobook-note post. After Sharon's review:
  7 of 10 posts are humour/terms/questions, slide counts 4-7, first Dark Romance
  Dictionary (Mon) and first wrong-answers-only (Sat). For the Fans (Nyla K) is MM
  (Sharon confirmed). Saved for later: The Stolen Fae, Elite Forces, Ashfall,
  To Catch a Firefly, Him.
- **Week 3 delivery FAILED on Instagram/Facebook (checked Sun Dec 13, 10:40am ET):** of the nine
  posts due Mon-Sat only four went out (w3-1 a day late, w3-3, w3-5, w3-8). Missed: w3-2,
  w3-4, w3-6, w3-7, w3-9. Cause: GitHub starts scheduled runs hours late (logs show evening
  runs arriving 1-3am ET), so post.py says "not posting time" and does nothing. A fix is
  proposed to Sharon and NOT yet applied. So week 3 cannot test the new content mix on
  Instagram; judge it on TikTok numbers (asked Dec 13).
- **Week 3 TikTok views (Sharon, Dec 13):** Mon dictionary 487 · Tue midday narrators 42 ·
  Wed red flags 819 (best since House rules) · Thu MM 371 · Fri not posted · Sat (Friday's
  Bourbon and Lies) 226 · Sun Moronova 22 after a few minutes. Vulgar / insinuating wins; the
  narrator post and the title-led audiobook post lost. Sharon dropped midday posting.
- **Week 4 (Dec 14-20), approved and queued Dec 13:** `weeks/week4.py`, seven posts:
  forbidden ranked, dictionary vol. 2, red flags part two, Credence (one book), Christmas
  grandma, Ruby M. Darling, naughty list. Saved for week 5: "why we like him aggressive",
  why choose / more than one, Goodreads "they forgot a category", 2026 reading wrapped,
  Threshing Day romantasy list.
- **Robot fix (Dec 13, Sharon: "make sure GitHub posts every time"):** the workflow now
  wakes every hour (plus extra runs 3:37-6:37pm ET); a run that starts early waits inside the
  job until 7:10pm, a late run posts straight away, and yesterday's misses are caught up.
  The save step merges with anything pushed meanwhile. Tested on w3-10 (posted 7:36pm Dec 13).
- **After approval, every week:** render the TikTok versions (copy
  `weeks/week2_tiktok.py`), save them in `tiktok/week<n>/`, and republish
  that week's page with the TikTok images in place of the feed images
  (same file names). Instagram and Facebook post on their own, so the page's
  Save buttons are only used for TikTok. Done this way for week 2 on Nov 29.
- **Week 4 TikTok views (Sharon, Dec 21):** Mon forbidden ranked 179 · Tue dictionary vol. 2 349 ·
  Wed midday "Make me" 141 · Wed red flags part two 347 · Thu Credence (one book, question-led) 397 ·
  Fri Christmas grandma 440 (best) · Sat Ruby M. Darling 336 · Sun naughty list 348. Evening average
  ~342, no evening post under 170: a steadier floor than week 3, but no breakout. Seasonal reader-life
  scene won; question-led single-book beat every earlier title-led book post; sequels lost ground to
  their originals (red flags 819 -> 347, dictionary 487 -> 349); midday flopped again.
- **Double-post fix (Dec 21):** each evening two queued runs both posted (Facebook twice for w4-4..w4-7,
  Instagram twice for w4-4) because GitHub checks out the commit that *triggered* a run, so the second
  run held an old queue.json. Now: checkout uses `ref: main`; post.py reloads the newest queue from
  GitHub after waiting and re-checks GitHub before every single post; Facebook also checks the Page's
  latest posts for the same caption (Instagram already did). Tested with a manual run Dec 21.
- **Week 5 delivery (checked Dec 27):** w5-1 to w5-6 each posted once to Instagram and Facebook at 7:10pm ET, no doubles, no misses: the Dec 21 double-post fix and hourly robot worked. w5-7 was due 7:10pm tonight. Week 5 TikTok numbers requested from Sharon Dec 27.
- **Week 6 (Dec 28 - Jan 3), mock-ups built Dec 27, awaiting approval:** `weeks/week6.py`. Isekai POV, dictionary vol. 4, pick one, NYE first-book-of-2027 (Legacy of Gods r6), resolutions, hockey MM (Him r5), texts from the hero. Payoffs: Strict rules, loose morals · Don't ask nicely · Green light only · Lick, sip, regret. · Undress to impress · Slippery when wet. · Kneel for me.
- **Week 5 TikTok views (Sharon, Dec 29):** Mon dictionary vol. 3 375 · Tue heroes' jobs 260 · Wed Christmas family 259 · Thu Elite Forces (question-led book) 415 (best) · Fri Dear Santa 369 · Sat awards 187 · Sun why choose 162. Evening average ~290 (week 4 ~342); post-Christmas weekend was soft. Question-led single book beat everything again; a new hook kept dictionary vol. 3 above vol. 2; plain-question covers with no open loop (heroes' jobs, family dinner) under-performed their content; abstract "awards" and title-heavy "why choose" lists were the lows.
