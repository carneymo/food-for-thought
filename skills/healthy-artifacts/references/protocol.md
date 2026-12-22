# Discernment assessment · 1.5 preview

## Evidence first

Inspect supplied content passively. For UTF-8 text or HTML run python3 scripts/inventory.py "local-file" on a safe local copy. For other formats use extracted text and check rendered pages or screenshots. Never execute supplied applications. Raw HTML can include hidden or duplicate templates or omit generated cards. A script is evidence of a possible view, not proof of what the reader saw. Count displayed progress totals before inferring counts from markup. Keep separate denominators for questions, cards, groups, votes and results. Do not equate members of a group with the whole collection. If counts conflict, retain both and leave the disputed count unknown.

Verify ratio_candidates visually when OCR splits labels. For a full review normalize confirmed progress totals to inventory.observed.cards, questions, scenarios or items and mirror them in the corresponding workflow expected_counts. For a deliberately narrower request keep out-of-scope counters in a separate inventory field. Keep the inventory output in the private inventory object and add provenance for visible text, sections, tabs, controls, charts, tables, actions, distinct decisions and recurring variants. Mark observed facts with their locations, derived counts with arithmetic, estimated quantities with sampling basis, and missing information as unknown. For rendered-only material count visible items, mark uninspected regions and never extrapolate hidden views from image dimensions. For English prose inspect sentence and paragraph distributions, Flesch estimates, numerical and identifier density and candidate acronyms. Check definitions before first use. Exclude navigation or code from prose metrics when possible. Scores are approximate signals, never multipliers. Omit unsupported metrics.

## Stable scope

Use the reader's explicit task if given. Otherwise use the same domain-familiar newcomer and full substantive document, book, supplied message or deck. Separate optional references and linked materials. Cover an entire questionnaire including all question groups and required actions. In tools and dashboards inventory every primary workflow in display order, including inaccessible ones. A task ends at a meaningful outcome. One card is a unit, not a finished questionnaire. Use the primary call to action for the headline only if unambiguous. Never add alternatives or reprice shared setup inside a combined path. Keep format (message, document, application, dashboard, book, presentation, other) independent of purpose (awareness, understanding, discovery, alignment, decision, action, exploration). If voting establishes a specification use Decision. State what is unclear about the vote instead of inferring consent.

## Representation and human effort

For each representation field record the observed cue and what this reader must do or mark unknown. Anchor severity to the reader's behavior. Direct means explicit and adjacent. Lookup means a recoverable local detour. Reconstruction requires carrying context between views, comparing explanations or resolving a conflict. Unresolved means the available information cannot settle it. Apply these anchors separately to:

- language — long clauses, unexplained terminology, shifting referents
- density — competing facts or concept changes within one paragraph or panel
- structure — hidden prerequisites, unclear route, references across tabs
- ambiguity — missing baselines, unexplained denominators, unclear agreement or contradictory states
- visual — colors, badges, labels and legends interpreted together
- interaction — record visibility, voting criteria, reset behavior and requested action

Ask what a newcomer must establish to perform the first independent action. Recognizing the title is rarely enough. For voting, identify the exact proposition, alternatives, comparison baseline and consequence of the vote. A model's plausible interpretation does not establish the reader's understanding. Do not count every colored element as a new task. Charge one distinct extra step for an evidenced detour, even when several factors explain it. If the issue remains unresolved, state the question, exclude unbounded investigation and mark blocked completion partial. Never manufacture extra time just because something looks dense.

## Price and replay

Use references/example.json as a schema. Run python3 scripts/assess.py --charts NEW_LOCAL_DIRECTORY < input.json > diagnostics.json. Use locally generated JSON only. For books follow reading-reports.md using the same inventory, duration and phase conventions. Each workflow declares task, assessed_path (exact priced subset), gaps and ordered sections. Each unit is a mutually exclusive batch of comparable instances. Supply unique name, count, inspected, source, evidence and activities. If a workflow has a reliable displayed total across batches, set expected_counts, e.g. {"cards":12}, and put "kind":"cards" on each matching batch. Do this for ALL known counters. Supply null count and unknown source when needed. Include missing units, never drop them silently.

Split first encounter, recurring pattern, exception and changed layout into separate batches. Inspect first, middle and last when available plus each distinct variant. Inspect all small or exceptional groups where practical. Supply sample_basis only when observed instances support the same work across the batch. Price first-time learning once and charge later reorientation only for concrete changes. No automatic learning discount. Do not multiply setup across items. Each activity prices one occurrence per unit:

    [phase, operation, [interaction,context,recursion,knowledge], anchor, quantity, optional extra-work reason]

Phases: orient (learn task, notation, rules, navigation), engage (perform task), reorient (repair lost understanding within the task), resume (restore after an actual or explicitly modeled interruption). Any phase can recur. Charge underlying operations at normal difficulty. Use 1 for acquiring facts, 2 for grasping meaning, 3 for relating facts or prior knowledge, 4 for weighing or deciding. Record a vote separately from evaluating it only when distinct. Follow references/model.md for 1–5 factor ratings. Use the optional reason only on a distinct extra activity caused by representation. Discernment and orientation overlap and are already included. Never add either again.

Experimental anchors in seconds per occurrence:

| Key | Unit | Seconds |
|---|---|---:|
| prose / technical / close | 100 words, quantity may be fractional | 25–33 / 33–55 / 55–100 |
| term / legend / diagram | one interpretation | 10–30 / 10–25 / 30–90 |
| compare / reconcile | one comparison or conflict | 15–30 / 30–90 |
| decide / record | one choice or entry | 20–45 / 3–5 |
| revisit | one return to an earlier explanation | 10–30 |

Use an anchor by default. Replace it with [low,high] seconds and give unit.timing_basis for measured or materially different work. Avoid double charging a close read and the same reasoning. Do not add free-floating penalties or tune toward expected totals.

## Report coverage per task

- Complete — all scoped material inspected and represented. Durations remain estimates.
- Estimated — known quantities, sampled recurring work with explicit justification.
- Partial — incomplete evidence. Name and show only the assessed portion. Check priced sections for actual counts. Whole workflow unknown.
- Insufficient — no defensible price. State what is missing without a number.

Copy result.time and phase_times for display. Use the generated chart if available. Put coverage beside the task and keep explanations short. Only diagnostics show interval endpoints or detailed exclusions. The output contains the exact input, priced steps, coverage and subtotals. Show only the compact label unless asked. For diagnostics return the local diagnostics.json file, including observations, evidence, timing and factor assumptions. Replay its inputs object through assess.py. For books keep the original reading JSON and inventory and export per-chapter steps and calculator results on request. Do not include personal records, embedded code or the original artifact in diagnostics.

## Repeatability check

Collect five independent exports from identical inputs, task, reader and access, without showing previous scores. Run python3 scripts/repeatability.py run1.json run2.json run3.json run4.json run5.json. Resolve scope or inventory drift before comparing scores. Experimental gates: exact counts, coverage and path, cost within 15% of median, intensity within 10%, dominant operation agreement at least 80%, maximum share spread 10 percentage points. Compare controlled versions with identical underlying decisions, then collect observed orientation time, first independent decision, revisits and comprehension. Replay checks arithmetic only. These thresholds do not demonstrate calibration.
