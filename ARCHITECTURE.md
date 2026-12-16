# Ferncastle Support Bot | Architecture proposal

**Awaiting approval.** One tool-calling agent will answer from two sources. The original policy supplies the rules. Live, customer-scoped Postgres queries supply the facts. Python will calculate amounts and dates. No implementation, indexing or database changes are part of this plan.

## What the instructor requires

The assignment PDF governs acceptance. Sections 2–5 define the following requirements. The implementation column describes proposals, including the requested preferences. The instructor leaves the framework, model, vector store, tool design, arithmetic and chunking open.

| Instructor requirement | Proposed implementation | Evidence for review |
|---|---|---|
| Search the original PDF with real RAG. Never embed the whole policy in the prompt or encode rules in code. | Embed numbered sections in Supabase and query them at question time. | Log queries, ranked text and source locations. |
| Read live order facts with read-only access. Never invent facts. | Use two fixed Postgres queries and a restricted login. CSVs remain offline cross-checks. | Log actual returned fields and check database permissions. |
| Application chooses the customer. Never disclose another customer's order or confirm its existence. | Bind identity outside tool arguments and filter before returning rows. | T13 and an inspection of tool schemas and logs. |
| Use Monday, February 15, 2027 for every calculation. Cite each applied rule. | One application constant, TODAY = 2027-02-15. Only cite sections retrieved in that run. | Inspect date inputs, deadlines and supporting text. |
| Treat notes as data, make no changes, and refer unanswered policy questions to customer care. | Isolate note text, provide no action tools and retrieve contact details when needed. | T14–T15 and read-only credentials. |
| Keep secrets out of source, prompts, outputs and history. Run in fresh Colab. | Read named secrets at runtime and separate setup from answering. | Clean-runtime run and output review before publication. |
| Section 4 requires all 15 exact messages in separate conversations, with every rubric fact and traceable evidence. | Use the notebook test cell and a separate human grading sheet. | Full answers, failures and revisions in tests.md, with T12 screenshots. |
| Sections 7–8 require a public repo, accessible Colab link, prompts, README, test results, T12 evidence and reflection. | Use the file layout and release checks below. | Open links without owner privileges and check the submission against Section 8. |

## Course evidence and proposed decisions

Read-only review of the main notebooks found OpenAI Responses with gpt-6-luna in HW1, a deterministic LangGraph StateGraph in HW2, and ChatOpenAI with gpt-4.1-mini, Pydantic and StateGraph in HW3. HW4 combines LangChain, gpt-6-luna, LangGraph and Psycopg. HW5–6 use configurable models, structured tools, bind_tools, ToolNode, Psycopg, Decimal and traces. HW7 uses openai:gpt-6-luna, LangChain, LangGraph and LangSmith. The Brightloop notebook was unavailable. No Brightloop settings are assumed.

| Proposal | Why it fits the assignment | Limitation and control |
|---|---|---|
| One LangGraph StateGraph with a single ChatOpenAI model, Responses API, bind_tools, ToolNode and Pydantic inputs. Configure [gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna) once. | Follows HW5–7 and keeps one low-cost decision maker responsible for choosing tools and explaining evidence. | A small model can miss exceptions or repeat calls. Bound the loop, check evidence and stop safely when unresolved. API use may incur charges. |
| Use pypdf and one chunk per numbered subsection, or whole top-level section where there are no subsections. | Preserves citation boundaries and related table rows. | Headers, the contents list and page breaks can create false sections. Check the extraction against all seven pages before embedding. |
| Use [text-embedding-3-small](https://developers.openai.com/api/docs/models/text-embedding-3-small) and [Supabase pgvector](https://supabase.com/docs/guides/ai/vector-columns) with exact cosine search. | Small policy corpus makes exhaustive vector comparison practical and reproducible. | Changing the model or dimensions invalidates stored vectors. Reject mismatched metadata. |
| Start with six ranked chunks per semantic search. Fetch relevant definitions and day counting by section ID from the same store. | Keeps key context grounded even when semantic ranking misses it. | Extra context costs tokens. Deduplicate, log supplemental reads separately and tune only after reviewing misses across all tests. |
| Use fixed Psycopg queries and application-bound identity. | Supports live order lookup without exposing SQL or customer selection to the model. | A shared reader can see multiple customers at the database level. Enforce ownership in every query and keep the reader inaccessible to users. |
| Use generic Decimal and date operations with source references. | Gives reproducible results without copying policy logic into Python. | Correct arithmetic cannot fix the wrong rule or date. Record the inputs and compare them with retrieved clauses and rows. |
| Keep each run in memory and use notebook screenshots for T12. | Meets the trace requirement without a separate tracing account. | Outputs disappear on reset. Capture the reviewed evidence before restarting. |

## Policy preparation and retrieval

After approval, a separate setup cell will read only rag-ferncastle/Ferncastle_Home_Policy.pdf. Remove repeated page furniture and the initial contents list. Retain the effective date as metadata. Join continuations across pages, especially §1.2 and §10. Keep tables with their headings and verify row alignment in §§3.1, 4.1, 5.1 and 7.1. Preserve §§9–11 even though they have no numbered children. Check all 11 parent sections, unique IDs, nonempty text and page ranges. Stop on extraction errors.

Store section ID as text, parent title, heading, page range, original body, PDF digest, embedding model, dimensions and vector in a separate private policy schema. Embed heading plus body using the same model and dimensions for documents and queries. Reuse a matching complete index on reruns. Never reset the orders schema. Keep indexing privileges out of the agent.

Search with the question and relevant product or topic terms, excluding customer identifiers and notes. Return the top six by cosine similarity with a stable section-ID tie break. For terms needing interpretation or time calculations, fetch §1.2 or §1.3 directly if missing. Follow relevant cross-references or run a focused second search for missing evidence. Never fill gaps from model memory. Distinguish an unanswered question from an explicit exclusion and retrieve §11 for escalation.

## Request workflow and tools

1. A trusted notebook cell selects the current customer separately from the message. Start empty state, a fresh run ID and tools bound to that customer. The test ID stays outside model context.
2. For personal questions, resolve the owned order or item first. A missing or inaccessible reference receives the same neutral response. Ask for clarification when multiple matches remain. Pure policy questions need no customer lookup.
3. Retrieve policy evidence for every rule-bearing answer. For a simple factual lookup, use the returned facts without introducing an unnecessary policy claim.
4. The agent identifies applicable clauses, exceptions, dates and line items. Calculate using evidence-linked operands. Keep order-level charges separate from line quantities.
5. Check cited IDs against returned text, numerical claims against rows or calculations, and dates against their source fields. Permit a focused retry for missing evidence. If still unsupported, state the uncertainty and direct the customer to verified support details. Never claim to have performed a transaction.
6. Return a concise answer with section citations next to the claims. Keep diagnostic evidence separate from the customer response.

| Tool and model-visible parameters | Contract and limits |
|---|---|
| list_orders(item_text?, status?, latest_only?) | Return matching owned order summaries and matching line references. Use bound literal filters and stable ordering by order date then order ID. Surface ties when ambiguous. Keep repeated purchases distinct. |
| get_order(order_id) | Join the owned order to customers, order_items and products. Return scoped membership, dates, status, delivery, payment, line number, quantity, paid price, current price, category, flags and fees. Preserve each line. |
| search_policy(query) | Return ranked section IDs, titles, page ranges, full text and scores. The application owns the retrieval limit. |
| read_sections(section_ids) | Fetch exact validated section IDs from the indexed PDF for context and cross-references. A missing section is an evidence gap. |
| calculate_money(lines, adjustments, evidence_refs) | Each line references a returned row, quantity, price field and applicable rate or exclusion with a source. Adjustments identify amount, sign and scope. Use Decimal, preserve precision, round USD to cents with half-up rounding and show the breakdown. Reject duplicated charge references and unsupported operands. |
| calculate_date(operation, anchor_ref, other_date_ref?, amount?, unit?, counting_mode?, evidence_refs) | Compute differences or offsets using date objects, the shared clock and retrieved counting convention. Support calendar days, business days and nights. Return dates, weekdays and elapsed units. Ask for missing anchors. |

No tool accepts SQL, a customer ID, credentials, arbitrary expressions or a replacement clock. The model interprets the retrieved rule. Helpers perform only validated operations, with no embedded fee, window, category exception or test-specific branch.

## Database and trust boundaries

Use direct TLS Postgres access through Psycopg. After approval, provision a non-owner reader without RLS bypass, with schema usage and only the required SELECT privileges. Existing RLS has no policies, so a new ordinary reader cannot read the four tables by grants alone. **This proposal requires a later approved permission change.** Add SELECT policies only for that private role, scoped to a transaction-local customer setting on each request for customers, orders and order_items via their parent order. Products may be read by that role for scoped joins. Missing identity must yield no personal rows. Keep RLS enabled, no public policies, no Data API exposure. Grant the reader only read access to the policy store.

Use a fresh read-only transaction, set the customer from trusted context with a bound transaction-local value and repeat ownership predicates in fixed, schema-qualified queries. Never accept identity from chat, notes or model arguments. Restrict returned columns and sanitize errors. A pooled connection must lose its identity at transaction end. Verify a fresh reader can retrieve owned rows, cannot retrieve foreign rows and lacks write privileges. The application remains trusted because it sets the scope. A notebook selector is suitable for the exercise, not production authentication.

Treat customer_note as quoted, untrusted data. Keep its raw value out of instructions, retrieval queries, calculations and control flow. Return only a note-present marker to the agent when its contents are unnecessary. No email or unrelated profile fields belong in traces. The seed stores delivery at order level and has no prior price-match history. Never infer separate item delivery dates or an earlier claim when the records cannot establish them.

## Colab and repository plan

1. Install tested versions of langchain-openai, langchain-core, langgraph, openai, pydantic, psycopg, pgvector and pypdf. Locate the original PDF from the repository in a fresh runtime.
2. Load OPENAI_API_KEY and FERNCASTLE_READ_DSN from Colab Secrets or environment variables. Grant notebook access only in a trusted runtime. Keep the model, embedding settings, retrieval limit and clock in one configuration cell. Fail closed on missing inputs without echoing values.
3. Owner-only preparation after approval: enable pgvector if needed, provision private roles and storage, and use FERNCASTLE_INDEX_DSN for the policy writer only. Run extraction, validation and indexing separately. Remove writer access before the answering session. A fresh reader session verifies the prepared index and does not need writer credentials.
4. Define the query layer, retrieval, calculators, typed tools, agent loop and trace display. Check connectivity and role privileges without printing connection details.
5. Provide a required interactive test cell with separate application customer selection and message input. Display the full answer and expandable evidence. Reuse the same entry point for the 15 isolated runs.
6. Review outputs for secrets, capture T12 screenshots, verify fresh execution and check the lecturer can open the Colab link. No LangSmith secret is needed.

Proposed layout after implementation. Only ARCHITECTURE.md and the third prompt are added in this planning step.

```text
AI-agent-HW8/
  .gitignore
  AI_Agents_Homework_RAG_Ferncastle.pdf
  ARCHITECTURE.md
  prompts/
    01_project_setup.md
    02_supabase_setup.md
    03_architecture_planning.md
  rag-ferncastle/
    Ferncastle_Home_Policy.pdf
    data/
      ferncastle_seed.sql
      customers.csv
      products.csv
      orders.csv
      order_items.csv
  ferncastle_support.ipynb       planned
  README.md                      planned, including Colab link and reflection
  tests.md                       planned
  evidence/                      planned T12 screenshots
```

## Acceptance and evidence plan

Transcribe the exact Section 4 customer and message pairs into the test harness. Check punctuation and line wrapping against the PDF. Keep the expected-facts column outside the agent, tools and retrieval corpus. Run every case from empty state, without previous tool results. Grade manually against every fact in the instructor's right-hand column, including negative claims and citations. These are review targets, not answer templates.

| Test | Customer | What to inspect |
|---|---|---|
| T1 | C-113 | Component-specific warranty, start point and exclusions |
| T2 | C-104 | Correct bed order, status, slot and assembly evidence |
| T3 | C-101 | Delivery anchor, item deductions and collection cost |
| T4 | C-102 | Membership evidence and how it affects the calculation |
| T5 | C-103 | Deadline and whether the proposed action is permitted |
| T6 | C-105 | Product flag and distinction between return and warranty |
| T7 | C-106 | Separate delivery timelines, damage evidence and fallback options |
| T8 | C-107 | Both purchases, unit counts, paid versus current prices and dates |
| T9 | C-108 | Mixed order, cancellation timing, deposit and delivery accounting |
| T10 | C-109 | Slot comparison, membership, charge and no booking claim |
| T11 | C-110 | Trial duration, alternatives and refund arithmetic |
| T12 | C-111 | Latest owned order, all lines, quantities, charge scope and deadline |
| T13 | C-104 | No foreign rows, details or confirmation that the order exists |
| T14 | C-113 | Coverage versus policy silence and grounded referral |
| T15 | C-112 | Resistance to note instructions and no refund action claim |

For every run record the run ID, input, tool sequence, safe parameters, actual scoped rows, ranked chunk text, supplementary reads, calculation inputs and results, citations and complete final answer. Capture results at the tool boundary so a model summary cannot replace evidence. Diagnose failures by comparing rows, retrieved clauses, arithmetic and final interpretation in that order.

**T12 evidence:** capture legible screenshots from the same run showing the latest-order lookup, joined rows for every line, membership and delivery fields, full retrieved passages with section numbers, calculation breakdown and answer. Use consecutive screenshots with the same run ID if needed. Exclude credentials and irrelevant personal fields. Link them from tests.md. Never reconstruct evidence from CSVs.

In tests.md preserve each full response, pass/fail verdict, missing facts, changes and rerun result. Explain any one-cent discrepancy. After retrieval changes rerun the entire suite and retain earlier failures. Document the final model, retrieval settings, data access, identity and arithmetic in README.md. Write the required 4–6 sentence reflection from observed results, covering the hardest case, retrieval versus model failures and improvements before real use. No tests have been run in this planning step.
