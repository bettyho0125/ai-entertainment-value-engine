# AI Entertainment IP Value Engine

An AI-assisted decision-support project for evaluating the commercial potential,
financial value, and investment risk of entertainment IP.

**Current phase** — Phase 1 documentation. The repository has no application
implementation. The existing local environment uses macOS and Python 3.12.10
in `.venv`.

## V1 — AI Movie Investment Evaluator

The first milestone evaluates already released films to test whether historical
comparables can forecast **reported worldwide theatrical gross for the original
run** for movies released theatrically in the United States. Each replay hides
the target outcome until scoring. Source rights, market coverage, and the gross
reporting basis are pending feasibility review.

Begin with a deterministic forecast. Evaluate whether pretrained AI improves
forecast accuracy, comparable quality, or analyst efficiency. The eventual V1
workflow accepts an unreleased concept and returns evidence, a gross forecast,
and conditional investment analysis using approved cash-flow assumptions.
Users enter a short synopsis and known details in a guided form, then see a
worldwide gross estimate, comparable films, and suggestions they can explore
by comparing revised forecasts.

## Roadmap

- **V1** — Comparable-based theatrical forecasting, backtesting, scenario analysis,
  and conditional ROI and NPV.
- **V2 — AI Franchise Expansion Evaluator** — Sequels, game adaptations, and
  licensing opportunities.
- **V3 — AI Entertainment IP Value Engine** — Cross-platform IP valuation across
  movies, streaming, games, merchandise, and theme parks, with pricing and
  portfolio optimization.

## Project documentation

- [Project charter](docs/project_charter.md)
- [Product requirements](docs/product_requirements.md)
- [Architecture](docs/architecture.md)
- [Data requirements](docs/data_requirements.md)
- [Data feasibility audit and current findings](docs/data_feasibility_audit.md)
- [Valuation methodology](docs/valuation_methodology.md)
- [Evaluation plan](docs/evaluation_plan.md)
- [Development roadmap](docs/roadmap.md)
- [AI coding agent instructions](AGENTS.md)
