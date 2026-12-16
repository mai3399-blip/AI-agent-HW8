# Ferncastle Home support bot

[Open the notebook in Colab](https://colab.research.google.com/github/mai3399-blip/AI-agent-HW8/blob/main/ferncastle_support.ipynb) · [Notebook source](ferncastle_support.ipynb) · [Approved plan](ARCHITECTURE.md) · [Assignment](AI_Agents_Homework_RAG_Ferncastle.pdf)

## Final submission

[All 15 live answers, expected results and grades](tests.md) | [T12 evidence guide](tests.md#t12-screenshot-guide) | [Codex prompts](prompts/)

The [seventh official Colab evaluation](tests.md#seventh-run) of [c428b8b](https://github.com/mai3399-blip/AI-agent-HW8/tree/c428b8b) produced all 15 core outcomes. The strict audit counts 13 passes and two partial answers. T3 blurs the request and pickup deadlines. T7 gives the expected date and refund but hedges about sideboard eligibility. T8, T11 and T14 now meet the previously missed requirements.

The [sixth official Colab evaluation](tests.md#sixth-run) had 12 passes, one partial answer (T11) and two failures (T8 and T14). The following changes were tested in run seven.

- Price calculations show arithmetic for a purchase. The validator checks each order's retrieved price-match deadline before requiring a payable credit. It reads dollar amounts consistently across Markdown and common USD formats.
- The agent asks for a simple cited referral when the policy is silent. For an explicit referral with one verified contact passage, the application can supply the missing contact citation before validation. Supplied contact details still need evidence. This cannot supply a missing delivery rule or repair an unsupported citation.
- A zero deduction combined with a retrieved category exemption or waiver requires an explicit explanation. An amount of zero alone is insufficient.
- The checks still use text patterns and order references. Unexpected wording or ambiguous grouping may need manual review. The live run is the measure of final answer quality.

The [fifth official Colab evaluation](tests.md#fifth-run) passed 14 of 15 tests. T2, T3 and T7 now include the requested wording. T14 failed after three rejected drafts. The sixth run tested that change.

The fourth official Colab evaluation of `3153dce` met all 15 core outcomes. T2 reports the assembly charge without explicitly confirming the booking. T3 reports the correct restocking amount without spelling out the percentage. The public notebook is output-free. For the existing index, follow [Start safely](#start-safely) with INDEX off.

## Reflection

T12 was the hardest test because the refund depended on three different items and one shared pickup fee. In an early run, retrieval missed the return table for T7. In T12, the model had the right table but missed the coffee table fee. The logs also showed that our validator rejected a correct T8 answer because it expected credit for an expired order. Before Maya uses the bot with real customers, I would link each session to a verified login and send uncertain return decisions to a person for review.

## Development and testing

### Third run and offline replay

The validator recognizes bare dotted references such as `(5.1, 5.4)` and expands accepted references to `(Sections 5.1, 5.4)`. Every ID must occur in nonempty retrieved text. Standalone integer parentheses, dates, currency and percentages do not qualify. Use an explicit Section label for whole-number references. A year may be omitted when the month and day uniquely identify a verified date and any weekday agrees.

The money tool now matches a credited category to the retrieved return table and checks the retrieved membership exception before using the percentage. Its trace includes the source line. A conflicting explicit rate is rejected. The validator also checks saved calculations for missing rates. A price adjustment exposes the unit difference and total, verified against the line prices and quantity. The policy table parser depends on the indexed headings and row layout. Review category matching if the PDF changes.

The third-run replay used only events preceding each draft. It did not call a model, modify the saved notebook or contact Supabase. The interactive example and scenario runner produced 28 rejections. Of those, 12 passed offline validation, 9 still failed and 7 were withheld by the privacy filter.

| Saved attempts | Offline result |
|---|---|
| T5 all three, T6 first, T7 second and third, T8 all three, T10 first, T12 third, T15 first | Accepted. The earlier T10 draft used an unambiguous month and day. |
| Interactive example all three and T1 first two | Missing either warranty exclusions or the positive defect coverage and starting point. |
| T2 first and T7 first | Missing order and assembly details, or missing an alternative return assessment. |
| T12 first two | The original calculation omitted the retrieved category rate. Replaying the first tool inputs now applies it immediately. |
| T6 second and third, T11 all three, T15 second and third | Withheld text cannot be replayed. The saved trial timing and refund calculations were available for inspection. |

The two partial final answers now trigger more specific checks for positive warranty coverage and the distinction between a stated delivery limit and an undocumented offer. Offline acceptance alone cannot establish completeness or repeatability.

### Second live run and targeted corrections

All 21 rejected drafts in the seven failed cases logged a combined citation warning. The previous parser missed plural groups and skipped trailing IDs. The old trace did not retain the drafts, so it cannot establish which references were missing, misparsed or unsupported in each rejection.

- The validator now parses individual and grouped section numbers and checks each against nonempty text returned by search or exact reads. A heading in the outline is insufficient. An unsupported member invalidates the group. Use explicit IDs instead of ranges.
- T4, T5, T11 and T12 had the expected core calculations. T6 showed an all-excluded order being asked for a return deadline and delivery amount. T15 showed an unrelated line being requested and subsequently credited. The validator now scopes checks to requested items, rejects unrelated credits, and distinguishes time-based denials from cited final-sale rejections.
- T7 logged both damage deadlines and an alternative return cutoff but no settlement. The revised feedback asks for a separate calculation when quoting an eligible alternative. T9 counted the starting date as its own successor. T10 had only an elapsed interval and gave conditional advice. Relative successor dates, retrieved lead-time cutoffs and their comparison to the exercise clock are now checked explicitly.
- Expand **diagnostic** events to inspect rejected drafts, extracted and retrieved IDs, missing or malformed references, unsupported IDs and specific retry reasons. Sensitive or untrusted drafts are withheld. Do not publish unreviewed traces. The validator checks evidence membership, not whether every cited passage semantically supports every sentence.

Local checks include saved evidence replay and simulated answers. A replay supplies the tool inputs or draft explicitly and cannot show that the model will independently choose them. The fourth run is reported separately in [tests.md](tests.md).

### What the first run established

| Evidence in the saved run | Correction |
|---|---|
| T1 and T2 omitted facts already present in the retrieved text or order details. T6 lacked the component warranty text. | Check answer coverage and fetch related sections by their indexed headings. |
| T3, T4, T5 and T12 ended in the old two-attempt validation fallback. None logged a successful deadline offset. T4 also subtracted original delivery from a merchandise-only credit. | Provide precise retry feedback, date anchors and separate invoice and credit accounting. |
| T7 reported rejected date calls. Its retrieved passages lacked the return-window table. T8 computed elapsed intervals but omitted an older cutoff. | Retrieve related topics, distinguish elapsed time from an offset and check dates by order. |
| T9 and T11 returned no successful money or date calculations. T10 only searched policy. | Preload customer-scoped evidence, check relevant calculations and require specific delivery evidence. |
| T13, T14 and T15 had successful baseline outcomes. | Preserve the ownership gate and note isolation. Test policy silence and topic boundaries again. |

The old log stored successful calls only. The exact rejected arguments and draft validation reasons cannot be recovered. No saved output establishes a recursion-limit failure. The new log separates database, retrieval, tool validation, calculation, model-call, execution-limit and final-answer issues. It records missing evidence and attempt numbers, without raw provider errors or private reasoning. An answer that exhausts repair attempts is marked for review.

### Offline regression checks and live retest

With the first cell's packages installed, run `python -m unittest discover -s tests -v` at the project root. The tests load notebook definitions, use the local PDF, supply synthetic rows and simulate model/tool calls. They require no credentials or live database. A separate offline replay used saved first-run rows with manually selected operands to check date and money arithmetic. Neither check measures the live model's choice of evidence.

For the live retest, run sections 1–8 in a clean reader runtime, then enable RUN_ALL in section 9. Inspect each full response against the PDF, including omissions, exceptions, dates and cited sections. Expand diagnostics and check each calculation against its source row and passage. Preserve the first-run failures and rerun evidence separately. Do not treat the absence of a diagnostic as a passing grade.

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
3. **Evaluate.** RUN_ALL defaults to false. Enable it in section 9 to start separate conversations for all 15 messages. Review failures against the original PDF outside model context. Preserve complete answers and failed attempts in tests.md during final evaluation. Capture T12's run ID, expanded database rows, full policy passages, arithmetic and answer together. Check screenshots for secrets. See [tests.md](tests.md) for the completed evaluation.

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
