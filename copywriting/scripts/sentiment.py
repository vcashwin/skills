#!/usr/bin/env python3
"""Collect what real users say against a competitor, with a link for every line (the enemy, researched).

  python3 sentiment.py jira --also "slow,per seat,bloated,hate" --since 2025-01-01 --min-points 3 > jira.md
  python3 sentiment.py "linear app" --also "per seat,pricing,missing" --sources hn,reddit

Sources: Hacker News (Algolia API, always works) and Reddit (public JSON; it rate-limits, so failures are
reported, not fatal). Output: markdown, newest first, one quote + date + points + URL per row, grouped by the
term that matched. Quotes are verbatim and trimmed, never rewritten. Read the threads before you use a line:
a complaint out of context is a lie you'll get caught in.
"""
import argparse, datetime as dt, html, json, re, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "copywriting-skill/1.0 (competitor research; contact: repo owner)"}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r: return json.loads(r.read().decode("utf-8", "replace"))

def clean(t): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()

def near(text, product, term, gap=200):
    """The stretch of text where the product and the complaint word sit within `gap` characters, or None."""
    low = text.lower(); p = product.lower().split()[0]; t = (term or product).lower()
    ps = [m.start() for m in re.finditer(re.escape(p), low)]; ts = [m.start() for m in re.finditer(re.escape(t), low)]
    best = min(((abs(a - b), min(a, b), max(a, b)) for a in ps for b in ts), default=None)
    if not best or best[0] > gap: return None
    i = max(0, best[1] - 60); j = min(len(text), best[2] + 140)
    return ("…" if i else "") + text[i:j] + ("…" if j < len(text) else "")

def hn(product, term, since, min_points):
    q = urllib.parse.quote(f'"{product}" {term}'.strip()); ts = int(dt.datetime.fromisoformat(since).timestamp()); rows = []
    for tags in ("comment", "story"):
        try: data = get(f"https://hn.algolia.com/api/v1/search?query={q}&tags={tags}&numericFilters=created_at_i>{ts}&hitsPerPage=40")
        except Exception as e: print(f"<!-- hn {tags} failed: {e} -->"); continue
        for h in data.get("hits", []):
            text = clean(h.get("comment_text") or h.get("story_text") or h.get("title") or "")
            quote = near(text, product, term)
            if not quote: continue
            pts = h.get("points") or 0
            if tags == "story" and pts < min_points: continue
            rows.append({"date": h["created_at"][:10], "src": "HN " + tags, "pts": pts, "who": h.get("author", ""), "quote": quote,
                         "url": f"https://news.ycombinator.com/item?id={h['objectID']}"})
    return rows

def reddit(product, term, since, min_points):
    q = urllib.parse.quote(f'"{product}" {term}'.strip()); rows = []
    try: data = get(f"https://www.reddit.com/search.json?q={q}&sort=top&t=year&limit=40")
    except Exception as e: print(f"<!-- reddit failed ({e}); try again later or open old.reddit.com/search?q={q} -->"); return rows
    for c in data.get("data", {}).get("children", []):
        d = c["data"]; date = dt.datetime.utcfromtimestamp(d["created_utc"]).date().isoformat()
        if date < since or d.get("score", 0) < min_points: continue
        text = clean(d.get("title", "") + ". " + d.get("selftext", "")); quote = near(text, product, term)
        if not quote: continue
        rows.append({"date": date, "src": "r/" + d.get("subreddit", ""), "pts": d.get("score", 0), "who": d.get("author", ""), "quote": quote,
                     "url": "https://www.reddit.com" + d.get("permalink", "")})
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("product"); ap.add_argument("--also", default="slow,expensive,per seat,hate,bloated,switched from")
    ap.add_argument("--since", default=(dt.date.today() - dt.timedelta(days=540)).isoformat()); ap.add_argument("--min-points", type=int, default=3)
    ap.add_argument("--sources", default="hn,reddit"); a = ap.parse_args()
    print(f"# What people say against {a.product}\n\nCollected {dt.date.today().isoformat()}, since {a.since}. Verbatim, trimmed. Open the link before quoting.\n")
    seen = set(); total = 0
    for term in [t.strip() for t in a.also.split(",") if t.strip()]:
        rows = []
        if "hn" in a.sources: rows += hn(a.product, term, a.since, a.min_points)
        if "reddit" in a.sources: rows += reddit(a.product, term, a.since, a.min_points); time.sleep(2)
        rows = [r for r in rows if not (r["url"] in seen or seen.add(r["url"]))]
        if not rows: continue
        print(f"## \"{term}\" ({len(rows)})\n\n| date | where | pts | quote | link |\n|---|---|---|---|---|")
        for r in sorted(rows, key=lambda r: r["date"], reverse=True)[:25]:
            print(f"| {r['date']} | {r['src']} · {r['who']} | {r['pts']} | {r['quote'].replace('|', '/')} | {r['url']} |"); total += 1
        print()
    print(f"_{total} items. Next: group them into 5–8 pains in the users' own words, and note what users LIKE about {a.product}: never attack that._")

if __name__ == "__main__": main()
