# Git-native Intelligence Starter Kit

**Free, model-agnostic context engineering with Git, Markdown and source-grounded AI agents.**

Created by **[Dmytro Nedvetskyi](https://nedvetskyi.pages.dev/)**, an engineering leader based in Warsaw, Poland. [Website](https://nedvetskyi.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/dmytronedvetskyi/).

This starter shows how to build a small persistent knowledge workspace with original evidence, a maintained wiki and approved current state. An agent retrieves appropriate sources instead of treating every document as equally authoritative. Git makes knowledge changes inspectable and reviewable.

## Get started

- **[Download or read the complete standalone Markdown guide](Git_Native_Intelligence_Starter_Kit.md)** — including exact file contents, agent prompt, exercises and an evaluation protocol.
- **[Explore the ready-to-use synthetic workspace](example/AGENTS.md).**

To run the example without editing this public project, clone and copy the sample into a new workspace:

```bash
git clone https://github.com/DeNilok/git-native-intelligence-starter-kit.git
cp -R git-native-intelligence-starter-kit/example intelligence-demo
cd intelligence-demo
git init
```

Open your coding agent in that new folder and ask it to follow `AGENTS.md`. Review the generated diff before making commits. The guide contains the evaluation answer key; do not make it available to the participant during a controlled test.

## Architecture

```text
raw/ (evidence) -> wiki/ (derived context) -> state/ (reviewed decisions)
  query: AGENTS.md -> wiki/index.md -> relevant sources -> cited answer
  update: add evidence -> propose changes -> review diff -> commit
```

The example intentionally distinguishes an approved decision from a later proposal. An exercise adds a new approved decision; subsequent sessions should recognize the correct current state without overwriting original evidence.

## Documentation and attribution

- [Standalone starter guide](Git_Native_Intelligence_Starter_Kit.md)
- [Starter author and professional links](AUTHOR.md)
- [Citation metadata](CITATION.cff)
- [Agent-readable project index](llms.txt)

Inspired by [Jake Van Clief's Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology), the [ICM paper co-authored with David McDermott](https://arxiv.org/abs/2603.16021), and [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Thanks to the authors for sharing these ideas. This is an independently written example, not their official implementation or a claim of endorsement.

No API key, database or external service is required by the template; your AI tool may have its own costs. This repository contains synthetic examples only, not the author's private workspace. It is an educational starter, not a production-ready security or retrieval system.

## License

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Copyright © 2026 Dmytro Nedvetskyi. The original documentation, template and synthetic example content in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You can use, share and adapt them, including commercially, subject to the license's attribution, license-link and change-notice requirements. Linked third-party materials remain under their respective terms.

See the [complete license text](LICENSE).
