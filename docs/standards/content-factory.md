# Educational content factory v2

The owner identified three critical deficiencies: notes were Markdown only, slide binaries were absent from the lesson directories, and notebooks delegated the actual learning code to shared/. Stop expansion beyond M05 until remediation of existing 34 units is reviewed.

## Required student-facing files for every unit
- notes.fa.pdf — actual readable Persian handout (Vazirmatn, RTL, page numbers, sources); notes.fa.md is an authoring source, not a substitute.
- slides/lecture.pptx — actual editable presentation; slides/lecture.pdf — actual PDF presentation. slides/lecture.json is a regeneration source, not a substitute.
- notebooks/lab.ipynb — independently runnable teaching notebook(s), with definitions, examples, datasets, experiments and exercises inside the file.
- exercises.md, solutions.md, references.md and README with direct links; teaching plan and instructor material kept as appropriate.
- For advanced projects: project code, tests, datasets and reproducible setup distinct from instructional notebooks.

Write original Persian content using reviewed book passages and current primary sources; distinguish retrieved excerpts from full review. Each deliverable must be available as a tracked file in its unit directory, not solely as a transient GitHub Actions artifact. Keep editable sources for updates. The media builder renders PDFs and slides, validates page counts and font presence, writes a source/hash manifest, and publishes draft binaries only to the development branch. Human visual inspection is still required. Use meaningful diagrams and worked numerical examples; do not inflate page counts.

Before accepting a unit: independent kernel execution, source check, detailed educational review, visual review of each exported page, and document version evidence. CI failures block acceptance. Repeated local teaching code is permitted. Reuse shared code only in projects or reference implementations, not to hide key learning steps. No recording before global instructor review and content freeze.
