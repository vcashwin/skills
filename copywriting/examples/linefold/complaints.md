# What people say against the alternatives (Jira, Linear, and running agents without either)

An example of step 3 of the workflow: the enemy, in users' own words, each with a link. Collected on
2026-11-27 with

```bash
python3 scripts/sentiment.py jira   --also "slow,clicks,search,workflow,rovo,pricing"
python3 scripts/sentiment.py linear --also "bloated,agent,credits,per seat"
python3 scripts/sentiment.py "coding agents" --also "review,bottleneck,sessions,which one"
```

and then by reading every comment kept, in its thread. The script finds candidates; a person decides what a
quote means. All quotes are verbatim and public. Limits: Hacker News only (Reddit and the review sites refused
automated reads that day), so this skews to engineers who comment on HN.

## Themes, by how often and how hard they come up

### 1. Jira is slow: the UI, the search, the clicks (very common, strong)
- "Even changing the type of a ticket or moving it takes like 20 clicks and a minute" — https://news.ycombinator.com/item?id=48439688
- "Half the time I just grep the ticket key in Slack because it's faster than using Jira's own search." — https://news.ycombinator.com/item?id=47842642
- "Jira takes a measurable amount of time to make bulk-changes to a single ticket, which is insane." — https://news.ycombinator.com/item?id=47343711

### 2. Jira becomes the work (common, strong)
- "Instead of becoming a tool to manage work, it starts getting in the way of real work and becomes work itself." — https://news.ycombinator.com/item?id=44836561
- "It's a dream tool for someone who wants to make a career out of looking busy and inventing process" — https://news.ycombinator.com/item?id=47346316
- "the power to actually configure it to be sane is always reserved by a few people who don't want to bother" — https://news.ycombinator.com/item?id=48264451

### 3. Review is the new bottleneck (common and rising, not about any vendor)
- "If someone doesn't think code review is the bottleneck, chances are they've got AI doing their code reviews too." — https://news.ycombinator.com/item?id=50539709
- "We are using AI to do the first pass at code reviews but they still are a bottleneck. The number of requests has exploded" — https://news.ycombinator.com/item?id=50541157
- "huge generated PRs that are too big to honestly review, all while an AI reassuringly whispers in my ear \"just trust me.\"" — https://news.ycombinator.com/item?id=46711497

### 4. Many agents: which one is doing what, and where does its work live (rising, strong among heavy users)
- "Most of my time building feels like a dance across (i) Claude/Codex TUIs (ii) Github PRs and (iii) Jira/Linear/etc issues." — https://news.ycombinator.com/item?id=50181189
- "At some point, parallel work on N issues leads to 3*N windows." — https://news.ycombinator.com/item?id=50181189
- "With several running at once, how do you know one is ready for review: a notification, or do you just check on them between other work?" — https://news.ycombinator.com/item?id=50451027

### 5. Atlassian's prices and the push to Cloud (medium, angry)
- "So everybody was forced to move to Cloud or just pay an enormous amount on DC licenses." — https://news.ycombinator.com/item?id=45179262
- "Lately we had to cut the number of licences and users, since it was incredibly expensive." — https://news.ycombinator.com/item?id=48264047

### 6. AI bolted onto Jira (medium, strong)
- "My heart bleeds for Rovo's product managers. They must also see that nobody actually wants or needs or even likes Rovo." — https://news.ycombinator.com/item?id=49334167
- "In Bitbucket, Rovo tells me it can't write a PR description because it can't see the code." — https://news.ycombinator.com/item?id=50372955
- "Unfortunately doesn't tell me how make Rovo go away." — https://news.ycombinator.com/item?id=49333657

### 7. Linear's turn to AI (medium, mixed)
- "those of us who just want a goddamn issue tracker, to start looking elsewhere" — https://news.ycombinator.com/item?id=47513164
- "The linear agent, doesn't seem to read the AGENTS.md file, follow along on a PR nor nor let you configure a sandbox" — https://news.ycombinator.com/item?id=48562531
- "I think having agents in these products is weird - and most people would rather access the basic features / data via their own agent of choice" — https://news.ycombinator.com/item?id=47512568

### 8. Linear is getting heavier (medium, moderate)
- "Linear was simple and fast. Unfortunately it is has become an example of creeping complexity." — https://news.ycombinator.com/item?id=48442448
- "We adopted it in 2021 and it was amazing. Now it's bloated." — https://news.ycombinator.com/item?id=48443482

## The other side (read this before writing a single line)

Sentiment mining lies by omission unless you also collect the praise. Here it changes what can be posted.

- "Linear is the best web app I have ever seen, period. It is also the best bug-tracker I've ever used." — https://news.ycombinator.com/item?id=48438082
- "Linear is great though, a real refreshment after JIRA torture." — https://news.ycombinator.com/item?id=48438525
- "I think Jira gets unwarranted hate. … It's the PMs that turn it into a nightmare" — https://news.ycombinator.com/item?id=44129011
- "the difference between Linear and JIRA has immediately evaporated" (driving Jira through an agent) — https://news.ycombinator.com/item?id=48438734

So: "Linear is slow" would be false to most of its users and fails the falsify test in public. "Jira is slow"
is true and a thousand accounts have signed it. The complaints nobody owns yet are themes 3 and 4, and they
are about an approach, not a company.

## Facts from the companies' own pages (fetched 2026-11-27; re-fetch before use)

| fact | where |
|---|---|
| "Sandbox runtime still uses Linear AI credits, so your workspace needs an AI credit balance even with BYOK." | https://linear.app/docs/ai-credits |
| "Agents are not counted as billable seats in Linear." | https://linear.app/docs/agents-in-linear |
| "On December 3, 2026, pay-as-you-go billing takes effect for Rovo credits." "Pay as you go is enabled by default". Calls from Claude or ChatGPT through the Rovo MCP server spend credits too. | https://support.atlassian.com/rovo/docs/rovo-usage-limits/ |

A complaint is a seed; an official sentence is a fact. Posts against a competitor quote the second kind.

## From complaint to line

| what they said | the line down the middle | what we can point at |
|---|---|---|
| "3*N windows" | three windows per issue \| one page | a screenshot of one issue with its session and pull request |
| "how do you know one is ready for review" | "it's still running" \| it waited 26 hours | the timestamps in the session log |
| "takes like 20 clicks and a minute" | clicks \| nobody clicked | status changes stamped seconds after the PR opened and merged |
| "review is the bottleneck" | hidden in a PR queue \| next to the issue | don't claim it is solved; show where it sits |

## House rules for using these

- Link the comment. Never @-mention or pile onto its author; they were talking to someone else.
- Quote under 25 words, exactly, typos included.
- A rival's fans read your post too. "Here is the pain people describe, here is what we do" survives them;
  "X is bad" does not.
- Naming a competitor is the owner's call, every time.
