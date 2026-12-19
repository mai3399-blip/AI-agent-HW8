# Ferncastle Home support bot

[Open the notebook in Colab](https://colab.research.google.com/github/mai3399-blip/AI-agent-HW8/blob/main/ferncastle_support.ipynb) · [Notebook source](ferncastle_support.ipynb) · [Approved plan](ARCHITECTURE.md) · [Assignment](AI_Agents_Homework_RAG_Ferncastle.pdf)

## Final submission

[All 15 live answers, expected results and grades](tests.md) | [T12 evidence guide](tests.md#t12-screenshot-guide) | [Codex prompts](prompts/)

The submitted notebook matches [c428b8b](https://github.com/mai3399-blip/AI-agent-HW8/tree/c428b8b), the implementation used in the [seventh official Colab run](tests.md#seventh-run). All 15 answers contained the core outcomes. **Strict review gave 13 passes and two partial answers.**

- **T3** gives the correct date and refund but suggests the sofa must be collected by the deadline. Section 5.1 allows pickup after a timely request.
- **T7** gives the correct sideboard return date and amount but asks customer care to confirm eligibility that the assignment treats as established.
- **T9** meets the required cancellation outcome. Its additional explanation of installments relies on a rule stated for returns.

The public notebook has no saved outputs. [The evaluation report](tests.md) preserves the actual answers, earlier test history and corrections. The [T12 guide](tests.md#t12-screenshot-guide) identifies the saved evidence for the submitted run.

## Reflection

**1. Which test was hardest, and why?**



The hardest test for me was T7 because the bot had to handle two damaged products, check different deadlines, and apply different warranty and return rules.



**2. Which failures came from retrieval, and which from the model?**



Some retrieval failures happened because the bot did not find all the relevant policy sections, so I added extra retrieval of important sections, such as the rules for counting days. In T3, the model had the correct information but did not clearly explain the difference between the deadline for requesting a return and the actual pickup date.



**3. What would you change before Maya puts the bot in front of real customers?**



I would test more situations, such as return requests on the last allowed day and returns of only some products from an order. I would also test more attempts to access other customers' orders and improve the bot's answers when the policy is not clear.

## Verification

Run `python -m unittest discover -s tests -v` from the project root with the notebook dependencies installed. All 51 offline tests passed on the submitted implementation. They use the local policy PDF, synthetic rows and simulated tool calls. The live grades above come from reviewing the saved Colab answers against the assignment.

## Start safely

**Colab and Jedi.** The first cell installs `jedi==0.19.2` because Colab can ship IPython 7.34.0 without its required Jedi package. This pin accepts Colab's Parso 0.8.8. It leaves IPython and Parso under Colab's management. If the only message in an existing session was that Jedi was missing, run the updated first cell and look for `No broken requirements found.` before continuing. The local compatibility check cannot certify the entire hosted runtime.

**Recovering from the Colab dependency conflict.** If you ran the old install cell, choose **Runtime → Disconnect and delete runtime**, then reopen the GitHub notebook above. Check that the first cell pins both `langchain==1.5.2` and `langgraph==1.2.12`. The former requires `langgraph>=1.2.12,<1.3.0`. Installing both together avoids relying on Colab's changing preinstalled LangChain version. Run the install cell alone first. Its `%pip check` covers the entire runtime. If Colab requests a session restart, restart before importing packages and rerun the check. Resolve any notebook dependency errors before continuing. For initial indexing, select INDEX again and stop after section 3.

Use a private runtime and review the cells before granting secret access. Never paste a key, password or connection string into notebook code, chat, screenshots, Git or a shared output. The public notebook contains no saved outputs. OpenAI usage can incur costs.

### Owner setup

The existing project is **ferncastle-hw8**, ref `zuwfdvmsgrnwyxvhnmiy`. The [migration](supabase/migrations/20261216000100_ferncastle_access.sql) was already applied once via SQL. Do not rerun it or the original seed. The seed drops the orders schema. To reproduce on a separate empty authorized installation, the prerequisites are the instructor's seeded tables, Supabase Postgres 17 and an administrator. Apply the migration once after verifying the target. The notebook explicitly checks the project ref.

Both new login roles were created without passwords. The owner must set **different** generated passwords privately. From a trusted local psql session connected as the project administrator using a secure prompt, run `\password fc_hw8_indexer` and `\password fc_hw8_reader` separately. Use the hidden interactive prompts. Store the values in a password manager. Do not put the administrator connection in Colab. No role needs public Data API access.

In Supabase **Connect**, select the [shared session pooler](https://supabase.com/docs/guides/database/connecting-to-postgres) on port 5432. Privately construct one connection URI per role using the displayed host, database postgres, username consisting of the role followed by a dot and the project ref, and that role's own URL-encoded password. The notebook also accepts the direct project host with the plain role name on IPv6-capable networks. It requires TLS and rejects the wrong project or role. Do not use a transaction pooler, public API key or administrator login.

In Colab's key icon panel, add the following secrets. Enable notebook access only for the current session's pair. Environment variables of the same names also work outside Colab.

| Secret name | Index runtime | Answer runtime |
|---|---|---|
| OPENAI_API_KEY | Embeddings | Question embeddings and model |
| FERNCASTLE_INDEX_DSN | fc_hw8_indexer only | Disable |
| FERNCASTLE_READ_DSN | Disable | fc_hw8_reader only |

1. **Index once.** Open a fresh runtime. Set INDEX to true in section 3. Run from the install cell through section 3 only. Compare the displayed tables to the PDF. Expect 26 verified chunks. A missing secret, revision mismatch or incomplete index stops the run. Disconnect and delete the runtime, reset INDEX to false and revoke index secret access.
2. **Answer.** Enable only the reader and OpenAI secrets. Start a fresh runtime and run through section 8. Section 3 verifies the existing index. Section 6 forces a real tool call with all six schemas and stops on failure. It does not switch models. Section 8 sends one example question. Edit its trusted customer selector and question for interactive tests.
3. **Evaluate.** RUN_ALL defaults to false. Enable it in section 9 to start a fresh conversation for each of the 15 questions. Expand events to check the retrieved passages, order rows and calculations. Review each answer against the original assignment outside the model context. The submission uses the saved seventh run.

## How answers are produced

- A single LangGraph loop uses LangChain ChatOpenAI, the Responses API and [gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna). MODEL and the exercise clock are defined once in section 1. The agent uses the fixed Monday, February 15, 2027 date. No test labels or expected answers enter its messages.
- pypdf reads the SHA-256-checked original from the repository or a pinned GitHub revision. The cover is retained for inspection. The contents list verifies 11 parent headings. The ordered body is reconstructed exactly after trimming margins and removing page headers. The 26 variable-length chunks follow numbered sections and subsections without sliding-window overlap. Tables and continuations stay together, with parent headings and source page ranges.
- [text-embedding-3-small](https://developers.openai.com/api/docs/models/text-embedding-3-small) embeds heading and text into 1,536 dimensions. A digest covers the PDF, parser output and embedding settings. A unique document/section key and insert-on-conflict protect reruns. Existing text is checked before reuse. A changed revision needs a separately authorized index run.
- **search_policy** starts with six cosine-ranked pgvector hits plus missing definitions and counting guidance. Topic cues select related section titles from the PDF outline. **read_sections** fetches missing text from the index, including relevant exceptions and membership guidance. The model can refine searches. The outline is navigation metadata. Only returned passages count as citation evidence.
- **list_orders** and **get_order** use fixed parameterized Psycopg queries. Every read runs in a fresh read-only transaction with a transaction-local customer setting. RLS and explicit ownership predicates filter orders and lines. A missing scope yields no personal rows. Catalog data is shared. Explicit order IDs are checked before model invocation. A foreign or unknown ID yields the same response. Only a note-presence flag is returned. Raw note instructions cannot reach the model.
- The application preloads owned summaries for personal questions, matches product words and repeated purchases, and retrieves full line details. Explicit references are checked first. Ambiguous product matches can still require clarification. Each conversation has independent state. A LangGraph tool node dispatches the six typed LangChain tools and returns actionable, sanitized errors to the same model.
- **calculate_money** requires one disposition per line of a single order. It computes a merchandise credit, exclusion or quantity-adjusted price difference. Percentage deductions attach to individual credits. There is one shared fee input per calculation. Original delivery and assembly count toward the invoice and enter the credit only when explicitly included. An uncredited original fee is never subtracted from merchandise. Decimal totals round half-up to cents.
- **calculate_date** takes a returned row key and a separate date column. It always returns elapsed days and can compute a deadline. Durations, rates and shared charges reference literal facts extracted from retrieved sections, including hyphenated periods and relative day phrases. The model remains responsible for choosing the correct rule, date field, eligibility and charge scope.
- Expand each event to inspect actual returned records, source text and calculation traces. External tracing is disabled. Tool validation, a bounded loop and checks for section IDs, order references, dates and dollar amounts reduce errors. These checks do not prove semantic correctness. A wrong clause, lost table alignment or an omitted line still requires review.

## Security and verification boundaries

The notebook operator controls the customer selection. A chat message cannot set it. The reader can set its own transaction context through direct SQL, so protect its credentials and the notebook runtime. This exercise assumes a trusted operator. A production app would need server-side authenticated identity. Neither business role inherits admin rights. The indexer has SELECT and INSERT on policy storage only among application tables. RLS remains enabled and neither application schema is granted to anon or authenticated. See [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) and [roles](https://supabase.com/docs/guides/database/postgres/roles).

Initial checks compared sorted full-row digests before and after migration for customers (15), products (30), orders (42) and order_items (64). All matched. Original role-based SQL checks covered missing scope, own and foreign orders, access grants, denied write plans and empty vector search. The evaluation fixes involve no database migration or new credentials.
