"""Offline checks for evidence association and customer-facing formats."""
import unittest
from decimal import Decimal

from test_regressions import ns, ROWS, ORDER
from test_validation import evidence


class Reliability(unittest.TestCase):
    def test_currency_formats(self):
        for text in ("**$1,245.50**", "$ 1245.5", r"\$1,245.50", "USD 1,245.50",
                     "1,245.50 USD", "1245.50 dollars", "US$1245.50", "$**1245.50**"):
            with self.subTest(text=text):
                self.assertEqual(ns["dollar_values"](text), {Decimal("1245.50")})
        self.assertFalse(ns["dollar_values"]("12% (3.1) 2028-01-01"))
        self.assertTrue(ns["check_answer"]("USD 987.65 (1.2)",evidence("1.2"),set(),[]))

    def test_multi_order_price_windows(self):
        log=evidence("2.2")
        ids=[ORDER,"FC-90001"]
        for oid,qty,start,due in zip(ids,[2,1],["2027-02-10","2027-01-01"],["2027-02-24","2027-01-15"]):
            key=oid+":1"
            row=dict(ROWS[0],order_id=oid,key=key,quantity=qty,order_date=start)
            item=ns["Allocation"](row=key,action="difference",section="2.2")
            calc=ns["settle"]([item],{key:row},{"2.2":"Price match"},False,False,None)
            log.extend([dict(tool="get_order",result=[row]),
                        dict(tool="calculate_date",result=dict(row=key,field="order_date",date=due,duration="2.2:14 days")),
                        dict(tool="calculate_money",result=calc)])
        def check(recent,old):
            answer=f"{ids[0]} through 2027-02-24: {recent}.\n{ids[1]} expired 2027-01-15. {old} (2.2)"
            return ns["check_answer"](answer,log,{"price"},ids)
        for value in ("**$49**", "USD 49.00", "49 dollars", r"\$49"):
            self.assertFalse(check("$24.50 each, total "+value,"No credit."))
        self.assertTrue(check("$24.50 each","No credit."))
        self.assertTrue(check("$49","You receive $24.50."))
        self.assertTrue(check("$24.50","Credit $49."))
        self.assertTrue(check("$48","No credit."))
        log.pop(2)
        self.assertTrue(check("$49","No credit."))

    def test_referral_uses_retrieved_source(self):
        log=evidence("3.1","11")
        q="Do you deliver to Exampleville? Do you offer a teacher discount?"
        base="Exampleville is outside the delivery zones (3.1). The policy is silent about this discount. "
        def check(answer):
            return ns["check_answer"](answer,log,set(),[],q)
        for line in ("Ask customer care.", "Please check with customer support.",
                     "Contact customer care at care@ferncastle.example or 555-0142."):
            raw=base+line
            self.assertTrue(check(raw))
            cited=ns["cite_referral"](raw,log)
            self.assertFalse(check(cited))
            self.assertEqual(ns["cite_referral"](cited,log),cited)
            self.assertFalse(check(raw+" (Section 11)"))
        for bad in ("fake@example.org","000-0000","https://wrong.example","09:32"):
            raw=base+"Contact customer care at "+bad+"."
            self.assertTrue(check(raw+" (Section 11)"))
            self.assertEqual(ns["cite_referral"](raw,log),raw)
        raw=base+"Ask customer care."
        self.assertEqual(ns["cite_referral"](raw,evidence("3.1")),raw)
        self.assertTrue(check(ns["cite_referral"](raw.replace("(3.1)",""),log)))
        self.assertTrue(check(ns["cite_referral"](raw+" (Section 99)",log)))
        self.assertIn("withheld",ns["private_draft"](raw+" care@ferncastle.example",log))

    def test_zero_fee_requires_evidence_and_explanation(self):
        row=dict(ROWS[0],key="desk",club_member=False)
        item=ns["Allocation"](row="desk",action="credit",section="20.1")
        def check(text,table):
            log=evidence("1.2")
            log[0]["result"]["ranked"].append(dict(section="20.1",body=table))
            calc=ns["settle"]([item],{"desk":row},{"20.1":table},False,False,None)
            log.extend([dict(tool="get_order",result=[row]),dict(tool="calculate_money",result=calc)])
            return ns["check_answer"]("Net $69. "+text+" (20.1)",log,set(),[ORDER])
        table="Category Return window Restocking fee\nDesks 12 days None"
        self.assertTrue(check("Free exchange.",table))
        self.assertTrue(check("A restocking fee applies.",table))
        for phrase in ("No restocking fee.", "The restocking charge is waived.",
                       "Restocking does not apply.", "Without a restocking deduction."):
            self.assertFalse(check(phrase,table))
        self.assertFalse(check("","No specific fee evidence."))
        self.assertTrue(check("","There is no restocking fee on desks."))
        self.assertFalse(check("No restocking charge applies.","There is no restocking fee on desks."))


if __name__=="__main__":
    unittest.main()
