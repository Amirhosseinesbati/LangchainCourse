"""Offline AgentOS reference slice: scoped evidence, explicit draft approval."""
from dataclasses import dataclass
import argparse
import json
from typing import TypedDict
from uuid import uuid4

from langgraph.graph import END, START, StateGraph


@dataclass(frozen=True)
class Evidence:
    tenant: str
    question: str
    citation: str
    quote: str


@dataclass(frozen=True)
class Authority:
    tenant: str
    may_draft: bool = False


class State(TypedDict, total=False):
    authority: Authority
    question: str
    mode: str
    approved: bool
    preferred_style: str
    evidence: Evidence | None
    status: str
    quote: str | None
    citation: str | None


FIXTURE = (
    Evidence("studio-a", "hours", "A1", "خانهٔ هنر ساعت ۹ باز می‌شود."),
    Evidence("studio-b", "hours", "B1", "خانهٔ هنر ساعت ۱۰ باز می‌شود."),
)


def build_graph(corpus):
    data = {}
    seen = set()
    for evidence in corpus:
        pair = (evidence.tenant, evidence.question)
        if pair in data or (evidence.tenant, evidence.citation) in seen:
            raise ValueError("ambiguous scoped evidence")
        data[pair] = evidence
        seen.add((evidence.tenant,evidence.citation))

    def retrieve(s):
        return {"evidence":data.get((s["authority"].tenant,s["question"]))}

    def decide(s):
        if s["mode"] == "draft" and not s["authority"].may_draft:
            return dict(status="denied",quote=None,citation=None)
        evidence = s["evidence"]
        if evidence is None:
            return dict(status="abstained",quote=None,citation=None)
        if s["mode"] == "answer":
            status = "answered"
        else:
            status = "draft_only" if s.get("approved") is True else "awaiting_review"
        return dict(status=status,quote=evidence.quote,citation=evidence.citation)

    g = StateGraph(State)
    g.add_node("retrieve",retrieve)
    g.add_node("decide",decide)
    g.add_edge(START,"retrieve")
    g.add_edge("retrieve","decide")
    g.add_edge("decide",END)
    return g.compile()


def handle(graph, authority, *, question, mode="answer", approved=False, preferred_style="plain"):
    """Caller supplies trusted fixture authority/approval; no auth or external write here."""
    if mode not in {"answer","draft"} or not authority.tenant:
        raise ValueError("invalid scope or operation")
    if preferred_style not in {"plain","brief"}:
        raise ValueError("invalid style")
    state = graph.invoke(dict(authority=authority,question=question,mode=mode,
                              approved=approved,preferred_style=preferred_style))
    status = state["status"]
    output = {"status":status,"quote":state["quote"],"citation":state["citation"]}
    audit = {"id":uuid4().hex,"decision":status}
    return output,audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--question",default="hours")
    args = parser.parse_args()
    response,audit = handle(build_graph(FIXTURE),Authority("studio-a"),question=args.question)
    print(json.dumps({"response":response,"audit":audit},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
