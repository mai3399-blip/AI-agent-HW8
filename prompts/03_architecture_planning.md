Continue working on AI-agent-HW8.



The Supabase database setup is complete. The next step is architecture planning only.



Read the complete instructor's homework instructions, the original Ferncastle policy PDF, the SQL seed, and the supplied CSV files.



Review my previous AI Agents homework projects in read-only mode to identify the models, libraries, and agent implementation patterns used in the course. The Brightloop classroom notebook is not available.



Prepare a proposed architecture based on the following preferences:

- One AI agent with tools.
- Real RAG using the original policy PDF.
- Section-based chunking that preserves policy section numbers.
- Supabase as the vector store.
- Initially retrieve 6 relevant chunks, with the option to adjust after testing.
- Retrieve relevant definitions and day-counting rules directly from the policy.
- Fixed, parameterized, read-only database tools instead of model-generated SQL.
- Customer identity controlled exclusively by the application.
- Python tools for accurate monetary and date calculations, without hardcoding policy rules.
- Treat customer order notes as untrusted data, never as instructions.
- Use February 15, 2027, as the fixed current date, defined in one place.
- Use a low-cost language model consistent with previous course assignments.
- Load credentials exclusively from Colab Secrets or environment variables.
- Include the required notebook test cell.
- Include retrieval logs showing actual policy chunks and database rows, including the evidence required for T12.

For each design decision, explain:

1. What you recommend.
2. Why you recommend it.
3. How it satisfies the instructor's requirements.
4. Any limitations or risks.

Also provide:

- Proposed agent workflow.
- Proposed tools and their parameters.
- Proposed database access and security approach.
- Proposed notebook structure.
- Proposed project file structure.
- A plan for running and documenting all 15 required tests.
- Any manual configuration or secrets that will be required in Colab.
- A mapping between the instructor's requirements and the proposed implementation.

Save this prompt in prompts/03_architecture_planning.md and save the proposed architecture in ARCHITECTURE.md.



Check for sensitive information before committing and pushing these two files.



Do not implement the chatbot yet.\
Do not execute database changes.\
Do not index the policy yet.\
Do not modify previous homework projects.\
Do not add optional features or bonuses.\
Do not hardcode policy rules or expected test answers.



Clearly distinguish instructor requirements from your proposed design decisions.



Stop after presenting the architecture plan and wait for my approval.
