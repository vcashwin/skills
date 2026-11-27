# Brief: a week of X posts for the founder of Linefold

Linefold is an issue tracker where coding agents (Claude Code, Codex, Cursor) pick up issues, and the issue,
the agent's session and the pull request sit on one page. The posts go out from the founder's own account.
This is `templates/brief.md`, filled in. Dates are November 2026.

## Who I'm talking to
- One person: a CTO or founder of a small software company who already runs three to five coding agents at
  once and pays for a Claude or Codex plan out of habit.
- Where they are, on what device, ten seconds ago:
  - **Laptop, second tab.** They gave an agent a task, it said "working…", they switched to X. They have 30 to
    90 seconds, half their attention, and feel slightly guilty.
  - **Phone, one thumb.** Sofa at 11 PM or the queue for coffee. About 38 characters a line, under two seconds
    a post.
- What's around my words: model-launch rumours, benchmark screenshots, "10x" threads, launch videos with
  gradients. Everything is shouting and most of it is designed.
- What they want this week, in their words: "I don't want to be the slow part." "I want to look like I have
  this agent thing figured out." "I want to know it won't wreck production while I sleep."

Desires, in order: stop being the bottleneck; feel ahead; stay in control; keep money already being spent;
have a number worth telling someone.

Lines that make them roll their eyes: "10x your team", "the future of work", "agents on the team", anything
with "unlock", any card with a logo in the corner.

## A → B
- Now they think: "My tracker is where I write things down after the work. The agents live in my terminal."
- After this they think: "The tracker should be where I hand work to agents and see which one is waiting on
  me. This person is clearly living it."
- Then they do: follow. A few reply with their own story. A few click the link in the first reply.

One step per post. No post tries to do the whole move.

## Something to say
- The belief: when agents write the code, the slow part is the person, and the tracker should show it.
- What only we can do that they care about: publish our own repo's numbers. The product is built by the
  agents it manages, so every claim is a `git log` away.

## Enemy (pick one)
- [x] Approach: three windows per piece of work (agent terminal, GitHub, tracker). In a user's own words: "At
  some point, parallel work on N issues leads to 3*N windows." (https://news.ycombinator.com/item?id=50181189)
- [x] Belief: "it's still running." Often it is waiting for you.
- [ ] Competitor: not in this set. Naming a rival needs the owner's sign-off and an official source for every
  line (see complaints.md).

## Facts (each with proof)
| fact | proof | the story behind it |
|---|---|---|
| 318 commits landed on main in 30 days | `git log origin/main --since=2026-10-28 --until=2026-11-27 --oneline \| wc -l` | |
| 5 of them don't carry Claude as co-author; one of those carries Cursor | `git log origin/main --since=… --until=… --invert-grep -i --grep='Co-Authored-By: Claude' --format=%s` (without `-i` it reports 41: the trailer's case varies) | the odd ones out are a revert, a merge commit, a dev-script fix, one Cursor commit and one early squash |
| 148 of the 318 landed between midnight and 6 AM, author's clock | `git log … --format=%ad --date=format:%H \| awk '$1<6' \| wc -l` | |
| 243 pull requests merged in the same 30 days; median open → merge 16 minutes | `gh pr list --state merged --search 'merged:>=2026-10-28' --limit 500 --json createdAt,mergedAt` | not used in the end: big, but no story |
| A crash reached Sentry at 11:08 PM on a Saturday; an agent had it 16 seconds later; PR at 11:35 PM; merged 12:36 AM | issue history timestamps; `gh pr view <n> --json createdAt,mergedAt,commits` | nobody was at a desk. a person did review and merge it |
| An agent killed the main dev server twice by cleaning up with `pkill -f` | the rule added to AGENTS.md that day: `git log -S'Stop only processes you started' -- AGENTS.md` | the rule reads like a note on the fridge |
| A finished session waited 26 hours for one click | session log: blocked 8:35 PM one day → 10:33 PM the next | the owner was away from the laptop |
| The model list Claude Code downloads still names Opus 5-5 | `curl -s https://downloads.claude.ai/model-catalog/v1/catalog.json \| grep -o 'claude-[a-z]*-[0-9][0-9a-z-]*' \| sort -u` (it prints nothing without `https://`) | everyone is refreshing X for 5.6 |
| "everything else is a revert away." | a CTO's public reply on X to the question; link kept with the draft | his line was better than ours, so we quote it |

## The line down the middle
| before / them / guessed | after / us / measured |
|---|---|
| twitter says the model is out | the file says 5-5 |
| "it's still running" | it waited 26 hours for one click |
| "agents write most of our code" | 318 commits, 5 without Claude's name |
| "agents on the team" | 11:08 PM crash, 12:36 AM merged, a Saturday |
| a rule about "trust" | "everything else is a revert away." |

## Where it runs
- Channel and size: X, the founder's account. Text first. Media only when it is the proof: a terminal, the
  line in the file, a 16-second screen recording.
- One element or more? One. No card, no wordmark, no headline on a picture. The first set had all four ad
  elements and read as ads (posts.md).
- Where the link goes: first reply, on two posts out of six. The other four don't mention the product.

## Rewrite ladder
`python3 scripts/versions.py new sentry-saturday "CTO, laptop second tab; agents fix things while you're out; point at timestamps"`
