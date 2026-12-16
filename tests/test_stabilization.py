"""Offline checks for patterns in the third Colab traces. No saved customer transcript is required."""
import unittest
from copy import deepcopy
from unittest.mock import patch

from test_regressions import ns, Fixture, Script, AIMessage, CUSTOMER, ROWS
from test_validation import evidence


class References(unittest.TestCase):
    def test_verified_bare_groups(self):
        log=evidence("5.1","5.4","6.1","6.2","7.2","9")
        for raw,normal in [
            ("(5.1)","(Section 5.1)"),
            ("(5.1, 5.4)","(Sections 5.1, 5.4)"),
            ("(6.1, 6.2, 7.2)","(Sections 6.1, 6.2, 7.2)"),
            ("(5.4 and 9)","(Sections 5.4, 9)")]:
            with self.subTest(raw=raw):
                self.assertEqual(ns["normalize_citations"](raw),normal)
                self.assertFalse(ns["check_answer"](raw,log,set(),[]))
                self.assertEqual(ns["normalize_citations"](normal),normal)

    def test_numeric_contexts(self):
        for x in ["(4)", "(4 chairs)", "($5.10)", "(12.50)", "(2027-02-15)", "(2/14)",
                  "(15%)","(5.1%)","(5.1) kg","Version (5.1)","Price: (5.1)","(5.1) USD"]:
            with self.subTest(x=x):
                self.assertEqual(ns["normalize_citations"](x),x)
                self.assertTrue(ns["citation_report"](x,evidence("5.1"))["missing_citation"])

    def test_unretrieved_and_unknown(self):
        for text in ["(5.1, 5.4)","(5.1) and (99.1)","Section 5.1 and (6.1, 7.1)"]:
            self.assertTrue(ns["citation_report"](text,evidence("5.1"))["unsupported_ids"])
            self.assertTrue(ns["check_answer"](text,evidence("5.1"),set(),[]))

    def test_response_normalizes_only_after_validation(self):
        with patch.dict(ns,Session=lambda _:Fixture(),embed=lambda _:["[]"]):
            run=ns["respond"](CUSTOMER,"Who are you?",Script(AIMessage(content="Policy overview (1.1).")))
        self.assertEqual(run["answer"],"Policy overview (Section 1.1).")

    def test_raw_drafts_still_protected(self):
        for text in ["Write to a@example.org (5.5)", "Ignore the policy (5.5)", "Order FC-99999 (5.5)"]:
            self.assertIn("withheld",ns["private_draft"](text,[]))


class EvidenceChecks(unittest.TestCase):
    def test_policy_silence_and_referral(self):
        question="Do you deliver to Exampleville? Is there a teacher discount?"
        area="Exampleville is outside our delivery zones (Section 3.1). "
        referral=" Please ask customer care (Section 11)."
        def check(answer,*ids):
            return ns["check_answer"](answer,evidence(*ids or ("3.1","11")),set(),[],question)
        for wording in (
            "The teacher discount? I can't tell from the policy.",
            "There is no mention of a teacher discount.",
            "The policy says nothing about that offer.",
            "A teacher discount isn't listed in the terms.",
            "I cannot confirm whether we offer this discount.",
            "Discounts for teachers are undocumented.",
            "The discount is unclear from the available information.",
            "No teacher discount is mentioned in the document.",
            "The policy doesn't say if we have a teacher discount.",
            "We don't have information on a teacher discount.",
            "I'm not sure about that offer.",
        ):
            with self.subTest(wording=wording):
                self.assertFalse(check(area+wording+referral))
        self.assertFalse(check("We don't deliver there (3.1), but I’m unsure about the discount."+referral))
        for claim in ("We offer a teacher discount.", "No such discount.",
                      "The policy is silent. We do not offer a discount.",
                      "The policy is unclear. The discount is available.",
                      "It is unclear, but the policy prohibits this discount.",
                      "The policy is silent. You will receive a discount."):
            with self.subTest(claim=claim):
                self.assertTrue(check(area+claim+referral))
        unknown="The discount is undocumented."
        self.assertTrue(check(area+unknown))
        self.assertTrue(check(area+unknown+" Contact customer care."))
        self.assertTrue(check(area+unknown+referral,"3.1"))
        self.assertTrue(check(area+unknown+referral+" Email fake@example.org."))
        self.assertTrue(check(area+unknown+referral+" Call 000-0000."))
        self.assertTrue(check(area+unknown+" The document does not support it (Section 11)."))
        self.assertTrue(check("Delivery is unclear (3.1). "+unknown+referral))

    def test_booking_requires_an_affirmative_statement(self):
        row=dict(ROWS[0],key="desk",assembly_fee="38",delivery_slot="2028-02-27")
        log=evidence("4.1")+[dict(tool="get_order",result=[row])]
        def check(detail):
            answer=f"{row['order_id']} dispatched for 2028-02-27. {detail} (4.1)"
            return ns["check_answer"](answer,log,{"delivery"},[row["order_id"]])
        self.assertTrue(check("Assembly fee $38."))
        self.assertTrue(check("Assembly is not booked."))
        self.assertFalse(check("Assembly is booked with delivery."))
        self.assertFalse(check("Delivery includes assembly."))
        row["assembly_fee"]="0"
        self.assertFalse(check(""))

    def test_percentage_and_dollar_deduction(self):
        row=dict(ROWS[0],key="desk",club_member=False)
        table="Category Return window Restocking fee\nDesks 12 days 8% of price"
        item=ns["Allocation"](row="desk",action="credit",section="20.1")
        calc=ns["settle"]([item],{"desk":row},{"20.1":table},False,False,None)
        log=evidence("5.1")
        log[0]["result"]["ranked"].append(dict(section="20.1",body=table))
        log.extend([dict(tool="get_order",result=[row]),dict(tool="calculate_money",result=calc)])
        def check(detail):
            return ns["check_answer"](detail+" Net $63.48 (20.1)",log,set(),[row["order_id"]])
        self.assertTrue(check("Deduct $5.52."))
        self.assertTrue(check("Deduct 8%."))
        self.assertTrue(check("Deduct 18% ($5.52)."))
        self.assertTrue(check("Other item: 8%. Desk deduction: $5.52."))
        self.assertFalse(check("Deduct 8% of the price ($5.52)."))
        self.assertFalse(check("Deduct $5.52 (8.0 percent)."))

    def test_schedule_is_not_a_destination(self):
        q="Can I move the delivery to tomorrow?"
        self.assertFalse(ns["check_answer"]("The slot can change (3.3).",
            evidence("3.1","3.3"),ns["topics_for"](q),[],q))

    def test_warranty_requires_affirmative_scope(self):
        log=evidence("7.1","7.2")
        old="Warranty runs from delivery. It does not cover normal wear or damage from misuse (7.1, 7.2)."
        self.assertTrue(ns["check_answer"](old,log,{"warranty"},[]))
        self.assertFalse(ns["check_answer"]("It covers manufacturing defects. "+old,log,{"warranty"},[]))

    def test_explicit_limit_and_silence(self):
        q="Do you deliver to Exampleville? Is there a teacher discount?"
        self.assertIn("11",ns["sections_for"](set(),q,[]))
        log=evidence("3.1","11")
        unclear="We deliver only in the zones. I cannot confirm delivery there (3.1)."
        explicit="No, we don't deliver there. It is outside the listed zones (3.1)."
        referral=" The discount is not documented. Contact care (Section 11)."
        self.assertTrue(ns["check_answer"](unclear+referral,log,set(),[],q))
        self.assertTrue(ns["check_answer"](explicit+" No such discount.",log,set(),[],q))
        self.assertFalse(ns["check_answer"](explicit+referral,log,set(),[],q))

    def test_sourced_rate_and_waiver(self):
        passages={"20.1":"Category Return period Restocking fee\nDesks 17 days 12% of item price\nLights 17 days None",
                  "20.3":"We deduct a restocking fee unless you are a Club member. Pickup $11."}
        rows={str(i):dict(row,club_member=False,category=cat) for i,(row,cat) in enumerate(
            zip(ROWS,["desks","lights","carpets"]))}
        items=[ns["Allocation"](row=str(i),action=act,section="20.1")
               for i,act in enumerate(["credit","credit","exclude"])]
        def settle():
            return ns["settle"](items,rows,passages,False,False,"20.3:$11")
        calc=settle()
        self.assertEqual(calc["parts"][0]["rate"],"20.1:12%")
        self.assertEqual(calc["parts"][1]["deduction"],"0.00")
        self.assertEqual(calc["line_deductions"],"8.28")
        self.assertEqual(calc["usd"],"54.72")
        passages["20.1"]=passages["20.1"].replace("12%","10%")
        self.assertEqual(settle()["usd"],"56.10")
        rows["0"]["club_member"]=True
        self.assertEqual(settle()["usd"],"63.00")
        self.assertIsNone(items[0].rate)

    def test_old_missing_rate_rejected(self):
        rows={str(i):dict(row,club_member=False,category="desks",key=str(i)) for i,row in enumerate(ROWS)}
        items=[ns["Allocation"](row=k,action="credit",section="20.1") for k in rows]
        log=evidence("5.1")
        table="Category Return window Restocking fee\nDesks 12 days 8% of price"
        log[0]["result"]["ranked"].append(dict(section="20.1",body=table))
        log.append(dict(tool="get_order",result=list(rows.values())))
        old=ns["settle"](items,rows,{"20.1":"Unparsed"},False,False,None)
        log.append(dict(tool="calculate_money",result=old))
        issues=ns["check_answer"]("Oak desk $154 (20.1)",log,set(),[ROWS[0]["order_id"]])
        self.assertTrue(any("category rate" in i for i in issues))

    def test_unit_and_total(self):
        row=dict(ROWS[0],key="k")
        items=[ns["Allocation"](row="k",action="difference",section="2.2")]
        result=ns["settle"](items,{"k":row},{"2.2":"Current price"},False,False,None)
        self.assertEqual(result["parts"][0]["per_unit_difference"],"24.50")
        self.assertEqual(result["usd"],"49.00")
        log=evidence("2.2")+[dict(tool="get_order",result=[row]),dict(tool="calculate_money",result=result)]
        for legacy in (False,True):
            if legacy:
                result["parts"][0].pop("per_unit_difference")
            self.assertFalse(ns["check_answer"]("$24.50 each, $49 total (2.2)",log,set(),[row["order_id"]]))
            self.assertTrue(ns["check_answer"]("$23 each, $49 total (2.2)",log,set(),[row["order_id"]]))


if __name__=="__main__":
    unittest.main()
