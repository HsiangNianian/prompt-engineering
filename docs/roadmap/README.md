# Roadmap

This roadmap grows an executable research and reference prototype, not a hosted product. A
milestone is complete only when its experiment data, evaluation method, and limitations can be
inspected.

## M0: Reproducible prompt comparisons

- [x] Typed variants, cases, rendered prompts, and results
- [x] OpenAI Responses API provider boundary
- [x] Offline rendering and an online comparison CLI
- [x] Deterministic expected-term smoke evaluator
- [ ] Persist run manifests and JSONL results under ignored local output directories
- [ ] Record provider request identifiers and dependency versions in manifests

## M1: Evaluation contracts

- [ ] Load experiment specifications from versioned JSON files
- [ ] Add exact-match, schema, and rubric evaluators
- [ ] Separate task success metrics from style preferences
- [ ] Add repeated trials and uncertainty summaries

## M2: Regression suites

- [ ] Compare candidate prompts against a named baseline
- [ ] Define cost, latency, and quality acceptance thresholds
- [ ] Produce a local Markdown report suitable for code review
- [ ] Add a credential-safe CI fixture suite

## M3: Interoperability

- [ ] Export rendered prompts and evaluation contracts as stable JSON
- [ ] Accept provider adapters without coupling experiments to orchestration frameworks
- [ ] Document handoff contracts with the sibling context, harness, loop, and graph projects

GitHub milestones and issues should mirror these phases. Issues should describe an observable
vertical outcome, not an unbounded request to “improve prompts.”
