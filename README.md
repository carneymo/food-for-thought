# Food for Thought

We've made information extraordinarily easy to produce. How hard is it to digest?

<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/cognitive-effort-mobile-2b8b7c0e.svg">
  <img src="docs/assets/cognitive-effort-33d95179.svg" width="100%" alt="Can you look at this real quick? Each square represents 10 cognitive calories spent getting oriented, reading or analyzing. A team update costs 50 and a strategy brief 150. At 300 each, a research paper changes the design while another unsolicited Claude artifact leaves us needing a meeting.">
</picture>

[**Cognitive Nutrition**](docs/philosophy.md) explores how people absorb information, exercise judgment and sustain demanding work. Its first practical application is [Healthy Artifacts](skills/healthy-artifacts/README.md), a Claude skill that helps readers decide where to spend their attention.

## Try Healthy Artifacts

1. Download `healthy-artifacts.zip` from [Releases](https://github.com/carneymo/food-for-thought/releases). The source archives contain the entire project.
2. Upload that ZIP intact as a custom skill in Claude with code execution enabled.
3. Attach a document and ask “What could I understand in 30 minutes? Show me the cognitive composition.”

The estimates are experimental comparisons. They cannot measure health, performance or anyone's daily capacity.

## Develop and release

Run `python3 build.py` from the repository root after staging new files. It builds each skill under `dist/` and tests the extracted packages. Each skill needs a SKILL.md, VERSION and tests directory.

Open a pull request for review. To release a new version, bump the skill's VERSION and update its README and [changelog](CHANGELOG.md). After tests pass on the default branch, GitHub Actions publishes new versions with tags such as `healthy-artifacts-v1.1.0`. Existing releases are skipped.
