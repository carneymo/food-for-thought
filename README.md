# Food for Thought

We've made information extraordinarily easy to produce. How hard is it to digest?

<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/cognitive-effort-mobile-2b8b7c0e.svg">
  <img src="docs/assets/cognitive-effort-33d95179.svg" width="100%" alt="Can you look at this real quick? Each square represents 10 cognitive calories spent getting oriented, reading or analyzing. A team update costs 50 and a strategy brief 150. At 300 each, a research paper changes the design while another unsolicited Claude artifact leaves us needing a meeting.">
</picture>

[**Cognitive Nutrition**](docs/philosophy.md) explores how people absorb information, exercise judgment and sustain demanding work. Its first practical application is [Healthy Artifacts](skills/healthy-artifacts/README.md), a Claude skill that helps readers decide where to spend their attention.

**Compact preview · 1.5.0** — Plan with rounded times. On image-capable clients the skill can render intensity charts using local Pillow and DejaVu Sans or Liberation Sans. Numeric tables highlight the same peaks elsewhere.

**Assessment** — Start with “Assess the full artifact. Show coverage for each workflow.” Ask “Export the assessment diagnostics JSON” to check the inventory and replay the estimate. A partial estimate covers only the named portion. Getting oriented and repairing a misunderstanding both count inside the total. Duration anchors remain experimental.

Healthy Artifacts v1.5 shows total effort and intensity together. Ask “Where does the effort go?” for a plain-language breakdown, section bars where useful and up to three healthy habits. For tools, compare independent workflows. Readers decide what deserves their time.

## Chapter reports

Ask “Compare these books chapter by chapter” or “Export this reading assessment as a PDF.” Bars show calories per minute on one shared scale. The full-book estimate appears alongside the cost per 30 minutes. PDF export needs Python and ReportLab. The text table uses only Python’s standard library.

## Reading a book

Ask “What would a typical half hour of reading cost, and where could I stop?” For books the first number covers a representative 30 minutes. The label also shows the whole work, calories per 1,000 words, how much earlier context carries forward and what you would have to revisit after a break. Compare the same reading task and reader across books.

## Try Healthy Artifacts

Choose **one** ZIP from [Releases](https://github.com/carneymo/food-for-thought/releases/latest). Skip GitHub’s source archives.

| Download | Contents |
|---|---|
| [food-for-thought.zip](https://github.com/carneymo/food-for-thought/releases/latest/download/food-for-thought.zip) | Recommended plugin with the Food for Thought name, icon and Healthy Artifacts skill |
| [healthy-artifacts.zip](https://github.com/carneymo/food-for-thought/releases/latest/download/healthy-artifacts.zip) | Standalone Healthy Artifacts skill |

Upload the intact ZIP through Claude’s plugin upload with code execution enabled. Attach a document and ask “What could I understand in 30 minutes? Show me the cognitive composition.”

The estimates are experimental comparisons. They cannot measure health, performance or anyone's daily capacity.

## Develop and release

Run `python3 build.py` after staging new files. It builds both ZIPs under `dist/`, runs tests on each extracted package and checks that the embedded skill matches the standalone skill.

Edit the plugin metadata, icon and overview under [plugin/](plugin/). The build sets the packaged manifest version from [Healthy Artifacts VERSION](skills/healthy-artifacts/VERSION). Bump that version for changes to either package and update the [changelog](CHANGELOG.md).

After tests pass on the default branch, GitHub Actions publishes both assets under one tag such as `healthy-artifacts-v1.1.0`. Reruns add missing assets and preserve existing downloads.
