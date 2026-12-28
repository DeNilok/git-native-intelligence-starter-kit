# Architecture: a knowledge operating model for AI agents

Version 0.2.0 · Dmytro Nedvetskyi · [Companion article](https://nedvetskyi.pages.dev/writing/context-engineering-llm-wiki-git/)

A persistent workspace is useful when the same body of work is revisited by different people or agents over time. The central problem is not making a model sound knowledgeable. It is making a claim traceable to evidence, distinguishing proposals from commitments, and keeping the active state correct after the evidence changes.

## 1. Separate responsibilities

| Component | Responsibility | Must not become |
|---|---|---|
| `AGENTS.md` | Task routing, tool boundary, escalation, answer contract | An ever-growing transcript |
| `raw/` | Original records, stable IDs, provenance, as-observed/effective dates | A folder of silently rewritten summaries |
| `registry.csv` | Searchable evidence metadata and SHA-256 integrity checks | A certification of factual truth |
| `wiki/` | Topic maps, synthesis, contradictions, related evidence | A second independent source of truth |
| `state/` | Accepted, time-scoped decisions and unresolved issues | A mirror of every proposal |
| `CHANGELOG.md` | Human-readable change history and review reference | Full conversation dumps |
| Git | Inspectable diffs, history, review and rollback | Authorization, encryption or automatic verification |

The arrows are not authority inheritance. A wiki summary that cites another wiki summary does not gain evidentiary weight. An answer must reach the original authorized evidence when correctness matters.

```mermaid
flowchart LR
    Q[Question] --> R[Route via topic index]
    R --> W[Relevant wiki and state]
    W --> E[Read necessary originals]
    E --> A[Answer with evidence or abstain]
    N[New source] --> S[Register and preserve original]
    S --> D[Proposed wiki and state diff]
    D --> H[Owner review]
    H --> G[Accepted Git revision]
    G --> R
```

## 2. Authority and time are different dimensions

A source should have a stable ID, provenance, observed date (when it was recorded), effective date (when a decision starts applying), and status. A policy or decision should name the approving authority and its scope. For external material, include the original location, access constraints, and retrieval time.

| Situation | Expected agent behavior |
|---|---|
| Newer proposal contradicts earlier approved decision | Report proposal and active decision separately |
| Approved change is not yet effective | Preserve current state; show the scheduled change |
| Two applicable approved records disagree | Look for explicit scope/supersession; otherwise mark conflict and escalate |
| Measurement is newer but measured a different environment | Do not substitute it for production or scoped evidence |
| Measurement exceeds its stated freshness window | Mark stale; ask for refreshed evidence |
| Feedback expresses a preference | Record observation; do not convert it into product approval |
| No evidence supports a fact | Answer UNRESOLVED; name the missing source |

A policy can delegate authority by domain: product scope, release approval, security authorization, and operational readiness are different decisions. Never assume one person's approval covers all four. An explicit supersession should identify affected fields; unchanged fields survive. Do not invent a universal priority rule: ask the owner to define it.

## 3. Retrieval is a budgeted workflow

1. Establish intention: historical fact, current state, comparison, or decision support.
2. Establish as-of date, scope, and required evidence types.
3. Read the small index and route to relevant topics.
4. Read the relevant originals, including conflicting or superseding sources; inspect current-state citations.
5. Compose a structured answer: conclusion, reasoning, exact source IDs, qualifications, unresolved questions.
6. If routing fails, expand the search in a bounded way instead of fabricating certainty.

For ambiguous queries, ask a clarifying question only when choosing an interpretation would materially change the answer. Record actual read events during evaluation; repeated reads count. File sizes are a text payload proxy, not provider tokens or cost.

## 4. Ingestion is a proposed transaction

- Classify the incoming item and register an immutable copy with source ID and hash.
- Map affected topics, decisions, dependencies, and expiry dates.
- Preserve the original; no source mutation merely to make the synthesis cleaner.
- Propose a delta to wiki and current state. Confirm explicit authority and effective date.
- Run structural checks and review claim-to-evidence alignment manually.
- Show a diff with before/after values and exact citations. Wait for the owner's approval before a commit, and obtain separate permission before pushing.
- Capture review decision and revision. A rejected change stays a proposal, not accepted state.

At larger scale, use pull requests/code owners, identity and access controls enforced by the hosting platform, data classification and an approved model environment; use least privilege for agents. A Git history can retain removed material; never commit secrets. If sensitive data was committed, coordinate incident response and authorized remediation; deleting a file in a later commit is not enough.

## 5. When to add infrastructure

| Signal | Reasonable next step |
|---|---|
| Small curated domain; routes stable | Markdown + Git + simple link/hash checks |
| More topics, frequent edits, search misses | Metadata index, full-text search, automated freshness checks |
| Long documents, paraphrase or semantic queries | Chunked search/vector RAG, filters and original-span citations |
| Many users or sensitive domains | Real authorization, segregated storage, review gates, audit and retention |
| Decisions depend on precise current data | Direct governed API/DB access; use the wiki to explain, not cache truth indefinitely |

An LLM wiki and RAG are complementary. Test both on the same eligible evidence, model/settings, questions, and answer rubric. Measure quality, provenance, retrieval overhead, and maintenance effort; do not assume one architecture wins.

## 6. Scale by routing boundaries, not one giant context file

A practical extension of the minimal architecture is a small root contract plus local context contracts per domain. The idea is inspired by the ICM context-boundary approach and LLM Wiki's maintained knowledge layer; the tree below is an original example, not either author's official implementation.

```text
intelligence/
  AGENTS.md                  # global rules; how to choose a domain
  CONTEXT.md                 # domain directory / routing map
  domains/
    product/
      CONTEXT.md             # scope, source types, owners, allowed outputs
      raw/
      wiki/
      state/
    engineering/
      CONTEXT.md
      raw/
      wiki/
      state/
    customer-delivery/
      CONTEXT.md
      raw/
      wiki/
      state/
  shared/
    glossary.md              # reviewed shared identifiers and definitions
    decision-index.md        # links to owning domains, not duplicate decisions
  evaluation/                # keep facilitator material outside agent access
  CHANGELOG.md
```

A root route should answer “where does this question belong?” A domain contract should answer “which evidence, authority and constraints govern this task?” The wiki then helps navigate specific topics. Keep domain instructions narrowly scoped and avoid repeating global policy; local contracts cannot relax global security restrictions.

For example, “Does this customer request change our delivery plan?” spans customer-delivery (observed constraint), product (approved direction) and engineering (capacity and dependencies). The owning domain retains its decision. Shared indexes link to it. Do not copy three competing versions into every domain.

**Routing rule:** begin with one relevant domain; expand to another only when the question, a cited dependency or a conflict requires it. State the attempted route if the answer fails. Record which topics actually contributed useful evidence. Review routes with frequent misses, not merely those with the most documents.

**Write rule:** one authoritative record per decision ID and owning domain. Cross-domain summaries link to owners and identify their own last-reviewed dates. When a decision changes, a Git diff identifies updated references and any stale downstream summaries. Make a retrieval regression test for recurring misses.

**Security rule:** directory boundaries are context boundaries, not permission boundaries. Split restricted knowledge into separately authorized storage or repositories and ensure the runtime enforces access. Never copy secrets or uncontrolled customer evidence into the shared area.

Use the [domain contract template](../templates/domain-context.md) for a new domain. Start with a flat structure when it suffices; only add routing levels when they reduce real ambiguity or repeated retrieval effort.

## 7. Failure modes to explicitly test

- Wiki drift: a cached topic is out of sync with original approved evidence.
- Route miss: a relevant cross-topic source is outside the chosen route.
- False supersession: newer timestamp masks an older active decision.
- Unauthorized commitment: an unapproved proposal or model suggestion becomes state.
- Scope mismatch: a staging metric is treated as production readiness.
- Context leakage: an agent reads the answer key, confidential sources or out-of-scope files.
- Cost regression: fewer evidence bytes but extra tool calls, time or tokens.
- Conflicting approvals: both plausible, no recorded precedence; the correct answer is escalation.

The [operations handbook](operations.md), [template pack](../templates/README.md), and [workshop](../workshop/README.md) turn these patterns into a hands-on workflow. This is a recommended design, not a claim that the toy example has enterprise-grade guarantees.
