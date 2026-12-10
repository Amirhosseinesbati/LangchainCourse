# Project briefs v0.2 — planning drafts

All projects use Python, synthetic or appropriately licensed data, documented environment and baseline. No live credentials in repository. Acceptance thresholds below are suggested for teaching fixtures, not production promises. Each project must eventually include README, architecture, starter/solution, tests, evaluation results, costs and limitations.

| ID | Project / modules | MVP and data | Baseline | Acceptance evidence |
|---|---|---|---|---|
| P01 | Structura AI / M01–04 | Extract typed fields from 30 synthetic invoices/resumes | Regex and direct prompt | Schema valid on all accepted outputs; report field F1 and rejection cases |
| P02 | ToolPilot / M05 | Task management on local SQLite, read/write distinction | Deterministic CLI | No unauthorized write; bounded steps; duplicate action test |
| P03 | Persian Knowledge Engine / M06–07 | Bilingual corpus with document/page IDs and labeled queries | BM25 and dense 2-step | Recall@K, MRR, groundedness, citation checks and abstain cases |
| P04 | WorkflowOS / M08 | Approval workflow with persistent state | Linear state machine | Resume after restart, isolation, no repeated effect |
| P05 | MemoryMate / M09 | Synthetic preferences and correction/deletion | Recent messages only | Recall and relevance; no cross-user leakage; deletion tests |
| P06 | AgentBench Lab / M10–11 | Same bounded tasks across agent patterns | Single direct model and deterministic workflow | Success, steps, cost, latency and termination |
| P07 | ResearchTeam AI / M12 | Research from licensed corpus, worker contracts | Single agent | Citation validity, ablation and coordination overhead |
| P08 | DeepResearch Engine / M13–14 | Multi-stage report in sandbox with local MCP | Single retrieval workflow | Provenance, tool permissions, task budget and failure recovery |
| P09 | AgentOps Studio / M15–19 | Local evaluation dashboard and deployable service | Static metrics report | Regression, trace, tenant isolation, restore and load-test evidence |
| P10 | Research Reproduction / M20 | Small-scale reproduction of one selected paper | Published or justified simplified baseline | Reproducible protocol, uncertainty, limitations and negative results |

## Optional projects
Each has a distinct scope and suggested acceptance evidence; specifications remain drafts.

| ID | Scenario | Evidence |
|---|---|---|
| O01 | Structured content generator | schema and style rubric |
| O02 | Customer feedback classifier | held-out confusion matrix |
| O03 | Regulations assistant | citation and abstention on licensed sources |
| O04 | Multimodal document retrieval | retrieval recall by modality |
| O05 | Approval workflow | reject/approve/resume tests |
| O06 | Travel planner using fixtures | constraint satisfaction and no invented bookings |
| O07 | Personal tutor | learning progress and memory relevance |
| O08 | Personal knowledge assistant | deletion and source trace |
| O09 | Data analysis agent | numerical accuracy on fixed dataset |
| O10 | Technical documentation agent | source fidelity and version match |
| O11 | Software engineering team | sandbox task tests and baseline |
| O12 | Market analysis team | source provenance and uncertainty |
| O13 | Coding agent | sandbox patch and test evidence |
| O14 | Browser research agent | controlled website and trace |
| O15 | Database MCP service | read-only permissions and schema |
| O16 | Project management integration | fixture updates and approval |
| O17 | Customer support product | resolution and escalation metrics |
| O18 | Organizational automation | idempotency and audit log |
| O19 | RAPTOR reproduction | retrieval baseline and cost |
| O20 | Planning comparison | task success and bounded compute |

## Capstone M21 — AgentOS
MVP: authenticated local platform that answers questions over a permitted corpus, runs a permissioned tool workflow, persists state, and exposes evaluation and traces. Add multi-agent or Deep Agents only where measurable benefit outweighs complexity. Deliver PRD, ADRs, threat model, architecture, runnable deployment, dataset manifest, evaluation report, test results, backup/restore demonstration. No real user data, uncontrolled browser actions or costly live calls required. Final quantitative gates set after baseline evaluation.
