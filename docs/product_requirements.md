# Product requirements

## Users and stories

- A film investment analyst wants to replay a released film with its outcome
  hidden so they can judge historical forecast performance.
- An analyst wants to see why titles were selected and where they differ so
  they can assess the relevance of the historical evidence.
- A deal reviewer wants to vary costs, receipts, and timing so they can see
  which approved assumptions change the investment outcome.
- An investment decision-maker eventually wants to submit an unreleased
  concept and receive a reviewable forecast and decision-support report.

## First milestone

| Requirement | Expected behavior |
|---|---|
| Historical case intake | Select a released film, decision date, and versioned input snapshot. Hide the actual gross from the forecast pipeline. |
| Comparable selection | Filter, score, and select eligible earlier films. Explain content, commercial profile, cast and director signals, and material differences where available. |
| Forecast | Return a deterministic median estimate of worldwide original-run theatrical gross from the pre-release snapshot, or an insufficient-evidence result with reasons. |
| Historical assessment | Reveal actual gross after forecast generation and compare on the same basis. Record forecast and abstention counts. |
| Traceability | Expose comparable IDs, selection reasons, observations, exclusions, and data and rule versions. |

## Later V1 workflow

An interactive intake accepts storyline, proposed cast and director, budget,
and release strategy, allowing unknown inputs. A report presents comparable
evidence, forecast uncertainty, and, when required deal terms are supplied,
studio receipts, break-even gross, ROI, NPV, scenario results, and sensitivities.
Any investment recommendation must follow approved criteria and cite the
underlying evidence and assumptions. A missing required input produces a
clear explanation and withholds the affected output.

## Open decisions

Approve the intended user and decision stage, minimum input fields, whether
manual comparable overrides are permitted, thresholds for abstention, and the
form of any eventual recommendation. The first milestone can be assessed in a
local batch workflow before committing to an application interface.
