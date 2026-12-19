"""Checks on the built PDF (run from class8-maths/book after build.sh):
   python scripts/check_pdf.py [path/to/pdftotext] [file.pdf]
 - TOC page numbers match the pages where each chapter / front section really starts
 - every inside page has the "Freebirds Edu Lab" header and footer; covers have none
 - every chapter starts on a right-hand (odd) page
 - no unrendered LaTeX ($ signs) or maths errors in the text
"""
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
PDFTOTEXT = sys.argv[1] if len(sys.argv) > 1 else "pdftotext"
PDF = sys.argv[2] if len(sys.argv) > 2 else "Freebirds_Maths_Class8.pdf"

txt = subprocess.run([PDFTOTEXT, "-layout", "-enc", "UTF-8", PDF, "-"], capture_output=True).stdout.decode("utf-8")
pages = txt.split("\f")
if pages and not pages[-1].strip():
    pages = pages[:-1]
n = len(pages)
fails = 0


def bad(msg):
    global fails
    fails += 1
    print("FAIL:", msg)


# ---- header / footer ----
for i, p in enumerate(pages, 1):
    lines = [l for l in p.split("\n") if l.strip()]
    if i in (1, n):
        if "Freebirds Edu Lab" in (lines[0] if lines else "") and i == 1 and "FREEBIRDS" not in lines[0]:
            bad(f"cover page {i} seems to have a header")
        continue
    if not lines:
        bad(f"page {i} is completely empty (no header/footer)")
        continue
    if lines[0].strip() != "Freebirds Edu Lab":
        bad(f"page {i}: header missing (first line {lines[0].strip()[:40]!r})")
    last = lines[-1].split()
    if " ".join(last[:3]) != "Freebirds Edu Lab" or last[-1] != str(i):
        bad(f"page {i}: footer/page number wrong (last line {lines[-1].strip()[:60]!r})")
print(f"pages: {n}; header/footer checked on pages 2..{n - 1}")

# ---- where things start ----
starts = {}
for i, p in enumerate(pages, 1):
    m = re.search(r"^\s*CHAPTER\s*\n\s*(\d+)\s*\n", p, re.M)
    if m:
        starts[f"ch{int(m.group(1))}"] = i
    if re.search(r"^\s*Preface\s*$", p, re.M) and "Dear student" in p:
        starts["preface"] = i
    if re.search(r"^\s*How to use this book\s*$", p, re.M) and "Every chapter is made" in p:
        starts["how"] = i

# ---- TOC entries ----
toc_page = next(i for i, p in enumerate(pages, 1) if re.search(r"^\s*Contents\s*$", p, re.M))
toc = pages[toc_page - 1]
entries = re.findall(r"^\s*(?:(\d+)\s+)?(.+?)\s*\.{3,}\s*(\d+)\s*$", toc, re.M)
print(f"TOC on page {toc_page}: {len(entries)} entries")
for num, title, pg in entries:
    key = f"ch{num}" if num else ("preface" if title.startswith("Preface") else "how")
    real = starts.get(key)
    status = "ok" if real == int(pg) else "MISMATCH"
    if status != "ok":
        bad(f"TOC {key} says {pg}, actual {real}")
    print(f"  {key:8s} toc {pg:>4s}  actual {real}  {status}  {title[:50]}")
for k, v in starts.items():
    if k.startswith("ch") and v % 2 == 0:
        bad(f"{k} starts on even (left-hand) page {v}")
if len([k for k in starts if k.startswith("ch")]) != 14:
    bad(f"found {len(starts)} starts: {starts}")

# ---- unrendered maths ----
for i, p in enumerate(pages, 1):
    if "maths error" in p:
        bad(f"page {i}: maths error")
    for m in re.finditer(r"\$[^$\n]{1,40}\$|\\(frac|times|sqrt|angle)\b", p):
        bad(f"page {i}: raw LaTeX {m.group(0)[:40]!r}")

print("ALL CHECKS PASSED" if not fails else f"{fails} problem(s)")
