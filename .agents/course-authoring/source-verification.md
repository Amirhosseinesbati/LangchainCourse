# Source and version verification

1. Record the repository revision and relevant worktree changes. Use the curriculum, lesson plan and linked notebooks to establish what is taught. Resolve the actual lesson environment from the applicable requirements, lockfile and kernel. Record Python and exact package versions for the material under test, including provider SDK when applicable. Distinguish the course pin from any separately verified upstream release.
2. For every consequential or version-sensitive claim (imports, signatures, defaults, deprecations, model capabilities, output contracts), open the owning official docs and, where needed, the matching tagged source, release notes or exact installed package. Start with [LangChain Python documentation](https://docs.langchain.com/oss/python/langchain/overview), [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview), [Deep Agents documentation](https://docs.langchain.com/oss/python/deepagents/overview), or the owning provider documentation as applicable. A moving docs page or search result alone cannot establish compatibility with a pin. Use the book for conceptual lineage and primary papers for research claims. Give page, chapter, heading or anchor when it helps locate evidence.
3. When current docs and the course pin differ, test against the pin and teach the verified pinned behavior. Label newer material separately and name any migration implication. Leave the course environment intact unless the task authorizes a version change. If official sources cannot be reached, record the gap and qualify or omit unsupported claims.
4. Run relevant examples or their smallest representative checks with the course environment. Prefer local execution, fixtures and tagged offline notebook checks. Follow `docs/standards/live-api-testing.md` and `model-provider.md` for live work. Keep costs and credentials out of authoring checks unless live execution is explicitly authorized. Distinguish local execution, live execution, simulation and planned or unverified behavior.

Keep an evidence row for each material claim or example group. A short Markdown table in the source or QA record is sufficient.

| Claim or example ID | Course revision / Python / package pin | Primary source and checked date | Check and observed result | Status |
| --- | --- | --- | --- | --- |
| [ID] | [revision and version] | [anchor or tag, YYYY-MM-DD] | [command, kernel, or inspection and its result] | [verified offline / verified live / source only / simulated / blocked] |

For a blocked row identify the specific missing evidence and how it affects use. Keep test command, scope and output status reproducible without recording raw secrets, prompts containing private data or private traces.
