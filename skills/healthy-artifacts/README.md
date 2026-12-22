# Cognitive Nutrition

## Healthy Artifacts · 1.5.0

> Create a healthy, highly capable organization that can sustain exceptional performance over time, recognize when extraordinary effort is warranted, and deliberately recover afterward.

An eight-hour shift tells us little about the physical demands of a job. The same is true of a day spent thinking, deciding and exercising judgment. AI makes it cheap to produce information. Every recipient still has to work out what it means, whether to trust it and why it matters.

Cognitive Nutrition is a way to discuss those demands. Healthy Artifacts is its first capability. It gives the recipient a practical answer to one question. **What could I understand in the next half hour, and what would it take out of me?**

**Compact preview · 1.5.0** — Plan with rounded times. On image-capable clients the skill can render intensity charts using local Pillow and DejaVu Sans or Liberation Sans. Numeric tables highlight the same peaks elsewhere.

**Assessment** — Start with “Assess the full artifact. Show coverage for each workflow.” Ask “Export the assessment diagnostics JSON” to check the inventory and replay the estimate. A partial estimate covers only the named portion. Getting oriented and repairing a misunderstanding both count inside the total. Duration anchors remain experimental.

Healthy Artifacts v1.5 shows total effort and intensity together. Ask “Where does the effort go?” for a plain-language breakdown, section bars where useful and up to three healthy habits. For tools, compare independent workflows. Readers decide what deserves their time.

## Chapter reports

Ask “Compare these books chapter by chapter” or “Export this reading assessment as a PDF.” Bars show calories per minute on one shared scale. The full-book estimate appears alongside the cost per 30 minutes. PDF export needs Python and ReportLab. The text table uses only Python’s standard library.

## What changed in 1.3

The label starts with the cost and states the exact task it covers. A reference can take a few seconds to use and much longer to read end to end. The first useful insight gets its own time. A 30-minute block is a comparison interval.

The calculator now separates the kind of thinking from its difficulty. Matching a name to one row and reconciling conflicting rules both require integration, at different rates. The strongest sustained demand sets one of five difficulty levels. Consider interacting facts, context held across sections, reinterpretation and prerequisite knowledge. Each increase multiplies the base rate by another 1.5. This curve is experimental. A full read, a critical review and acting on a decision have separate costs.

Detailed reasoning metrics remain available on request.

## Reading the label

The headline is a rounded midpoint. **Sustained complex reasoning** adds up the minutes spent on complex or harder comprehension, integration and judgment. Its percentage describes their share of all calories. The minutes can occur in separate stretches and already count toward the total.

Each colored square represents 10 cognitive calories. The table doubles as the key. Ask for “monochrome”, “ASCII” or “no visuals” if your client renders emoji poorly. Long strips stop at 900 calories (six standard rows or three wide rows) and show the remaining cost numerically. Four rows separate taking in information, understanding, connecting the dots, and evaluating & deciding. Purple identifies orientation separately. Each minute counts once. The default shows an approximate time. Ask for diagnostics to see ranges and raw timings. Ask for the detailed breakdown to see the activities, optional sections, overlapping demands when estimated and separate cost of critical review. Zero indicates that no phase was primarily spent on that activity.

The same label applies to human-written and AI-generated documents, including PRDs, designs, PDFs, Markdown, reports and presentations. It estimates the effort of the reader's task. Use the available content to choose a path through a spreadsheet or interactive application.

## Reading a book

Ask “What would a typical half hour of reading cost, and where could I stop?” For books the first number covers a representative 30 minutes. The label also shows the whole work, calories per 1,000 words, how much earlier context carries forward and what you would have to revisit after a break. Compare the same reading task and reader across books.

## Use it

Upload the original ZIP through Claude's custom skill upload with code execution enabled. Attach a document, artifact, export or source in a conversation where the skill is enabled. A private artifact in another conversation may need to be attached.

Try these prompts.

- “Give this a Cognitive Nutrition label. What could I understand in 30 minutes?”
- “Assess this design document for a first-time reviewer. Separate the main argument from the appendix.”
- “I have ten minutes before a planning meeting. Where should I start?”
- “Compare these two versions for a reader who understands integrations but is new to billing.”
- “Make this healthier. Preserve the exception cases and the evidence behind the recommendation.”
- “What effort would it take to introduce this as a shared tool?”

The estimates are deliberately provisional. Use the reasons and ranges to decide where to spend attention. The 2,000-unit reference is an arbitrary common denominator. It says nothing about what any person can sustain in a day.

## Maintain it

The entry point is SKILL.md. The label lives in templates/label.md. See references/model.md for numerical assumptions and examples/ for worked examples. From this directory run `python3 -B -m unittest discover -s tests` with standard Python 3.8 or newer. The calculator uses only the standard library and reads numeric JSON on standard input. No telemetry or stored profiles.

Keep the original folder name when repackaging. Include the healthy-artifacts directory directly at the ZIP root. When changing the model, update the assumptions, tests and worked examples together. Compare the same artifact under both versions before drawing conclusions.

## Future directions

Personal calibration could begin with three voluntary samples across familiar and unfamiliar topics. Compare actual orientation time, progress at 30 minutes, ability to explain the result, perceived effort and friction with baseline forecasts. Keep estimates of subject fluency separate from navigation effort and time of day. Three observations start the conversation. They cannot establish a person's daily capacity or surge limit.

A future artifact register could reuse the purpose, audience and version information. Registration, workplace monitoring and personal profiling are outside this release. Local teams should adapt healthy working habits to their own people and operating conditions.
