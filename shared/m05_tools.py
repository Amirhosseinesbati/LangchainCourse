"""ToolPilot: single-session educational sandbox; no network."""
import json
import sqlite3

READ_TOOLS = {"read_stock", "read_policy"}
WRITE_TOOLS = {"reserve_stock"}
POLICIES = {"returns": "Synthetic policy: returns within 14 days."}
ROLES = {"viewer": READ_TOOLS, "operator": READ_TOOLS | WRITE_TOOLS, "admin": READ_TOOLS | WRITE_TOOLS}


class ProtocolError(ValueError):
    pass


def fail(code):
    return {"ok": False, "error_code": code}


def select_tools(role, intent):
    """Relevance filter, not an authorization boundary."""
    relevant = {"read_stock", "reserve_stock"} if intent == "reserve" else READ_TOOLS
    return sorted(ROLES.get(role, set()) & relevant)


class ToolPilot:
    """Trusted single-session host; approval must never come from the model."""
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript("""
            CREATE TABLE stock(sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL CHECK(quantity >= 0));
            INSERT INTO stock VALUES ('BOOK', 3), ('PEN', 5);
            CREATE TABLE receipts(call_id TEXT PRIMARY KEY, request TEXT NOT NULL, result TEXT NOT NULL);
        """)

    def close(self):
        self.db.close()

    def quantity(self, sku):
        row = self.db.execute("SELECT quantity FROM stock WHERE sku=?", (sku,)).fetchone()
        return row[0] if row else None

    def dispatch(self, role, name, args, call_id, *, approved=False):
        if not isinstance(name, str) or name not in READ_TOOLS | WRITE_TOOLS:
            return fail("unknown_tool")
        if name not in ROLES.get(role, set()):
            return fail("forbidden")
        if not isinstance(call_id, str) or not 1 <= len(call_id) <= 128:
            return fail("invalid_call_id")
        if not isinstance(args, dict):
            return fail("invalid_arguments")
        if name == "read_policy":
            if set(args) != {"document"} or not isinstance(args["document"], str) or args["document"] not in POLICIES:
                return fail("invalid_arguments")
            return {"ok":True,"data":{"document":args["document"],"text":POLICIES[args["document"]]}}
        expected = {"sku","quantity"} if name == "reserve_stock" else {"sku"}
        if set(args) != expected or not isinstance(args["sku"],str) or not 1 <= len(args["sku"]) <= 32:
            return fail("invalid_arguments")
        sku = args["sku"]
        if name == "read_stock":
            amount = self.quantity(sku)
            return fail("not_found") if amount is None else {"ok":True,"data":{"sku":sku,"quantity":amount}}
        q = args["quantity"]
        if type(q) is not int or not 1 <= q <= 100:
            return fail("invalid_arguments")
        if approved is not True:
            return fail("approval_required")
        request = json.dumps([role,name,args],sort_keys=True)
        with self.db:
            old = self.db.execute("SELECT request,result FROM receipts WHERE call_id=?", (call_id,)).fetchone()
            if old:
                return json.loads(old[1]) if old[0] == request else fail("call_conflict")
            updated = self.db.execute("UPDATE stock SET quantity=quantity-? WHERE sku=? AND quantity>=?",(q,sku,q))
            if updated.rowcount != 1:
                return fail("insufficient_stock" if self.quantity(sku) is not None else "not_found")
            result = {"ok":True,"data":{"sku":sku,"reserved":q,"remaining":self.quantity(sku)}}
            self.db.execute("INSERT INTO receipts VALUES (?,?,?)",(call_id,request,json.dumps(result)))
            return result


def run_loop(model,pilot,role,question,*,max_rounds=4,max_calls=8):
    """Scripted model protocol; never accepts approval from model or runs writes."""
    if type(max_rounds) is not int or not 1 <= max_rounds <= 20 or type(max_calls) is not int or not 1 <= max_calls <= 50:
        raise ValueError("invalid limits")
    if not isinstance(question,str) or not 1 <= len(question) <= 2000:
        raise ValueError("invalid question")
    messages = [{"role":"user","content":question}]
    count = 0
    seen = set()
    for _ in range(max_rounds):
        reply = model(messages)
        if not isinstance(reply,dict) or not isinstance(reply.get("calls"),list):
            raise ProtocolError("invalid response")
        calls = reply["calls"]
        if not calls:
            text = reply.get("text")
            if not isinstance(text,str) or not text.strip():
                raise ProtocolError("missing final text")
            return {"status":"completed","text":text,"messages":messages+[{"role":"assistant","content":text}]}
        if count + len(calls) > max_calls:
            return {"status":"call_limit","messages":messages}
        ids = []
        for call in calls:
            if not isinstance(call,dict) or set(call) != {"id","name","args"} or not isinstance(call["id"],str) or not 1 <= len(call["id"]) <= 128:
                raise ProtocolError("invalid call")
            ids.append(call["id"])
        if len(set(ids)) != len(ids) or set(ids) & seen:
            raise ProtocolError("duplicate call IDs")
        seen.update(ids)
        messages.append({"role":"assistant","calls":calls})
        for call in calls:
            result = pilot.dispatch(role,call["name"],call["args"],call["id"])
            messages.append({"role":"tool","tool_call_id":call["id"],"content":json.dumps(result,ensure_ascii=False)})
            count += 1
    return {"status":"round_limit","messages":messages}
