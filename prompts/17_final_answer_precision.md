Before submission, I want to address the remaining qualifications identified in the final audit of the seventh official evaluation.



The current implementation achieves all 15 core outcomes, but the strict evaluation is 13 full passes and 2 partial answers.



Make minimal, generic system-prompt improvements addressing the following:

1. Return deadlines:\
   Clearly distinguish the deadline for requesting a return from the date when the item must physically be returned or collected. Follow the retrieved policy precisely.
2. Eligibility:\
   When the retrieved policy and verified order data establish eligibility, state the conclusion clearly. Do not introduce unnecessary uncertainty or require additional eligibility confirmation. Preserve any actual policy conditions.
3. Unsupported inferences:\
   Do not extend rules from one process to another unless the retrieved policy explicitly supports that interpretation. Avoid unnecessary additional claims about refunds, payment methods or installments.

Prefer prompt-only improvements. Do not add more validation rules unless you identify a concrete technical necessity and obtain my approval first.



Do not hardcode scenario IDs, customer IDs, order IDs, dates, amounts or expected answers.



Preserve the current working implementation, including all tools, retrieval, arithmetic, security, customer isolation and citation protections.



Run all 51 existing regression tests and replay the successful seventh-run answers.



Save the prompt in `prompts/17_final_answer_precision.md`.



Commit and push the minimal changes.



Report exactly what changed, regression results and any remaining limitations.



Do not perform paid API calls or claim that the remaining qualifications are resolved until verified through an actual Colab execution.
