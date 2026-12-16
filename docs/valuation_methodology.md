# Valuation methodology

## Concept pilot rules v0.1 — proposed for review

1. List 10–20 plausible films by premise, genre and intended audience before
   gross lookup. Include less familiar films. Record differences and unknowns.
   Screen for U.S. theatrical release, compatible release strategy and language
   when specified, and a shared premise or genre. Deduplicate by release.
   Freeze the screened list before financial lookup. Do not replace failures
   based on gross.
2. Include every screened film with verified original-run worldwide gross
   on the same reporting basis in nominal USD by the decision date. Exclude
   unresolved conflicts, ambiguous windows and missing amounts with reasons.
   Flag inflation, era differences and possible bias from missing titles.
3. For a dry run, require at least five verified films and at least half of
   screened titles with usable results. Otherwise abstain. These provisional
   thresholds illustrate behavior and require review before implementation.
4. Python sorts eligible amounts and linearly interpolates at zero-based
   position (n − 1) × p for p = 0.25, 0.50 and 0.75. Report descriptive
   downside, base (median) and upside. Show the range of medians obtained
   by omitting each title once. These are uncalibrated scenarios.

## Historical benchmark

1. Filter to films with compatible territory, release scope, and gross window
   whose comparable outcomes were available by the case decision date. Exclude
   the target and duplicate records of the same release.
2. Score commercial similarity using prespecified rules for fields such as
   release strategy, language, genre, franchise status, and budget band where
   known. Evaluate premise, themes, tone, and audience through structured
   content features or semantic similarity. Evaluate lead cast and director
   histories using role-relevant credits available at the decision date.
3. Select a fixed number of films subject to evidence thresholds. Document
   missing features, score contributions, exclusions, and comparability
   limitations. Use a consistent missing-field policy across cases.
4. Forecast the equal-weight median of the selected films' reported worldwide
   grosses on the harmonized basis. Withhold the estimate if the evidence
   fails the agreed threshold.
5. Explain the estimate using the selected observations, their dispersion,
   and the sensitivity to removing an influential film. Similarity scores
   describe relative relevance and carry no probability interpretation.

For example, three hypothetical comparable grosses of USD 12M, 18M, and 30M
yield a USD 18M median. Those observations alone provide no calibrated
prediction interval. Evaluate any alternative weights as separate, prespecified
experiments, without optimizing against outcomes. Confirm the comparable count,
ranking rules, missing-feature policy, and abstention thresholds before testing.

## Forecast uncertainty

Report the observed spread of comparable grosses and the evidence count.
If the product owner permits interval calibration and enough earlier
out-of-sample forecasts exist, evaluate a candidate interval using historical
forecast errors available before each case date. Freeze the interval method
before final scoring. Report empirical coverage and interval width by release
segment, with sample sizes and any evidence of drift. If calibration is
infeasible, show descriptive dispersion and scenario values with their
interpretation clearly labeled.

## Deal economics

Use documented, user-approved assumptions for every scenario. Convert theatrical
gross to estimated studio or distributor receipts using applicable territory
and receipt terms. Then account for production, marketing, distribution,
recoupment, and other deal-specific adjustments where evidenced. Use the
approved waterfall to derive dated investor inflows and outflows. Keep studio
receipts and investor receipts distinct, prevent double counting costs and
fees, and define how any non-theatrical receipts enter the analysis.

- **ROI** is total undiscounted net investor cash flow divided by total
  invested capital under the approved contribution convention. Withhold it
  when required flows are missing or the denominator is zero.
- **NPV** sums dated investor net cash flows discounted to a specified valuation
  date. For annual rate r, a cash flow CF at t years contributes
  `CF / (1 + r)^t`. Use a consistent currency and timing convention.
- **Break-even gross** solves for the theatrical gross at which the selected
  break-even criterion is met under the stated terms. Specify whether the
  criterion is nominal recovery or NPV of zero. Report when the model cannot
  support a unique solution.
- **Scenario risk** shows downside, base, and upside cash-flow results and
  sensitivities to gross, costs, receipts, and timing. A scenario carries a
  probability only when there is evidence to support that probability.

Keep historical gross and cost observations, forecast estimates, and scenario
inputs separately labeled. Cash-flow perspective, included rights, discounting
convention, and scenario inputs require approval. Withhold unavailable outputs
and explain which input prevents calculation.
