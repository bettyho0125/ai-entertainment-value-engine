# Architecture

## Proposed V1 data flow

1. Ingest rights-cleared historical observations, resolve film and release IDs,
   and validate territory, units, dates, and missingness.
2. Build a case snapshot using information available at its decision date.
   Store the target outcome separately for evaluation.
3. Normalize structured features. Optional pretrained LLM extraction returns
   schema-validated fields, source spans, and unknown values.
4. Filter to eligible historical films, score the remaining pool, and select
   comparables. Optional pretrained embeddings add content similarity after
   eligibility filtering.
5. Aggregate selected worldwide original-run grosses using the versioned forecast rule.
   Return estimates and evidence availability or abstain.
6. Apply deterministic cash-flow functions to separately approved scenarios.
   Produce a report with traceable inputs, results, and exclusions.
7. In historical replay, join the saved forecast with the target outcome and
   score the result through a separate evaluation entry point.

## Component boundaries

| Component | Input and output |
|---|---|
| Historical data adapter | Provider records into normalized, dated observations and provenance |
| Feature extraction | Permitted source text into validated fields with evidence and extraction version |
| Comparable retrieval | Case snapshot and eligible pool into ranked IDs and score contributions |
| Forecasting | Comparable IDs and eligible historical outcomes into gross estimates and evidence diagnostics |
| Financial valuation | Forecast or scenario gross plus approved deal terms into dated cash flows and metrics |
| Reporting | Observations, estimates, and assumptions into a reviewable record |
| Backtesting | Frozen forecast records and withheld outcomes into metrics and experiment comparisons |

## Technology decisions

Python 3.12.10 and local execution are the proposed starting point. Begin with
simple tabular storage and exact similarity search at pilot scale. Selection of
storage format, LLM provider, embedding model, and application framework follows
data, privacy, and workload validation. Cache extracted features and embeddings
only within approved license and confidentiality terms. Version source
snapshots, rules, prompts, models, and inputs so runs can be reproduced.

Treat text retrieved for explanations as evidence, and restrict generated
explanations to supplied facts and computed values. Validate extracted values
against cited input. Keep API credentials and confidential briefs outside
versioned project files.

Keep asset identity, territory, rights, provenance, and dated cash flows
independent of theatrical forecast rules. Later asset classes can supply their
own data adapters and forecast logic through those boundaries.
