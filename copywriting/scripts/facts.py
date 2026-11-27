#!/usr/bin/env python3
"""Mine facts you can point at from a git repo (and GitHub, when `gh` is signed in).

  python3 facts.py                       # current repo, last 30 days, default branch
  python3 facts.py --days 90 --branch origin/main --repo owner/name

"If in doubt, give me a fact." Each line it prints is a seed for copy: a number, what it counts, and the exact
command that proves it, so anyone can check it (the falsify test). It only reports; turning a fact into a line
is your job (references/moves.md: work the fact).
"""
import argparse, json, re, subprocess, collections, datetime as dt

def sh(cmd):
    try: return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120).stdout.strip()
    except Exception: return ""

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=30); ap.add_argument("--branch"); ap.add_argument("--repo")
    a = ap.parse_args()
    branch = a.branch or sh("git symbolic-ref --short refs/remotes/origin/HEAD") or "HEAD"
    since = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
    facts = []
    def fact(text, proof): facts.append((text, proof))

    log = f"git log {branch} --since={since}"
    total = int(sh(f"{log} --oneline | wc -l") or 0)
    if total:
        fact(f"{total} commits landed on {branch.split('/')[-1]} in the last {a.days} days", f"{log} --oneline | wc -l")
        co = collections.Counter(re.sub(r"\s*<.*", "", l.split(":", 1)[1]).strip() for l in sh(f"{log} --format=%B").splitlines() if l.lower().startswith("co-authored-by:"))
        # -i matters: the trailer's case varies ("Co-authored-by"), and a proof that undercounts is a false fact
        grep = "-i --grep='Co-Authored-By: \\(Claude\\|Codex\\|Cursor\\|Copilot\\|Devin\\)'"
        ai = sh(f"{log} {grep} --oneline | wc -l").strip()
        if ai and int(ai):
            fact(f"{ai} of those {total} commits carry an AI co-author line", f"{log} {grep} --oneline | wc -l")
            rest = sh(f"{log} --invert-grep {grep} --format='%h %ad %s' --date=short")
            if rest: fact(f"the {len(rest.splitlines())} without one:\n      " + "\n      ".join(rest.splitlines()[:12]), f"{log} --invert-grep {grep} --format='%h %s'")
        for name, n in co.most_common(5): fact(f"{n} co-author lines name {name}", f"{log} --format=%B | grep -i co-authored-by | sort | uniq -c")
        days = collections.Counter(sh(f"{log} --format=%ad --date=short").splitlines())
        if days:
            d, n = days.most_common(1)[0]; fact(f"busiest day: {n} commits on {d}", f"{log} --format=%ad --date=short | sort | uniq -c | sort -rn | head -1")
            fact(f"commits landed on {len(days)} of the last {a.days} days", f"{log} --format=%ad --date=short | sort -u | wc -l")
        hours = collections.Counter(int(h) for h in sh(f"{log} --format=%ad --date=format:%H").split())
        night = sum(n for h, n in hours.items() if h < 6)
        if night: fact(f"{night} commits were made between midnight and 6 AM (author's clock)", f"{log} --format=%ad --date=format:%H | awk '$1<6' | wc -l")
        stat = sh(f"{log} --shortstat --format=")
        ins = sum(int(x) for x in re.findall(r"(\d+) insertion", stat)); dele = sum(int(x) for x in re.findall(r"(\d+) deletion", stat))
        if ins: fact(f"{ins:,} lines added, {dele:,} removed", f"{log} --shortstat --format= ")

    repo = a.repo or sh("gh repo view --json nameWithOwner -q .nameWithOwner")
    if repo:
        raw = sh(f"gh pr list --repo {repo} --state merged --search 'merged:>={since}' --limit 1000 --json number,title,createdAt,mergedAt,additions,deletions")
        try: prs = json.loads(raw)
        except Exception: prs = []
        if prs:
            proof = f"gh pr list --repo {repo} --state merged --search 'merged:>={since}' --limit 1000 --json number | jq length"
            fact(f"{len(prs)} pull requests merged in the last {a.days} days ({len(prs) / a.days:.1f} a day)", proof)
            def mins(p): return (dt.datetime.fromisoformat(p["mergedAt"].replace("Z", "+00:00")) - dt.datetime.fromisoformat(p["createdAt"].replace("Z", "+00:00"))).total_seconds() / 60
            byt = sorted(prs, key=mins); med = mins(byt[len(byt) // 2])
            fact(f"median time from opening a pull request to merging it: {med:.0f} minutes", proof.replace("number", "createdAt,mergedAt"))
            f = byt[0]; fact(f"fastest: #{f['number']} \"{f['title'][:60]}\" merged {mins(f):.0f} minutes after it opened", f"gh pr view {f['number']} --repo {repo} --json createdAt,mergedAt")
            big = max(prs, key=lambda p: p["additions"] + p["deletions"]); fact(f"biggest: #{big['number']} changed {big['additions'] + big['deletions']:,} lines", f"gh pr view {big['number']} --repo {repo} --json additions,deletions")
            perday = collections.Counter(p["mergedAt"][:10] for p in prs); d, n = perday.most_common(1)[0]
            fact(f"most merged in one day: {n} on {d}", proof.replace("number", "mergedAt"))
    if not facts: print("No facts found: run it inside a git repository (and sign in to gh for pull requests)."); return
    print(f"# Facts, counted {dt.date.today().isoformat()} (window: {since} → today)\n")
    for text, proof in facts: print(f"- {text}\n    proof: `{proof}`")
    print("\nPick ONE. A fact with a story behind it beats ten without (350 million Americans is a fact, and dull).")

if __name__ == "__main__": main()
