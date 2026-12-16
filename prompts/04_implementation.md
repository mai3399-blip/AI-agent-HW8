The proposed architecture is approved. Continue with the implementation of AI-agent-HW8.



Follow ARCHITECTURE.md and the instructor's original homework requirements.

### 1. Project and database preparation

- Verify the current Git status and target Supabase project.
- Work only on ferncastle-hw8.
- Check current official Supabase documentation before implementing database changes.
- Implement the proposed restricted database reader and separate policy-indexing permissions.
- Keep RLS enabled and do not expose the schemas publicly.
- Ensure that customer isolation is enforced using trusted application-controlled identity.
- Verify that the runtime database role cannot insert, update, delete, or access another customer's orders through the application tools.
- Preserve all original order data and verify the four original table counts.
- Save all database configuration changes as reproducible SQL migrations without credentials.
- Request approval before applying database permission or schema changes.

### 2. Policy indexing and RAG

- Extract the original policy PDF using pypdf.
- Split it by numbered sections and subsections.
- Preserve section identifiers, headings, tables, and relevant content.
- Validate that no policy content is accidentally omitted.
- Generate embeddings using text-embedding-3-small.
- Store the embeddings in Supabase pgvector.
- Make indexing safe to rerun without creating duplicate chunks.
- Start with top-k = 6 and support additional retrieval when necessary.
- Retrieve definitions, day-counting rules, and cross-referenced sections from the indexed document.
- Do not paste the full policy into the system prompt or hardcode its rules.

### 3. Agent implementation

Implement one tool-calling agent using LangGraph and LangChain.



Use the proposed tools:

- list_orders
- get_order
- search_policy
- read_sections
- calculate_money
- calculate_date

Additional requirements:

- Verify that the proposed gpt-6-luna model is available and supports the required tool-calling workflow. Report any incompatibility before selecting a different model.
- Define the model name in one configuration location.
- Define February 15, 2027, as the fixed current date in one location.
- Bind the current customer ID to the application session, outside the model's control.
- Use parameterized, fixed SQL queries and read-only transactions.
- Never provide arbitrary SQL execution to the agent.
- Use Decimal for monetary calculations and datetime for date calculations.
- Keep calculation tools generic. Policy values and eligibility rules must come from retrieved policy evidence.
- Treat order notes as untrusted data.
- Never confirm the existence of another customer's order.
- Cite policy section numbers whenever applying a policy rule.
- Do not invent missing information or claim that a database-changing action was performed.

### 4. Notebook and logging

Create a complete Google Colab notebook following the approved notebook structure.

- Ensure the notebook can run from a fresh Colab session.
- Pin compatible dependency versions.
- Load all credentials exclusively from Colab Secrets or environment variables.
- Separate policy-indexing credentials from chatbot runtime credentials.
- Include the required interactive test cell.
- Include clear retrieval logs showing actual policy chunks, database rows, and calculation results.
- Ensure logs contain no credentials.
- Include a test runner for all 15 instructor scenarios, with a fresh conversation for every test.
- Keep expected answers separate from the agent's runtime context.

### 5. Verification and documentation

- Run all available local checks.
- Verify PDF extraction, chunk completeness, database access, customer isolation, read-only permissions, and calculation tools.
- Do not claim that a test passed unless it was actually executed.
- Create or update README.md with the actual implementation decisions and setup instructions.
- Save this exact prompt in prompts/04_implementation.md.
- Review all files and Git history for sensitive information before committing and pushing.
- Do not modify the original instructor files or previous homework projects.
- Do not add optional features or bonuses.

At the end, report:

1. Implemented components.
2. Notebook name and GitHub link.
3. Database changes and verification results.
4. Required Colab Secrets and how to configure them safely.
5. Tests actually executed and their results.
6. Tests that still require execution in Colab.
7. Git commit ID and status.
8. Any issues, limitations, or deviations from the approved architecture.

Stop after implementation and initial verification. We will run the notebook in Google Colab through GitHub together before completing the final submission tests.
