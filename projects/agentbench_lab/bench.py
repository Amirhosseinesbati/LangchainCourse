"""A deterministic architecture benchmark, not an LLM quality comparison."""
from dataclasses import dataclass
import json

CASES = {"hello":"سلام", "refund":"هفت روز", "shipping":"سه روز", "unknown":"abstain"}
POLICY = {"refund":"هفت روز", "shipping":"سه روز"}
ARCHITECTURES = ("direct","tool_first","bounded")


@dataclass(frozen=True)
class Result:
    answer: str
    reason: str
    tools: tuple[str,...] = ()


def run_case(architecture, case, *, limit=2):
    if type(limit) is not int or limit<0:
        raise ValueError("tool budget must be a nonnegative integer")
    if architecture not in ARCHITECTURES or case not in CASES:
        raise ValueError("unknown architecture or fixture")
    # The direct baseline has no policy evidence and deliberately makes no guess.
    if architecture=="direct":
        return Result("سلام","greeting") if case=="hello" else Result("no-context","no_tool")
    if architecture=="bounded" and case=="hello":
        return Result("سلام","greeting")
    if not limit:
        return Result("abstain","budget")
    result=POLICY.get(case)
    if case=="hello":
        return Result("سلام","greeting",("lookup",))
    if result is None:
        return Result("abstain","no_evidence",("lookup",))
    return Result(result,"evidence",("lookup",))


def compare(limit=2):
    rows={}
    for architecture in ARCHITECTURES:
        trace={case:run_case(architecture,case,limit=limit) for case in CASES}
        rows[architecture]={
            "total":len(CASES),
            "correct":sum(trace[k].answer==value for k,value in CASES.items()),
            "tool_calls":sum(len(r.tools) for r in trace.values()),
            "budget_stops":sum(r.reason=="budget" for r in trace.values()),
        }
    return rows


if __name__=="__main__":
    print(json.dumps(compare(),indent=2,ensure_ascii=False))
