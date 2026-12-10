# Shared course standards

## Establish scope from the current checkout

Use repository instructions first. Read `docs/curriculum.yaml`, the target README under `modules/`, its linked plans and notebooks, and `docs/glossary.md` before selecting coverage or terminology. Use `docs/standards/content-factory.md` for deliverable scope and paths, and read `lesson-standard.md`, `pedagogy-v3.md` and `course-definition-of-done.md` in the same directory for the applicable requirements. For slides also read `slide-standard.md`. Look for a maintained example and documented build commands on the same checkout.

A chapter-based checkout uses the chapter's `materials/handout.pdf` and `materials/slides.pptx`, with editable handout source nearby. Earlier lesson-based checkouts can use `notes.fa.md`, `notes.fa.pdf` and `slides/lecture.*` in lesson directories. Confirm the standard and established sibling paths before writing. Retain the active layout during revision. If course context is missing, use the supplied brief, label the result as a draft and identify the missing course checks.

## Persian and technical text

Write natural Persian, with Persian ی and ک, standard نیم‌فاصله, and names consistent with the course glossary. Introduce a new concept with its English term on first use when useful. Preserve spelling and case of Python code, identifiers, API names, CLI invocations, paths, URLs, machine-readable numbers and literal output. In mixed lines isolate technical runs with native character direction, HTML `<bdi dir="ltr">` where supported, or a separate LTR block. Give Persian headings, paragraphs, lists, tables and captions true RTL direction and physical right alignment. Code, math, technical axes and commands use independent LTR direction.

## Visual system

Use the active course theme or a compatible nearby artifact. For an unbranded draft, a documented fallback is the course's historical Modern Editorial palette: warm paper `#F6F1E8`, dark ink `#24314B`, cobalt `#2949AC`, pale fill `#E6E9F3` and terracotta `#B44C42` for accents. Use white for printing where suitable. Prefer an available, licensed Persian font such as Vazirmatn and a distinct monospace code font. Verify font substitution in the final output. Use consistent semantic roles, contrast and redundant labels for meaning. For digital text, use WCAG AA contrast as a practical baseline (4.5:1 for normal text and 3:1 for large text). Give instructional figures text equivalents and disclose synthetic data. Use the direction that makes the concept readable while preserving technical axes and semantics.

## Teaching alignment

Give each key outcome a worked example, practice opportunity or observable check. Reuse an example across both media when available. Use concrete and abstract representations together, include retrieval practice and provide feedback. Cite borrowed figures, ideas and quotations. Keep licensed material, credentials and confidential instructor material out of public deliverables. Course acceptance, recording and publishing remain governed by the course's own release gates.

## Design references

- [IES practice guide on instruction and study](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)
- [W3C Arabic and Persian layout requirements](https://www.w3.org/International/alreq/)
- [WCAG contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [Microsoft PowerPoint accessibility guidance](https://support.microsoft.com/en-us/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25)
