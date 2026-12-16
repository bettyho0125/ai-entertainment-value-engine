# Evaluation plan

## Manual concept check

Review the [pilot](manual_pilot.md) for relevance, material mismatches,
unsupported claims, citation accuracy and reasons for abstention. Count
suggested, screened, verified and excluded titles separately. Track review
time, cost and response latency when available. Repeat a search to assess
candidate overlap and compare calculations on identical evidence. Test
missing amounts, duplicate releases, conflicting currencies and rereleases.
A fictional case demonstrates workflow only.

## Historical replay

Use 2000–2022 openings for feasibility and workflow validation and reserve
2023–2025 openings for untouched final scoring. Assign films by first public
U.S. theatrical opening date. Build one snapshot per film as of 28 calendar
days before that opening. Restrict comparable evidence, including final
worldwide original-run gross, to what was available by that decision date.
Generate and persist the forecast before revealing the target's actual gross.
Score on the same worldwide market coverage basis, currency basis, and
original-run treatment used for comparables.

December 31, 2025 is the inclusive study cutoff. Exclude films that opened
after that date and data first available after it from benchmark development,
testing, and measurement. Score only films whose final worldwide original-run
gross was available by the cutoff. Retain eligible films with missing or late
grosses in the coverage denominator. Report eligible cases, forecast coverage,
scoring coverage, and errors by release pattern.

Freeze the case population, eligibility rules, aggregation, metrics, and
acceptance thresholds before final scoring. Use earlier periods to check data
quality and workflow validity. Prespecify ranking rules without fitting
similarity weights to historical outcomes. Keep prompts and pretrained model
versions fixed for the final evaluation.

## Comparisons

| Variant | Change |
|---|---|
| Baseline A | Median of the eligible genre cohort |
| Baseline B | Structured commercial ranking and median of selected titles |
| Experiment C | Baseline B with LLM-extracted content features |
| Experiment D | Baseline B with pretrained semantic embeddings |
| Experiment E | Commercial, LLM-extracted, and semantic features combined |
| Cast and director ablations | Add each signal separately against the same frozen reference ranking before testing their combination |

Keep cases, eligible pool, and median aggregation consistent for isolated
comparisons. Baseline A uses its eligible genre cohort and serves as a
separate simple benchmark. For ranking variants, use the same selection limit
and abstention rules. Evaluate extraction independently against human-reviewed
fields and evidence. Assess comparable relevance separately through a
consistent analyst rubric.

## Metrics and validity

- Report gross-dollar MAE, WAPE, signed forecast bias, forecast coverage,
  abstention rate, and segment-level results. WAPE is summed absolute error
  divided by summed absolute actual gross. Mark it undefined for a zero total.
- Report pairwise error reduction on common forecasted cases with sample
  counts, alongside full-cohort forecast coverage. Report interval coverage
  and width only for methods that produce intervals.
- Measure LLM field accuracy, unsupported extraction rate, and analyst time
  including review and corrections.
- Audit date availability, duplicate titles and releases, franchise
  concentration, small-title representation, and budget-linked missingness.
  Probe LLM memorization by comparing masked and unmasked cases. Exclude
  post-decision information from forecast inputs.
- Verify financial formulas with synthetic cases and hand-checked calculations.
  Historical ROI and NPV performance claims require actual deal cash flows.

## Strategy suggestions

Have film analysts review suggestions for specificity, grounding in the cited
evidence, and whether the user can act on them. Check that variant reports show
the changed inputs, the original and revised estimates, and any changes in
comparables. Use the same forecast rules for both estimates. Interpret the
difference as a scenario comparison under the stated assumptions. Review
suggestion quality separately from historical forecast accuracy.

## Acceptance decisions

The product owner must approve wide-release eligibility and treatment of
limited-to-wide rollouts, tolerable
error and bias, minimum sample and coverage levels, and the minimum incremental
gain for retaining an AI component. Freeze those decisions before opening the
final period. Report where comparisons are inconclusive and scope conclusions
to the measured populations. Claims about investment returns require separate
evidence of realized investment outcomes.
