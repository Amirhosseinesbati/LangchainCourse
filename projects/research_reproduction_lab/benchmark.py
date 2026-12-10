"""Small deterministic public-fact fixture, not a reconstruction of any research result."""
import json

DOCS = {
    "hours": "خانه هنر ساعت ۹ باز می شود",
    "loan": "مهلت امانت کتاب ده روز است",
    "reading": "خانه هنر سالن مطالعه دارد",
}
ALIASES = {"بازگشایی":"باز", "امانتداری":"امانت", "مطالعه‌خانه":"سالن"}
CASES = (
    ("بازگشایی هنر","hours"),
    ("امانتداری کتاب","loan"),
    ("مطالعه‌خانه هنر","reading"),
)


def rank(query, *, normalize_aliases):
    tokens = query.split()
    if normalize_aliases:
        tokens = [ALIASES.get(w,w) for w in tokens]
    terms = set(tokens)
    return sorted(DOCS, key=lambda doc: (-len(terms & set(DOCS[doc].split())),doc))


def compare():
    rows = []
    for query,gold in CASES:
        baseline, candidate = [rank(query, normalize_aliases=enabled)[0] == gold
                               for enabled in (False,True)]
        rows.append({"query":query,"gold":gold,"baseline_hit":baseline,"alias_hit":candidate})
    return {"rows":rows,"n":len(rows),
            "baseline_hit_at_1":sum(x["baseline_hit"] for x in rows)/len(rows),
            "alias_hit_at_1":sum(x["alias_hit"] for x in rows)/len(rows)}


if __name__ == "__main__":
    print(json.dumps(compare(),indent=2,ensure_ascii=False))
