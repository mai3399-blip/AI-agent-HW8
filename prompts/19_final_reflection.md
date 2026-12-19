Please make a final documentation-only update to the AI-agent-HW8 repository.



First, verify the current Git branch, working tree, latest commit, and remote repository.



Replace the existing Reflection section in README.md with the following exact text:

## Reflection

**1. Which test was hardest, and why?**



The hardest test for me was T7 because the bot had to handle two damaged products, check different deadlines, and apply different warranty and return rules.



**2. Which failures came from retrieval, and which from the model?**



Some retrieval failures happened because the bot did not find all the relevant policy sections, so I added extra retrieval of important sections, such as the rules for counting days. In T3, the model had the correct information but did not clearly explain the difference between the deadline for requesting a return and the actual pickup date.



**3. What would you change before Maya puts the bot in front of real customers?**



I would test more situations, such as return requests on the last allowed day and returns of only some products from an order. I would also test more attempts to access other customers' orders and improve the bot's answers when the policy is not clear.

### Requirements

- Keep the reflection exactly as written, including the three numbered questions and five answer sentences.
- Do not rewrite, shorten, or expand the reflection.
- Save this prompt in the prompts/ directory using the next available sequential number and the name final_reflection.md.
- Do not change any other README content unless a prompt index or prompt count needs to be updated.
- Do not modify the notebook, agent logic, system prompt, database, retrieval process, validation logic, dependencies, or test results.
- Preserve all previous test answers and the honest evaluation history in tests.md.
- Do not run paid API calls or another live evaluation.
- Do not rewrite Git history or force-push.
- Verify that no credentials, private paths, or secrets are introduced.

### Final verification and submission

Review the Git diff and confirm that only the intended documentation changes were made.



Stage the relevant files, commit with the message "Finalize homework reflection", and push to the main branch of the existing public GitHub repository.



Verify that the updated README is publicly accessible and that the GitHub and Google Colab links still work.



Report the changed files, final commit hash, verification results, and whether the push was successful.



Do not make any additional changes.
