"""Guard the actual Word-to-PDF paragraph alignment, not just text direction."""
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]

@unittest.skipUnless(all(importlib.util.find_spec(m) for m in ("docx", "pptx", "markdown_it")), "Requires the media dependencies")
class HandoutDirectionTests(unittest.TestCase):
    def test_reference_urls_keep_their_ltr_paragraph(self):
        from docx import Document
        from docx.oxml.ns import qn

        scripts = Path(__file__).resolve().parents[1] / "scripts"
        with patch.object(sys, "path", [str(scripts), *sys.path]):
            from build_lesson_deliverables import render_markdown

        doc = Document()
        render_markdown(doc, "## منابع\n\n- https://docs.python.org/3.12/tutorial/", reference_section=True)
        heading, url = doc.paragraphs
        self.assertEqual(heading._p.pPr.find(qn("w:bidi")).get(qn("w:val")), "1")
        self.assertEqual(url._p.pPr.find(qn("w:bidi")).get(qn("w:val")), "0")
        self.assertEqual(url.text, "• https://docs.python.org/3.12/tutorial/")


@unittest.skipUnless(shutil.which("libreoffice") and shutil.which("pdftotext") and all(importlib.util.find_spec(m) for m in ("docx","pptx","markdown_it")), "Run in the media rendering environment")
class RightAlignmentTests(unittest.TestCase):
    def test_persian_heading_and_prose_start_at_right_margin(self):
        sys.path.insert(0,str(ROOT/"scripts"))
        try:
            from build_lesson_deliverables import style_paragraph, add_text
            from docx import Document
            from docx.shared import Mm
            from docx.oxml.ns import qn
            with tempfile.TemporaryDirectory() as work:
                tmp=Path(work)
                doc=Document()
                sec=doc.sections[0]
                sec.page_width=Mm(210)
                sec.left_margin=sec.right_margin=Mm(20)
                for heading in (True,False):
                    p=doc.add_paragraph()
                    style_paragraph(p,heading=heading)
                    add_text(p,"آزمایش راست‌چین فارسی",size=16)
                    self.assertEqual(p._p.pPr.jc.get(qn("w:val")),"start")
                p=doc.add_paragraph()
                style_paragraph(p,rtl=False,code=True)
                add_text(p,"print(123)",code=True,size=12)
                doc.save(tmp/"alignment.docx")
                subprocess.run(["libreoffice",f"-env:UserInstallation={(tmp/'profile').as_uri()}","--headless","--convert-to","pdf","--outdir",str(tmp),str(tmp/"alignment.docx")],check=True,capture_output=True)
                subprocess.run(["pdftotext","-bbox-layout",str(tmp/"alignment.pdf"),str(tmp/"bbox.xml")],check=True)
                lines=ET.parse(tmp/"bbox.xml").findall(".//{*}line")
                self.assertEqual(len(lines),3)
                for line in lines[:2]:
                    self.assertGreater(float(line.attrib["xMin"]),300)
                    self.assertAlmostEqual(float(line.attrib["xMax"]),538.6,delta=12)
                self.assertAlmostEqual(float(lines[2].attrib["xMin"]),56.7,delta=12)
        finally:
            sys.path.pop(0)
