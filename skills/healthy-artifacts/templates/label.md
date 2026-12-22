# Default label

Use this order. Begin with the title, without narration. Keep the summary to two plain sentences covering the artifact and reader task. No separate purpose, return, adoption or verdict fields.

**[Title]**

# [headline] cognitive calories
### [rate_text] cal/min · [intensity] intensity

[Strip and key]

**[Purpose type]** · [format and size] · [time range] · ~[reference_share] of the illustrative 2,000-calorie reference

[Two sentences. Add one scope line only when needed to distinguish a task, assumption, sample or exclusion.]

### Cognitive Nutrition Facts

| Where your effort goes | Calories | Share |
|---|---:|---:|
| 🟪 Getting oriented | | |
| 🟦 Taking in information | | |
| 🟩 Understanding | | |
| 🟧 Connecting the dots | | |
| 🟥 Evaluating & deciding | | |

**What drives the effort?** [One or two concrete sentences explaining the dominant demand and a surprising low or absent one.]

[Conditional section or workflow table, then optional collective demand.]

### 🌱 Healthy habits

**[Role]** — [Specific action.]

*Estimated range [range] cognitive calories.*

## Interpret the evidence

Use breakdown.display in order. Understanding means grasping one idea. Connecting the dots relates ideas or prior knowledge. Evaluating & deciding weighs evidence, choices or consequences. Check whether a zero reflects absent work, a connection already made for the reader or work embedded in another step. Never double-count. Use <1% when positive but rounded to zero. Avoid generic definitions in the output.

Use unrounded midpoint cost divided by midpoint minutes. Experimental bands in cal/min are 🟢 Very low below 8, 🟢 Low from 8, 🔵 Moderate from 12, 🟡 High from 16, 🟠 Very high from 20 and 🔴 Extreme from 25. Prefix intensity with its dot when color is available. For substantial prose with reliable counts add cal per 1,000 words.

## Effort by section or workflow

Default to a table when divisions help plan time, choose depth or locate a peak. Use meaningful sections in source order, slide groups, or independent reference tabs. Omit artificial splits, brief messages and unsupported estimates. Use actual steps for each group. Never spread a preexisting total across guessed rows. Run python3 scripts/sections.py with local JSON on stdin, optionally --ascii. Use the returned total for the headline and the Markdown table after composition. Example input:

    {"sections":[{"title":"Scope","steps":[[1,2,0,1],[8,10,2,1]]},{"title":"Decisions","steps":[[2,3,4,3]]}]}

Use four-factor profiles in real assessments. Include setup once in the first group, then each work step once. Round only for display. Identify a shorter path and its subtotal when useful, including prerequisites. For applications replace sections with workflows and add "selected":0 at top level for the first workflow (zero-based). Give each alternative its own setup and stopping point. Never sum alternatives. One supported path needs only a scoped headline. Describe known limits rather than inferring unobserved flows.

## Collective demand and habits

Only with supplied or evidenced reach, show estimated readers × individual effort and combined reader time. Distinguish reach, assumed readership and observed participation. Round expected readers once and disclose the assumption. Membership alone supports only a clearly labeled full-readership scenario. Never infer personal attention or evaluate employees.

Choose zero to three habits, usually one or two. Omit the heading for zero. Label each Creator, Participant or Facilitator. Roles may repeat. Tie each action to evidence in one or two sentences. Reinforce existing strengths, suggest a shared walkthrough or protect time for necessary reasoning. Skip generic advice and forced simplification.

## Display rules

Use color by default, including in a terminal unless the user or client indicates a limitation. Copy each row from `label.strip.rows` on its own line with Markdown hard breaks, outside code blocks. Add a small “1 square = 10 cognitive calories” key. Use the corresponding mark from `label.strip.marks` beside each activity in the table. The colored purpose icon is separate from the squares.

On a monochrome request, missing emoji or reported display issues, use numeric style 1. Render the spaced shapes in a plain fenced block and use “1 mark = 10 cognitive calories”. Match the table symbols and omit the purpose emoji. For ASCII-only use style 2. Reuse the same estimates when switching. Do not claim to detect the reader’s font. For screen readers or a no-visuals request omit marks and retain labeled numbers.

Use 15 marks per row unless a wide layout is known (30). Cap at 90 marks (900 calories), six rows of 15 or three rows of 30. When `extra_calories` is positive add “+N calories” beside the key. Above the cap the visible marks sample the whole mix proportionally. Keep the full headline and table. Below 10 calories omit the strip and key. If the calculator cannot run, allocate one mark per full 10 calories proportionally by largest remainder as described in the model. Never use the strip as evidence of sufficiency.

## Detail only when requested

If asked for a breakdown, rationale or review, add the volume and competing purposes, assumed reader, subject complexity, first 30-minute milestone, core vs optional costs and any important evidence limits. Name the strongest sustained factor and the passage that drives it. Identify any distinct return pass. Show the ordered activity table (minutes, rate, calories and both scenario totals). If assessed, describe overlapping reasoning time separately. Zero means no phase was primarily spent on the activity. Explain necessary effort and avoidable friction. For a deeper review, price the requested tests separately from the read. If unspecified, choose a consequential case. For a recommendation on a whole proposal, also test the pivotal assumption and major exceptions. Do not include these details by default.
