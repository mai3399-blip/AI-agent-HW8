Before submitting Homework 8, I want to resolve the two remaining wording qualifications and the repository privacy issue.



The fourth official live evaluation achieved all 15 core outcomes, but I want every instructor requirement to be satisfied explicitly.

### 1. Complete the remaining answer requirements

- T2: Explicitly state that assembly is booked, based on the actual order evidence. Reporting the $119 assembly charge alone is insufficient.
- T3: Explicitly state that the $284.85 restocking deduction represents 15% of the item price, based on the retrieved policy.

Implement minimal, generic improvements so that:

- Delivery answers explicitly communicate whether assembly is booked when supported by the order data.
- Percentage-based deductions include both the applicable percentage and the calculated monetary amount.

Do not hardcode these requirements to specific scenario IDs, customers, orders, percentages or monetary amounts.



Avoid another architectural redesign or unnecessary validation complexity.

### 2. Repository privacy cleanup

Inspect all tracked files and the complete Git history for unnecessary personal information, including:

- My Windows username.
- Absolute local filesystem paths.
- Personal academic directory paths.
- Other unnecessary personal identifiers.

Replace personal filesystem references with generic placeholders while preserving the original meaning and instructions of the saved prompts.



Prepare a safe Git history cleanup plan that preserves the project files, development history and submission requirements.



Before rewriting Git history or force-pushing, explain exactly what will change, the risks, and how the cleanup will be verified. Wait for my explicit approval before performing those operations.



Do not remove required academic attribution or fictional instructor-provided customer data.

### 3. Regression verification

- Run all existing regression tests.
- Add generic tests covering explicit assembly-booking statements and percentage-based deductions.
- Replay all 15 final answers from the fourth official live evaluation where applicable.
- Verify that the other successful scenarios remain supported.
- Preserve all existing security protections.

### 4. Preserve the working system

Do not change:

- The model.
- Dependencies.
- Supabase data, roles or permissions.
- Credentials.
- Existing embeddings.
- Fixed current date.
- Instructor-provided questions and files.
- Core agent architecture.

Do not introduce unrelated features or bonuses.

### 5. Documentation and GitHub

Save this prompt in `prompts/12_final_polish_and_privacy.md`.



Commit and push the targeted implementation improvements.



Do not mark the two wording qualifications as resolved in the live evaluation report until the corrected answers have actually been verified in Colab.



Report:

- Exact implementation changes.
- Regression test results.
- Remaining limitations.
- The proposed Git history privacy cleanup plan.
- Instructions for the final live verification.

Do not run paid API calls or rewrite Git history without my approval.
