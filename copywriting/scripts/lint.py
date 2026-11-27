#!/usr/bin/env python3
"""Lint a piece of copy against the three tests and the house taste.

  python3 lint.py draft.txt            # or: echo "text" | python3 lint.py -
  python3 lint.py draft.txt --json     # machine-readable
  python3 lint.py draft.txt --width 38 # characters per line where it will be read (38 = X on a phone)

It can't judge taste. It catches what is mechanical: word-shaped air, ad signals, AI tells, lines too long for a
phone, and copy with nothing in it that could be proved wrong. Every flag names the rule it comes from
(references/principles.md). A clean lint is the entry ticket to the human tests, not a pass.
Exit code: 0 clean, 1 warnings only, 2 at least one hard fail.
"""
import json, re, sys

AIR = """seamless seamlessly powerful robust innovative innovation revolutionary revolutionize game-changer game-changing
unlock unleash elevate supercharge leverage streamline effortless effortlessly cutting-edge next-level next-gen empower
transform transformative solution solutions world-class best-in-class best-of-breed magic magical delightful delight
frictionless holistic synergy scalable intuitive robustly reimagine reimagined redefine redefining turbocharge
state-of-the-art mission-critical end-to-end ecosystem paradigm disrupt disruptive bespoke curated passionate
journey landscape realm tapestry testament pivotal crucial vital foster harness navigate elevate boost
optimize optimise maximize maximise simplify productivity efficient efficiency better faster smarter easier""".split()
INTENSIFIERS = "very really truly incredibly extremely absolutely literally totally insanely highly super so just simply actually basically genuinely honestly".split()
HEDGES = ["i think", "i believe", "kind of", "sort of", "a bit", "maybe", "perhaps", "might be", "could be", "arguably", "in my opinion", "probably"]
TEMPLATES = [r"^unpopular opinion", r"^hot take", r"^here'?s the thing", r"let that sink in", r"^the truth is", r"^in today'?s",
             r"excited to (share|announce)", r"thrilled to", r"^here'?s (why|how|what)", r"\(thread\)", r"^thread:", r"read that again",
             r"^stop scrolling", r"^most people (don'?t|think)", r"^nobody (is )?talk", r"^pov:", r"this is your sign", r"^imagine (if|a world)",
             r"buckle up", r"^breaking:", r"changed everything", r"you won'?t believe", r"^i'?m humbled", r"here'?s what i learned"]
AI_TELLS = [(r"\b(isn'?t|is not|aren'?t|wasn'?t|not)\b[^.?!\n]{1,40}[.,;]\s*(it'?s|it is|they'?re|that'?s)\b", "the 'isn't X. it's Y' slogan shape"),
            (r"\bnot (just|only)\b[^.?!\n]{1,60}\bbut\b", "'not just X but Y'"),
            (r"—", "an em dash"), (r"\bdelve\b", "'delve'"), (r"\bthe result\?", "'The result?'"),
            (r"\bwhether you'?re\b", "'whether you're…'"), (r"\bit'?s worth noting\b", "'it's worth noting'"),
            (r"\bmoreover\b|\bfurthermore\b|\bin conclusion\b", "essay connectives"), (r"\blet'?s dive\b|\bdive in\b", "'dive in'")]
AD_SIGNALS = [(r"#\w+", "a hashtag"), (r"!", "an exclamation mark"), (r"\b(sign up|try it free|try now|link in bio|learn more|get started|book a demo|dm me)\b", "a call to action in the body"),
              (r"\b(?!(?:BYOK|HTTP|HTTPS|JSON|YAML|HTML|SAML|SCIM|CRUD|REST|NASA|TODO|AGENTS|CLAUDE|README)\b)[A-Z]{4,}\b(?!\.\w)", "a word in ALL CAPS"), (r"👇|🚀|🔥|💯|✨|🧵|⚡", "ad emoji")]
CONCRETE = [(r"\d|\b(once|twice|thrice|half|double|dozen|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million)\b", "a number"), (r"\b\d{1,2}:\d{2}\b|\b(am|pm)\b", "a time"), (r"[\"“][^\"”]{3,}[\"”]", "a quote"),
            (r"(?<![.?!]\s)(?<!^)\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b", "a proper noun")]

def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", text) if s.strip()]

def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w: return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1 and not w.endswith(("le", "ee")): n -= 1
    return max(n, 1)

def grade(text):
    words = re.findall(r"[A-Za-z']+", text); sents = max(len(sentences(text)), 1)
    if not words: return 0.0
    return round(0.39 * len(words) / sents + 11.8 * sum(map(syllables, words)) / len(words) - 15.59, 1)

def lint(text, width=38):
    out = []; low = text.lower()
    def add(level, rule, msg, where=""): out.append({"level": level, "rule": rule, "msg": msg, "where": where})
    lines = text.strip().split("\n"); paras = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]
    first = lines[0].strip() if lines else ""
    # 1. can I visualize it: word-shaped air
    for w in re.findall(r"[a-z][a-z'-]+", low):
        if w in AIR: add("fail" if w not in ("better", "faster", "smarter", "easier", "simplify", "boost") else "warn", "visualize",
                         f"'{w}' can't be dropped on a foot. Zoom in: what do you actually mean?", w)
        if w in INTENSIFIERS and w not in ("so", "just"): add("warn", "kaplan", f"'{w}' is working against you. Cut it or replace it with the fact.", w)
    for h in HEDGES:
        if h in low: add("warn", "falsify", f"'{h}' takes your head off the chopping block. Say it or don't.", h)
    # 2. can I falsify it: is there anything that could be proved wrong
    found = [name for rx, name in CONCRETE if re.search(rx, text, re.M)]
    if not any(n in found for n in ("a number", "a time", "a quote")):
        add("fail", "falsify", "Nothing here can be checked: no number, time or quote. If in doubt, give a fact.")
    # 3. templates, AI tells, ad signals
    for rx in TEMPLATES:
        m = re.search(rx, low, re.M)
        if m: add("fail", "nobody-else", f"Template opener '{m.group(0)}': a thousand accounts have signed this line.", m.group(0))
    for rx, name in AI_TELLS:
        m = re.search(rx, text, re.I)
        if m: add("warn", "taste", f"Reads as machine-made: {name}.", m.group(0)[:60])
    for rx, name in AD_SIGNALS:
        m = re.search(rx, text)
        if m: add("warn", "not-an-ad", f"It looks like an ad: {name}.", m.group(0))
    # 4. shape on the screen where it is read
    if len(first) > width * 2: add("warn", "first-line", f"First line is {len(first)} chars: over two lines on a phone ({width}/line). It has one job, getting the second line read.", first[:50])
    for p in paras:
        # a paragraph is prose (one long line) or a deliberate stack of short lines; either way no single line may wrap past two
        for l in [l for l in p.split("\n") if l.strip()]:
            n = -(-len(l) // width)
            if n > 2: add("warn", "two-lines", f"A line runs {n} lines on a phone. Two is the limit: cut a word, a sentence, or split it.", l[:50])
    for s in sentences(text):
        n = len(s.split())
        if n > 22: add("warn", "simple", f"{n}-word sentence. You can't write simply, only rewrite simply.", s[:50])
    if re.search(r"\band\b", first, re.I) and len(first.split()) > 6: add("warn", "scope", "'and' in the opening line: an idea's strength is inversely proportional to its scope.", first[:50])
    g = grade(text)
    if g > 8: add("warn", "simple", f"Reading grade {g}. Aim for 5 to 8 in the opening.")
    if len(text) > 280: add("info", "length", f"{len(text)} characters (an X post shows 280 without 'Show more').")
    return {"grade": g, "chars": len(text), "concrete": found, "flags": out,
            "questions": [{"sentence": s, "visualize": None, "falsify": None, "nobody_else": None} for s in sentences(text)]}

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; width = 38
    if "--width" in sys.argv: width = int(sys.argv[sys.argv.index("--width") + 1]); args = [a for a in args if a != str(width)]
    src = args[0] if args else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    r = lint(text, width)
    if "--json" in sys.argv: print(json.dumps(r, indent=2)); sys.exit(0)
    order = {"fail": 0, "warn": 1, "info": 2}
    for f in sorted(r["flags"], key=lambda f: order[f["level"]]):
        print(f"{f['level'].upper():5} [{f['rule']}] {f['msg']}" + (f"  « {f['where']} »" if f["where"] else ""))
    print(f"\n{r['chars']} chars · grade {r['grade']} · concrete things found: {', '.join(r['concrete']) or 'none'}")
    print("\nNow the part a script can't do. For each sentence: can I see it? can it be proved false? could a competitor sign it?")
    for q in r["questions"]: print(f"  [ see? ][ check? ][ only us? ]  {q['sentence']}")
    levels = {f["level"] for f in r["flags"]}
    sys.exit(2 if "fail" in levels else 1 if "warn" in levels else 0)

if __name__ == "__main__": main()
