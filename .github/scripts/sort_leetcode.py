"""Move binary search solutions saved by LeetCommit into
leetcode2/binary search/<easy|medium|hard>/<problem>/.

LeetCommit saves to <folder>/<problem>/<language>_v<N>.<ext> plus notes.md.
Anything that is not a binary search problem is left where it is.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
DEST = ROOT / "leetcode2" / "binary search"
SKIP = {"leetcode", "leetcode2", "sorting algos"}
SOLUTION = re.compile(r"^(?P<lang>.+)_v(?P<n>\d+)(?P<ext>\.\w+)$")
KNOWN = json.loads((Path(__file__).parent / "leetcode_problems.json").read_text())
OTHER = set(KNOWN["other"])


def lookup(slug):
    """Return the difficulty for a binary search problem, else None."""
    if slug in KNOWN["binary_search"]:
        return KNOWN["binary_search"][slug]
    if slug in OTHER:
        return None
    # Newer than the bundled list: ask LeetCode.
    body = json.dumps({
        "query": "query q($s: String!) { question(titleSlug: $s) "
                 "{ difficulty topicTags { slug } } }",
        "variables": {"s": slug},
    }).encode()
    request = urllib.request.Request(
        "https://leetcode.com/graphql", data=body,
        headers={"Content-Type": "application/json",
                 "User-Agent": "Mozilla/5.0",
                 "Referer": f"https://leetcode.com/problems/{slug}/"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            question = json.load(response)["data"]["question"]
        if question and any(t["slug"] == "binary-search" for t in question["topicTags"]):
            difficulty = question["difficulty"].lower()
            return difficulty if difficulty in ("easy", "medium", "hard") else None
    except Exception as error:
        print(f"::warning::Could not look up {slug}, leaving it in place: {error}")
    return None


def move(source, target):
    target.mkdir(parents=True, exist_ok=True)
    renames = {}
    for file in sorted(source.iterdir()):
        match = SOLUTION.match(file.name)
        if not match:
            continue
        # LeetCommit restarts at v1 once a file has moved, so number upwards.
        n = int(match["n"])
        while (target / f"{match['lang']}_v{n}{match['ext']}").exists():
            n += 1
        name = f"{match['lang']}_v{n}{match['ext']}"
        file.rename(target / name)
        renames[file.name] = (name, match["lang"], match["n"], n)

    notes = source / "notes.md"
    if notes.exists():
        text = notes.read_text(encoding="utf-8")
        for old, (new, lang, old_n, new_n) in renames.items():
            if old != new:
                text = text.replace(old, new)
                text = re.sub(rf"(?m)^(## {re.escape(lang)} \S+ v){old_n}\b",
                              rf"\g<1>{new_n}", text)
        saved = target / "notes.md"
        if saved.exists():
            text = re.sub(r"\A# .*\n+", "", text)  # keep a single title
            text = saved.read_text(encoding="utf-8").rstrip() + "\n\n" + text
        saved.write_text(text, encoding="utf-8")
        notes.unlink()

    for file in list(source.iterdir()):
        if not (target / file.name).exists():
            file.rename(target / file.name)
    if not any(source.iterdir()):
        source.rmdir()


for top in sorted(ROOT.iterdir()):
    if not top.is_dir() or top.name.startswith(".") or top.name in SKIP:
        continue
    for problem in sorted(p for p in top.iterdir() if p.is_dir()):
        if not any(SOLUTION.match(f.name) for f in problem.iterdir()):
            continue
        difficulty = lookup(problem.name)
        if difficulty:
            move(problem, DEST / difficulty / problem.name)
            print(f"{problem.name} -> {difficulty}")
