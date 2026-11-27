# Posts: before and after

Seven posts were written first and read like copy. Six were rewritten; one was killed. Each entry: the first
version, what `scripts/lint.py --width 38` and the three tests said, the rewrite, and the move that changed it.
The media column matters as much as the words: every designed card became the raw thing it was describing.

## 1. The model rumour

**Before** (with a designed card)
> everyone's refreshing for opus 5.6.
>
> claude code learns about new models from a model list anthropic signs and pushes to it. you can read it
> yourself.
>
> today it prints opus 5.5. the day it prints 5-6, it's in claude code.

Lint: 1 WARN (a line runs 3 phone lines). Tests: it explains a mechanism nobody asked about, and the command in
the picture had no `https://`, so it printed nothing. A falsifiable claim that was false.

**After** (a terminal screenshot: the command and the one line it printed)
> twitter says opus 5.6 is here.
>
> the model list claude code downloads still says 5-5.
>
> one line of curl, if you'd rather check than refresh:

Lint: clean. Moves: the line down the middle (what twitter says | what the file says), point don't talk. The
reader can run it in ten seconds; that is the whole post.

## 2. The rules card

**Before** (with a designed card listing the rules)
> rules for running a team of coding agents, after 243 merged PRs in 30 days:

Lint: clean, and that is the lesson: lint can't see that the rules on the card were opinions, not things
that had happened. Could a competitor sign it? Every account in the niche has.

**After** (a screenshot of the real line in the file)
> an agent tidied up after itself with pkill.
>
> it took my server down with it. twice.
>
> so our AGENTS.md now has a line that reads like a note on the fridge.
>
> what's the strangest rule in yours?

Lint: clean. Moves: fresh bread (what happened, with the detail you'd cut), scope (a list of rules → one), a
question the reader can answer from memory at a keyboard.

## 3. The waiting agent

**Before** (with a designed card)
> run 5 coding agents at once and you get one new problem:
>
> which one is waiting on me?
>
> so we built one list of every session across Claude Code, Codex and Cursor. the ones that need you sit on
> top.

Lint: 2 WARN ("and" in the opening line; a 3-line paragraph). Tests: "so we built" turns line three into an
ad, and nothing in it happened to anyone.

**After** (text only)
> one of my agents needed one click from me to ship.
>
> I was away from my laptop. it waited 26 hours.
>
> go check your other tab.

Lint: clean. Moves: talk to them where they are (they are in the other tab), exact number, make them feel
smart (no moral). The product moved to the first reply, as the answer: *the first group in our agent list is
"Needs input". "Running" comes second.* plus the link.

## 4. The big number

**Before** (with a designed card)
> 243 pull requests merged in 30 days.
>
> 313 of 318 commits on main were co-authored by Claude.
>
> my job moved from writing code to deciding what's worth building. that part didn't get faster.

Lint: 2 WARN ("faster"; a 3-line paragraph). Tests: two facts, then a moral that any founder could sign.

**After** (a terminal: the `git log` command and the five subject lines it printed)
> 318 commits landed on main in 30 days.
>
> 148 of them between midnight and 6 AM.
>
> 5 don't have Claude's name on them. one of those has Cursor's.

Lint: clean. Moves: work the fact (find the odd one out: 5, not 313), cut the moral. The reader does the
subtraction and the "while I slept" themselves.

## 5. The Saturday crash

**Before** (with a 16-second screen recording)
> 11:08 PM: a crash lands in Sentry.
> 12:36 AM: the fix is merged.
>
> an agent picked it up 16 seconds after the alert and opened the PR 27 minutes later.
>
> this is what we mean by agents on the team ↓

Lint: 1 WARN (3-line paragraph). Tests: the last line is "we" explaining itself, with an arrow to an ad.

**After** (the same recording)
> 11:08 PM. a crash lands in Sentry.
> 11:08 PM and 16 seconds. an agent has it.
> 11:35 PM. pull request.
> 12:36 AM. merged.
>
> it was a saturday night.

Lint: clean. Moves: point don't talk (four timestamps), exact numbers, end on a detail not a lesson. First
reply: *this ran in Linefold, the tracker I'm building. the crash, the agent's session and the pull request
sit on one page.* plus the link.

## 6. The merge rule

**Before** (with a designed card)
> what an agent can merge on its own, and what should still wait for a human.
>
> the rule isn't trust. it's blast radius.

Lint: FAIL (nothing checkable) + 2 WARN (the "isn't X. it's Y" slogan shape; "and" in the opening line).
Tests: "blast radius" has to be translated, and the rule was not something we could prove we follow.

**After** (a quote-post of the CTO's own reply; no image)
> asked a CTO how he lets agents merge their own pull requests.
>
> "everything else is a revert away."
>
> what isn't: database migrations, and anything that goes out to customers.

Lint: clean. Moves: someone else's sentence was better than ours, so use theirs (taste, not invention);
zoom in from "blast radius" to "database migrations".

## 7. Killed

> unpopular opinion: the most important thing you'll write in 2027 isn't code.
>
> it's the issue.
>
> an agent builds exactly what the issue says. vague issue, vague PR. just faster.

Lint: FAIL (template opener) + 3 WARN. No rewrite survived, because there was no fact under it. It comes back
when there is a real issue to show and what came back from it. Until then it is word-shaped air.

## Killed by the falsify test before anyone saw them

Lines that sounded good and were not true when checked against the timestamps:

- "the agent took 26 minutes. I took 61." The agent pushed two more commits after the review. Cut.
- "I found out at 7 AM." The owner merged it himself at 12:36 AM. Cut.
- "it waited 26 hours on a macOS popup." The 26 hours are in the log; the cause is not. It became "needed one
  click from me".
- A curl command without `https://` in an image. It prints nothing. Someone would have tried it.

A fake specific is the only fatal mistake on the taste page. Every number above has its command in brief.md.

## What changed across the set

| | first set | rewrite |
|---|---|---|
| media | 6 designed cards (headline, picture, wordmark), 1 recording | 3 raw artifacts, 1 recording, 2 text only |
| lint | 2 FAIL, 4 with warnings, 1 clean | 6 clean |
| lines that are checkable facts | about half | all but the questions |
| mentions of the product in the post | 3 of 7 | 0 of 6 (2 first replies) |
| last line | a moral | a detail, a question, or the reader's own situation |
