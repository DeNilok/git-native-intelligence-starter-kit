# Reproducible evaluation protocol

The Atlas corpus is an educational example, **not an experiment result**.
The public companion article reports a different small synthetic pilot;
do not transfer its measured percentages to this workshop.

## Frozen baseline

1. Record the repository commit, initial workspace copy, exact questions,
   model, runtime, configuration (including available tools) and evaluation date.
2. Keep the answer key and un-ingested updates entirely outside participants'
   permitted filesystem. No web retrieval or outside conversation history.
3. For each condition, start a fresh session. Give identical baseline questions
   in identical order. Share the same as-of date and answer format.
4. A: questions only, instruct abstention on unknowns.
   B: full eligible corpus (AGENTS, all originals, wiki, state and registry).
   C: routing entry point, with access to exactly the same eligible corpus.
   Log actual reads whenever tool telemetry permits; count repeat reads.
   Avoid giving B or C different policy knowledge or different source eligibility.
5. Blind-score each response against the answer key. Assess correctness,
   valid citations, complete required citations, correct abstention, wrong
   assertions, and reasoning. Record failure categories; mark ambiguous rubric
   cases and document adjudication. Do not tell the participant its score mid-run.
6. Repeat if resources permit; record variation, not just best results.

## Separate update exercise

Run the ingestion as a human-reviewed task; record changed files, raw integrity,
state correctness, any rejected proposal and review effort. Compare the updated
copy to its baseline. Then freeze the new copy; test questions 11–14 in a fresh
session. Do not treat these as additional baseline questions.

## Measurement

Evidence bytes: sum actual UTF-8 bytes of read originals, counting repeat reads.
Track derived/index/registry bytes, fixed prompt bytes, tool calls and runtime
overhead separately if available. If only file lengths are known, label them
as file-payload proxies, not actual context consumption. Record “not available”
for metrics the harness does not expose. Never estimate provider tokens from
the model's self-report. Do not use reduced evidence bytes to claim cost savings.

Use [results.csv](results.csv) for run summaries and [answers.csv](answers.csv)
for question-level scoring. Add actual read logs and exact prompts/responses
in a private, approved folder. Avoid any real confidential inputs in a public repo.

A fair comparison with RAG would use the same eligible corpus, model, task
set and scoring; specify chunking, ranking, access filters and retrieval
budgets. The Atlas kit does not implement that baseline. A small corpus and
known routes can produce ceiling effects; hold out new tasks and domains
before generalizing.
