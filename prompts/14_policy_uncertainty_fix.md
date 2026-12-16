The fifth official live Colab evaluation is complete. Inspect the executed notebook `ferncastle_support (6).ipynb`.



Results:

- 14/15 scenarios passed all expected instructor outcomes.
- T2, T3 and T7 now explicitly include the previously missing details.
- T14 is the only failed scenario.

T14 successfully retrieved Sections 3.1 and 11. All three answer attempts failed final validation with the same issue:



"Distinguish an undocumented offer from an explicit prohibition. Refer the customer to the retrieved contact details."



The final answer was:\
"I could not verify the answer. Please contact customer care."



All three rejected drafts were withheld by the privacy filter.



Please perform a minimal, targeted correction:

1. Inspect the exact validation logic responsible for this failure.
2. Determine whether it unnecessarily requires specific wording or rejects valid expressions of uncertainty.
3. Ensure that multi-part policy questions can independently communicate a supported restriction and uncertainty about an undocumented policy.
4. Accept semantically equivalent, factually correct wording without requiring a particular phrase.
5. Ensure that customer-care referrals are appropriately supported by retrieved policy evidence.
6. Preserve the distinction between an undocumented offer and an explicitly prohibited offer.
7. Do not weaken sensitive-content protection or invent the contents of withheld drafts.
8. Add regression tests covering multiple valid phrasings and incorrect unsupported claims.
9. Replay all 14 successful fifth-run answers against their actual evidence to verify that they remain accepted.
10. Run all existing and new regression tests.

Do not hardcode the instructor's question, Toronto, student discounts, scenario IDs, customer IDs or policy answers into runtime logic.



Do not change the model, dependencies, database, embeddings, credentials, fixed date, architecture or unrelated validation rules.



Save this prompt in `prompts/14_policy_uncertainty_fix.md`.



Document the fifth official evaluation honestly, commit and push the targeted correction, and report the exact changes and regression results.



Do not perform paid API calls or claim live success before the next Colab evaluation.
