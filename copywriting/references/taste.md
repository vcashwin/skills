# Taste: what bad looks like, and when to stop

`scripts/lint.py` catches the mechanical half of this page. The other half is judgment; read it before a
session.

## Word-shaped air

Sentences that say nothing because nothing in them could be wrong.

- Adjectives doing a fact's job: seamless, powerful, robust, intuitive, effortless, better, faster, smarter.
- Verbs with no object you can see: unlock, elevate, empower, streamline, supercharge, transform, leverage.
- Category nouns: solution, platform, ecosystem, experience, journey, workflow (when "the list" would do).
- Intensifiers: very, really, truly, incredibly. Each one admits the word after it was too weak.
- Hedges: I think, kind of, maybe, arguably. Say it or cut it.

Fix every one with the same question: what do I actually mean? Then write that.

## Templates (a thousand accounts already signed these)

"Unpopular opinion:" · "Hot take:" · "Here's the thing" · "Let that sink in" · "Most people don't realise" ·
"Nobody is talking about" · "X changed everything" · "Excited to announce" · "(thread) 🧵" · "Read that
again" · "POV:" · "This is your sign" · "The truth is" · "In today's world" · "Stop scrolling".

A template opener tells the reader they have read this post before. Open with the fact instead.

## Machine tells

- The slogan shape "it isn't X. it's Y." and "not just X, but Y". One per month, if the X is something people
  really believe.
- Three adjectives in a row; three parallel fragments as a closer ("Faster. Cheaper. Yours.").
- Em dashes, "delve", "the result?", "whether you're a … or a …", essay connectives.
- A neat moral in the last line. Real stories end on a detail, not a lesson.
- Symmetry everywhere. People are lumpy; leave one line a bit odd.
- Specifics that are plausible but not real. The worst tell of all, and the only fatal one.

## It looks like an ad

- A logo in the corner. A headline on a gradient. A product card with rounded corners and a tagline.
- "We" doing things for "you". A call to action in the body. A link in the post.
- Hashtags, exclamation marks, a row of emoji, title case.
- A claim with no way to check it.

What does not look like an ad: a terminal, a log, a diff, a raw screenshot with real data, a photo, a chart
with its source, a quote from a named person, a plain sentence.

## Abstractions that sound clever

"Blast radius", "leverage", "the bottleneck moved", "trust, but verify". If the reader has to translate it,
you have made them do your job. Name the object: the billing table, the migration, the Friday deploy.

## Voice

Write the way the person talks when they are telling a friend what happened. Check against their real
messages. If they would not say the sentence out loud, it goes. Lowercase and fragments are fine if that is how
they write; they are not a style to apply.

## Before → after (from one real rewrite session)

| before (reads like copy) | why it failed | after |
|---|---|---|
| "unpopular opinion: the most important thing you'll write in 2027 isn't code. it's the issue." | template opener; slogan shape; nothing checkable | a real issue and what came back from it |
| "this is what we mean by agents on the team ↓" | "we" explaining itself; arrow to an ad | cut. the timestamps were already the post |
| "the rule isn't trust. it's blast radius." | slogan shape; abstraction | "everything else is a revert away." (a CTO's own words, quoted) |
| "243 pull requests merged in 30 days. … my job moved from writing code to deciding what's worth building." | fact, then a moral | "318 commits landed on main in the last 30 days. 5 don't have Claude's name on them." |
| a designed card with a headline and a wordmark | four ad elements | the terminal output the number came from |

## The gate

Ship at 9 out of 10 or not at all. Ask, in this order:

1. Would I stop for this if a stranger posted it?
2. Can I remove a word? A sentence? The image? (Try each. If it survives, it stays removed.)
3. Is every claim on the fact sheet, with its proof?
4. Could a competitor post it tomorrow with their name on it?
5. Would the person whose name is on it say it out loud, to a customer, without wincing?
6. Read it after a walk. Does line one still make you need line two?

If it fails, the missing thing is almost never a better word. It is a better fact, a truer story or a smaller
idea. Go back to step 2 or 3 of the workflow, not step 5.
