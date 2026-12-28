# Copyable templates

These templates are a starting point for your own private, authorized workspace.

1. Copy the file contracts below into an empty directory; do not copy the public workshop's fictional facts.
2. Replace placeholders, define scope and authorities, and connect only approved input sources.
3. Use `raw/` for originals, `wiki/` for derived summaries, `state/` for the reviewed effective state, and `registry.csv` for hashes when useful.
4. Use the [operations handbook](../docs/operations.md) for setup, query, ingestion and freshness prompts.

Templates:
- [Workspace contract](AGENTS.md) — task routing and authority map.
- [Domain context contract](domain-context.md) — local scope, decision authority and cross-domain routing.
- [Source record](source-record.md) — provenance, status, authority and supersession.
- [Wiki topic](wiki-topic.md) — derived synthesis, conflicting evidence and review queue.
- [Current state](current-state.md) — effective decisions, constraints, uncertainty and next review.
- [Change proposal](change-proposal.md) — reviewable before/after state changes.
- [Registry header](registry.csv) — one row per original record; SHA-256 over exact raw file bytes.

A real source may be a binary attachment or externally governed document. The simple validator expects local Markdown records; adapt metadata and storage policy for your actual environment. Never store secrets or confidential records in an unapproved repository. Original starter templates by [Dmytro Nedvetskyi](https://nedvetskyi.pages.dev/), CC BY 4.0.
