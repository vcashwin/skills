#!/usr/bin/env python3
"""The rewrite ladder: keep every version of a line next to the others, so you can be terrible on the way to good.

  python3 versions.py new launch-post "who it's for; where they read it; the one thing to say"
  python3 versions.py add launch-post "first try at the line"      # or pipe text in:  pbpaste | python3 versions.py add launch-post -
  python3 versions.py show launch-post                             # all versions, numbered, with length and lint status
  python3 versions.py pick launch-post 7                           # marks v7 as the one; prints it

"You can't write simply, only rewrite simply." Copy the last version, change one thing, add it again. Aim for
10 to 25 before you pick. Showing someone three versions gets you "use that sentence in this one"; showing one
gets you "I like it". Files live in ./copy/<slug>.json (plain JSON, safe to commit).
"""
import json, os, subprocess, sys, datetime as dt

def path(slug): return os.path.join("copy", slug + ".json")
def load(slug):
    if not os.path.exists(path(slug)): sys.exit(f"no ladder called {slug}: run `versions.py new {slug} \"brief\"` first")
    return json.load(open(path(slug)))
def save(slug, d): os.makedirs("copy", exist_ok=True); json.dump(d, open(path(slug), "w"), indent=2, ensure_ascii=False)
def lint(text):
    here = os.path.dirname(os.path.abspath(__file__))
    r = subprocess.run([sys.executable, os.path.join(here, "lint.py"), "-", "--json"], input=text, capture_output=True, text=True)
    try: flags = json.loads(r.stdout)["flags"]
    except Exception: return "?"
    f = sum(x["level"] == "fail" for x in flags); w = sum(x["level"] == "warn" for x in flags)
    return "clean" if not f and not w else f"{f} fail, {w} warn"

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd, slug = sys.argv[1], sys.argv[2]
    if cmd == "new":
        save(slug, {"brief": sys.argv[3] if len(sys.argv) > 3 else "", "created": dt.date.today().isoformat(), "versions": [], "picked": None}); print(path(slug)); return
    d = load(slug)
    if cmd == "add":
        text = sys.stdin.read() if (len(sys.argv) < 4 or sys.argv[3] == "-") else sys.argv[3]
        d["versions"].append({"text": text.strip("\n"), "note": sys.argv[4] if len(sys.argv) > 4 else ""}); save(slug, d); print(f"v{len(d['versions'])} added")
    elif cmd == "show":
        print(f"# {slug}\nbrief: {d['brief']}\n")
        for i, v in enumerate(d["versions"], 1):
            mark = "  ← picked" if d.get("picked") == i else ""
            print(f"── v{i} · {len(v['text'])} chars · {lint(v['text'])}{' · ' + v['note'] if v.get('note') else ''}{mark}\n{v['text']}\n")
        if len(d["versions"]) < 5: print(f"{len(d['versions'])} versions. Keep going: the dirty water comes out first.")
    elif cmd == "pick":
        n = int(sys.argv[3]); d["picked"] = n; save(slug, d); print(d["versions"][n - 1]["text"])
    else: sys.exit(__doc__)

if __name__ == "__main__": main()
