"""src/*.md 원고에서 GitHub Pages 용 HTML(site/)과 벨로그 업로드용 md(velog/)를 만든다."""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "docs"
VELOG = ROOT / "velog"
BASE_URL = "https://klcubedutyfree-code.github.io/color-grade-series/"
SERIES_TITLE = "색 단계 숫자 읽기"

ARTICLES = [
    ("01-why-uswds", "프리퀄"),
    ("02-grade-curve", "본편"),
    ("03-krds-vs-uswds", "후속"),
]

FOOTNOTE_REF = re.compile(r"\[(\d+)\](?!\()")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")


def inline(source, footnotes=True):
    """한 줄 안의 강조 · 코드 · 링크 · 각주 표시를 HTML 로 바꾼다."""
    codes = []

    def keep_code(match):
        codes.append(f"<code>{html.escape(match.group(1))}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, source)
    text = html.escape(text, quote=False).replace("\\*", "*")
    text = LINK.sub(lambda match: f"<a href=\"{match.group(2)}\">{match.group(1)}</a>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    if footnotes:
        text = FOOTNOTE_REF.sub(lambda match: f"<sup class=\"ref\"><a href=\"#fn-{match.group(1)}\">[{match.group(1)}]</a></sup>", text)
    return re.sub(r"\x00(\d+)\x00", lambda match: codes[int(match.group(1))], text)


def table(rows):
    cells = [[cell.strip() for cell in row.strip().strip("|").split("|")] for row in rows]
    head, body = cells[0], cells[2:]
    out = ["<div class=\"table\"><table><thead><tr>"]
    out += [f"<th>{inline(cell)}</th>" for cell in head]
    out.append("</tr></thead><tbody>")
    for row in body:
        out.append("<tr>" + "".join(f"<td>{inline(cell)}</td>" for cell in row) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def to_html(markdown):
    """원고가 쓰는 마크다운만 다룬다: 제목 · 문단 · 수식 · 그림 · 표 · 목록."""
    lines = markdown.splitlines()
    out, index, in_notes = [], 0, False
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
        elif line.startswith("# "):
            index += 1
        elif line.startswith("## "):
            title = line[3:].strip()
            in_notes = title == "주석"
            out.append(f"<h2>{html.escape(title)}</h2>")
            index += 1
        elif line.strip() == "$$":
            end = lines.index("$$", index + 1)
            out.append(f"<div class=\"math\">\\[{html.escape(chr(10).join(lines[index + 1:end]))}\\]</div>")
            index = end + 1
        elif line.startswith("!["):
            match = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)
            caption = ""
            if index + 2 < len(lines) and lines[index + 2].startswith("*") and lines[index + 2].endswith("*"):
                caption = f"<figcaption>{inline(lines[index + 2].strip('*'))}</figcaption>"
                index += 2
            out.append(f"<figure><img src=\"{match.group(2)}\" alt=\"{html.escape(match.group(1))}\">{caption}</figure>")
            index += 1
        elif line.startswith("|"):
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                rows.append(lines[index])
                index += 1
            out.append(table(rows))
        elif re.match(r"(\d+\.|-) ", line):
            ordered = line[0].isdigit()
            items = []
            while index < len(lines) and re.match(r"(\d+\.|-) ", lines[index]):
                items.append(re.sub(r"^(\d+\.|-) ", "", lines[index]))
                index += 1
            tag = "ol" if ordered else "ul"
            if in_notes:
                body = "".join(f"<li id=\"fn-{number}\">{inline(item, footnotes=False)}</li>" for number, item in enumerate(items, 1))
                out.append(f"<{tag} class=\"notes\">{body}</{tag}>")
            else:
                out.append(f"<{tag}>" + "".join(f"<li>{inline(item)}</li>" for item in items) + f"</{tag}>")
        else:
            out.append(f"<p>{inline(line)}</p>")
            index += 1
    return "\n".join(out)


PAGE = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" onload="renderMathInElement(document.body)"></script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="series"><a href="index.html">{series}</a></header>
<main>
{body}
</main>
<footer>{footer}</footer>
</body>
</html>
"""


def title_of(markdown):
    return next(line[2:].strip() for line in markdown.splitlines() if line.startswith("# "))


def build():
    VELOG.mkdir(exist_ok=True)
    sources = {name: (ROOT / "src" / f"{name}.md").read_text(encoding="utf-8") for name, _ in ARTICLES}
    titles = {name: title_of(text) for name, text in sources.items()}
    for position, (name, part) in enumerate(ARTICLES):
        markdown = sources[name]
        neighbours = []
        if position > 0:
            before = ARTICLES[position - 1][0]
            neighbours.append(f"<a href=\"{before}.html\">← {html.escape(titles[before])}</a>")
        if position + 1 < len(ARTICLES):
            after = ARTICLES[position + 1][0]
            neighbours.append(f"<a class=\"next\" href=\"{after}.html\">{html.escape(titles[after])} →</a>")
        body = f"<p class=\"part\">{part}</p><h1>{html.escape(titles[name])}</h1>\n{to_html(markdown)}"
        footer = "<nav>" + "".join(neighbours) + "</nav>"
        (SITE / f"{name}.html").write_text(PAGE.format(title=html.escape(titles[name]), series=SERIES_TITLE, body=body, footer=footer), encoding="utf-8")

        velog = re.sub(r"^# .*\n+", "", markdown, count=1)
        velog = re.sub(r"\]\((images/[^)]+)\)", lambda match: f"]({BASE_URL}{match.group(1)})", velog)
        velog = re.sub(r"\]\((\d\d-[a-z-]+\.html)\)", lambda match: f"]({BASE_URL}{match.group(1)})", velog)
        (VELOG / f"{name}.md").write_text(velog, encoding="utf-8")

    items = "".join(
        f"<li><span class=\"part\">{part}</span><a href=\"{name}.html\">{html.escape(titles[name])}</a></li>" for name, part in ARTICLES
    )
    index_body = (
        f"<h1>{SERIES_TITLE}</h1><p>색 단계 0~100과 매직넘버가 어디서 왔고, 무엇으로 정의되며, "
        f"팔레트 도구에 무엇을 가져와야 하는지 세 편으로 정리했습니다.</p><ol class=\"toc\">{items}</ol>"
    )
    (SITE / "index.html").write_text(PAGE.format(title=SERIES_TITLE, series=SERIES_TITLE, body=index_body, footer=""), encoding="utf-8")


if __name__ == "__main__":
    build()
    print("ok")
