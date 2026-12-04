# Course media builder

The editable source is slides/lecture.json; generated PPTX contains editable text and shapes. For all six M01 units the local renders were visually reviewed (Python 3.13.5, python-pptx 1.0.2, LibreOffice; Noto Sans Arabic and DejaVu Sans installed). All six remain draft educational content. Install these fonts locally from their legitimate distribution; font files are not included. The media toolchain is separate from the core lock.

Example, from repo root in a separate environment:

```bash
python -m pip install python-pptx==1.0.2
mkdir -p build/slides
python scripts/build_slides.py modules/M01-python-engineering/M01.01-introduction/slides/lecture.json build/slides/M01.01.pptx
libreoffice --headless --convert-to pdf --outdir build/slides build/slides/M01.01.pptx
```

On Windows use PowerShell equivalents or LibreOffice UI for PDF export. Review every page for clipping, RTL, code, diagrams and glyphs; generated does not mean approved. Do not mix the media environment with runtime SDKs unless tested. No font files or copyrighted books in this repository.

## Module-wide export and kernel verification
Use `python scripts/build_module_media.py --module M01 --out build/slides` to render all units and `python scripts/validate_notebooks.py --module M01 --kernel python3` to run actual kernels after installing the separate media/notebook dependencies. The optional GitHub workflow validates and exports artifacts. It does not publish binaries to main or authorize recording. Review artifact files before use.
