---
name: copywriting
description: Writes copy that doesn't read like copy (X and LinkedIn posts, hooks, headlines, taglines, landing pages, ads, emails, launch lines, competitor positioning) with a method distilled from Harry Dry's copywriting interview. Three pieces (who you're talking to, something to say, saying it well), three tests per sentence (can I visualize it, can I falsify it, can nobody else say it), and scripts that mine checkable facts from a repo, collect competitor complaints with sources, keep a rewrite ladder, lint drafts and show them inside a real phone feed. Use when the user asks for copy, a post, a tweet, a hook, a headline, a tagline, a landing page, an ad, a rewrite that "sounds less like marketing" or "less like AI", or posts against a competitor.
---

# Copywriting

Copy is an argument whose conclusion is "do this". It works when a stranger reads the first line, needs the
second, and believes both. Everything here serves one move: take the reader from what they think now (A) to
what you want them to think (B). You can't start a race in the middle.

**You are bad at this by default.** A model strings together words that were already in that order. Good copy
needs three things you don't have: taste, conviction and experience. So borrow them: taste from
[references/swipe.md](references/swipe.md) and [references/taste.md](references/taste.md), conviction from what
the person believes (ask), experience from what actually happened (logs, repo, tickets, their own words).
If you have no real fact and no real belief, stop and get one. Don't decorate.

Read [references/principles.md](references/principles.md) once per session. It is short.

## Workflow

1. **The reader, in reality** ([references/reader.md](references/reader.md)). Name one person, where they are
   standing or sitting, which device, what they were doing ten seconds ago and what else is on the screen. A
   tourist walking past a café reads "Coffee + pastry = £5", not the menu. Write the A → B line:
   *"Now they think ___. After this they think ___."* Use `templates/brief.md`.
2. **Something to say.** One belief, not three. What is wrong with the world that this fixes? What can only
   this person or product do that people care about? If the brief has an "and" in it, cut it in half.
3. **Seeds: facts and enemies.** Never start from adjectives.
   - `python3 scripts/facts.py` mines facts from the repo and GitHub, each with the command that proves it.
   - `python3 scripts/sentiment.py <competitor> --also "slow,per seat,..."` collects what real users say
     against the alternative, with a link for every line. Enemy types: a different **A**pproach, a different
     **B**elief, a **C**ompetitor.
   - Ask the person for the story behind the best fact: time, place, what went wrong.
4. **Draft in the place it will be read.** Draw a line down the page; write the conflict on each side
   (before | after, them | us, guess | measured). Then use the moves in
   [references/moves.md](references/moves.md): zoom in until every noun is an object, point instead of talk,
   compare to something they know, say what it replaces, borrow the structure of an ad you love.
5. **Rewrite on a ladder.** `python3 scripts/versions.py new <slug> "<brief>"`, then `add` every version.
   Copy the last one, change one thing, add it again. 10 to 25 versions. The first ones are dirty water from
   the tap; let it run. Never polish version 1.
6. **Three tests on every sentence** (answer in writing, per sentence):
   - *Can I visualize it?* If you can't drop it on your foot, zoom in.
   - *Can I falsify it?* True or false, checkable. Head on the chopping block.
   - *Can nobody else say it?* If a competitor could sign it, it's not yours yet.
   Three no's: rubbish. Three yes's: you're onto something. Then `python3 scripts/lint.py <file>` for the
   mechanical part (word-shaped air, templates, AI tells, ad signals, lines too long for a phone).
7. **Put it in the feed.** `node scripts/feed.mjs v7.txt v9.txt v12.txt --name … --handle …` renders each
   version between other posts on a phone. Do the two-second test: look away, look back, one Mississippi,
   two Mississippi. If you don't get it, the reader won't.
8. **Cut.** Any word not working for you is working against you. Pull a sentence out: if the paragraph still
   stands, the sentence should not have been there. No paragraph longer than two lines on the target screen.
9. **The gate.** Walk away, come back. Can you add a word and make it better? Take one away? If either, it
   isn't done. 9 out of 10 or it doesn't ship. Say so plainly when nothing reaches 9; offer what's missing
   (usually a fact or a story), not a 7 dressed up.
10. **Deliver.** The piece; the fact sheet (every claim → its proof); three runner-up versions with one line
    each on why they lost; where and when it should run; what it should look like (see "It must not look like
    an ad").

## It must not look like an ad

People skip what looks like an advert. An ad has four elements: headline, subhead, picture, logo. If the piece
works with one of them, use one. On a feed that means: plain text beats a designed card; a real screenshot, a
terminal, a log, a photo of the thing beats a poster; no logo unless the logo is the point; no call to action in
the body (the link goes in a reply). Words and picture are one job: the picture shows what the line can't say,
the line says what the picture can't show. Design the copy in the tool that will carry it, at the size it will
be seen.

## What "done" looks like

- One reader, one belief, one fact with a story behind it.
- First line creates a question; second line pays it and creates the next.
- Nothing in it could be signed by a competitor, and nothing in it could not be proved.
- It sounds like something that happened, at a time, in a place ("fresh bread, warm to touch").
- It passes `lint.py` and the two-second test in `feed.mjs`.
- The person whose name is on it would say it out loud.

## Files

- `references/principles.md`: the method, with timestamps into the source interview.
- `references/reader.md`: the reader-in-reality worksheet and the physics of each channel.
- `references/moves.md`: the toolbox for saying it well, each move with a before and after.
- `references/taste.md`: what bad looks like (word-shaped air, templates, AI tells, ad signals) and the gate.
- `references/swipe.md`: the ads discussed in the interview and why each works; add your own.
- `templates/brief.md`: the one-page brief (reader, A → B, belief, enemy, facts).
- `scripts/facts.py`, `scripts/sentiment.py`, `scripts/versions.py`, `scripts/lint.py`, `scripts/feed.mjs`.
- `examples/linefold/`: a worked example: `brief.md`, `complaints.md` (what users say against the alternatives,
  with links) and `posts.md` (seven posts before and after: six rewritten, one killed).

Never invent a fact, a quote, a number or a testimonial. A fake fact fails the falsify test the day someone
checks it, and takes every true line down with it.
