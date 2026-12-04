"""Run an offline MemoryMate demo and deterministic labelled retrieval checks."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from .store import Scope, PreferenceStore


def run_demo(path):
    store=PreferenceStore(path)
    a,b=Scope("local","a"),Scope("local","b")
    store.remember(a,"language","fa",expected=0,source="turn-1",confirmed=True)
    b_pref=store.remember(b,"language","ar",expected=0,source="turn-2",confirmed=True)
    current=store.remember(a,"language","en",expected=1,source="turn-3",confirmed=True)
    labelled=[(a,["language"],{"language":"en"}),(b,["language"],{"language":"ar"}),
              (a,["tone"],{}),(Scope("separate","a"),["language"],{})]
    trace=[]
    recent_turns_baseline={}
    for scope,keys,want in labelled:
        got=store.context(scope,keys,40)
        trace.append({"scope":scope.user,"requested":keys,"expected":want,"observed":got,
                      "recent_turns_only":recent_turns_baseline})
    store.forget(a,"language",expected=current.revision)
    assert store.get(a,"language") is None
    assert PreferenceStore(path).get(b,"language")==b_pref
    return {"cases":trace,"correct":sum(x["expected"]==x["observed"] for x in trace),
            "baseline_correct":sum(x["expected"]==x["recent_turns_only"] for x in trace),
            "total":len(trace),"forgotten":{"context":store.context(a,["language"],40)}}


if __name__=="__main__":
    with TemporaryDirectory() as work:
        result=run_demo(Path(work)/"preferences.db")
        assert result["total"]==result["correct"] and not result["forgotten"]["context"]
        print(json.dumps(result,ensure_ascii=False,indent=2))
