# Data requirements

## On-demand evidence

Collect only what the case needs. Record the brief version, decision date,
candidate order, discovery method, reasons, discrepancies, URLs, retrieval
time and use permissions. Verify title, year and release identity before
joining observations. Keep AI suggestions separate from verified records.
Unresolved rights block the affected use. A source link alone cannot verify
a gross window. Apply historical availability checks separately for replay.

## Population and forecast label

Start with films released theatrically in the United States. Forecast one
reported worldwide theatrical gross per film for the full original run.
Include original theatrical runs across markets even when they open on
different dates and exclude later rereleases. Use the first public U.S.
theatrical opening as the forecast anchor. Record the provider's market
coverage, currency basis, release treatment, and finalization evidence.
Preserve missing market observations as unknown. Retain separately reported
domestic and international figures as source observations.

The initial benchmark covers wide releases. The feasibility audit also
includes limited-only and limited-to-wide releases to inform any expansion.
The provider, wide-release eligibility rule, and rollout treatment remain open.

## Minimum proposed records

| Record | Fields |
|---|---|
| Film and release | Internal and provider IDs, title, release ID and start date, territory, release type, language, genres, and source |
| Gross observation | Release ID, gross amount and currency, territory, reporting window and end date, release scope, availability date, and source |
| Content and credits | Dated synopsis or premise, tone or subgenre where evidenced, person IDs, roles, billing where available, and source |
| Production budget | Optional amount or range, currency, planned or actual status if known, cost definition, source, source date, reliability status |
| Deal assumptions | Scenario ID, cash-flow perspective, costs, receipt rules, timing, currency, discount rate, and approval record |

Keep event date, evidence availability date, and ingestion date distinct. Mark
missing, withheld, and verified zero separately. Preserve conflicting sourced
budget figures or a sourced range. Production budget is optional for comparable
eligibility. Marketing and distribution expenses require their own evidence.

## Source candidates and rights

| Candidate | Use and verification |
|---|---|
| [IMDb public datasets](https://www.imdb.com/interfaces/) | Candidate metadata for eligible personal and noncommercial research. The published files lack gross and production budget fields. Confirm terms against intended use. |
| [TMDB](https://developer.themoviedb.org/docs/faq) | Candidate content and credits. Confirm attribution, permitted use, dated availability, and commercial licensing where applicable. |
| [IMDb and Box Office Mojo licensed API](https://data.imdb.com/documentation/api-documentation/getting-access/) | Candidate for box office. Verify territory, release-level reporting, budget coverage, and storage rights. |
| [The Numbers / OpusData](https://www.the-numbers.com/data-services) | Candidate licensed gross, release, credits, and budget data. Request coverage details, terms, and pricing if paid access is approved. |
| [Kaggle TMDB Box Office Prediction](https://www.kaggle.com/competitions/tmdb-box-office-prediction) | Candidate for an earlier-period workflow prototype only, subject to reuse terms. Verify gross definition and provenance. The competition predates the 2023–2025 test period. |
| Authorized disclosures and production records | Title-specific budget or deal evidence when available. Verify cost definitions, rights, and source dates. |

Prioritize legally usable free data. Determine permissions for intended use,
retention, joining, embeddings, external inference, and derived outputs before
selecting a source. Candidate availability for this project is unverified.

## Feasibility blockers and quality checks

The historical forecast milestone needs a rights-cleared gross target and
enough dated features and outcomes to reconstruct the eligible pool. Profile
ID join rates, duplicate releases, inconsistent currency and territory, label
maturity, and missingness across release eras and wide versus limited release.
Check for underrepresentation of low-gross titles and bias from budget
disclosure. If no candidate meets the requirements, report the blocker and
request approval for paid data or a narrower, defensible scope.
