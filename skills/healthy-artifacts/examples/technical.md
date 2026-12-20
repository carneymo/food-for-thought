## Cognitive Nutrition · From payment to reconciliation

**Purpose** — Trace a payment that posts successfully but fails to match an invoice.

**Why you might care** — Before changing the matching rules, see which identifier must survive a correction.

First read by an integration engineer new to billing.

| Characteristic | Assessment |
|---|---:|
| Words | ~3,000 |
| Views / controls | 7 / 18 |
| Purposes | 1 |
| Subject / presentation complexity | High / moderate |
| Cognitive density | Mixed · strategy chapter to advanced science text |
| Cognitive calories per minute | ~19 |
| Orientation | 3–5 min |
| Progress in 30 minutes | 42–60% |
| Estimated total time | 48–65 min |
| 30-minute servings | 1.6–2.2 |
| **Total cognitive calories** | **905–1,225** |
| Share of 2,000-unit reference | 45–61% |

### Cognitive composition

| Activity | Time | Cognitive calories |
|---|---:|---:|
| Orientation | 3–5 min | 30–50 |
| Follow the posting example | 20–25 min | 300–375 |
| Trace the identifier across systems | 15–20 min | 375–500 |
| Work through corrections | 10–15 min | 200–300 |
| **Total** | **48–65 min** | **905–1,225** |

**First 30 minutes** — Finish “Posting a payment” and begin tracing the unmatched invoice. Save correction scenarios for a second sitting.

**Main demand** — Tracing the identifier costs the most effort, even though the posting example takes longer. Three views use different names for the same identifier. The worked example illustrates the mapping. It does not establish production behavior.

*Experimental effort estimates. The reference is for comparison only.*

---

Illustrative inputs for maintainers. Allow 20–25 minutes for reading, 15–20 minutes to trace the identifier, then 10–15 minutes to resolve corrections. Exclude these notes from the label.

`{"orientation":[3,5,10],"work":[[20,25,15],[15,20,25],[10,15,20]]}`

If asked to improve it, use one persistent sample payment ID and display each local field name beside it. Preserve the correction examples, since they are the reason a reader would investigate the mapping.
