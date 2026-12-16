"""Offline tests against the notebook itself. Run from the repository root."""
import ast
import contextlib
import io
import json
import unittest
from copy import deepcopy
from datetime import date
from pathlib import Path
from unittest.mock import patch

from langchain_core.messages import AIMessage
from pydantic import ValidationError

# Only execute declarations in cells that also run external operations.
book = json.loads(Path("ferncastle_support.ipynb").read_text(encoding="utf-8"))
code = ["".join(c["source"]) for c in book["cells"] if c["cell_type"]=="code"]
ns = {"__name__": "ferncastle_offline"}
import sys
import types
module = types.ModuleType(ns["__name__"])
sys.modules[module.__name__] = module
ns = vars(module)
for index, source in enumerate(code[1:8],1):
    tree = ast.parse(source)
    if index in (3,6):
        tree.body = [node for node in tree.body if isinstance(node,ast.FunctionDef)]
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(tree, f"cell{index}", "exec"), ns)

CUSTOMER = "C-900"
ORDER = "FC-90000"
ROWS = [dict(order_id=ORDER,line_no=n,quantity=qty,unit_price=price,current_price="10",
             delivery_fee="42",assembly_fee="0",category="desks",name="Oak desk",
             delivered_date=date(2028,2,27),order_date=date(2028,2,20),delivery_slot=date(2028,2,27),
             clearance=False,made_to_order=False,club_member=True,status="dispatched",note_present=True)
        for n,qty,price in [(1,2,"34.50"),(2,1,"5.00"),(3,1,"80")]]
PASSAGES = {"1.3":"Timing", "20":"Desk 12 days 10%\nCollection $7.50. The next day. Trial 21-night."}

class Fixture:
    customer = CUSTOMER
    def fetch(self,sql,*args):
        if sql==ns["SEARCH_SQL"]:
            return [deepcopy(ns["chunks"]["1.1"])]
        if sql==ns["READ_SQL"]:
            return [deepcopy(ns["chunks"][s]) for s in args[1]]
        assert args[0]==CUSTOMER
        if sql==ns["DETAIL_SQL"]:
            return deepcopy(ROWS) if args[1]==ORDER else []
        assert sql==ns["LIST_SQL"]
        return [dict(order_id=ORDER,items=["Oak desk"],status="dispatched",order_date="2028-02-20")]

class Script:
    def __init__(self,*steps):
        self.steps=iter(steps)
    def bind_tools(self,*a,**kw):
        return self
    def invoke(self,messages):
        return next(self.steps)

class Regressions(unittest.TestCase):
    def setUp(self):
        self.log=[]
        self.rows={f"{ORDER}:{r['line_no']}":r for r in ROWS}
        self.items=[ns["Allocation"](row=k,action=a,section="20",rate=rate)
                    for k,a,rate in zip(self.rows,["credit","credit","exclude"],["20:10%",None,None])]
        self.tools={t.name:t for t in ns["build_tools"](Fixture(),self.log)}
        self.tools["get_order"].invoke({"order_id":ORDER})
        self.tools["read_sections"].invoke({"section_ids":["1.3"]})

    def test_refund_accounting(self):
        calc=ns["settle"](self.items,self.rows,PASSAGES,False,False,"20:$7.50")
        self.assertEqual((calc["original_total"],calc["merchandise_credit"],calc["line_deductions"],
                          calc["shared_fee"],calc["usd"]),("196.00","74.00","6.90","7.50","59.60"))
        self.assertEqual(calc["parts"][-1]["net"],"0.00")
        self.assertEqual(ns["settle"](self.items,self.rows,PASSAGES,True,False,None)["usd"],"109.10")

    def test_missing_duplicate_and_unsupported_operands(self):
        for items in [self.items[:-1],self.items+self.items[:1],
                      [self.items[0].model_copy(update={"rate":"20:99%"})]+self.items[1:]]:
            with self.assertRaises(ns["EvidenceIssue"]):
                ns["settle"](items,self.rows,PASSAGES,False,False,None)
        with self.assertRaises(ns["EvidenceIssue"]):
            ns["settle"](self.items,self.rows,PASSAGES,False,False,"20:$999")
        with self.assertRaises(ValidationError):
            ns["Allocation"](row="x",section="20",action="credit",sign=-1)

    def test_line_quantity_and_difference(self):
        items=[i.model_copy(update={"action":"difference","rate":None}) if j==0 else
               i.model_copy(update={"action":"exclude"}) for j,i in enumerate(self.items)]
        self.assertEqual(ns["settle"](items,self.rows,PASSAGES,False,False,None)["usd"],"49.00")

    def test_text_periods_and_calendar(self):
        self.assertEqual(ns["period"]("20:next day",PASSAGES),(1,"days"))
        self.assertEqual(ns["period"]("20:21 night",PASSAGES),(21,"nights"))
        with self.assertRaises(ns["EvidenceIssue"]):
            ns["period"]("20:7 days",PASSAGES)
        self.assertEqual(ns["date_math"](date(2028,2,28),None,1,"days","exclude_start")["date"],"2028-02-29")
        self.assertEqual(ns["date_math"](date(2028,2,25),None,1,"business_days","exclude_start")["date"],"2028-02-28")

    def test_date_tool_and_errors(self):
        with patch.dict(ns["chunks"],{"20":dict(section="20",body=PASSAGES["20"])}):
            self.tools["read_sections"].invoke({"section_ids":["20"]})
        args=dict(row=next(iter(self.rows)),field="delivered_date",duration="20:12 days")
        call=lambda kw: json.loads(ns["dispatch"](self.tools,"calculate_date",kw,self.log))
        self.assertEqual(call(args)["date"],"2028-03-10")
        for kw in [dict(args,row="2028-02-27"),dict(args,field="invented"),dict(args,duration="20:5 days")]:
            self.assertEqual(call(kw)["error"]["stage"],"tool_validation")
        self.assertNotIn("invented",json.dumps(self.log))

    def test_identity_and_note_boundary(self):
        for tool in self.tools.values():
            self.assertFalse(set(tool.args)&{"customer_id","sql","today","customer"})
            with self.assertRaises(ValidationError):
                tool.invoke({"customer_id":"C-000"})
        self.assertIn("o.customer_id=%s",ns["DETAIL_SQL"])
        self.assertIn("o.customer_id=%s",ns["LIST_SQL"])
        self.assertIn("is not null as note_present",ns["DETAIL_SQL"])
        self.assertNotIn("customer_note",json.dumps(self.log))
        with patch.dict(ns,Session=lambda _:Fixture()):
            run=ns["respond"](CUSTOMER,"Show FC-99999",None)
        self.assertEqual(run["answer"],ns["UNAVAILABLE"])
        self.assertEqual(run["events"][0]["result"],[])

    def test_multiple_matches(self):
        summaries=[dict(items=[item],order_id=i) for i,item in enumerate(
            ["Oak desk","Oak desk","Oak vase","Red bench"])]
        matched=ns["relevant_orders"]("My oak desk and red bench",summaries)
        self.assertEqual([s["order_id"] for s in matched],[0,1,3])

    def test_supplemental_context(self):
        ids=ns["sections_for"]({"returns"},"return", [dict(ROWS[0],made_to_order=True)])
        titles=" ".join(ns["chunks"][s]["title"] for s in ids).lower()
        for word in ("club","warranty","refund","final sale"):
            self.assertIn(word,titles)

    def test_topic_boundaries(self):
        self.assertNotIn("damage",ns["topics_for"]("A student discount?"))
        self.assertIn("damage",ns["topics_for"]("My chair is dented"))

    def test_delivery_omissions_and_expired_deadline(self):
        issues=ns["check_answer"]("February 27, 2028 (Section 1.3)",self.log,{"delivery"},[ORDER])
        self.assertTrue(any("status" in i for i in issues))
        self.assertTrue(any("reference" in i for i in issues))
        self.assertTrue(ns["check_answer"]("The window expired (Section 1.3)",self.log,{"returns"},[ORDER]))

    def test_money_tool_with_real_schema(self):
        with patch.dict(ns["chunks"],{"20":dict(section="20",body=PASSAGES["20"])}):
            self.tools["read_sections"].invoke({"section_ids":["20"]})
        args={"items":[t.model_dump() for t in self.items],"fee":"20:$7.50"}
        result=json.loads(self.tools["calculate_money"].invoke(args))
        self.assertEqual(result["usd"],"59.60")
        self.assertEqual(result["credited_delivery"],"0.00")
        self.assertEqual(result["original_delivery"],"42.00")
        self.assertTrue(ns["check_answer"]("You can return it (Section 20)",self.log,{"returns"},[ORDER]))

    def test_retrieval_and_model_diagnostics(self):
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:["[]"]):
            run=ns["respond"](CUSTOMER,"Warranty?",Script())
        self.assertEqual(run["events"][-1]["result"]["stage"],"model")
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:1/0):
            run=ns["respond"](CUSTOMER,"Warranty?",Script())
        self.assertEqual(run["events"][-1]["result"]["stage"],"retrieval")

    def test_personal_question_and_repair(self):
        client=Script(AIMessage(content="General answer."),
                      AIMessage(content="",tool_calls=[dict(id="timing",name="calculate_date",
                                args=dict(row=ORDER+":1",field="delivery_slot"))]),
                      AIMessage(content="Your slot is February 27, 2028. There is no fee for Club members (Section 3.3)."))
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:["[]"]):
            run=ns["respond"](CUSTOMER,"Can I move my delivery?",client)
        events=run["events"]
        self.assertNotIn("review_required",run)
        self.assertEqual([e["tool"] for e in events[:3]],["list_orders","get_order","search_policy"])
        self.assertIn("final_validation",[e["result"]["stage"] for e in events if e["tool"]=="diagnostic"])

    def test_bounded_failure_and_diagnostic(self):
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:["[]"]):
            run=ns["respond"](CUSTOMER,"Warranty?",Script(*(AIMessage(content="Unsupported.") for _ in range(3))))
        self.assertTrue(run["review_required"])
        self.assertEqual(sum(e["tool"]=="diagnostic" for e in run["events"]),3)

    def test_graph_tool_retry(self):
        bad=AIMessage(content="",tool_calls=[dict(id="bad",name="calculate_date",args={"row":"unknown"})])
        good=AIMessage(content="",tool_calls=[dict(id="ok",name="read_sections",args={"section_ids":["11"]})])
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:["[]"]):
            run=ns["respond"](CUSTOMER,"How to contact care?",Script(bad,good,AIMessage(content="Contact customer care (Section 11).")))
        self.assertNotIn("review_required",run)
        self.assertTrue(any(e["tool"]=="diagnostic" and e["result"]["stage"]=="tool_validation" for e in run["events"]))

    def test_redacted_database_error(self):
        with patch.object(Fixture,"fetch",side_effect=RuntimeError("private provider error")):
            failed=ns["dispatch"](self.tools,"get_order",dict(order_id=ORDER),self.log)
        self.assertEqual(json.loads(failed)["error"]["stage"],"database")
        self.assertNotIn("private provider",failed)

    def test_answer_validation(self):
        for answer in ["October 33, 2028", "2028-02-29", "$8,001.99", "See FC-99999", "I issued a refund."]:
            self.assertTrue(ns["check_answer"](answer+" (Section 1.3)",self.log,set(),[]))

if __name__=="__main__":
    unittest.main()
