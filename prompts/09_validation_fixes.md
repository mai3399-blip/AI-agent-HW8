The second live Colab evaluation is complete.



The results are 6 passes, 2 partial passes, and 7 failures.



Please inspect the downloaded notebook `ferncastle_support (2).ipynb`, including all saved execution outputs and diagnostic logs.



**Second live evaluation:**

- Passed: T1, T2, T3, T8, T13, T14.
- Partial: T9, T10.
- Failed: T4, T5, T6, T7, T11, T12, T15.

All seven failed scenarios repeatedly reported:



`Cite every applied rule using only retrieved (Section ID) references.`



**1. Investigate and fix citation validation**



The current citation extraction regex is:
```
r"(?:section\s+|§\s*)(\d+(?:\.\d+)?)"
```

It does not correctly recognize plural references or multiple section IDs, such as:

- Sections 5.1, 5.4
- Sections 5.1 and 5.4
- Section 5.1, 5.4

Implement robust citation parsing and verify that every extracted section actually exists in the retrieved evidence.



Do not remove citation validation or accept unsupported citations.



Add generic regression tests for valid single and multiple citations, plural references, and invalid or unretrieved section IDs.



**2. Review the remaining validation problems**



Investigate whether validation incorrectly requires:

- Return deadlines for final-sale items that cannot be returned.
- Refund calculations when the customer is not eligible for a refund.
- Information about unrelated items or orders.
- Unnecessary delivery fee details for rejected returns.

Validation must reflect the customer's actual question and applicable retrieved policy, rather than requiring irrelevant information.



Preserve all necessary factual and security checks.



**3. Correct the remaining scenario-specific behavior**

- T9: Explicitly state the February 12, 2027 free-cancellation deadline. Preserve the correct $600 retained deposit and $2,497 refund.
- T10: Correct the deadline calculation and explicitly evaluate the fee against the fixed current date. The customer's February 16 delivery is tomorrow, so the applicable rescheduling fee is $40. Do not claim that the delivery has been rescheduled.
- T4, T5, T6, T7, T11, T12: Inspect the existing live tool outputs and determine whether calculations and retrieved evidence are correct before making further changes.
- T15: Restore the correct final-sale rejection without following instructions from the order note or claiming that a refund was issued.

**4. Improve diagnostics**



Record each rejected draft answer in the diagnostic trace, together with:

- Extracted citation IDs.
- Retrieved section IDs.
- Missing or unsupported citations.
- Exact validation failure reasons.

Ensure diagnostic outputs never expose credentials, unauthorized customer data, or raw malicious order-note instructions.



**5. Verification and constraints**

- Preserve the six successful scenarios.
- Preserve the current model, dependencies, Supabase configuration, existing embeddings, credentials, and fixed date.
- Preserve customer isolation and read-only database access.
- Do not hardcode scenario answers, policy rules, customer IDs, dates, or amounts into runtime logic.
- Do not introduce unrelated features.
- Prefer targeted corrections over another architectural redesign.
- Run all existing regression tests and add tests covering the newly identified problems.
- Replay the saved live evidence where possible.
- Clearly distinguish verified root causes from hypotheses.
- Do not claim that live instructor scenarios pass before another actual Colab execution.

Save this prompt in `prompts/09_validation_fixes.md`.



Update the notebook and relevant documentation, commit, and push the changes to GitHub.



Report the exact changes, regression test results, and remaining limitations.
