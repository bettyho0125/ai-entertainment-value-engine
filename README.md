# AI Entertainment IP Value Engine

An AI-assisted decision-support project for evaluating the commercial potential,
financial value, and investment risk of entertainment IP.

**Current phase** — Personal prototype with a read-only TMDB lookup. The existing local environment uses macOS and Python 3.12.10
in `.venv`.

## V1 — AI Movie Investment Evaluator

Start with an unreleased movie concept. A pretrained AI suggests comparable
films, then the analyst verifies their results on demand. Python will compute
a worldwide original-run theatrical gross estimate when evidence supports it.
A report can also explain why an estimate is unavailable. No upfront movie
database or model training is required.

See the [manual pilot](docs/manual_pilot.md) for a fictional case and the
[source review](docs/data_feasibility_audit.md) for outstanding checks.
Historical replay will test forecast accuracy separately. Investment metrics
depend on approved deal assumptions.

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

## Local TMDB lookup

For a personal noncommercial connection check, put the API Read Access
Token in the ignored project file `.env` as `TMDB_READ_ACCESS_TOKEN=...`
or export that variable. Keep the file private. Run `.venv/bin/python tmdb.py`
for Gravity (2013) or append a positive TMDB movie ID. The command prints
a single JSON report without caching movie records. Zero or missing budget
and revenue appear as null. Revenue is unverified for original-run forecasting.
The command is separate from historical replay.

This product uses the TMDB API but is not endorsed or certified by TMDB.

## Compare a shortlist

Use the same TMDB token as above. Screen candidates first and record the
reason for each selection before looking up financials. Run this example
from the repository root or replace `-` with a local CSV path and omit the
here-document. Keep private shortlists and reports outside Git.

```sh
.venv/bin/python comparables.py - <<'CSV'
title,year,reason
Gravity,2013,Orbital survival
The Martian,2015,Engineering and rescue
CSV
```

The command sends titles, primary release years and matched IDs to TMDB.
Reasons stay in the local Markdown output. Use the original or English
title and TMDB's primary year, which can differ from the US opening year.
Only a unique case-insensitive match confirmed in movie details counts.
Duplicates share one TMDB ID. Searches over ten pages require manual
review to bound request volume. Unknown financial fields stay unknown.

Exit 0 means every row matched or was a duplicate. Exit 1 leaves a partial
report with unresolved rows. Exit 2 indicates an input or setup problem.
The report shows up to five cast members. Currency, US theatrical eligibility
and original-run coverage still need verification before forecasting.
Run offline checks with `.venv/bin/python -m unittest -v`.
