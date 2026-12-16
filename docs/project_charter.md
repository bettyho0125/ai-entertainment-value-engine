# Project charter

## Business objective

Evaluate whether AI-assisted content understanding and comparable analysis
improve movie investment decision support. The first milestone tests whether an analyst can turn
a fictional brief into a reviewable report using on-demand research. Measure
comparable relevance, evidence quality and effort. Measure forecast accuracy
later on released films with withheld outcomes.

## Approved direction

- V1 population starts with movies released theatrically in the United States.
  The target is reported worldwide theatrical gross, for the full original run, using a consistent
  provider definition and excluding later rereleases. The initial wide-release benchmark forecasts 28
  days before opening and uses evidence available through December 31, 2025,
  subject to each case's earlier forecast cutoff for inputs.
- Start with a manual concept pilot, then automate the verified steps.
  Compare AI against deterministic baselines before claiming improvement.

- Use pretrained models only. Use deterministic financial calculations and
  explicit, user-approved business assumptions.
- Preserve V2 and V3 on the roadmap. Franchise expansion, game adaptation,
  merchandise, theme park valuation, portfolio optimization, and
  production-grade infrastructure are outside V1.

## Stakeholders

| Role | Responsibility |
|---|---|
| Product owner | Approves scope, data spending, assumptions, and acceptance thresholds |
| Film investment analyst | Reviews comparable evidence, deal inputs, and scenario results |
| Investment decision-maker | Uses the report alongside independent diligence |
| Data and engineering owner | Tracks rights and coverage, implements replay controls, and maintains reproducibility |

Roles describe proposed responsibilities. Individual assignments are open.

## Success and open decisions

Pilot success means the analyst can trace selections, exclusions and
calculations or explain an abstention. Accuracy claims require a representative,
rights-cleared historical sample and reproducible point-in-time evaluation.

Each AI component needs evidence of
its claimed benefit. Quantitative acceptance thresholds remain open until the
product owner defines meaningful error and coverage tolerances.

The provider, wide-release eligibility rule, treatment of limited-to-wide
rollouts, budget for data, and investor cash-flow
perspective remain open. See the
[roadmap](roadmap.md) for the approval gates.
