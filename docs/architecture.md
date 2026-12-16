# Architecture

## Proposed V1 data flow

1. Capture a dated brief locally. Send only permitted, minimal descriptors to
   external services. Keep confidential text and deal terms local by default.
2. Extract traits with evidence. Ask pretrained AI for candidates, reasons
   and mismatches. Record the list and screening rules before requesting gross.
3. Resolve identities and check scope via permitted sources. Fetch financial
   evidence for screened releases only. Flag conflicts and unavailable sources.
4. Pass verified observations to Python for aggregation or abstention.
   Render citations, exclusions and sensitivity. Compute financial scenarios
   separately only with approved terms.
5. Later, replay dated snapshots offline. Disable live lookup and isolate
   target outcomes until scoring. A current search cannot reconstruct a
   historical candidate pool.

## Component boundaries

| Component | Input and output |
|---|---|
| On-demand source adapter | Permitted lookups into dated evidence with release IDs and provenance |
| Feature extraction | Permitted source text into validated fields with evidence and extraction version |
| Comparable retrieval | Brief into proposed titles, then screened IDs and reasons |
| Forecasting | Comparable IDs and eligible historical outcomes into gross estimates and evidence diagnostics |
| Financial valuation | Forecast or scenario gross plus approved deal terms into dated cash flows and metrics |
| Reporting | Observations, estimates, and assumptions into a reviewable record |
| Backtesting | Frozen forecast records and withheld outcomes into metrics and experiment comparisons |

## Technology decisions

Python 3.12.10 and local execution are the proposed starting point. Start with a
per-request evidence record. No persistent catalog is required. Choose search,
model and data providers after checking privacy, licensing, cost and latency.
A permitted cache or catalog can follow if repeated lookups justify it.
Version inputs, rules, prompts and models. Retain snapshots only as allowed.
Distinguish recalculation on fixed evidence from a fresh search that may vary.

Treat text retrieved for explanations as evidence, and restrict generated
explanations to supplied facts and computed values. Validate extracted values
against cited input. Keep API credentials and confidential briefs outside
versioned project files.

Keep asset identity, territory, rights, provenance, and dated cash flows
independent of theatrical forecast rules. Later asset classes can supply their
own data adapters and forecast logic through those boundaries.
