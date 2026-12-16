# AI coding agent instructions

## Work boundaries

- Phase 1 covers documentation. Application code, dependency installation,
  dataset acquisition, frontend work, and commits require separate direction.
- Use the repository's existing Python 3.12.10 environment for authorized
  implementation. Keep changes small and reviewable. Use AI assistance to
  draft and troubleshoot, then verify behavior and review the diff.
- Read the charter, requirements, and methodology before changing workflow
  behavior. Carry unresolved product decisions forward explicitly.

## Forecasting and data rules

- V1 uses pretrained models and prespecified rules. Custom ML training,
  fine-tuning, and outcome-optimized similarity weights are out of scope.
- Keep observations, computed estimates, and user-approved assumptions distinct.
  Record provenance, availability dates, units, and versions. Preserve unknowns.
- Keep target outcomes inaccessible to extraction, retrieval, and forecasting.
  Respect historical cutoffs and use the untouched test period only for final
  evaluation.
- Verify data rights before storing, embedding, sharing, or transmitting data.
  Keep credentials, private project briefs, and licensed raw data out of Git.
- For concept research, record AI candidates and reasons before gross lookup.
  Verify each cited value and release basis. Abstain when evidence is inadequate.
  A live search cannot substitute for a dated historical replay.
- LLMs may propose candidates, extract and explain grounded information.
  Python owns forecast aggregation and financial calculations.

## Verification during implementation

Test changes at the normal entry point. Prioritize reproducibility,
point-in-time eligibility, missing inputs, cross-territory and currency
mismatches, and deterministic cash-flow calculations. Use synthetic fixtures
for calculation checks and rights-cleared historical observations for
performance claims. Update the relevant documentation when a decision changes.
