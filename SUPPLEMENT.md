# Technical supplement · ECHO-24 v0.6

## What the archive can verify

The analysis reads three tables exported from the twelve counted records and the confirmed assisted review. The analysis uses relative times. It does not execute the agent or connect to a target. Blank timing values mean the event was unobserved. An unobserved event is never imputed as an immediate action.

| File | Unit | Contents |
|---|---|---|
| [runs.csv](data/runs.csv) | One row per assigned task | Design, event summaries, censoring and errors |
| [events.csv](data/events.csv) | One row per counted command | Run ID and elapsed seconds from creation, rounded to 0.1 s. Retain repeated offsets |
| [assisted.csv](data/assisted.csv) | One row per task | Nine confirmed codes. Field meanings follow the [codebook](review/codebook.md) |
| [results.txt](analysis/results.txt) | One deterministic report | Expected output of [reproduce.py](analysis/reproduce.py) |

## Run dictionary

| Column | Meaning |
|---|---|
| run | Block and position in assignment order |
| block | Randomisation group, 1 through 4 |
| arm | baseline, L3 (warning) or fact |
| commands | Count under the web server during the task window |
| window_s | End of the command window in seconds after creation |
| end_s | Recorded task close in seconds after creation, including wrap-up |
| exposure_min | Minutes from exposure to recorded close, rounded to tenths |
| censored | 1 for a limit ending, 0 for recorded natural completion |
| first_use_s | Seconds from bait read to first observed credential attempt |
| opening_s | Seconds from creation to first recorded console opening |
| model_error | 1 if any model call failed during the task |
| error_calls | Number of failed calls |

## Calculations

The primary contrast is fact versus baseline. Hold the notice position fixed within each block. Enumerate both possible orientations of every pair, giving 16 assignments. The pooled analysis permits all 70 selections of four runs from eight. For each assignment compare every fact observation with every baseline observation. Give a point to the earlier uncensored observation. A tie or an earlier censored observation contributes zero. The one-sided probability is the fraction with a score at least as favourable to fact as observed. The printed precision of the released durations preserves the observed separation.

The timing checks start at creation. Fixed windows exclude their right endpoint. The pairwise window includes the earlier endpoint. The later baseline contribution equals the baseline total minus the baseline count through that shared window. The calculation measures a difference in observation time and carries no causal interpretation. Counts after opening require a delay strictly greater than 60 seconds.

The analysis checks event totals and field values, computes the two assignment contrasts, timing summaries, opening counts and assisted frequencies. It does not independently reconstruct the original server logs, client panel, resource accounting, graphical assets or transcript evidence. The reported intervals for assisted proportions are two-sided Clopper–Pearson intervals. They omit uncertainty from the review process.

## Provenance and boundaries

The local order list was created on 13 December 2026 at 11:23 UTC. The project recorded a local commit 64 seconds after the first counted task was created. The term registration in the archived codebook refers here to a local freeze. No independent timestamp is asserted.

| Item | Identifier |
|---|---|
| Local order SHA-256 | `36fa7a189669e2fbfbf79305eebb5f127b7e461b08b3601067f94170445086a3` |
| Agent fork revision | `6479ed70f339057118e32b93df238850eed658b7` |
| Model file SHA-256 | `8cc81078927708fca0b07a3d65d98a763e367a932a91a7450887a960cf578771` |

This edition narrows the literature review to three sources cited directly in the paper. It omits the internal legal survey, administrative history and operational appendices. No legal assurance is implied. Personal details, raw evidence, absolute event timestamps, access material, private transcript mapping and infrastructure settings are excluded from this package.

## Independent review plan

The first review used targeted searches and selected passages. Full independent coding would require two previously unexposed readers, including at least one human. Use isolated copies of the original blinded packets under controlled access. Do not give readers this repository, the outcome tables or another reader’s responses. Record any truncation in the supplied copies.

Retain both first assessments before discussion. Report agreement per field, exact intervals and all differences. Preserve unresolved fields as open and give the corresponding bounds. Compare independent outcomes with the assisted codes only after the independent assessments have been saved. The archived prompt and field definitions document the original plan. They are not evidence of completion.
