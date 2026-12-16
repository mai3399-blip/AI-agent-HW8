Inspect the sixth official live Colab execution in `ferncastle_support (7).ipynb`.



The strict manual evaluation is:

- 12 fully passed.
- 1 partial: T11.
- 2 failed: T8 and T14.

We have repeatedly added validation rules, but correct or substantially correct answers are still being rejected. Before making another correction, investigate the existing validation architecture and identify unnecessary brittleness.

### T8 — Correct draft rejected

The first draft correctly stated:

- The eligible order.
- The ineligible order.
- Both relevant deadlines.
- A $30 difference per chair.
- A $120 total credit.

Nevertheless, the validator rejected it with:\
"Show the verified applicable price adjustment in dollars."



Inspect the actual draft, calculation tool results and validation logic together.



Determine whether the problem is amount formatting, Markdown formatting, evidence association, calculation result selection, wording requirements or another cause.



The answer must remain grounded in actual tool results. Do not simply bypass monetary verification.

### T14 — Customer-care citation failure

Sections 3.1 and 11 were retrieved successfully.



All three attempts failed with:

- "Refer the customer to customer care and cite the retrieved contact section: 11."
- "Use only contact details from the cited contact section."

Investigate why the retrieved contact evidence was not correctly incorporated into the final answer.



A referral to customer care with a valid citation is sufficient when the policy does not answer a question. The instructor does not require the bot to reproduce every contact detail.



If contact details are supplied, they must be verified against retrieved evidence.



Do not invent the contents of withheld drafts.

### T11 — Missing explicit fee exemption

The answer correctly calculated the $1,120 mattress refund and explained the trial and exchange options.



However, it did not explicitly state that there is no restocking fee.



Ensure that applicable fee exemptions are communicated explicitly when supported by the retrieved policy.

### Review the existing validation architecture

Review the existing validation rules for:

- False rejections of correct answers.
- Unnecessary exact wording requirements.
- Conflicting requirements.
- Markdown and currency formatting sensitivity.
- Incorrect association between calculations and answer amounts.
- Requirements that exceed the instructor's actual expectations.

Prefer simplifying brittle validation logic over adding more overlapping rules.



Preserve all security, customer isolation, read-only access, evidence grounding, arithmetic verification and citation protections.



Do not hardcode scenario IDs, customer IDs, order IDs, expected answers, policy amounts or percentages into runtime logic.

### Verification

- Replay the actual rejected T8 draft against its actual evidence.
- Add regression tests for equivalent monetary formats and valid alternative wording.
- Test customer-care referrals with valid citations, both with and without explicit contact details.
- Test explicit fee exemptions.
- Replay all previously successful answers against their saved evidence.
- Run all existing and new regression tests.
- Record the sixth official evaluation honestly.

Do not change the model, dependencies, database, embeddings, credentials, fixed date or core agent architecture.



Do not perform paid API calls.



Save this prompt in `prompts/15_validation_reliability.md`.



Commit and push the targeted corrections.



Report the confirmed root causes, simplified or corrected validation rules, regression results, remaining limitations and instructions for the next live verification.



Do not claim that all 15 scenarios pass until verified in an actual Colab execution.
