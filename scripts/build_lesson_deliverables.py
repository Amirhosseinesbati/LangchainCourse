"""Build real draft handout PDFs and slide PPTX/PDF files from versioned sources.

No network, inference, credentials or automatic publishing. The media workflow
installs the font and rendering tools. Human page-level review remains required.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor
from markdown_it import MarkdownIt
from build_slides import build

FONT = "Vazirmatn"
LATIN = "DejaVu Sans"
MONO = "DejaVu Sans Mono"
BG = "F6F1E8"
INK = "24314B"
TEAL = "2949AC"
ACCENT = "B44C42"
PALE = "E6E9F3"
MUTED = "5C6170"
PARSER = MarkdownIt("commonmark", {"html": False}).enable("table")
INLINE_IDENTIFIER = re.compile(r"((?<![\w./])\.env(?:\.[A-Za-z0-9_-]+)?(?![\w./])|(?<![\w@])@[A-Za-z_]\w*|\b\d{4}-\d{2}-\d{2}\b|\bM\d{2}\.\d{2}\b)")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def xml(parent, tag, **attrs):
    node = OxmlElement("w:" + tag)
    for k, v in attrs.items():
        node.set(qn("w:" + k), str(v))
    parent.append(node)
    return node


def has_persian(text):
    return bool(re.search(r"[\u0600-\u06ff]", text))


def format_run(run, text, *, size=12, bold=False, italic=False, code=False, color=INK):
    rtl = has_persian(text) and not code
    family = MONO if code else FONT if rtl else LATIN
    run.font.name = family
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)
    props = run._element.get_or_add_rPr()
    fonts = props.rFonts
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn("w:" + attr), family)
    xml(props, "rtl", val="1" if rtl else "0")
    xml(props, "szCs", val=int(size * 2))
    if bold:
        xml(props, "bCs")
    if italic:
        xml(props, "iCs")
    xml(props, "lang", val="fa-IR" if rtl else "en-US", bidi="fa-IR")
    return run


def add_text(p, value, **kw):
    if value:
        return format_run(p.add_run(value), value, **kw)


def style_paragraph(p, *, rtl=True, heading=False, code=False):
    props = p._p.get_or_add_pPr()
    xml(props, "bidi", val="1" if rtl else "0")
    # Logical start preserves physical right alignment in RTL on LibreOffice.
    jc = props.get_or_add_jc()
    jc.set(qn("w:val"), "start" if rtl else "left")
    f = p.paragraph_format
    f.space_after = Pt(8 if not code else 4)
    f.line_spacing = 1.42 if not code else 1.16
    f.widow_control = True
    if code:
        f.keep_together = True
    if heading:
        f.keep_with_next = True
        f.space_before = Pt(12)


def render_inline(p, token, *, size=12, bold=False, color=INK):
    emph = False
    strong = bold
    links = []
    for child in token.children or []:
        kind = child.type
        if kind == "text":
            for segment in INLINE_IDENTIFIER.split(child.content):
                if INLINE_IDENTIFIER.fullmatch(segment):
                    # LibreOffice otherwise moves leading punctuation across the identifier.
                    segment = f"\u200e{segment}\u200e"
                add_text(p, segment, size=size, bold=strong, italic=emph, color=color)
            if links:
                links[-1][1] += child.content
        elif kind == "code_inline":
            add_text(p, f"\u200e{child.content}\u200e", size=max(9, size-1), code=True, color=TEAL)
        elif kind in ("softbreak", "hardbreak"):
            p.add_run().add_break() if kind == "hardbreak" else add_text(p, " ", size=size)
        elif kind == "strong_open":
            strong = True
        elif kind == "strong_close":
            strong = bold
        elif kind == "em_open":
            emph = True
        elif kind == "em_close":
            emph = False
        elif kind == "link_open":
            links.append([child.attrGet("href") or "", ""])
        elif kind == "link_close":
            href, label = links.pop()
            if href and href != label:
                add_text(p, " (" + href + ")", size=9, color=MUTED)
        elif kind == "image":
            # Never fetch remote images. Preserve alt and source, require explicit local
            # image rendering before accepting a final handout.
            add_text(p, "[Image: " + child.content + " | " + (child.attrGet("src") or "") + "]", size=10)
        else:
            if child.content:
                add_text(p, child.content, size=size, color=color)


def render_table(doc, tokens):
    rows = []
    row = None
    for token in tokens:
        if token.type == "tr_open":
            row = []
        elif token.type == "inline" and row is not None:
            row.append(token)
        elif token.type == "tr_close":
            rows.append(row)
            row = None
    if not rows:
        raise ValueError("Empty Markdown table")
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = "Table Grid"
    xml(table._tbl.tblPr, "bidiVisual", val="1")
    for r, values in enumerate(rows):
        xml(table.rows[r]._tr.get_or_add_trPr(), "cantSplit")
        if len(values) != len(rows[0]):
            raise ValueError("Ragged Markdown table")
        for c, token in enumerate(values):
            cell = table.cell(r, c)
            p = cell.paragraphs[0]
            style_paragraph(p, rtl=has_persian(token.content))
            render_inline(p, token, size=10, bold=(r == 0))
            if r == 0:
                xml(cell._tc.get_or_add_tcPr(), "shd", fill=PALE)
    xml(table.rows[0]._tr.get_or_add_trPr(), "tblHeader", val="1")


def render_markdown(doc, source, *, reference_section=False):
    tokens = PARSER.parse(source)
    levels = []
    i = 0
    while i < len(tokens):
        token = tokens[i]
        kind = token.type
        if kind in ("bullet_list_open", "ordered_list_open"):
            levels.append({"ordered": kind == "ordered_list_open", "next": int(token.attrGet("start") or 1)})
        elif kind in ("bullet_list_close", "ordered_list_close"):
            levels.pop()
        elif kind == "heading_open":
            level = int(token.tag[1])
            if reference_section:
                level = max(2, level)
            p = doc.add_paragraph()
            style_paragraph(p, rtl=has_persian(tokens[i+1].content), heading=True)
            render_inline(p, tokens[i+1], size=25 if level == 1 else 17 if level == 2 else 14,
                          bold=True, color=INK if level == 1 else TEAL)
            i += 1
        elif kind == "paragraph_open":
            p = doc.add_paragraph()
            rtl = has_persian(tokens[i+1].content)
            style_paragraph(p, rtl=rtl)
            if levels:
                level = levels[-1]
                label = str(level["next"]) + ". " if level["ordered"] else "• "
                level["next"] += 1
                add_text(p, label, size=12, color=TEAL)
                if rtl:
                    p.paragraph_format.right_indent = Mm(4 * len(levels))
                else:
                    p.paragraph_format.left_indent = Mm(4 * len(levels))
            render_inline(p, tokens[i+1])
            i += 1
        elif kind in ("fence", "code_block"):
            p = doc.add_paragraph()
            style_paragraph(p, rtl=False, code=True)
            xml(p._p.get_or_add_pPr(), "shd", fill=PALE)
            add_text(p, token.content.rstrip(), size=10, code=True)
        elif kind == "table_open":
            end = i+1
            while end < len(tokens) and tokens[end].type != "table_close":
                end += 1
            render_table(doc, tokens[i:end+1])
            i = end
        elif kind == "hr":
            p = doc.add_paragraph()
            style_paragraph(p)
            add_text(p, "ــــــــــــــــــــــــ", color=MUTED)
        elif kind in ("heading_close", "paragraph_close", "list_item_open", "list_item_close", "blockquote_open", "blockquote_close"):
            pass
        elif kind == "inline":
            raise ValueError("Unexpected inline token")
        else:
            raise ValueError(f"Unsupported Markdown block: {kind}")
        i += 1


def study_figure(doc, slide):
    """Compact study figure based on the actual diagram/data of the lesson."""
    typ = slide["type"]
    caption = doc.add_paragraph()
    style_paragraph(caption, heading=True)
    add_text(caption, "شکل | " + slide["title"], size=14, bold=True, color=ACCENT)
    if typ == "flow":
        items = slide["items"]
        count = len(items)
        table = doc.add_table(rows=2, cols=2*count-1)
        table.autofit = False
        for i,col in enumerate(table.columns):
            col.width = Mm(160 / (count + .22*(count-1)) * (.22 if i%2 else 1))
        for i,(label,body) in enumerate(items):
            c = 2*(count-1-i)
            for row,content in enumerate((label,body)):
                cell=table.cell(row,c)
                p=cell.paragraphs[0]
                style_paragraph(p, rtl=bool(re.search(r"[\u0600-\u06ff]",content)))
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_after=Pt(4)
                add_text(p,content,size=10,bold=(row==0),color=TEAL if row==0 else INK)
                xml(cell._tc.get_or_add_tcPr(),"shd",fill=PALE)
            if c>0:
                p=table.cell(0,c-1).paragraphs[0]
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                add_text(p,"←",size=14,bold=True,color=ACCENT)
    elif typ == "matrix":
        values=slide["values"]
        table=doc.add_table(rows=len(values),cols=len(values[0]))
        table.style="Table Grid"
        for r,row in enumerate(values):
            for c,value in enumerate(row):
                cell=table.cell(r,c)
                p=cell.paragraphs[0]
                p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                add_text(p,f"{value:.2f}",size=12,bold=True,color=INK)
                tint=max(0,min(1,float(value)))
                shade="".join(f"{round(a+(b-a)*tint):02X}" for a,b in zip((246,241,232),(174,190,235)))
                xml(cell._tc.get_or_add_tcPr(),"shd",fill=shade)
    elif typ == "bars":
        scale=max(slide["values"])
        for label,value in zip(slide["labels"],slide["values"]):
            p=doc.add_paragraph()
            style_paragraph(p,rtl=False)
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.tab_stops.add_tab_stop(Mm(47))
            add_text(p, f"{label}: {value:.4g}\t", size=10, bold=True)
            add_text(p,"█"*round(25*value/scale),size=10,color=TEAL)
    else:
        raise ValueError("Unsupported study figure")
    body=doc.add_paragraph()
    style_paragraph(body)
    add_text(body,slide.get("body",""),size=11,color=MUTED)
    if typ in {"flow","matrix"}:
        for row in table.rows:
            xml(row._tr.get_or_add_trPr(), "cantSplit")
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.keep_with_next = True


def handout(notes, references, unit, out, slides=None):
    doc = Document()
    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(22)
    section.bottom_margin = Mm(21)
    section.left_margin = section.right_margin = Mm(20)
    section.header_distance = section.footer_distance = Mm(9)
    doc.core_properties.title = unit + " — LangchainCourse handout"
    doc.core_properties.author = "LangchainCourse"
    doc.core_properties.subject = "Draft instructional handout"
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(12)
    header = section.header.paragraphs[0]
    style_paragraph(header)
    add_text(header, "مهندسی هوش مصنوعی  /  ", size=10, bold=True, color=TEAL)
    add_text(header, unit, size=9, color=MUTED)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_text(footer, unit + "  |  ", size=9, color=MUTED)
    run = footer.add_run()
    xml(run._r, "fldChar", fldCharType="begin")
    field = xml(run._r, "instrText")
    field.text = " PAGE "
    xml(run._r, "fldChar", fldCharType="end")
    render_markdown(doc, notes.read_text(encoding="utf-8"))
    if slides:
        figures=[s for s in slides["slides"] if s["type"] in {"flow","matrix","bars"}]
        if figures:
            p=doc.add_paragraph()
            style_paragraph(p, heading=True)
            add_text(p,"مرور تصویری",size=17,bold=True,color=TEAL)
            for figure in figures[:2]:
                study_figure(doc,figure)
    render_markdown(doc, references.read_text(encoding="utf-8"), reference_section=True)
    doc.save(out)


def convert_pdfs(documents, tmp, batch_size=20):
    """Bound each LibreOffice process and verify all conversions before staging."""
    for start in range(0, len(documents), batch_size):
        batch = documents[start:start + batch_size]
        profile = (tmp / f"lo-profile-{start}").as_uri()
        subprocess.run(["libreoffice", f"-env:UserInstallation={profile}",
                        "--headless", "--convert-to", "pdf", "--outdir", str(tmp),
                        *map(str, batch)], check=True, timeout=180)
        # LibreOffice can return zero even when it did not write every file.
        missing = [doc.name for doc in batch if not doc.with_suffix(".pdf").is_file()]
        if missing:
            raise RuntimeError(f"LibreOffice did not produce PDFs for: {', '.join(missing)}")


def validate_pdf(path, expected=None, render_dir=None):
    info = subprocess.check_output(["pdfinfo", str(path)], text=True)
    match = re.search(r"^Pages:\s+(\d+)", info, re.M)
    if not match:
        raise ValueError(f"Unreadable PDF: {path.name}")
    pages = int(match.group(1))
    if pages < 1 or (expected is not None and pages != expected):
        raise ValueError(f"Unexpected page count: {path.name}: {pages} vs {expected}")
    fonts = subprocess.check_output(["pdffonts", str(path)], text=True)
    if "vazirmatn" not in fonts.lower():
        raise ValueError(f"Persian font missing in PDF: {path.name}")
    # Render every page to confirm it can be decoded. This is not human visual QA.
    prefix = render_dir / path.stem
    subprocess.run(["pdftoppm", "-r", "48", "-png", str(path), str(prefix)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    images = list(render_dir.glob(path.stem + "-*.png"))
    if len(images) != pages or any(p.stat().st_size == 0 for p in images):
        raise ValueError(f"Page render failed: {path.name}")
    for image in images:
        image.unlink()
    return pages


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="build/published")
    parser.add_argument("--expected-count", type=int)
    parser.add_argument("--module", choices=[f"M{i:02d}" for i in range(1,22)],
                        help="Build just one module without changing the course-wide default")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    out = Path(args.out).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit("Use an empty staging directory")
    out.mkdir(parents=True, exist_ok=True)
    if "vazirmatn" not in subprocess.check_output(["fc-match", "-f", "%{family}", FONT], text=True).lower():
        raise SystemExit("Install Vazirmatn before building")
    pattern = (f"{args.module}-*/{args.module}.*/notes.fa.md" if args.module
               else "M*/M*.*/notes.fa.md")
    units = sorted(p.parent for p in (root/"modules").glob(pattern))
    if not units or (args.expected_count is not None and len(units) != args.expected_count):
        raise SystemExit(f"Unexpected unit count: {len(units)}")
    records = []
    with TemporaryDirectory(prefix="course-media-") as work:
        tmp = Path(work)
        render_dir = tmp/"renders"
        render_dir.mkdir()
        sources = []
        for unit in units:
            uid = unit.name.split("-")[0]
            notes, refs, slides = unit/"notes.fa.md", unit/"references.md", unit/"slides/lecture.json"
            data = json.loads(slides.read_text(encoding="utf-8"))
            if data["id"] != uid:
                raise ValueError(f"Slide ID mismatch: {uid}")
            note_doc = tmp/f"{uid}-notes.docx"
            deck = tmp/f"{uid}-slides.pptx"
            handout(notes, refs, uid, note_doc, slides=data)
            build(data, deck)
            with ZipFile(deck) as archive:
                if archive.testzip() is not None:
                    raise ValueError(f"Corrupt PPTX: {uid}")
            sources.append((unit, uid, notes, refs, slides, note_doc, deck, len(data["slides"])))
        convert_pdfs([p for item in sources for p in (item[5], item[6])], tmp)
        for unit, uid, notes, refs, slides, note_doc, deck, slide_count in sources:
            note_pdf, slide_pdf = note_doc.with_suffix(".pdf"), deck.with_suffix(".pdf")
            note_pages = validate_pdf(note_pdf, render_dir=render_dir)
            slide_pages = validate_pdf(slide_pdf, expected=slide_count, render_dir=render_dir)
            items = {}
            rel = unit.relative_to(root)
            for original, relative in [(note_pdf, rel/"notes.fa.pdf"), (deck, rel/"slides/lecture.pptx"), (slide_pdf, rel/"slides/lecture.pdf")]:
                target = out/relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(original, target)
                items[relative.as_posix()] = {"sha256": sha(target), "bytes": target.stat().st_size}
            records.append({"id":uid,"note_pages":note_pages,"slide_pages":slide_pages,
                            "sources":{p.relative_to(root).as_posix():sha(p) for p in (notes,refs,slides)},
                            "files":items,"qa":"automated page render and font check; human review pending"})
            print(f"PASS {uid}: {note_pages} handout pages, {slide_pages} slides")
    manifest = out/"docs/production/media-manifest.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps({"source_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip(),
                                     "status":"draft","design":"editorial-v4","font":FONT,"units":records},indent=2)+"\n",encoding="utf-8")
    print(f"Built {len(records)*3} real lesson files; {sum(r['note_pages'] for r in records)} handout pages; {sum(r['slide_pages'] for r in records)} slide pages")


if __name__ == "__main__":
    main()
