Continue working on AI-agent-HW8.



Complete the Supabase database setup according to Section 5 of the instructor's homework instructions.



Tasks:

1. Check the current Git status and confirm that you are working in AI-agent-HW8.
2. Check whether you have access to my Supabase account using the existing authenticated browser session, Supabase MCP, or CLI.
3. Inspect the existing Supabase projects and available free-plan capacity.
4. If possible, create a new free Supabase project named ferncastle-hw8. Do not select a paid plan.
5. If creating a new free project is not possible, stop and report the available options. Do not delete, pause, or modify any existing project.
6. Read the original file:\
   rag-ferncastle/data/ferncastle_seed.sql
7. Verify that the target project is correct and that running the seed will not overwrite existing data. Then execute the original SQL seed in the new project.
8. Verify the database:
   - Schema: ferncastle
   - customers: 15 rows
   - products: 30 rows
   - orders: 42 rows
   - order_items: 64 rows
   - Primary keys and foreign keys are valid.
   - Row Level Security is enabled on all four tables.
   - No public access policies have been added.
9. Save this prompt in prompts/02_supabase_setup.md.
10. Commit and push the new prompt after checking that it contains no credentials.

Security restrictions:

- Never print, commit, or expose API keys, passwords, database connection strings, or other secrets.
- Do not disable Row Level Security.
- Do not expose the database schema publicly.
- Do not modify the instructor's original SQL file.
- Do not modify previous homework projects.
- Do not implement the chatbot or index the policy yet.
- Do not make architecture or model decisions yet.
- If authentication or manual approval is required, ask me to complete that specific step.

At the end, report:

- Supabase project name and setup status.
- Database schema and verified row counts.
- Security verification results.
- Any manual actions still required from me.
- Git commit ID and status.
- Any issues or blockers.

Stop after completing the database setup and wait for further instructions.
