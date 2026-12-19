"""Check that every exercise's answers sit together in its own solution card.

Usage (from class8-maths):  python scripts/check_exercise_solutions.py chapters/ch01-*.md chapters/ch02-*.md

For each exercise card it checks that:
  1. the very next card is a solution card with the same topic, titled "Solutions to Exercise <same label>";
  2. the solution card has one "**N.**" block for every question N, in order, and no extra blocks;
  3. every sub-part (a), (b), ... asked in question N is answered inside block N;
  4. the exercise card itself gives no answers (no "Answer", no "**N.**" blocks);
  5. no solution block or "Solutions to Exercise" heading appears in any other card or outside all cards.
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
CARD = re.compile(r'<card id="([^"]+)" type="(\w+)" topic="([^"]*)"[^>]*>(.*?)</card>', re.S)
QLINE = re.compile(r"^(\d+)\.\s", re.M)          # "3. Question text" at line start
SOLHEAD = re.compile(r"^\*\*(\d+)\.\*\*", re.M)   # "**3.**" at line start
PART = re.compile(r"\(([a-h])\)")


def blocks(body, pattern):
    """Split body into {number: text} using the given heading pattern."""
    marks = list(pattern.finditer(body))
    out = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        out.append((int(m.group(1)), body[m.end():end]))
    return out


def check_file(path):
    text = open(path, encoding="utf-8").read()
    cards = CARD.findall(text)
    problems, summary = [], []

    # 5a. nothing that looks like a solution outside the cards
    outside = CARD.sub("", text)
    outside = re.sub(r"<!--.*?-->", "", outside, flags=re.S)
    if SOLHEAD.search(outside) or "Solutions to Exercise" in outside:
        problems.append("solution text found OUTSIDE any card")

    for i, (cid, typ, topic, body) in enumerate(cards):
        # 5b. solution headings only allowed in solution cards
        if typ != "solution" and (SOLHEAD.search(body) or "Solutions to Exercise" in body):
            problems.append(f"{cid} ({typ}) contains solution-style blocks")
        if typ != "exercise":
            continue

        label = re.search(r"Exercise (\w+)", body)
        label = label.group(1) if label else "?"
        questions = blocks(body, QLINE)
        qnums = [n for n, _ in questions]

        # 4. exercise card must not contain answers
        if re.search(r"\*\*Answers?:?\*\*", body):
            problems.append(f"{cid} Exercise {label}: answer text inside the exercise card")

        # 1. next card is the matching solution card
        if i + 1 >= len(cards) or cards[i + 1][1] != "solution":
            problems.append(f"{cid} Exercise {label}: next card is not a solution card")
            continue
        sid, _, stopic, sbody = cards[i + 1]
        if stopic != topic:
            problems.append(f"{sid}: topic '{stopic}' differs from exercise topic '{topic}'")
        if f"Solutions to Exercise {label}" not in sbody:
            problems.append(f"{sid}: heading does not say 'Solutions to Exercise {label}'")

        # 2. one block per question, in order
        sols = blocks(sbody, SOLHEAD)
        snums = [n for n, _ in sols]
        if qnums != list(range(1, len(qnums) + 1)):
            problems.append(f"{cid}: questions not numbered 1..n: {qnums}")
        if snums != qnums:
            missing = sorted(set(qnums) - set(snums))
            extra = sorted(set(snums) - set(qnums))
            problems.append(f"{sid}: solution numbers {snums} do not match questions {qnums}"
                            f" (missing {missing}, extra {extra})")

        # 3. every sub-part answered inside the same block
        sol_by_num = dict(sols)
        parts_total = 0
        for n, qtext in questions:
            # ignore figure panels: image alt text, captions and "Figure 4.6(a)" references are not question parts
            qtext = re.sub(r"!\[.*?\]\(.*?\)|^\*Figure.*$|Figure \d+\.\d+\([a-h]\)", "", qtext, flags=re.M)
            asked = sorted(set(PART.findall(qtext)))
            parts_total += len(asked) or 1
            answered = set(PART.findall(sol_by_num.get(n, "")))
            missing = [p for p in asked if p not in answered]
            if missing:
                problems.append(f"{sid} Q{n}: parts {missing} asked but not answered in block **{n}.**")
            if n in sol_by_num and len(sol_by_num[n].strip()) < 5:
                problems.append(f"{sid} Q{n}: solution block is empty")

        summary.append(f"  Exercise {label} ({cid} -> {sid}): {len(qnums)} questions, "
                       f"{parts_total} parts, {len(snums)} solution blocks")

    print(path)
    print("\n".join(summary))
    for p in problems:
        print("  PROBLEM:", p)
    return problems


all_problems = []
for f in sys.argv[1:]:
    all_problems += check_file(f)
if all_problems:
    raise SystemExit(f"{len(all_problems)} problem(s) found.")
print("All exercises have every answer inside their own solution card.")
