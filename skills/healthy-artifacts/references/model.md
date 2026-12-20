# Cognitive calories · model 1.2

Cognitive calories are relative units. A serving is 30 minutes. The 2,000-unit reference is a comparison convention, with no health or capacity interpretation. Use the same reader, task and scope across all figures. These hypotheses need calibration against real readers.

## Estimate the path

1. Choose a first-time reader familiar with the surrounding work unless told otherwise. State the finish line. Default to understanding the whole substantive artifact well enough to explain its main claim, conditions and unresolved boundaries. Cover one representative workflow for a tool. Distinguish recognizing an open choice from deciding it.
2. Start with the first useful insight. Estimate how soon this reader can explain something concrete, including orientation and a material qualification. Use a fraction of a minute for clear headlines. If this follows the modeled path, end a phase there and set `insight_after` to its 1-based work index. A faster alternate route gets a separate, labeled estimate. Never add it to total time.
3. Estimate shorter and longer plausible minutes for each distinct operation. Use 0–1 minute for an obvious route, 1–3 for labeled views, 3–8 for an unfamiliar interface. Estimate reading from visible content. Editable starting ranges are 180–240 words/min for clear prose, 110–180 for technical explanation and 60–110 for close analysis. A worked diagram can compress several paragraphs. Inspect what readers actually follow. Check the implied reading pace of the total.
4. Budget extra minutes only for distinct work such as retracing a disputed exception or comparing two separated accounts. Name the steps. Never add comprehension on top of a close read that already includes it. A decision meeting, external audit and implementing the proposal are separate tasks. For a requested deeper review, describe a useful critical review separately. Estimate incremental review time only for a bounded exercise supported by the material.
5. Keep to 2–5 substantive phases when practical. Group similar actions. Split a short burst of evaluation from a long explanation. Use a core subtotal when parts are optional. Preserve the full scope on comparisons.

## Rate each phase by the operation

Pass each work phase as `[short_minutes, long_minutes, base_rate, integration, judgment]`. Set the base for the material as presented. Then identify what this reader must connect and evaluate. Use the strongest sustained operation in that phase. The effective rate is the maximum of the three rates. This avoids charging twice when reasoning and reading happen together. These anchors are design assumptions, open to calibration.

| Base | Density | Activity |
|---:|---|---|
| 5 | Light · familiar article | Recognize or scan |
| 10 | Accessible · clear nonfiction | Follow a single explicit explanation |
| 15 | Substantial · strategy chapter | Follow a linked argument |
| 20 | Technical · engineering text | Trace a rule or dependency |
| 25 | Dense · advanced text | Work through unfamiliar abstractions |
| 30 | Intensive · research critique | Test a model against competing evidence |

| Level | Integration · what must I connect? | Judgment · what must I evaluate? |
|---:|---|---|
| 0 | Relationship supplied, no floor | Read or report a stated answer, no floor |
| 1 | Follow an explicit link or mapping, 15 | Apply a settled criterion to a case, 20 |
| 2 | Assemble dispersed facts into one account, 20 | Interpret a conditional boundary or weigh plausible readings, 25 |
| 3 | Reconstruct interacting states or models across exceptions, 25 | Test competing claims and defend a conclusion under uncertainty, 30 |

For each level above zero identify the actual link or test. Use zero when the representation already does that work. A glossary of 50 terms can be easy. A two-line exception can be demanding. Neither stakes, seniority, length, missing evidence, identifier counts nor the existence of a decision justifies a high rating alone. Repeatedly spotting "pending" is recognition. Explaining when a pending rule would change two workflows requires integration. Approving it is separate.

Use the dominant sustained levels in the detailed view (0 minimal, 1 low, 2 moderate, 3 high). Mention a localized peak when it matters. Never average the ordinal levels or charge a document-wide multiplier. Call out removable navigation effort separately from necessary reasoning. State what a better representation already saves the reader.

## Show how long the hard work lasts

In detailed mode, report minutes of **moderate or high** integration and judgment separately when material. For each scenario, sum work minutes where that dimension is level 2 or 3. The calculator returns `integration_minutes` and `judgment_minutes`. Report both alongside concrete tasks. They overlap. When reporting their union, use `integration_or_judgment_minutes`, which counts each qualifying phase once. These minutes are already included in the total. They describe exposure across a path, not uninterrupted focus or an added charge. For zero minutes use a short qualitative label. Leave unclassified durations unknown when replaying older inputs.

## Keep the depth of reading visible

During analysis distinguish three outcomes. **First insight** is the earliest useful takeaway. **Understanding** means being able to explain the conditions and limits, including what remains open. **Critical review** means testing whether the stated intent survives a specific exception and defending a conclusion. Name the test. Estimate the extra time after reading in a second calculation with zero orientation unless a new surface requires it. If asked for a combined estimate, append those work phases once and recalculate. State what would still require external evidence. Do not invent an approval timeline.

When the author's aim is a quick introduction, check whether the opening alone tells a reader what changes, what must stay true and who is affected. If the reader needs the reference sections for those answers, say which fact is missing. Keep the cost of the shorter task separate.

## Calculate and check

Run from the skill folder. Use numeric inputs only. Orientation is a triple. Older three-number work phases remain valid for replay with the supplied rate and no inferred ratings. Use five numbers for new assessments.

```sh
python3 scripts/calculate.py <<'JSON'
{"orientation":[0.5,1,10],"work":[[1,2,10,0,0],[3,5,15,2,1],[2,3,15,3,2]],"insight_after":1,"operations":[1,2,3]}
JSON
```

If execution is unavailable use the same arithmetic manually. For each scenario independently:

- Sum minutes and minutes × effective rate across phases, including orientation once. Mean rate = total calories / total minutes. Distinguish the costliest phase from the hardest minute.
- First insight includes orientation through the named work phase. Progress in 30 minutes = clamp((30 − orientation) / substantive minutes, 0, 1). This is the share of the path by time, never retention. Use the phase order to name the milestone. First-serving cost includes only time actually used up to 30 minutes.
- Serving equivalents = total minutes / 30. Reference share = calories / 2,000 × 100%. Values above 100% imply nothing about a person's limits.
- Map composition rows to activities by index. Keep repeated rates separate. Group rows only by summing corresponding endpoints. Exclude subtotals when adding. Confirm that detailed rows reconcile with exact totals. Show time and calorie ranges without rounding away small values. Keep exact totals for checking. In short summaries use approximate whole calories, round time to a useful interval and prefer “under a minute” over spurious precision. Sort each displayed metric independently. Round percentages and rates sensibly without rounding partial completion to 100%.
- For a shorter window also report the requested milestone. Optional deeper review must have its own scope and estimate. Never add hypothetical review to default understanding.

Sanity check the result against the actual path. Explain an unexpectedly high or low estimate through a concrete operation. Do not target an expected score or spread. For version comparisons, distinguish changed minutes from changed rates and disclose changes in reader, task or coverage.

## Calculate the compact label

Include an `operations` array of numeric codes, one per work phase. Orientation is automatic. Pick the dominant activity by what the reader actually does. Split work when a distinct operation has a defensible duration, keeping both endpoint totals unchanged.

1. Information consumption — scan or read the presented facts.
2. Comprehension — follow an explanation or example to grasp its meaning.
3. Integration — combine pieces into a single account.
4. Judgment — apply criteria, weigh interpretations or evaluate a choice.

Each minute belongs to one operation for display. This classification never changes cost. A phase can demand both integration and judgment. The detailed time measures can overlap while calorie shares cannot. Never fabricate activity for a missing category. Mark it zero. Match the example labels in the package.

Use `label.headline` and `label.breakdown` exactly. The headline is the midpoint of the two total estimates rounded half up to tens from 50 onward, otherwise to units. Use finer precision for narrow ranges when necessary. Reference share is the displayed estimate divided by 2,000. Round half up to whole percentages and show <1% when needed. Use no daily quota language. Round scenario times and bounds for readability. Mean rate uses the original totals. Pick the nearest density band to the mean, using the higher band for a tie.

For manual fallback allocate the displayed calories and 100 percentage points separately in proportion to each operation's unrounded midpoint cost. Take floors and distribute remaining units by largest fractional remainder, breaking ties in table order. Mark positive values rounding to zero as <1. Preserve tiny fractional headlines. Keep exact scenario totals for the detailed view. When replaying an old model, supply operations from the observed activities or leave the breakdown unknown.

## Display options

With operations, the calculator returns `label.strip`. Use numeric `style` 0 for color (default), 1 for separated monochrome shapes, 2 for ASCII. Numeric `width` defaults to 15 marks and optionally allows 30. Each mark stands for 10 calories of the displayed total. Allocate min(floor(headline / 10), 3 × width) marks by largest remainder from the original midpoint weights. Group in fives, show any remainder separately, and retain the numeric table even when a small category gets no mark. Options affect display only.
