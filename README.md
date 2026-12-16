# Ferncastle Home support bot

[Open the notebook in Colab](https://colab.research.google.com/github/mai3399-blip/AI-agent-HW8/blob/main/ferncastle_support.ipynb) · [Notebook source](ferncastle_support.ipynb) · [Approved plan](ARCHITECTURE.md) · [Assignment](AI_Agents_Homework_RAG_Ferncastle.pdf)

**Initial implementation.** The restricted database roles and empty vector table are in place. The first live embedding run, account-specific model check and all 15 graded scenarios are pending. No generated answer or simulated result counts as a pass.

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
3. **Evaluate later.** RUN_ALL defaults to false. Enable it in section 9 to start separate conversations for all 15 messages. Review failures against the original PDF outside model context. Preserve complete answers and failed attempts in tests.md during final evaluation. Capture T12's run ID, expanded database rows, full policy passages, arithmetic and answer together. Check screenshots for secrets. The reflection and graded results belong to that later stage.

## How answers are produced

- A single LangGraph loop uses LangChain ChatOpenAI, the Responses API and [gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna). MODEL and the exercise clock are defined once in section 1. The agent uses the fixed Monday, February 15, 2027 date. No test labels or expected answers enter its messages.
- pypdf reads the SHA-256-checked original from the repository or a pinned GitHub revision. The cover is retained for inspection. The contents list verifies 11 parent headings. The ordered body is reconstructed exactly after trimming margins and removing page headers. Subsections, tables and continuations stay together, with parent headings and source page ranges.
- [text-embedding-3-small](https://developers.openai.com/api/docs/models/text-embedding-3-small) embeds heading and text into 1,536 dimensions. A digest covers the PDF, parser output and embedding settings. A unique document/section key and insert-on-conflict protect reruns. Existing text is checked before reuse. A changed revision needs a separately authorized index run.
- **search_policy** uses exact cosine ranking over private pgvector data, initially six hits. It can supplement missing definitions and counting guidance from §§1.2–1.3. **read_sections** follows references by ID. The model can refine searches. Logs distinguish scored hits from exact reads. The model sees retrieved passages only.
- **list_orders** and **get_order** use fixed parameterized Psycopg queries. Every read runs in a fresh read-only transaction with a transaction-local customer setting. RLS and explicit ownership predicates filter orders and lines. A missing scope yields no personal rows. Catalog data is shared. Explicit order IDs are checked before model invocation. A foreign or unknown ID yields the same response. Only a note-presence flag is returned. Raw note instructions cannot reach the model.
- **calculate_money** uses observed line references, signed Decimal terms, retrieved quotes, quantity, duplicate checks and half-up cent rounding. **calculate_date** uses recorded dates, TODAY and generic calendar, night, business-day or year operations. The agent selects applicable clauses, exclusions and grouping. The tools do not contain policy schedules or expected results.
- Expand each event to inspect actual returned records, source text and calculation traces. External tracing is disabled. Tool validation, a bounded loop and checks for section IDs, order references, dates and dollar amounts reduce errors. These checks do not prove semantic correctness. A wrong clause, lost table alignment or an omitted line still requires review.

## Security and verification boundaries

The notebook operator controls the customer selection. A chat message cannot set it. The reader can set its own transaction context through direct SQL, so protect its credentials and the notebook runtime. This exercise assumes a trusted operator. A production app would need server-side authenticated identity. Neither business role inherits admin rights. The indexer has SELECT and INSERT on policy storage only among application tables. RLS remains enabled and neither application schema is granted to anon or authenticated. See [Supabase RLS](https://supabase.com/docs/guides/database/postgres/row-level-security) and [roles](https://supabase.com/docs/guides/database/postgres/roles).

Initial checks compared sorted full-row digests before and after migration for customers (15), products (30), orders (42) and order_items (64). All matched. Live role-based SQL checks covered missing scope, own and foreign orders, access grants, denied write plans and empty vector search. These used administrative SET ROLE, not password logins. Local checks covered notebook validity, extraction, tool schemas, date and money arithmetic, a simulated model/tool exchange and simulated index reuse. No live model output, policy embeddings or final scenario scores are claimed.
