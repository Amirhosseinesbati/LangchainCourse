# Owner corrections: physical RTL alignment and direct instructional code

Owner reported that the actual PDF rendered Persian text on the left despite RTL text order, and that RUN_LIVE made beginner examples unnecessarily complicated. Both are acceptance defects.

Changes:
- Renderer uses logical paragraph start with bidi enabled; Persian headings, body and table cells physically right-aligned, code remains LTR. Local LibreOffice reproduction showed right => left and start => right. A rendered-PDF geometry regression test is added to the publishing workflow. All actual PDFs must be regenerated and visually checked after the change.
- All existing 34 notebooks have explicit right-aligned RTL HTML blocks for Persian explanations, preserving code cells as Python. Notebook viewers may sanitize style differently; inspect actual target viewers before acceptance.
- Student-facing API cells are direct SDK calls, with no RUN_LIVE condition and no artificial response. Tags skip-execution and requires-live-model (or requires-network) apply only to external-dependent cells in automated offline validation. Interactive Run All may make paid requests; students must read the cost notice and use their own private .env. Offline CI reports skipped cells as NOT RUN, never as verified live results.
- Source handouts for M03–M05 updated to match direct cells. Reference production code may retain opt-in safety controls.
- Previous CI failures traced to missing teaching dependencies in general unittest job, and M02.07 overwriting size used by solution assertions. Install actual environments and use distinct cache_size variable.

This is a remediation checkpoint, not acceptance. Re-run all gates, inspect refreshed PDF and notebook rendering, verify external model capabilities separately with a private local key. Do not start M06 until foundation acceptance. No credential stored or real request made here.
