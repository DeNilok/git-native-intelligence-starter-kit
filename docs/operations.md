# Operations handbook: from first workspace to recurring use

Use these workflows with any coding agent or with a human reviewer. Everything below assumes explicit authorization to access the workspace. Do not copy real confidential data into the public starter project.

## Start with one bounded problem

Choose a domain with repeated questions, changing evidence, and a real owner. Examples:
- Engineering leadership: ownership, cross-team decisions, dependencies, delivery readiness.
- Product management: discovery evidence, validated hypotheses, roadmap commitments, outcome metrics.
- Forward deployed engineering: customer-specific constraints, implementation observations, reusable patterns, rollout gates.

Write down one business outcome, the intended readers, what is authoritative, what is out of scope, and a clear escalation owner. Start with 10–30 approved, non-sensitive records. Don't ingest every meeting, email or wiki export by default.

## Four useful agent prompts

### A. Bootstrap an existing knowledge domain

```text
Use only <approved input folder> and <new workspace folder>.
Read the workspace contract. Propose a small topic taxonomy and decision
authority map; list uncertainties rather than inventing rules. For each
source, retain provenance, stable ID, status, observed/effective dates,
and content hash when a registry is used. Identify duplicates without
removing originals. Draft wiki routes and current state only from the
evidence. Show the file tree, unresolved conflicts and diff. Do not
commit, publish, access unrelated files, or change permissions.
```

### B. Answer from persistent knowledge

```text
Follow the workspace contract. Answer <question> as of <date>, scope
<domain/team/customer>. Route through the topic index. Read the minimum
original sources needed, including any relevant contradictions or
supersessions. Return conclusion, scope/date, source IDs, reasoning,
confidence limits and unresolved issues. If insufficient, say UNRESOLVED.
Do not modify files. If logging is required, record actual tool reads.
```

### C. Ingest a change (prepare, don't accept)

```text
Ingest the authorized source <path> into the workspace. Preserve
its original content and provenance. Do not rewrite existing raw sources.
List affected topics, current state and open conflicts. Distinguish a
proposal from an approved effective change. Add or update the registry,
draft the wiki and state changes, and append a proposed changelog entry.
Check links and hashes. Return the before/after values with IDs, any
required owner approvals, and the complete Git diff. Stop for review.
```

### D. Fresh-session maintenance review

```text
Audit the workspace as of <date> without changing files. Find stale
claims, broken evidence links, duplicate IDs, unresolved contradictions,
pending scheduled decisions, abandoned topics and scope mismatches.
Prioritize by effect on decisions and name the relevant owners.
Return a proposed maintenance plan; do not rewrite or commit anything.
```

## A practical operating cadence

| Trigger | Who reviews | Deliverable |
|---|---|---|
| New source | Knowledge steward / source owner | Registered original, proposed wiki/state delta |
| Decision changed | Domain decision owner | Explicit approval, scope, effective date and supersession |
| Weekly or at risk change | Steward | Freshness and conflict queue; ownership and next step |
| Before consequential action | Decision owner | Verified primary evidence, no unresolved blocking conditions |
| Monthly or after routing changes | Evaluation owner | Regression run with versioned questions and error analysis |

Cadence is an illustrative suggestion, not a universal SLA. The organization defines freshness, approval and retention by domain. For a small personal workspace, the same person may own multiple roles; in a team, separate them where stakes justify it.

## Review checklist

- [ ] Source authorized for this workspace and AI environment; no credentials or private data in a public repo.
- [ ] Source ID unique; original recorded with provenance, observed/effective dates and status.
- [ ] Authority/scope explicit; effective changes actually apply as of the requested date.
- [ ] Contradictions preserved and open conflicts surfaced.
- [ ] Original records unchanged; registry checks pass.
- [ ] Wiki and state claims independently checked against citations.
- [ ] Changed state is not accepted until the relevant owner approves.
- [ ] Diff and changelog explain the change; no unrelated edits.
- [ ] Read-only answer and evaluation sessions do not expose the answer key.
- [ ] No push, messages, external access or automated operational action without authorization.

## How to measure usefulness rather than just activity

Measure accuracy and correct abstention, source-grounding, time to answer, retrieval bytes, actual provider-reported token and latency metrics when available, and review/maintenance effort. For decision workflows, also track how often a response uses stale or superseded evidence, how often a human corrects state, and whether relevant decisions are actually taken.

Keep a baseline, repeated results, model/runtime configuration, corpus revision and actual read log. Separate measured quantities from estimates. A small synthetic workshop helps debug behavior, not establish production performance. See [evaluation](../workshop/evaluation/README.md) for a reproducible procedure.
