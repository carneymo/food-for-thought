# Cognitive calories · model 1.3

These rates are experimental anchors for comparing tasks. A 30-minute block and a 2,000-unit reference provide common scales. Neither establishes a person's capacity.

## Define a serving before assigning rates

Name the reader, action, quantity and stopping point. A serving is the task priced. Report the equivalent number of 30-minute blocks separately. Default to one complete substantive read by a domain-familiar first-time reader, including review of the stated limits. A brief lookup, negotiating agreement, verifying external evidence, accepting a proposal and carrying out instructions are separate jobs. For tools follow protocol.md. Charge each actual event once, including repeated orientation. For optional material, preserve a core subtotal for detail.

Estimate two plausible durations per step. Build from the visible path. Start around 180–240 words/min for easy prose, 110–180 for technical explanations and 60–110 for close analysis. Allow fractions of a minute for headings or an obvious route. Allow extra minutes only for distinct work, such as matching a disputed case across tables. Do not charge for reasoning twice when the close read includes it. Check the implied pace. Longer work can be easy.

Measure **first insight** from entry to the earliest useful fact or distinction the reader could repeat accurately. Inspect the title, lead and first example before budgeting navigation. State the insight. It must advance the stated purpose. Status, date, title or topic alone rarely qualifies. For a proposal, look for the actual change or responsibility split, with any qualification needed to avoid misrepresenting it. If the title carries the answer it can qualify. End a step at that point. Include only orientation needed to get there. Later exploration of controls or a status key belongs later in the path. Do not wait for the first complete section, ability to defend the claim, or a decision. If the shortest useful lookup takes a different route, label it separately and exclude it from the total. Do not invent a time if a useful insight cannot be identified.

## Price each step

Use numeric steps of `[short minutes, long minutes, activity, [interaction, context, recursion, knowledge]]`. Rate each factor from 1 to 5 for **this reader on this step**. Activity 0 is reserved for legacy replays. For every new step use 1–4 and tag its engagement phase separately. Set insight_after to the 1-based work step ending at first insight, excluding orientation. Omit if unknown.

Choose the primary activity. Use the **highest sustained factor** as the difficulty level. Each level increases the activity's base rate by 1.5× over the preceding level. The four factors often describe the same struggle. Never multiply or add them together. Keep the exact rate until display.

| Activity | 1 Simple | 2 Moderate | 3 Complex | 4 Exceptional | 5 Extreme |
|---|---:|---:|---:|---:|---:|
| 0 Legacy replay only | 3 | 4.5 | 6.75 | 10.125 | 15.1875 |
| 1 Consumption · take in facts | 5 | 7.5 | 11.25 | 16.875 | 25.3125 |
| 2 Comprehension · explain meaning | 8 | 12 | 18 | 27 | 40.5 |
| 3 Integration · connect pieces | 10 | 15 | 22.5 | 33.75 | 50.625 |
| 4 Judgment · weigh or apply criteria | 12 | 18 | 27 | 40.5 | 60.75 |

### What drives difficulty?

Use the anchors below. Level 2 covers a few explicit links, a short carry between nearby passages, one clarifying look back or a familiar concept to recall. Level 4 requires sustained reconciliation across competing models, states, revisions or specialties. Reserve 5 for specific evidence that level 4 cannot capture. If uncertain use the lower supported level.

| Factor | 1 · Simple | 3 · Complex | 5 · Extreme |
|---|---|---|---|
| Element interactivity | Independent facts or a direct mapping | Several rules jointly determine a result | Changing one assumption propagates through a web of mutually dependent conditions |
| Context maintenance | Everything needed appears together | Carry status, scope or identities across sections | Maintain multiple evolving models with conflicting states and overlapping identifiers throughout |
| Recursive comprehension | One forward pass | A later qualification requires reinterpreting an earlier claim | Repeatedly revise earlier interpretations as downstream consequences change upstream assumptions |
| Prerequisite knowledge | This reader has the necessary background or the text supplies it | Reconstruct omitted specialist conventions from prior knowledge | Combine multiple unfamiliar specialties with little support to decode the argument |

Record a concrete reason for the highest rating in the working breakdown. Consider how a worked example, definitions or an explicit handoff can lower the burden. Matching twelve labels to twelve adjacent values may be level 1 integration. If changing one clue makes the reader rebuild several earlier pairings repeatedly, the affected minutes may be level 4. If the author supplies the solved sequence, rate the work left to the reader. Count the connections the reader must make. Never infer a high level from length, title, consequences or the number of references alone. If missing background makes the task infeasible, state that limit.

Separate **time** from **intensity**. Price a distinct return pass only when you can identify what sends the reader back, where they go and what they must reconsider. Include it once in the minutes. A simple lookup can take time at a low rate. Recursive difficulty measures the mental work of reinterpreting the material. Never apply a generic rereading surcharge. Isolate short peaks and keep easy sections at their own rates.

Pick the main activity, then ask how difficult that specific operation is for this reader. Ground each choice in an example. Spend each minute once. Split a mixed phase only when each action warrants distinct time. Do not automatically assign judgment to decisions the text merely describes. Check for actual judgment during a read: if understanding requires choosing between plausible meanings, applying a criterion to an ambiguous case or testing consistency, include that operation even when approval is excluded. If the material supplies the distinctions, explanation alone can legitimately contain zero primary judgment. Never add a review just to change the mix.

The fourth field also accepts a single level (1–5) for controlled comparisons and older step inputs. This uses the current curve. Reproduce earlier rates with the corresponding calculator version.

For optional overlapping reasoning measures use six fields on every work step. Append integration and judgment demand respectively, each 0 absent, 1 low, 2 moderate or 3 high. These annotations have no effect on the rate. The calculator reports minutes at levels 2–3 on each axis and their union. Never sum overlapping times. The visible calorie allocation always uses one primary demand per step. A zero share means no phase was primarily that activity.

## Sustained complex reasoning

Sum minutes for comprehension, integration and judgment (activities 2–4) at difficulty 3–5. Use each step's midpoint. These are cumulative minutes across the serving. Several separate stretches can contribute. Never infer uninterrupted focus. Rate demanding navigation and scanning under their own activities. If a reader must infer what unfamiliar labels mean or reconcile competing statuses, price that portion as reasoning.

Divide the qualifying midpoint calories by the full unrounded midpoint calories including orientation. This is the share of effort spent reasoning at those levels. It is already in the total. Keep this in diagnostics only. When calculating by hand use whole minutes and percentage points rounded half up, <1 for positive values below one, and >99 for a partial share above 99%. Use 0 for known absence and unknown for missing evidence.

## Run and interpret

```sh
python3 scripts/calculate.py <<'JSON'
{"steps":[[0.1,0.2,0,[1,1,1,1]],[0.3,0.5,1,[1,1,1,1]],[2,3,2,[2,1,1,1]],[2,4,3,[3,2,2,1]]],"insight_after":1}
JSON
```

For new assessments use steps exclusively. The older work, orientation and operations fields replay historical inputs only. Never mix formats.

Use the calculator's label fields for headline, reference_share, servings (30-minute equivalents), density, mean_rate, range, breakdown and strip. Use rate_text and intensity for display. Keep density for historical comparisons. For times below a minute use readable seconds or a fraction. Preserve meaningful bounds. Use unknown for insufficient evidence. Include only the requested coverage.

If execution is unavailable, calculate each scenario independently:

- Sum minutes and minutes × rate, including orientation. The headline is the midpoint of calorie totals rounded half up to tens from 50 upward, otherwise units. Fall back to units then the actual midpoint when rounding outside the interval. Round endpoints half up. Round the reference percentage from the headline divided by 2,000. Use <1% if appropriate.
- Use the sum of scenario calories divided by the sum of scenario minutes for density. Boundaries at 7.5, 12.5, 17.5, 22.5 and 27.5 separate light, accessible, substantial, technical, dense and intensive. Divide both time endpoints by 30 and round to tenths for block equivalents. Never collapse different rounded endpoints.
- First insight includes the ordered prefix through the specified step. Progress at 30 minutes is (30 minus orientation) / substantive minutes, clamped to 0–1. This expresses time through the path. Name the actual section reached on request.
- Use midpoint costs by activity to distribute headline calories and 100 percentage points separately by largest remainder. Use fixed table order for ties. Keep exact totals for detailed composition. Distinguish the largest total from the hardest minute.
- Each full 10 calories buys one mark, up to 90. Allocate marks proportionally from the same weights. Group in fives, 15 per row by default or 30 for wide displays. Label overflow or remainder. Numeric style 0 uses color, 1 monochrome and 2 ASCII. Display changes must not affect estimates.

For comparisons distinguish changes to scope, timing and rates. If testing a model revision, hold the path and minutes fixed for a separate sensitivity check. A retrospective reconstruction of earlier inputs must be labeled. No result establishes observed effort or effectiveness.

## Reading across sessions

For prose, pass an optional positive integer `words` for the assessed scope, counted once even when revisiting a passage. For books and sustained readings add `long_form` with two numeric ratings as described in [the long-form label](../templates/long-form.md). Both inputs require steps. Use ordinary mode below 30 midpoint minutes. Omit words when unknown.

Use unrounded midpoint calories C and minutes T. Calories per 1,000 words = 1,000 × C / words. The representative serving costs 30 × C / T and contains 30 × complex minutes / T. Its average word coverage is 30 × words / T. Round the serving headline to units. The opening half hour follows actual step order and can differ materially. Do not derive rates from rounded headlines or average chapter rates without weighting by minutes. Qualitative ratings add no calories.
