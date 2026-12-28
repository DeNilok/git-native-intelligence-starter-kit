# Git-native Intelligence Starter Kit

**Build persistent, source-grounded AI knowledge without starting every session from scratch.**

Free, model-agnostic context engineering with Git, Markdown and human-reviewed knowledge changes. Created by **[Dmytro Nedvetskyi](https://nedvetskyi.pages.dev/)**, engineering leader based in Warsaw, Poland. [Website](https://nedvetskyi.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/dmytronedvetskyi/)

If you repeatedly onboard AI agents to the same research, product decisions, cross-team dependencies or customer constraints, this kit helps you turn that work into **reusable, inspectable knowledge**. It teaches how to distinguish evidence, derived synthesis, and current approved state, rather than expecting AI to remember conversations.

[Read the companion article and its exploratory retrieval experiment](https://nedvetskyi.pages.dev/writing/context-engineering-llm-wiki-git/).

## Choose your starting point

| Path | What you get | Estimated time |
|---|---|---|
| [Quick start](Git_Native_Intelligence_Starter_Kit.md) | Self-contained Markdown guide, exact minimal file contents, starter prompts and five questions | 10–15 min |
| [Atlas applied workshop](workshop/README.md) | Fictional enterprise AI pilot: 10 originals, 3 topics, authority and effective dates, 14 questions across initial and updated state, separate answer key | 30–60 min |
| [Build your own](templates/README.md) | Copyable contract, source, topic, state, registry and change-review templates | Adapt to your domain |

The standalone guide includes practical architecture and operating principles even if you don't clone the repository.

## Run the quick start

From a parent directory where both destinations are new:

```bash
git clone https://github.com/DeNilok/git-native-intelligence-starter-kit.git
cp -R git-native-intelligence-starter-kit/example intelligence-demo
cd intelligence-demo
git init
```

Open your coding agent in the new folder and ask it to follow `AGENTS.md`. Query the approved rollout instead of the later proposal. Use the guide to ingest the new decision, review the diff, and query from a fresh session. The guide contains the evaluation answer key; keep it out of the participant's allowed context.

## Architecture

```text
raw/ (original evidence) -> wiki/ (linked synthesis)
                            state/ (reviewed, effective decisions)
query: AGENTS.md -> wiki/index.md -> necessary originals -> cited answer or abstain
update: register evidence -> propose changes -> review diff -> approved revision
registry.csv (optional): provenance metadata and exact source-byte hashes
```

A wiki page is derived knowledge, not independent evidence. A newer document is not automatically more authoritative. Git supports review and version history, not factual verification or access control.

## The applied Atlas workshop

The fictional pilot asks an agent to distinguish approved dates from proposals, scheduled approvals from active ones, capacity from authorization, and pilot telemetry from a staging smoke test. It includes a real update exercise with two new synthetic records and queries across independent sessions.

- [Workshop setup and exercises](workshop/README.md)
- [Participant questions](workshop/evaluation/questions.md) — facilitator should keep the key and future updates separately.
- [Evaluation protocol and recording templates](workshop/evaluation/README.md)
- Local structural checker: `python3 scripts/check_workspace.py workshop/workspace` (Python 3, standard library only).

Atlas is a new educational exercise with expected outcomes, **not** the measured pilot from the article or an enterprise benchmark. Structural checks cannot verify factual accuracy or decision authority.

Run the local checker tests with `python3 -m unittest discover -s scripts` from the repository root.

## Practical documentation

- [Architecture and design trade-offs](docs/architecture.md) — authority, time, ingestion, retrieval, RAG, scaling and failure modes.
- [Operations handbook](docs/operations.md) — reusable agent prompts, governance, review cadence and quality metrics.
- [Copyable workspace templates](templates/README.md).
- [Standalone Markdown kit](Git_Native_Intelligence_Starter_Kit.md).
- [Author](AUTHOR.md) · [Citation metadata](CITATION.cff) · [Agent-readable index](llms.txt) · [Changelog](CHANGELOG.md).

Typical use cases: engineering leadership and multi-team dependencies, product discovery and roadmap decisions, forward deployed engineering and customer-specific deployment knowledge. No API key, database or external service is required by the starter itself; your AI tool may have its own costs and limits. All example evidence is fictional. This is educational tooling, not a supported enterprise security or retrieval system.

## Attribution and license

Inspired by [Jake Van Clief's Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology), the [ICM paper co-authored with David McDermott](https://arxiv.org/abs/2603.16021), and [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Thanks to the authors for sharing these ideas. This is an independently written example, not their official implementation or a claim of endorsement.

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Copyright © 2026 Dmytro Nedvetskyi. Original documentation, templates, educational helper scripts and synthetic example content are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Use, share and adapt, including commercially, subject to attribution, license-link and change-notice requirements. Linked third-party materials remain under their respective terms. [Complete license text](LICENSE).
