# Cognitive Nutrition
## Healthy Artifacts · 1.2.0

> Create a healthy, highly capable organization that can sustain exceptional performance over time, recognize when extraordinary effort is warranted, and deliberately recover afterward.

An eight-hour shift tells us little about the physical demands of a job. The same is true of a day spent thinking, deciding and exercising judgment. AI makes it cheap to produce information. Every recipient still has to work out what it means, whether to trust it and why it matters.

Cognitive Nutrition is a way to discuss those demands. Healthy Artifacts is its first capability. It gives the recipient a practical answer to one question. **What could I understand in the next half hour, and what would it take out of me?**

## What changed in 1.2

Read the big number first. It estimates the whole task. The label names the artifact’s purpose, what you gain and whether the evidence supports that outcome. A short decision memo may be exceptionally clear or missing the evidence needed to choose. The label tells you which, when possible.

## Reading the label

The headline is a rounded midpoint. Each colored square represents 10 cognitive calories. The table doubles as the key. Ask for “monochrome”, “ASCII” or “no visuals” if your client renders emoji poorly. Long strips stop after three rows and show the remaining cost numerically. A five-row table divides that estimate among orientation, information consumption, comprehension, integration and judgment. Each minute counts once. The range stays visible. Ask for a detailed breakdown to see the underlying phases, overlapping reasoning demands, optional sections and any additional cost of critical review.

The same label applies to human-written and AI-generated documents, including PRDs, designs, PDFs, Markdown, reports and presentations. It estimates the effort of the reader's task. Use the available content to choose a path through a spreadsheet or interactive application.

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
