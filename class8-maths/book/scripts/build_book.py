"""Assemble the book: front matter + all chapters + back cover -> book/book.html.

Run from class8-maths/book (build.sh does this):   python scripts/build_book.py
The chapter files are read only; their content is not changed. This script only
adds print markup around it:
  * <card ...> ... </card>         -> styled box with a coloured type label
  * "# Chapter N: Title"           -> chapter opener (new right-hand page)
  * image + "*Figure ...*" caption -> centred figure
  * "> **Exam tip:** ..."          -> coloured callout box
Then pandoc converts markdown -> HTML and scripts/math2svg.cjs turns LaTeX into SVG.
"""
import glob
import html
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
BOOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(BOOK)                      # class8-maths
CHAPTERS = os.path.join(ROOT, "chapters")
FRONT = os.path.join(BOOK, "frontmatter")
BUILD = os.path.join(BOOK, "build")

CHIP = {
    "concept": "Concept",
    "theorem": "Property / Theorem",
    "example": "Worked example",
    "exercise": "Exercise",
    "solution": "Solutions",
    "summary": "Chapter summary",
}
CARD_RE = re.compile(r'^<card id="([^"]+)" type="([a-z]+)" topic="([^"]*)" difficulty="(\d)">\s*$')
CHAPTER_RE = re.compile(r"^# Chapter (\d+): (.+?)\s*$")
IMAGE_RE = re.compile(r"^!\[[^\]]*\]\([^)]+\)\s*$")


def find_pandoc():
    p = shutil.which("pandoc")
    if p:
        return p
    try:
        import pypandoc
        return pypandoc.get_pandoc_path()
    except Exception:
        sys.exit("pandoc not found: pip install pypandoc_binary")


def chapter_files():
    """Core chapters only (chNN-*.md), in order. Optional extras would be named differently."""
    files = sorted(glob.glob(os.path.join(CHAPTERS, "ch[0-9][0-9]-*.md")))
    return files


INLINE_MATH_RE = re.compile(r"\$([^$\n]+?)\$")


def tidy_math(line, stats):
    """Pandoc ignores inline maths whose $ has a space just inside it ("$6 - 5 = $").
    Trim those spaces (display maths and the text itself are untouched)."""
    if "$$" in line:
        return line

    def fix(m):
        inner = m.group(1)
        if inner != inner.strip():
            stats["math_spaces_trimmed"] = stats.get("math_spaces_trimmed", 0) + 1
        return "$" + inner.strip() + "$"
    return INLINE_MATH_RE.sub(fix, line)


def convert_chapter(text, stats):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines = text.split("\n")
    out = []
    i = 0
    title = None
    num = None
    in_card = False
    while i < len(lines):
        ln = lines[i]
        m = CHAPTER_RE.match(ln)
        if m:
            num, title = int(m.group(1)), m.group(2)
            out += ["", f'<div class="chapter-opener" id="chapter-{num}">'
                        f'<p class="ch-label">Chapter</p><p class="ch-num">{num}</p>'
                        f'<h1 class="ch-title">{html.escape(title)}</h1></div>', ""]
            i += 1
            continue
        m = CARD_RE.match(ln)
        if m:
            cid, ctype, topic, diff = m.groups()
            assert ctype in CHIP, f"unknown card type {ctype} in {cid}"
            assert not in_card, f"nested card at {cid}"
            in_card = True
            stats[ctype] = stats.get(ctype, 0) + 1
            out += ["", f":::: {{.card .card-{ctype} #{cid}}}", "",
                    f'<p class="card-head"><span class="chip">{CHIP[ctype]}</span>'
                    f'<span class="lvl">Level {diff}</span></p>', ""]
            i += 1
            continue
        if ln.strip() == "</card>":
            assert in_card, "closing card without opening"
            in_card = False
            out += ["", "::::", ""]
            i += 1
            continue
        if IMAGE_RE.match(ln):
            block = [ln]
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            if j < len(lines) and lines[j].startswith("*Figure"):
                block += ["", tidy_math(lines[j], stats)]
                i = j + 1
            else:
                i += 1
            stats["figures"] = stats.get("figures", 0) + 1
            out += ["", "::: figure", *block, ":::", ""]
            continue
        if ln.startswith(">"):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(tidy_math(re.sub(r"^> ?", "", lines[i]), stats))
                i += 1
            first = block[0]
            kind = "tip" if "Exam tip" in first else "mistake" if "Common mistake" in first else "note"
            stats["callouts"] = stats.get("callouts", 0) + 1
            out += ["", f"::: {{.callout .{kind}}}", *block, ":::", ""]
            continue
        out.append(tidy_math(ln, stats))
        i += 1
    assert not in_card, "unclosed card"
    assert title, "no chapter title"
    return num, title, "\n".join(out)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def toc_html(chapters):
    items = ['<ul class="toc">',
             '<li class="toc-front"><a href="#preface"><span class="toc-title">Preface</span></a></li>',
             '<li class="toc-front"><a href="#how-to-use"><span class="toc-title">How to use this book</span></a></li>']
    for num, title in chapters:
        items.append(f'<li class="toc-ch"><a href="#chapter-{num}"><span class="toc-num">{num}</span>'
                     f'<span class="toc-title">{html.escape(title)}</span></a></li>')
    items.append("</ul>")
    return "\n".join(items)


def main():
    os.makedirs(BUILD, exist_ok=True)
    stats = {}
    chapters = []
    bodies = []
    for f in chapter_files():
        num, title, body = convert_chapter(read(f), stats)
        chapters.append((num, title))
        bodies.append(body)
    nums = [n for n, _ in chapters]
    assert nums == list(range(1, len(nums) + 1)), f"chapter numbers not sequential: {nums}"

    parts = []
    for f in sorted(glob.glob(os.path.join(FRONT, "*.md"))):
        name = os.path.splitext(os.path.basename(f))[0]          # e.g. 03-preface
        slug = name.split("-", 1)[1]
        txt = read(f)
        if slug == "contents":
            txt = re.sub(r"<!-- TOC:.*?-->", toc_html(chapters), txt, flags=re.S)
        txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)       # drop notes such as the DRAFT marker
        if slug == "cover":
            parts.append(txt.strip())
        else:
            parts.append(f"::::: {{.front .front-{slug}}}\n\n{txt.strip()}\n\n:::::")
    parts += bodies
    parts.append('<div class="cover-page back-cover"><img class="cover-img" src="assets/back-cover.svg" '
                 'alt="Back cover: a short description of the book, about the author, and Freebirds Edu Lab."></div>')
    md = "\n\n".join(parts) + "\n"
    md_path = os.path.join(BUILD, "book.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)

    raw = os.path.join(BUILD, "book_raw.html")
    subprocess.run([find_pandoc(), md_path, "-f", "markdown-implicit_figures+lists_without_preceding_blankline", "-t", "html5",
                    "--mathjax", "-s", "--template", os.path.join(BOOK, "template.html"),
                    "--metadata", "pagetitle=Class 8 Mathematics", "--wrap=none", "-o", raw],
                   check=True)
    out = os.path.join(BOOK, "book.html")
    subprocess.run(["node", os.path.join(BOOK, "scripts", "math2svg.cjs"), raw, out], check=True)

    print("chapters:", len(chapters), "| cards:", {k: v for k, v in stats.items() if k in CHIP},
          "| figures:", stats.get("figures", 0), "| callouts:", stats.get("callouts", 0),
          "| inline maths with stray spaces fixed:", stats.get("math_spaces_trimmed", 0))


if __name__ == "__main__":
    main()
