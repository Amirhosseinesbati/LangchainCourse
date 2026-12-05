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

## Typography and M02
Install Vazirmatn regular and bold from the official v33.003 release before building. The renderer now uses this font for Persian, DejaVu Sans for formulas/labels and DejaVu Sans Mono for code. M01 old renders used Noto Sans Arabic; regenerate both M01 and M02. `python scripts/build_module_media.py --module M02 --out build/M02` produces drafts. The media workflow now builds both modules. Verify actual installed/embedded fonts, page count and visual rendering; binary fonts are not in the repo.

## v2 actual lesson files
Install python-docx==1.2.0, python-pptx==1.0.2, markdown-it-py==3.0.0, LibreOffice Writer/Impress, poppler-utils and Vazirmatn. From repo root run `python scripts/build_lesson_deliverables.py --out build/published`. The staging directory contains real note PDFs and slide PPTX/PDFs at the lesson paths and source/hash manifest. The dedicated workflow publishes these draft files to course/full-production-plan only via a fast-forward push. It performs automated PDF decode, page count, font and source hash checks; human page review is required separately. For notebook verification use the isolated-kernel validator, not root-dependent imports.
