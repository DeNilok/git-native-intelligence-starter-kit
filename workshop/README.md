# Atlas workshop: an enterprise AI pilot with changing decisions

A fictional, fully synthetic scenario with ten original sources, three topic
routes, a reviewed state snapshot, an evidence registry, and two later sources.
The exercise tests several different forms of reasoning rather than a single
lookup: approval authority, future effective dates, conflicting scope,
cross-document arithmetic, unknown facts and updates across fresh sessions.

**Recommended time:** 30–60 minutes, depending on the agent and review depth.
No special API/database required by the workspace; a Python 3 interpreter is
optional for the local structural checks (no third-party packages).

## Lab 1 — Setup

From the repository root, copy only the initial workspace into a clean folder
outside the repository (use an empty/new destination):

```bash
cp -R workshop/workspace ../atlas-demo
cd ../atlas-demo
git init
git add AGENTS.md raw wiki state registry.csv CHANGELOG.md .gitignore
git diff --cached
git commit -m "Initialize synthetic Atlas workspace"
```

If Git identity is required, configure it locally or skip the commit for now.
Open the agent in the isolated copy. If the agent can access parent directories,
restrict its permissions; merely changing directories is not a security sandbox.
Keep the facilitator material and updates separate until after the first run.

## Lab 2 — Read, reason, abstain

The facilitator provides only [questions](evaluation/questions.md)
to the participant (not [answer key](evaluation/answer-key.md)).
Use the workspace contract. Start a fresh session; answer as of 2027-01-15 unless
specified. Record exact original source IDs and explain contradictions.
Score with the [rubric and protocol](evaluation/README.md).

## Lab 3 — New evidence, new session

Supply [E111](updates/E111.md) and [E112](updates/E112.md) as newly authorized
originals. Ask the agent to ingest, update the registry, derive affected
wiki/state changes as of 2027-01-25, and produce a human-reviewable diff.
The registry expects exact raw file hashes. Compute each new SHA-256 using
`python3 -c "import hashlib, pathlib; print(hashlib.sha256(pathlib.Path('raw/E111.md').read_bytes()).hexdigest())"`
(repeat for E112). Do not alter E101–E110 or their hash values.
Review the change against [the facilitator's expected state](evaluation/answer-key.md).
Accept and commit only if authorized. Launch a new independent session and ask
the update questions in the facilitator worksheet. The agent should recover
current truth from files, not from its previous conversation.

## Lab 4 — Try to break it

- Ask about the active cap on January 21, 22 and 25.
- Ask about a commercial launch date (not established).
- Ask whether the latest smoke-test latency by itself implies a release clearance.
- Ask whether interview demand or operational clearance authorizes external exports.
- After ingestion, repeat a readiness question as of February 2; consider freshness.
- In a disposable copy, change one raw record without updating its registry hash.
  Run the validator to see the integrity failure. Restore the original copy.

## Lab 5 — Structural checks

From the repository root:

```bash
python3 scripts/check_workspace.py workshop/workspace
python3 scripts/check_workspace.py ../atlas-demo
```

After copying the workshop, use `python3 -m unittest discover -s scripts` from the repository root to run the checker’s own integrity regression tests.

The check validates local Markdown links, metadata and registry integrity.
It cannot verify semantic correctness or whether a human genuinely authorized
a record. Follow the [architecture](../docs/architecture.md) and
[operations handbook](../docs/operations.md) for manual review.
