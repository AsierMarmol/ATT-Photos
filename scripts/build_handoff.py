"""Build the shared ATT handoff from reviewed Markdown, or check its freshness offline."""

import argparse
import hashlib
import re
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "ATT_Project_Handoff_Context.pdf"

# Public inputs in reading order. Never discover chapters from a contributor's directory.
HANDOFF_SOURCES = (
    "CHANGELOG.md",
    "docs/source/01_Project_Scope.md",
    "docs/source/02_Functional_Requirements_and_Acceptance_Criteria.md",
    "docs/source/03_Feasibility_Assessment.md",
    "docs/source/04_Data_and_Model_Evaluation_Plan.md",
    "docs/source/05_Technical_Requirements.md",
    "docs/source/06_Proposed_Technical_Design.md",
    "docs/source/07_Delivery_Roadmap.md",
    "docs/source/08_Repository_and_Development_Standards.md",
    "docs/source/09_Decision_and_Risk_Register.md",
    "docs/source/10_Validation_and_Acceptance_Plan.md",
    "docs/source/11_Codex_Kickoff_Brief.md",
    "CLAUDE.md",
    "START_CODEX.md",
    "docs/desktop.md",
    "docs/adr/0001-local-desktop.md",
    "docs/research/photo-preferences.md",
    "docs/evidence/desktop-probes.md",
    "README.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "docs/project/github-setup.md",
    "apps/desktop/README.md",
)


def chapters() -> dict[Path, str]:
    """Order the shared sources. Never package private archives or directory contents."""
    documents = {}
    for name in HANDOFF_SOURCES:
        path = ROOT / name
        if not path.is_relative_to(ROOT) or path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or unsafe handoff source: {name}")
        documents[path] = path.read_text(encoding="utf-8")
    return documents


def fingerprint(documents: dict[Path, str]) -> str:
    """Normalize working tree line endings, including those of the generator itself."""
    digest = hashlib.sha256(Path(__file__).read_text(encoding="utf-8").encode())
    for path, content in documents.items():
        digest.update(path.relative_to(ROOT).as_posix().encode() + b"\0" + content.encode() + b"\0")
    return "ATT-source-" + digest.hexdigest()


def current(pdf: Path, signature: str) -> bool:
    """Check the build's input marker without installing a PDF toolkit."""
    content = pdf.read_bytes() if pdf.is_file() else b""
    return (
        content.startswith(b"%PDF-")
        and signature.encode("ascii") in content
        and content.rstrip().endswith(b"%%EOF")
    )


def printable(value: str) -> str:
    return value.translate(
        str.maketrans({"\u2014": "-", "\u2013": "-", "\u2212": "-", "→": "->", "↓": "v"})
    )


def inline(line: str, source: Path, anchors: dict[Path, str]) -> str:
    """Render the subset of inline Markdown used by the handoff."""

    def link(match: re.Match[str]) -> str:
        text, href = match.groups()
        if not href.startswith("https://"):
            anchor = anchors.get((source.parent / href.split("#")[0]).resolve())
            if not anchor:
                return text
            href = "#" + anchor
        return f'<link color="#006B67" href={quoteattr(href)}>{text}</link>'

    line = escape(printable(line))
    line = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, line)
    line = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", line)
    return re.sub(r"\x60([^\x60]+)\x60", r'<font name="Courier-Bold">\1</font>', line)


def proportions(header: list[str], first: str) -> list[float]:
    if len(header) == 2:
        return [0.34, 0.66] if header[0] == "Path" else [0.26, 0.74]
    if len(header) == 5:
        return [0.08, 0.14, 0.30, 0.18, 0.30]
    if header[0] == "ID" and first.startswith(("NFR-", "FR-", "TR-")):
        return [0.105, 0.415, 0.48]
    if len(header) == 3:
        if header[0] in {"Capability", "Candidate", "Milestone", "Package", "Question", "Spike"}:
            return [0.20, 0.41, 0.39]
        return [0.21, 0.54, 0.25] if header[0] != "Risk" else [0.26, 0.18, 0.56]
    return [1 / len(header)] * len(header)


def render(documents: dict[Path, str], signature: str) -> bytes:
    """Typeset in two passes so the contents and internal destinations stay in sync."""
    from reportlab.lib.colors import HexColor
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import (
        BaseDocTemplate,
        CondPageBreak,
        Flowable,
        Frame,
        LongTable,
        PageBreak,
        PageTemplate,
        Paragraph,
        Preformatted,
        Spacer,
    )

    width, height = A4
    margin = 44
    span = width - 2 * margin
    ink, sea, pale = "#142F40", "#006D68", "#EDF6F4"
    log = documents[ROOT / "CHANGELOG.md"]
    release = re.search(r"^## (v[\d.]+) \| (\d{4}-\d\d-\d\d)$", log, re.M)
    if not release:
        raise ValueError("The change log needs a version and date heading")
    version, date = release.groups()
    titles = {}
    anchors = {}
    for i, (path, body) in enumerate(documents.items()):
        h1 = re.search(r"^# (.+)$", body, re.M)
        if not h1:
            raise ValueError(f"Missing title for {path.name}")
        titles[path] = printable(h1[1])
        anchors[path] = f"doc{i}"
    pages = {}

    def style(size: float, leading: float, bold: bool = False, color: str = ink, **kw):
        return ParagraphStyle(
            "ATT",
            fontName="Helvetica-Bold" if bold else "Helvetica",
            fontSize=size,
            leading=leading,
            textColor=HexColor(color),
            allowOrphans=0,
            **kw,
        )

    heading = style(21, 25, True, spaceAfter=12, keepWithNext=True)
    sub = style(13, 16, True, sea, spaceBefore=7, spaceAfter=4)
    minor = style(11, 14, True, spaceBefore=5, spaceAfter=4)
    body = style(10, 13.4, spaceAfter=5)
    bullet = style(10, 13.4, spaceAfter=4, leftIndent=13, bulletIndent=1, bulletColor=HexColor(sea))
    compact_body = style(9.6, 12.2, spaceAfter=4)
    compact_bullet = style(
        9.6, 12.2, spaceAfter=3, leftIndent=13, bulletIndent=1, bulletColor=HexColor(sea)
    )
    code = ParagraphStyle(
        "Code",
        fontName="Courier",
        fontSize=8.2,
        leading=10.4,
        leftIndent=8,
        spaceBefore=3,
        spaceAfter=8,
    )
    label = style(9, 12, True, sea, spaceAfter=5, keepWithNext=True)
    cell = style(9, 11.6)
    key = style(9, 11.6, True)
    th = style(9, 11.6, True, "#FFFFFF")

    class Destination(Flowable):
        def __init__(self, path: Path):
            super().__init__()
            self.path = path

        def draw(self):
            path = self.path
            pages[path] = self.canv.getPageNumber()
            self.canv.bookmarkPage(anchors[path])
            self.canv.addOutlineEntry(titles[path], anchors[path])

    def decorate(c, doc):
        c.saveState()
        c.setFillColor(HexColor(ink))
        c.setFont("Helvetica-Bold", 9)
        c.drawString(margin, height - 33, "ATT   /   PHOTO CLEANER")
        c.setFillColor(HexColor(sea))
        c.drawRightString(
            width - margin, height - 33, f"TEAM HANDOFF    {version}     /     {date}"
        )
        c.setStrokeColor(HexColor("#BDD7D4"))
        for y in (height - 43, 41):
            c.line(margin, y, width - margin, y)
        c.setFont("Helvetica", 8.5)
        c.drawString(margin, 25, "IE University     /     Advanced Tech Track")
        c.drawRightString(width - margin, 25, f"{doc.page:02}")
        if doc.page > 1:
            c.linkAbsolute("", "contents", (margin, 12, margin + 180, 39), thickness=0)
        c.restoreState()

    def contents(c, doc):
        decorate(c, doc)
        c.bookmarkPage("contents")
        c.addOutlineEntry("Team handoff", "contents")
        c.setFillColor(HexColor(ink))
        c.setFont("Helvetica-Bold", 29)
        c.drawString(margin, height - 87, "Intelligent Photo Cleaning")
        c.drawString(margin, height - 118, "& Management")
        c.setFillColor(HexColor(sea))
        c.setFont("Helvetica-Bold", 11)
        c.drawString(
            margin,
            height - 145,
            "Desktop software    /    Local processing    /    User-controlled export",
        )
        c.setFont("Helvetica", 10)
        c.setFillColor(HexColor(ink))
        c.drawString(
            margin,
            height - 167,
            "Start with the change log. Select a chapter to open it. Use the footer to return here.",
        )
        y = height - 206
        step = min(25, (y - 47) / len(documents))
        if step < 14:
            raise ValueError("Split the contents over two pages before adding more chapters")
        for i, path in enumerate(documents):
            top = y - step * i
            if i % 2 == 0:
                c.setFillColor(HexColor(pale))
                c.rect(margin, top - 7, span, step, fill=1, stroke=0)
            c.setFillColor(HexColor(sea))
            c.setFont("Helvetica-Bold", 9)
            tag = path.name[:2] if path.parent.name == "source" else ("LOG" if i == 0 else "REF")
            c.drawString(margin + 9, top, tag)
            c.setFillColor(HexColor(ink))
            c.setFont("Helvetica", 10)
            c.drawString(margin + 49, top, titles[path])
            c.drawRightString(width - margin - 10, top, str(pages.get(path, "")))
            c.linkAbsolute(
                "", anchors[path], (margin, top - 6, width - margin, top + step - 6), thickness=0
            )

    def table(rows, path):
        weights = proportions(rows[0], rows[1][0])
        cells = []
        for i, row in enumerate(rows):
            if len(row) != len(weights):
                raise ValueError(f"Malformed table in {path.name}")
            cells.append(
                [
                    Paragraph(inline(v, path, anchors), th if i == 0 else (key if j == 0 else cell))
                    for j, v in enumerate(row)
                ]
            )
        return LongTable(
            cells,
            colWidths=[w * span for w in weights],
            repeatRows=1,
            spaceAfter=8,
            style=[
                ("BACKGROUND", (0, 0), (-1, 0), HexColor(ink)),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor(pale), HexColor("#FFFFFF")]),
                ("LINEBELOW", (0, 1), (-1, -1), 0.3, HexColor("#CFDEDF")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ],
        )

    def section(path, text):
        compact = path.name.startswith(("01_", "06_", "08_")) or path.name in {
            "desktop.md",
            "CHANGELOG.md",
            "github-setup.md",
        }
        if path.name in {"CLAUDE.md", "START_CODEX.md"}:
            yield CondPageBreak(160)
            yield Spacer(1, 16)
        else:
            yield PageBreak()
        yield Destination(path)
        yield Paragraph(path.relative_to(ROOT).as_posix(), label)
        yield Paragraph(escape(titles[path]), heading)
        lines = iter(text.splitlines())
        for line in lines:
            line = line.strip()
            if not line or line.startswith(("<!--", "# ")):
                continue
            if line.startswith("```"):
                block = []
                for item in lines:
                    if item.startswith("```"):
                        break
                    block.append(printable(item))
                yield Preformatted("\n".join(block), code, maxLineLength=96)
            elif line.startswith("|"):
                rows = [line]
                for item in lines:
                    if not item.strip():
                        break
                    if not item.startswith("|"):
                        raise ValueError(f"Add an empty line after a table in {path.name}")
                    rows.append(item.strip())
                yield table(
                    [
                        [v.strip() for v in row.strip("|").split("|")]
                        for row in [rows[0], *rows[2:]]
                    ],
                    path,
                )
            elif line.startswith("##"):
                yield CondPageBreak(128 if path.name.startswith(("02_", "03_", "10_")) else 65)
                yield Paragraph(
                    inline(line.lstrip("# "), path, anchors),
                    minor if line.startswith("###") else sub,
                )
            elif line.startswith("- "):
                yield Paragraph(
                    inline(line[2:], path, anchors),
                    compact_bullet if compact else bullet,
                    bulletText="•",
                )
            else:
                yield Paragraph(
                    inline(line.removeprefix("> "), path, anchors),
                    compact_body if compact else body,
                )

    for _ in range(2):
        output = BytesIO()
        doc = BaseDocTemplate(
            output,
            pagesize=A4,
            title="ATT Photo Cleaner - Team handoff " + version,
            author="ATT Photo Cleaner",
            subject=signature,
            invariant=1,
        )
        frame = Frame(
            margin,
            54,
            span,
            height - 114,
            topPadding=0,
            bottomPadding=0,
            leftPadding=0,
            rightPadding=0,
        )
        doc.addPageTemplates(
            [
                PageTemplate("cover", [frame], onPage=contents, autoNextPageTemplate="chapter"),
                PageTemplate("chapter", [frame], onPage=decorate),
            ]
        )
        story = [Spacer(1, 1)]
        for path, text in documents.items():
            story.extend(section(path, text))
        doc.build(story)
    return output.getvalue()


def main() -> int:
    """Regenerate the public binder, or verify its source marker without dependencies."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check", action="store_true", help="Fail if the handoff is missing or stale"
    )
    mode.add_argument("--preview", action="store_true", help="Build a review copy in .cache")
    args = parser.parse_args()
    documents = chapters()
    signature = fingerprint(documents)
    if args.check:
        if not current(PDF, signature):
            print("Handoff is missing or out of date. Follow docs/desktop.md to rebuild it.")
            return 1
        print(f"Handoff matches all {len(documents)} Markdown sources and the generator.")
        return 0
    target = ROOT / ".cache" / PDF.name if args.preview else PDF
    if target.resolve() != target:
        raise ValueError("Unexpected handoff output link")
    target.parent.mkdir(exist_ok=True)
    data = render(documents, signature)
    if signature.encode("ascii") not in data:
        raise ValueError("Missing version marker")
    target.write_bytes(data)
    print(f"Built {target.relative_to(ROOT)} from {len(documents)} Markdown sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
