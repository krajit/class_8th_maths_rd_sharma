"""Structural checks for a chapter file.

Usage (from class8-maths):  python scripts/check_chapter.py chapters/ch01-squares-and-cubes.md
Checks: <card> / </card> balance and nesting, sequential IDs, allowed types,
image links point to existing files, concept-card word count, and the
minimum counts required per chapter.
"""
import os
import re
import sys
from collections import Counter

TYPES = {"concept", "theorem", "example", "exercise", "solution", "summary"}

path = sys.argv[1]
text = open(path, encoding="utf-8").read()
chap = re.search(r"ch(\d\d)-", os.path.basename(path)).group(1)
errors = []

# 1. balance and nesting
depth = 0
for m in re.finditer(r"<card\b[^>]*>|</card>", text):
    depth += 1 if m.group().startswith("<card") else -1
    if depth not in (0, 1):
        errors.append(f"nesting problem near offset {m.start()}")
opens = re.findall(r"<card\b([^>]*)>", text)
closes = text.count("</card>")
if len(opens) != closes:
    errors.append(f"{len(opens)} <card> but {closes} </card>")

# 2. ids, types, attributes
types = Counter()
for i, attrs in enumerate(opens, 1):
    a = dict(re.findall(r'(\w+)="([^"]*)"', attrs))
    want = f"ch{chap}-c{i:02d}"
    if a.get("id") != want:
        errors.append(f"card {i}: id {a.get('id')} expected {want}")
    if a.get("type") not in TYPES:
        errors.append(f"card {want}: bad type {a.get('type')}")
    if not a.get("topic") or not a.get("difficulty", "").isdigit():
        errors.append(f"card {want}: missing topic/difficulty")
    types[a.get("type")] += 1

# 3. images
base = os.path.dirname(path)
imgs = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", text)
for alt, src in imgs:
    if not os.path.isfile(os.path.normpath(os.path.join(base, src))):
        errors.append(f"missing image file: {src}")
    if len(alt.split()) < 6:
        errors.append(f"alt text too short: {src}")

# 4. concept-card word count (explanation only, excluding image lines and callouts)
for m in re.finditer(r'<card id="([^"]+)" type="concept"[^>]*>(.*?)</card>', text, re.S):
    body = "\n".join(l for l in m.group(2).splitlines()
                     if not l.startswith("![") and not l.startswith("*Figure") and not l.startswith(">"))
    body = re.sub(r"\$[^$]*\$", " X ", body)          # count each formula as one word
    words = len(re.findall(r"[A-Za-z0-9₹]+(?:[-'][A-Za-z]+)*", body))
    flag = "  <-- over 150" if words > 150 else ""
    print(f"  {m.group(1)} concept words: {words}{flag}")
    if words > 150:
        errors.append(f"{m.group(1)}: {words} words (>150)")

# 5. exercise/solution pairing and minimums
seq = [dict(re.findall(r'(\w+)="([^"]*)"', a))["type"] for a in opens]
for i, t in enumerate(seq):
    if t == "exercise" and (i + 1 >= len(seq) or seq[i + 1] != "solution"):
        errors.append(f"exercise card {i+1} not followed by a solution card")
if seq[-1] != "summary":
    errors.append("last card is not the summary")
if types["concept"] + types["theorem"] < 12:
    errors.append("fewer than 12 concept/theorem cards")
if types["example"] < 15:
    errors.append("fewer than 15 example cards")
if types["exercise"] < 6 or types["solution"] != types["exercise"]:
    errors.append("need >= 6 exercise cards with matching solutions")

print("cards by type:", dict(types), "| total:", sum(types.values()))
print("images referenced:", len(imgs), "| unique:", len({s for _, s in imgs}))
if errors:
    print("ERRORS:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("All structural checks passed.")
