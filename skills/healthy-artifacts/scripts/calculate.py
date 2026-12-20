"""Healthy Artifacts v1.2. Read one numerical model from stdin and print JSON."""
import json
import math
import sys
from fractions import Fraction

RATES = (5, 10, 15, 20, 25, 30)
INTEGRATION = (0, 15, 20, 25)
JUDGMENT = (0, 20, 25, 30)
REFERENCE = 2000
SERVING = 30


def check_phase(p):
    if not isinstance(p, list) or len(p) != 3:
        raise ValueError("Each phase needs [low minutes, high minutes, intensity].")
    lo, hi, rate = p
    if not all(type(n) in (float, int) and 0 <= n <= 1e9 and math.isfinite(n)
               for n in p) or lo > hi or rate not in RATES:
        raise ValueError("Use ordered nonnegative times and a rate of 5,10,15,20,25 or 30.")


def work_phase(p):
    """Return a priced phase and its optional reasoning profile."""
    if not isinstance(p, list) or len(p) not in (3, 5):
        raise ValueError("Use [low, high, base] with optional integration and judgment.")
    check_phase(p[:3])
    if len(p) == 3:
        return p, {}
    lo, hi, base, integration, judgment = p
    if any(type(n) is not int or n not in range(4) for n in p[3:]):
        raise ValueError("Integration and judgment must be integers from 0 through 3.")
    rate = max(base, INTEGRATION[integration], JUDGMENT[judgment])
    return [lo, hi, rate], dict(base_rate=base, integration=integration, judgment=judgment)


OPERATIONS = ("Orientation", "Information consumption", "Comprehension",
              "Integration", "Judgment")


def apportion(weights, total):
    """Largest remainders with stable ties. Preserve the displayed total."""
    scale = total / sum(weights)
    quotas = [w * scale for w in weights]
    parts = [int(q) for q in quotas]
    order = sorted(range(len(parts)), key=lambda i: parts[i] - quotas[i])
    for i in order[:total - sum(parts)]:
        parts[i] += 1
    return parts


MARKS = ("🟪🟦🟩🟧🟥", "·○◇◆■", ".o+#@")


def effort_strip(weights, headline, style, width):
    """One mark per ten units, with a bounded, proportional preview."""
    shown = min(int(headline // 10), 3 * width)
    counts = apportion(weights, shown)
    marks = MARKS[style]
    units = "".join(mark * n for mark, n in zip(marks, counts))
    sep, gap = ("", " ") if style == 0 else (" ", "   ")
    rows = []
    for start in range(0, shown, width):
        row = units[start:start + width]
        rows.append(gap.join(sep.join(row[i:i+5]) for i in range(0, len(row), 5)))
    remainder = headline - 10 * shown
    return {"rows": rows, "marks": list(marks), "unit": 10,
            "extra_calories": float(remainder) if isinstance(remainder, Fraction) else remainder}


def nutrition_label(phases, operations, style=0, width=15):
    """Display allocations do not change the underlying scenario costs."""
    if (not isinstance(operations, list) or len(operations) != len(phases) - 1
            or any(type(op) is not int or not 1 <= op <= 4 for op in operations)):
        raise ValueError("Supply one dominant operation (integer 1–4) per work phase.")
    weights = [Fraction(0) for _ in OPERATIONS]
    for (lo, hi, rate), op in zip(phases, [0] + operations):
        weights[op] += (Fraction(str(lo)) + Fraction(str(hi))) * int(rate) / 2
    midpoint = sum(weights)
    unit = 10 if midpoint >= 50 else 1
    headline = int(midpoint / unit + Fraction(1, 2)) * unit
    low, high = (sum(Fraction(str(p[i])) * int(p[2]) for p in phases) for i in (0, 1))
    if not low <= headline <= high:
        headline = int(midpoint + Fraction(1, 2))
    # Preserve very small or narrow estimates rather than reporting zero.
    if not low <= headline <= high:
        headline = midpoint
    calories = apportion(weights, headline) if isinstance(headline, int) else weights
    shares = apportion(weights, 100)
    return {
        "strip": effort_strip(weights, headline, style, width),
        "headline": float(headline) if isinstance(headline, Fraction) else headline,
        "reference_pct": round(float(100 * headline / REFERENCE), 4),
        "breakdown": [
            {"operation": name, "calories": float(cost) if isinstance(cost, Fraction) else cost,
             "percent": pct, "present": bool(weight)}
            for name, cost, pct, weight in zip(OPERATIONS, calories, shares, weights)
        ],
    }


def evaluate(data):
    allowed = {"orientation", "work", "insight_after", "operations", "style", "width"}
    if not isinstance(data, dict) or set(data) - allowed:
        raise ValueError("Unknown model field.")
    style, width = data.get("style", 0), data.get("width", 15)
    if type(style) is not int or style not in range(len(MARKS)):
        raise ValueError("Use style 0 (color), 1 (mono) or 2 (ASCII).")
    if type(width) is not int or width not in (15, 30):
        raise ValueError("Use 15 or 30 marks per row.")
    if ("style" in data or "width" in data) and "operations" not in data:
        raise ValueError("A visual strip needs operations.")
    orient = data.get("orientation", [0, 0, 5])
    work = data.get("work")
    if not isinstance(work, list) or not work:
        raise ValueError("Supply at least one substantive phase.")
    check_phase(orient)
    insight = data.get("insight_after")
    if "insight_after" in data and (type(insight) is not int or not 1 <= insight <= len(work)):
        raise ValueError("insight_after must be a 1-based work index.")
    work, profiles = zip(*(work_phase(p) for p in work))
    phases = [orient, *work]
    if sum(p[0] for p in work) < 0.01:
        raise ValueError("Substantive work must have a positive duration.")

    def scenario(i):
        substantive = sum(p[i] for p in work)
        duration = orient[i] + substantive
        cost = sum(p[i] * p[2] for p in phases)
        fraction = min(1, max(0, SERVING - orient[i]) / substantive)
        left = SERVING
        spent = 0
        for p in phases:
            minutes = min(left, p[i])
            spent += minutes * p[2]
            left -= minutes
        values = dict(orientation_minutes=orient[i], total_minutes=duration,
                      substantive_progress_at_30_pct=100 * fraction,
                      serving_equivalents=duration / SERVING,
                      total_calories=cost, reference_pct=100 * cost / REFERENCE,
                      mean_rate=cost / duration, calories_first_30=spent)

        # These durations describe the same timeline. Omit when legacy inputs
        # leave any work unclassified. Never add them to total_minutes.
        if all(profiles):
            for axis in ("integration", "judgment"):
                values[axis + "_minutes"] = sum(
                    p[i] for p, profile in zip(work, profiles) if profile[axis] >= 2
                )
            values["integration_or_judgment_minutes"] = sum(
                p[i] for p, profile in zip(work, profiles)
                if max(profile["integration"], profile["judgment"]) >= 2
            )

        if insight is not None:
            values["first_insight_minutes"] = sum(p[i] for p in phases[:insight + 1])
        return values

    def tidy(values):
        return {key: round(value, 4) for key, value in values.items()}

    fast, slow = scenario(0), scenario(1)
    composition = [
        {"index": i, "phase": "orientation" if i == 0 else "work",
         **(profiles[i - 1] if i else {}),
         "minutes": [low, high], "rate": rate,
         "calories": [round(low * rate, 4), round(high * rate, 4)]}
        for i, (low, high, rate) in enumerate(phases)
    ]
    result = {"shorter": tidy(fast), "longer": tidy(slow),
              "composition": composition,
              "reference": REFERENCE, "serving_minutes": SERVING}
    if "operations" in data:
        result["label"] = nutrition_label(phases, data["operations"], style, width)
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(evaluate(json.load(sys.stdin)), indent=2, allow_nan=False, ensure_ascii=False))
    except (ValueError, TypeError, OverflowError, RecursionError) as exc:
        sys.exit("Invalid model: " + str(exc))
