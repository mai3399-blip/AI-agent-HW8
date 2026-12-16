The third live Colab evaluation is complete. Inspect `ferncastle_support (3).ipynb`, including all final answers, rejected drafts, tool results, and diagnostic logs.



Results: 6 passes, 2 partial passes, and 7 failures.



Passed: T2, T3, T4, T9, T10, T13.\
Partial: T1, T14.\
Failed: T5, T6, T7, T8, T11, T12, T15.



The new diagnostics reveal a confirmed citation-format problem. The model frequently uses valid policy references without the word "Section", for example:

- (5.1)
- (5.1, 5.4)
- (2.2)
- (6.1, 6.2, 7.2)

These references are incorrectly classified as missing citations.



T8 produced the correct $120 adjustment and both deadlines in rejected drafts.



T12's third draft correctly included the $480.65 refund, $67.35 restocking fee, $79 pickup fee, clearance rug exclusion, non-refundable original delivery fee, and March 7 deadline. It was rejected because its citations were not recognized.



T7 also produced the correct sideboard refund in its final rejected draft.



Please perform a targeted stabilization pass rather than another architectural redesign.

1. Support bare parenthesized policy citations, including grouped IDs. Normalize valid references to a consistent customer-facing format where appropriate.
2. Continue rejecting unsupported or unretrieved section IDs. Do not mistake ordinary numbers, prices, dates, or percentages for citations.
3. Replay the actual rejected drafts from the third live execution through the corrected validator. Use real saved drafts rather than only synthetic examples.
4. Inspect T5 and T6 individually and resolve their remaining validation or reasoning failures.
5. Investigate T11's rejected drafts without weakening sensitive-content protection.
6. Ensure T12 correctly applies the restocking fee on the first successful calculation. Its earlier drafts incorrectly calculated $548 before reaching $480.65.
7. Ensure T8 can verify both the per-item price difference and the total adjustment.
8. Ensure T1 explicitly explains manufacturing-defect coverage and exclusions.
9. Ensure T14 distinguishes an explicit policy restriction from an undocumented policy. Delivery outside the three zones is explicitly unavailable, whereas student discounts are not documented.
10. Review whether the validator has become unnecessarily restrictive. Retain meaningful factual, citation, calculation, and security checks, but avoid rejecting otherwise correct answers because of harmless formatting differences.

Add regression tests using the actual failure patterns observed in the third execution.



Preserve genuine RAG, live customer-scoped database access, read-only permissions, the current model, dependencies, credentials, existing embeddings, and fixed date.



Do not hardcode instructor answers, scenario-specific dates, customer IDs, order IDs, amounts, or policy rules into runtime logic.



Do not add unrelated features or bonuses.



Save this prompt in `prompts/10_live_stabilization.md`.



Run all regression tests, update the notebook and documentation, commit, and push to GitHub.



Report which actual rejected drafts now pass validation, which still fail, and why.



Do not claim that corrected instructor scenarios have passed live testing until another actual Colab execution confirms their final answers.
