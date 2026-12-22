# Default label

Start with the title. No preamble or process narration. Keep the whole default to at most 75 prose words outside headings, tables, chart and numeric lines. Explain only what helps a reader decide how to engage. No purpose-fit verdict, limits section, estimated-range footer, half-hour block count, repeated workflow summary or generic disclaimer. Save the bounds, caveats and calculation details for requested diagnostics. Preserve any fact that changes the meaning of the number directly beside it.

**[Title] · [Format] · [Purpose]**

**[Coverage · task and quantity]**
# ~[headline] cognitive calories
### [rate_text] cal/min · [intensity] intensity · ~[time]

[Composition squares and short key]

[One sentence, at most 22 words, on what the reader does. No restatement of counts.]

[If several paths, one compact table of workflow, coverage, approximate time and calories only. Never sum alternatives. Choose the explicitly requested or clear primary task for the headline. If none dominates, lead with the table. Always name a partial scope BEFORE its number. Insufficient evidence gets “Full effort unknown” instead of a fabricated estimate.]

[Effort by section chart for the main task when useful. No paragraph explaining the chart.]

### Cognitive Nutrition Facts

| Where your effort goes | Calories | Share |
|---|---:|---:|
| 🟦 Taking in information | | |
| 🟩 Understanding | | |
| 🟧 Connecting the dots | | |
| 🟥 Evaluating & deciding | | |

**🟪 Getting oriented** · ~[phase_times.orient] · [rounded calories] cal included

**Discernment tax** · [One short sentence naming a concrete detour and its cause. If separately priced, include rounded time or calories once. Otherwise omit the number.]

[If there is no detour, use one short sentence explaining an unexpected high or zero share only when the table needs it. Include collective demand only on request.]

### 🌱 Healthy habits

**[Role]** — [One concrete action, 15 words or fewer. Usually one or two habits, never more than three. Omit the heading when none.]

Stop after the last useful habit. In diagnostics, preserve the full evidence, ranges and calculator inputs.

## Time and graphics

Use result.time and phase_times, including units. Numbers come from the central estimate rounded for planning. No decimals in durations. Examples include 30 sec, 1 min, 5 min, 1 hr and 1 hr 15 min. Rates retain meaningful precision. Never recompute calories from rounded times. Keep ranges only on request.

Use --charts with a new local directory. For image-capable clients show the generated chart PNG inline using the client's supported image output. Never substitute a file path, duplicate table or ASCII, block or emoji bars. When images are unavailable use the returned numeric sections table with bold peak values. This rule applies to intensity only. Retain the colored composition squares.

## Interpret the evidence

Use breakdown.display in order. Understanding means grasping one idea. Connecting the dots relates ideas or prior knowledge. Evaluating & deciding weighs evidence, choices or consequences. Check whether a zero reflects absent work, a connection already made for the reader or work embedded in another step. Never double-count. Use <1% when positive but rounded to zero. Avoid generic definitions in the output.

Use unrounded midpoint cost divided by midpoint minutes. Experimental bands in cal/min are 🟢 Very low below 8, 🟢 Low from 8, 🔵 Moderate from 12, 🟡 High from 16, 🟠 Very high from 20 and 🔴 Extreme from 25. Prefix intensity with its dot when color is available. For substantial prose with reliable counts add cal per 1,000 words.

## Effort by section or workflow

Default to a table when divisions help plan time, choose depth or locate a peak. Use meaningful sections in source order, slide groups, or independent reference tabs. Omit artificial splits, brief messages and unsupported estimates. Use scripts/assess.py per protocol.md. Show only the primary section chart by default. When a subtotal helps, include prerequisite work and exclusions. Use distinct labels for the fastest route and the whole task.

## Collective demand and habits

Only on request with supplied or evidenced reach, show estimated readers × individual effort and combined reader time. Distinguish reach, assumed readership and observed participation. Round expected readers once and disclose the assumption. Membership alone supports only a clearly labeled full-readership scenario. Never infer personal attention or evaluate employees.

Choose zero to three habits, usually one or two. Omit the heading for zero. Label each Creator, Participant or Facilitator. Roles may repeat. Tie each action to evidence in one sentence. Reinforce existing strengths, suggest a shared walkthrough or protect time for necessary reasoning. Skip generic advice and forced simplification.

## Display rules

Use only the four activity marks. Reserve purple for engagement. Never print literal HTML breaks. Use color by default, including in a terminal unless the user or client indicates a limitation. Copy each row from `label.strip.rows` on its own line with Markdown hard breaks, outside code blocks. Add a small “1 square = 10 cognitive calories” key. Use the corresponding mark from `label.strip.marks` beside each activity in the table. The colored purpose icon is separate from the squares.

On a monochrome request, missing emoji or reported display issues, use numeric style 1. Render the spaced shapes in a plain fenced block and use “1 mark = 10 cognitive calories”. Match the table symbols and omit the purpose emoji. For ASCII-only use style 2. Reuse the same estimates when switching. Do not claim to detect the reader’s font. For screen readers or a no-visuals request omit marks and retain labeled numbers.

Use 15 marks per row unless a wide layout is known (30). Cap at 90 marks (900 calories), six rows of 15 or three rows of 30. When `extra_calories` is positive add “+N calories” beside the key. Above the cap the visible marks sample the whole mix proportionally. Keep the full headline and table. Below 10 calories omit the strip and key. If the calculator cannot run, allocate one mark per full 10 calories proportionally by largest remainder as described in the model. Never use the strip as evidence of sufficiency.

## Detail only when requested

If asked for a breakdown, rationale or review, add the volume and competing purposes, assumed reader, subject complexity, first 30-minute milestone, core vs optional costs and any important evidence limits. Name the strongest sustained factor and the passage that drives it. Identify any distinct return pass. Show the ordered activity table (minutes, rate, calories and both scenario totals). If assessed, describe overlapping reasoning time separately. Zero means no phase was primarily spent on the activity. Explain necessary effort and avoidable friction. For a deeper review, price the requested tests separately from the read. If unspecified, choose a consequential case. For a recommendation on a whole proposal, also test the pivotal assumption and major exceptions. Do not include these details by default.
