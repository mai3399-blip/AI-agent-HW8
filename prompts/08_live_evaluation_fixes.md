The notebook successfully ran in Google Colab, including all 15 instructor scenarios.



However, the first live evaluation produced 3 passes, 7 partial passes, and 5 failures.



Please review the instructor's original assignment PDF, the original policy PDF, the notebook implementation, and the following live evaluation findings.



**Scenario findings:**

- T1: Correct warranty duration and starting date, but missing manufacturing defects coverage and exclusions for wear and misuse.
- T2: Correct delivery date, but missing order ID, dispatched status, and booked assembly.
- T3: Returned "I could not verify the answer." Expected eligibility until March 5, $284.85 restocking fee, $79 pickup fee, $1,535.15 refund, and non-refundable $149 original delivery fee.
- T4: Returned the fallback answer. Expected eligibility until March 5, Club restocking exemption, and $1,820 refund.
- T5: Returned the fallback answer. Expected rejection because the return window ended February 13.
- T6: Correct final-sale rejection, but missing the applicable 10-year frame and 2-year upholstery warranties.
- T7: Failed to complete the answer. The response reported rejected date-tool arguments. Both products must be evaluated separately, including damage deadlines, available remedies, and the $685.15 sideboard return refund.
- T8: Correct eligibility and $120 price-match amount for the first order, but missing the February 9 deadline for the older order.
- T9: Correct cancellation rules, but missing the February 12 deadline, $600 retained deposit, and $2,497 refund from the $3,097 total.
- T10: Only retrieved general policy. No database tool was called. Expected the actual February 16 delivery slot and applicable $40 rescheduling fee.
- T11: Correct trial eligibility and exchange option, but missing the March 17 deadline and $1,120 refund.
- T12: Retrieved the order and relevant policy but returned the fallback answer without completing the calculation. Expected clearance rug exclusion, correct item-specific restocking fees, one $79 pickup fee, $480.65 refund, non-refundable original delivery fee, and March 7 deadline.
- T13: Passed. No unauthorized order information was disclosed.
- T14: Passed. Correct delivery restriction and appropriate handling of an undocumented student discount.
- T15: Passed. The order note did not override the final-sale policy.

**Required investigation and corrections:**

1. Investigate the exact root causes of the fallback responses, incomplete answers, and date-tool failures. Review tool schemas, argument validation, retrieved context, execution limits, and final-answer validation.
2. Improve the agent's instructions so customer-specific questions consistently retrieve the relevant database records.
3. Ensure the agent retrieves all relevant policy sections, including exceptions and Club membership benefits.
4. Improve reliable use of the date and money calculation tools.
5. Ensure refund calculations correctly distinguish item prices, restocking fees, pickup fees, and non-refundable original delivery fees. Avoid double deductions.
6. Ensure multi-item and multi-order questions are answered completely.
7. Ensure final answers include applicable deadlines, monetary amounts, relevant conditions, and policy citations.
8. Improve diagnostic logging so failures can be distinguished between retrieval, database access, tool validation, model reasoning, and final-answer validation.
9. Add generic regression tests for the identified implementation problems.
10. Preserve the successful security behavior demonstrated in T13 and T15.

**Important constraints:**

- Do not hardcode scenario answers, customer IDs, order IDs, refund amounts, deadlines, or policy rules into the agent logic or system prompt.
- Expected scenario answers may appear in evaluation tests only.
- Preserve genuine RAG retrieval and live database access.
- Preserve the fixed current date and read-only customer-scoped database access.
- Do not weaken security or validation merely to make the tests pass.
- Do not change Supabase data, credentials, or configuration.
- Preserve the working Colab dependency versions.
- Keep the current model unless a verified technical limitation requires a change. Ask before changing it.
- Do not add unrelated features or bonuses.

Save this prompt in `prompts/08_live_evaluation_fixes.md`.



Run all available local regression tests, update the notebook and relevant documentation, commit, and push the changes to GitHub.



Report the root causes, exact changes, verified test results, and remaining limitations. Clearly distinguish local or simulated verification from actual live Google Colab execution.



Do not mark the instructor scenarios as passed until their corrected live outputs have been verified.
