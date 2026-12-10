"""Small teaching corpus and LangGraph fan-out plus single-worker baseline."""
from typing import Annotated, Literal, TypedDict
import json
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

Scope = Literal["quality", "cost"]
CORPUS: dict[Scope, dict[str, tuple[str, str]]] = {
    "quality": {"overlap": ("Q1", "Overlap can preserve evidence split across chunks.")},
    "cost": {"overlap": ("C1", "Overlap may duplicate text and increase indexing tokens."),
             "cache": ("C2", "A cache can avoid duplicate embedding computations.")},
}
CASES = (
    {"question":"overlap","scopes":["quality","cost"],"gold":{"Q1","C1"}},
    {"question":"cache","scopes":["cost"],"gold":{"C2"}},
    {"question":"unknown","scopes":["quality","cost"],"gold":set()},
)


class Hit(TypedDict):
    scope: Scope
    source: str
    quote: str


def combine(previous: list[Hit], updated: list[Hit]) -> list[Hit]:
    by_id = {}
    for hit in previous + updated:
        existing = by_id.setdefault(hit["source"], hit)
        if existing != hit:
            raise ValueError(f"Conflicting source id: {hit['source']}")
    return sorted(by_id.values(), key=lambda row: row["source"])


class Run(TypedDict, total=False):
    question: str
    scopes: list[Scope]
    requested: Annotated[list[str], lambda a, b: sorted(set(a+b))]
    hits: Annotated[list[Hit], combine]
    summary: str


class Work(TypedDict):
    question: str
    scope: Scope


def locate(work: Work) -> dict:
    match = CORPUS[work["scope"]].get(work["question"])
    hits = [] if match is None else [
        {"scope":work["scope"], "source":match[0], "quote":match[1]},
    ]
    return {"hits":hits, "requested":[work["scope"]]}


def dispatch(state: Run):
    scopes = list(dict.fromkeys(state["scopes"]))
    if not scopes:
        return "summarize"
    return [Send("locate", {"question":state["question"],"scope":scope}) for scope in scopes]


def summarize(state: Run) -> dict:
    return {"summary":" ".join(f'{r["quote"]} [{r["source"]}]' for r in state["hits"])
            or "No evidence in the selected scopes."}


def build():
    graph = StateGraph(Run)
    graph.add_node("locate", locate)
    graph.add_node("summarize", summarize)
    graph.add_conditional_edges(START, dispatch, ["locate","summarize"])
    graph.add_edge("locate","summarize")
    graph.add_edge("summarize",END)
    return graph.compile()


def single_equal_budget(question: str, scopes: list[Scope]) -> Run:
    """One sequential coordinator with access to the same sources and budget."""
    state: Run = {"requested": [], "hits": []}
    for scope in dict.fromkeys(scopes):
        observed = locate({"question": question, "scope": scope})
        state["requested"].append(scope)
        state["hits"] = combine(state["hits"], observed["hits"])
    return state | summarize(state)


def report() -> dict:
    engine = build()
    results = {}
    for mode in ("single_worker","single_equal_budget","fan_out","without_quality","without_cost"):
        rows = []
        for example in CASES:
            scopes = example["scopes"]
            if mode == "single_worker":
                selected = scopes[:1]
            elif mode.startswith("without_"):
                selected = [scope for scope in scopes if scope != mode.removeprefix("without_")]
            else:
                selected = scopes
            if mode == "single_equal_budget":
                result = single_equal_budget(example["question"], selected)
            else:
                result = engine.invoke({"question":example["question"],"scopes":selected})
            found = {row["source"] for row in result["hits"]}
            rows.append({"question":example["question"],"exact_sources": found == example["gold"],
                         "sources":sorted(found),"lookups":len(result["requested"]),
                         "summary":result["summary"]})
        results[mode]=rows
    return results


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
