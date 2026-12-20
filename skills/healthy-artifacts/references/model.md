# Cognitive calories · model 1.1

A serving is 30 minutes. The reference is 2,000 cognitive calories. Both are conventions. Calories express relative effort, with no physiological meaning. This is an uncalibrated heuristic. A reference share above 100% is possible and does not indicate overload. Never claim actual minutes saved or learning achieved from a forecast.

## Estimate minutes first

Pick one reader, task and scope. Use the shortest and longest plausible durations under those assumptions as two scenarios. They are planning estimates, not a statistical interval. Use whole minutes for ordinary work and fractions for very short pieces. Do not invent totals for an inaccessible artifact.

1. Estimate orientation once. Allow roughly 0–1 minute for an obvious path, 1–3 for labeled views, 3–8 for unfamiliar controls or scattered entry points. Go higher only with specific evidence. Include necessary navigation later in the relevant task.
2. Estimate substantive work by segment. For English prose, start around 180–240 words/minute for straightforward material, 110–180 for technical explanation, 60–110 for close analysis. These are editable starting assumptions. Prefer observed pacing or a worked walkthrough when available. A terse diagram may dominate the reading time.
3. Add time only for distinct operations outside that reading, such as tracing an exception, comparing rows, navigating to evidence, integrating separate views or following a workflow. Time a plausible path in terms of actual steps. For example, a simple chart may take under a minute. Following a correction across three systems could take several minutes. Do not add comprehension twice, charge a fixed price per view, or count the same content under different filters. Separate optional source audits and subsequent decision meetings.
4. Set a rate for each phase. Time describes how long the reader spends. The rate describes how hard the reader works in each minute. Use independent reasons for each. A long familiar task can be light. A fast comparison can require intense judgment. Never mechanically multiply time by a second complexity adjustment.

| Rate per minute | Density | Reading equivalent | Main demand |
|---:|---|---|---|
| 5 | Light | Familiar article | Recognize, scan |
| 10 | Accessible | Clear nonfiction | Follow a single explanation |
| 15 | Substantial | Strategy chapter | Follow linked arguments |
| 20 | Technical | Engineering textbook | Trace dependencies or rules |
| 25 | Dense | Advanced science text | Integrate unfamiliar abstractions |
| 30 | Intensive | Research critique | Test assumptions across models |

Use the dominant substantive phase for the reading analogy. For very different phases say “mixed” and identify the heaviest section. Use the time-weighted mean for calories/minute. The label can also name the peak phase. A peer with relevant knowledge may experience lower demand. Do not assume personal calibration.

## Calculate

From the skill directory, pass JSON with an optional orientation phase and an ordered list of substantive phases. Each triple is [shorter minutes, longer minutes, calories per minute]. Use numeric values only. Example for an architecture walkthrough follows.

```sh
python3 scripts/calculate.py <<'JSON'
{"orientation":[3,5,10],"work":[[20,25,15],[15,20,25],[10,15,20]]}
JSON
```

If execution is unavailable apply the same formulas manually. For each scenario:

- Total time = orientation + sum of substantive minutes.
- Calories = sum of minutes × rate across phases, including orientation. Mean rate = calories / total minutes.
- Progress at 30 min = clamp((30 − orientation) / substantive minutes, 0, 1). This estimates the share of the substantive path by effort time, not words or retained knowledge. Use real milestones to explain the forecast. If orientation alone consumes the window, show 0% of the substantive path.
- Serving equivalents = total time / 30. Keep partial servings. Reference share = calories / 2,000 × 100%.
- First-serving calories, if requested, count just the actual minutes consumed in the first 30, in phase order. An eight-minute artifact costs eight minutes of effort.
- For a shorter reader window, replace 30 with the requested minutes for the extra forecast. Keep the standard 30-minute comparison.

Display each pair of scenario values in ascending order. Use about two significant digits, whole percentages and one decimal for servings except where precision is needed to show very small values. Avoid rounding a partial result to 100% or a positive amount to zero. A clear single estimate is fine if the inputs are fixed. Report unknown where estimates have no basis. Base comparisons on unrounded values.

## Cognitive composition in every default label

While estimating, give each phase a concrete reader activity such as “Follow the correction across systems.” Keep that short ordered list locally. Send only the numerical triples to the calculator. It returns a composition array in reading order. Index 0 is orientation. Indices 1 onward match the work list, including repeated rates. Each row gives [shorter, longer] pairs for minutes and calories. Map the names back by position. The phase rate is available for explanation or review.

- Show the work once, usually in two to five activity rows plus the total. Group related steps when useful. For each group sum the shorter estimates together and the longer estimates together. Keep a demanding comparison separate from a long, easy read when that explains the burden.
- Show the same time and calorie endpoints in both tables. Retain enough decimals for the rows to add up. Use a single number if the endpoints coincide. Check the sum against each scenario before publishing. The overview's orientation time is already included.
- For optional sections show the core subtotal followed by the incremental cost and the full total. Exclude subtotal rows when summing. If the reader requested only the core task, place optional costs outside that total.
- Distinguish the largest total from the most demanding minute. Explain where the investment pays off or where the presentation creates avoidable effort. If the result is unclear, avoid a forced conclusion.

## Sanity check

Two 30-minute artifacts at 10 and 30 units/minute each take one serving. They cost 300 and 900 respectively. A 60-minute artifact at 20 costs 1,200 and uses two servings. With five minutes of initial orientation, the first half hour covers about 45% of substantive work (25/55). Show the likely milestone too. If a high-value takeaway appears in minute two, the reader should know that.
