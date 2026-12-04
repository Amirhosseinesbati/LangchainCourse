# Pedagogical remediation — 2026-12-04

Owner reported missing note PDFs / slide files and overly short notebooks importing shared implementation. Initial branch had 34 lesson notebooks and zero tracked lesson PDFs or PPTX. This is a material instructional defect, not merely a display issue.

All existing M01–M05 notebooks have been rewritten as standalone v2 drafts (34 notebooks / 617 cells), with visible local implementation, progressive sections, worked examples, failure cases and exercises/solutions. These numbers indicate draft coverage, not finished depth. No internal repository import should remain in lesson notebooks. Projects and reference implementations can retain shared/ independently. AvalAI remains the default for live model calls; only bounded optional cells, disabled by default, using an explicit local .env. No real key used.

Required evidence before resuming M06: isolated Jupyter runs for all 34; real note PDF, slide PPTX and slide PDF in each existing unit; manifest with source hashes; visual and scientific review, richer notebooks where needed; owner review of the revised learning experience. Generated outputs are draft, not authorized for recording. Full course gate unchanged.

Media output paths:
- modules/Mxx-name/Mxx.yy-topic/notes.fa.pdf
- modules/Mxx-name/Mxx.yy-topic/slides/lecture.pptx
- modules/Mxx-name/Mxx.yy-topic/slides/lecture.pdf

A separate publisher workflow creates these draft assets with Vazirmatn, validates fonts and PDF page counts, and uses a non-force push only to the existing course/full-production-plan branch. If repository settings or a concurrent change prevent push, report that failure rather than claim publication. Inspect the actual branch tree and rendered PDFs. No merge or release.
