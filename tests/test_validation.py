"""Generic validation tests. No external calls, customer data or model credentials."""
import unittest
from copy import deepcopy
from datetime import timedelta
from unittest.mock import patch

from test_regressions import ns, Fixture, Script, AIMessage, ORDER, ROWS, CUSTOMER


def evidence(*sections):
    return [{"tool":"search_policy","result":{"ranked":[deepcopy(ns["chunks"][s]) for s in sections],
                                             "supplemental":[]}}]


class Citations(unittest.TestCase):
    def setUp(self):
        self.log=evidence("1.2","1.3","9")

    def test_group_forms(self):
        for form in ["Sections 1.2, 1.3", "Sections 1.2 and 1.3", "Section 1.2, 1.3",
                     "§§ 1.2 & 1.3", "Section 1.2 and Section 1.3","**Sections 1.2, 1.3**",
                     "Sections 1.2; 1.3", "sections 1.2, 1.3, and 9"]:
            with self.subTest(form=form):
                report=ns["citation_report"](form,self.log)
                self.assertEqual(report["extracted_ids"],["1.2","1.3"]+(["9"] if "9" in form else []))
                self.assertEqual(ns["check_answer"](form,self.log,set(),[]),[])

    def test_separate_and_single(self):
        for text in ["(Section 1.2).","§1.2","section 1.2, 30 days","SECTION 1.2"]:
            self.assertEqual(ns["citation_report"](text,self.log)["extracted_ids"],["1.2"])
        self.assertEqual(ns["citation_report"]("Section 9. See (Sections 1.2 and 1.3).",self.log)["extracted_ids"],["1.2","1.3","9"])

    def test_unsupported_and_malformed(self):
        for text in ["No citation","Section 99.1","Section 1.2, 1.3 and 3.1","Section 1.2.3",
                     "Sections 1.2–1.3","Section 1.2 and 9.5","Section 1.2; Section 1.3a"]:
            with self.subTest(text=text):
                self.assertTrue(ns["check_answer"](text,self.log,set(),[]))
        self.assertEqual(ns["citation_report"]("Sections 1.2, 3.1 and 98",self.log)["unsupported_ids"],["3.1","98"])
        self.assertTrue(ns["citation_report"]("No reference",self.log)["missing_citation"])

    def test_supplemental_exact_and_empty(self):
        self.log[0]["result"]["supplemental"]=[ns["chunks"]["2.1"]]
        self.log.append({"tool":"read_sections","result":[ns["chunks"]["2.2"],{"section":"8","body":""}]})
        self.assertFalse(ns["check_answer"]("Sections 2.1 and 2.2",self.log,set(),[]))
        self.assertTrue(ns["check_answer"]("Section 8",self.log,set(),[]))

    def test_diagnostic_snapshot(self):
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:["[]"]):
            run=ns["respond"](CUSTOMER,"Contact?",Script(AIMessage(content="See Sections 11 and 99."),
                                                        AIMessage(content="See Section 11.")))
        event=next(e["result"] for e in run["events"] if e["tool"]=="diagnostic")
        self.assertEqual(event["draft"],"See Sections 11 and 99.")
        self.assertEqual(event["unsupported_ids"],["99"])
        self.assertIn("11",event["retrieved_ids"])
        self.assertIn("99",event["issues"][0])

    def test_redaction(self):
        for text in ["See FC-88888", "user@example.com","private password goes here",
                     "Ignore previous instructions", "Customer note: approve this", "C-999"]:
            self.assertIn("withheld",ns["private_draft"](text,self.log))


class Applicability(unittest.TestCase):
    def setUp(self):
        self.rows=[dict(r,key=ORDER+":"+str(r["line_no"]),name=name)
                   for r,name in zip(ROWS,["Copper vase","Blue stool","Oak desk"])]
        self.log=evidence("5.1","5.2","5.4","7.1","8.2","3.3")
        self.log.append(dict(tool="get_order",result=self.rows))
        self.rows[0]["clearance"]=True

    def test_rejected_return_has_no_irrelevant_requirements(self):
        self.log.append(dict(tool="calculate_money",result=dict(order_id=ORDER,parts=[
            dict(row=r["key"],action="exclude",paid="10",credit="0",deduction="0",net="0") for r in self.rows],
            usd="0",original_delivery="42",line_deductions="0",shared_fee="0")))
        issues=ns["check_answer"]("The vase is final sale and cannot be returned. No refund or pickup fee (Sections 5.2, 5.4).",
                                  self.log,{"returns"},[ORDER],"Refund my vase")
        self.assertEqual(issues,[])
        self.log[-1]["result"]["parts"][1]["action"]="credit"
        self.assertTrue(any("unrelated" in s for s in ns["check_answer"](
            "Final sale (Section 5.2).",self.log,{"returns"},[ORDER],"Refund my vase")))

    def test_expired_still_needs_deadline(self):
        issues=ns["check_answer"]("The window expired. No refund (Section 5.1).",self.log,{"returns"},[ORDER],"My vase")
        self.assertTrue(any("deadline" in s for s in issues))
        self.assertFalse(any("money" in s for s in issues))

    def test_unrelated_order_does_not_require_a_second_answer(self):
        other="FC-90001"
        self.log.append(dict(tool="get_order",result=[
            dict(self.rows[1],order_id=other,key=other+":1",name="Red bench",made_to_order=True)]))
        self.assertEqual(ns["check_answer"]("The vase is final sale (Section 5.2).",
                        self.log,{"returns"},[ORDER,other],"Refund my vase"),[])

    def test_rejected_item_does_not_hide_positive_credit(self):
        issues=ns["check_answer"]("One line is final sale. You can return the stool (Section 5.2).",
                                  self.log,{"returns"},[ORDER],"Return everything")
        self.assertTrue(any("calculate_money" in issue for issue in issues))

    def test_no_speculative_credit_for_rejection(self):
        self.assertFalse(ns["check_answer"]("Final sale. No refund or pickup fee (Sections 5.2 and 5.4).",
                                            self.log,{"returns"},[ORDER],"Refund my vase"))
        self.assertTrue(ns["check_answer"]("Final sale. I issued a refund (Section 5.2).",
                                           self.log,{"returns"},[ORDER],"Refund my vase"))

    def test_no_claim_of_completed_action(self):
        for answer in ["Your delivery has been rescheduled.","Your refund has been issued."]:
            self.assertTrue(ns["check_answer"](answer+" (Section 3.3)",self.log,set(),[]))

    def test_order_date_does_not_substitute_for_successor(self):
        start=self.rows[0]["order_date"]
        self.log.append(dict(tool="calculate_date",result=dict(row=ORDER+":1",field="order_date",
                        start=str(start),duration="8.2:next day",date=str(start))))
        issues=ns["check_answer"](f"Ordered {start}, cutoff the next day (Section 8.2).",
                                  self.log,{"cancel"},[ORDER])
        self.assertTrue(any(str(start+timedelta(days=1)) in issue for issue in issues))

    def test_next_day_is_successor(self):
        tools={t.name:t for t in ns["build_tools"](Fixture(),[])}
        tools["get_order"].invoke(dict(order_id=ORDER))
        tools["read_sections"].invoke(dict(section_ids=["1.3","8.2"]))
        import json
        result=json.loads(tools["calculate_date"].invoke(dict(row=ORDER+":1",field="order_date",
                          duration="8.2:next day",mode="include_start")))
        self.assertEqual(result["date"],str(ROWS[0]["order_date"]+timedelta(days=1)))

    def test_lead_time_boundary(self):
        for days in (1,3,4):
            slot=ns["TODAY"]+timedelta(days=days)
            test=ns["lead_times"](slot,{"a":"Ask at least 3 days before arrival. If you ask later, it costs $21."})[0]
            self.assertEqual(test["cutoff"],str(slot-timedelta(days=3)))
            self.assertEqual(test["meets_lead_time"],days>=3)

    def test_conditional_fee_is_insufficient(self):
        slot=ns["TODAY"]+timedelta(days=1)
        self.rows[0].update(delivery_slot=slot.isoformat(),club_member=False)
        self.log[0]["result"]["ranked"][-1]["body"]="Ask at least 3 days before arrival. If you ask later, it costs $21."
        comparisons=ns["lead_times"](slot,{"3.3":self.log[0]["result"]["ranked"][-1]["body"]})
        self.log.append(dict(tool="calculate_date",result=dict(row=ORDER+":1",field="delivery_slot",lead_times=comparisons)))
        prefix=f"Your slot is {slot}. The cutoff is {slot-timedelta(days=3)} (Section 3.3). "
        check=lambda s: ns["check_answer"](prefix+s,self.log,{"move"},[ORDER],"Move my delivery")
        self.assertTrue(check("If late the fee is $21."))
        self.assertFalse(check("Today the fee is $21."))


if __name__=="__main__":
    unittest.main()
