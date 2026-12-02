# Project charter

## Business objective

Evaluate whether AI-assisted content understanding and comparable analysis
improve movie investment decision support. The first measurable objective is
accuracy of reported worldwide theatrical gross forecasts on historical films.
Comparable relevance supports that objective. Analyst effort and extraction
accuracy provide separate measures of AI value.

## Approved direction

- V1 population starts with movies released theatrically in the United States.
  The target is reported worldwide theatrical gross, for the full original run, using a consistent
  provider definition and excluding later rereleases. The initial wide-release benchmark forecasts 28
  days before opening and uses evidence available through December 31, 2025,
  subject to each case's earlier forecast cutoff for inputs.
- Validate the evaluator on released films before extending it to unreleased
  concepts. Establish a deterministic baseline before evaluating AI features.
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

Success requires a rights-cleared, sufficiently representative dataset for the
target, a reproducible point-in-time benchmark, and a report that distinguishes
observations, estimates, and assumptions. Each AI component needs evidence of
its claimed benefit. Quantitative acceptance thresholds remain open until the
product owner defines meaningful error and coverage tolerances.

The provider, wide-release eligibility rule, treatment of limited-to-wide
rollouts, budget for data, and investor cash-flow
perspective remain open. See the
[roadmap](roadmap.md) for the approval gates.
