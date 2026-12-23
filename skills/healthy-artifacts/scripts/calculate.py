"""Healthy Artifacts v1.5. Read one numerical model from stdin and print JSON."""
import json
import math
import sys
from fractions import Fraction

# Difficulty compounds per step. All powers of 1.5 here are exact in binary.
BASE_RATES = (3, 5, 8, 10, 12)
LEVEL_FACTOR = 1.5
FACTORS = ("element_interactivity", "context_maintenance",
           "recursive_comprehension", "prerequisite_knowledge")
INTENSITIES = tuple(tuple(base * LEVEL_FACTOR ** n for n in range(5))
                    for base in BASE_RATES)
MAX_MARKS = 90

# Preserve the original rate rules for v1.2 inputs.
RATES = (5, 10, 15, 20, 25, 30)
INTEGRATION = (0, 15, 20, 25)
JUDGMENT = (0, 20, 25, 30)
REFERENCE = 2000
SERVING = 30


def check_minutes(lo, hi):
    if not all(type(n) in (float, int) and 0 <= n <= 1e9 and math.isfinite(n)
               for n in (lo, hi)) or lo > hi:
        raise ValueError("Use ordered, finite, nonnegative minutes.")


def check_phase(p):
    if not isinstance(p, list) or len(p) != 3:
        raise ValueError("Each phase needs [low minutes, high minutes, intensity].")
    lo, hi, rate = p
    check_minutes(lo, hi)
    if type(rate) not in (int, float) or rate not in RATES:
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


DISPLAY = ("Getting oriented", "Taking in information", "Understanding",
           "Connecting the dots", "Evaluating & deciding")


def intensity(rate):
    return ("Very low", "Low", "Moderate", "High", "Very high", "Extreme")[
        sum(rate >= edge for edge in (8, 12, 16, 20, 25))]


def rate_text(rate):
    for digits in range(1, 6):
        shown = round(rate, digits)
        if intensity(shown) == intensity(rate) and (shown > 20) == (rate > 20):
            return str(shown).removesuffix(".0")
    return str(rate)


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
    shown = min(int(headline // 10), MAX_MARKS)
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
        weights[op] += (Fraction(str(lo)) + Fraction(str(hi))) * Fraction(str(rate)) / 2
    midpoint = sum(weights)
    unit = 10 if midpoint >= 50 else 1
    headline = int(midpoint / unit + Fraction(1, 2)) * unit
    low, high = (sum(Fraction(str(p[i])) * Fraction(str(p[2])) for p in phases) for i in (0, 1))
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


def matrix_steps(steps):
    """Convert v1.3 steps once. Secondary demands never raise the rate."""
    if not isinstance(steps, list) or not steps:
        raise ValueError("Supply at least one step.")
    orient = [0, 0, INTENSITIES[0][0]]
    orientation_profile = {"activity": 0, "difficulty": 1}
    work, profiles, operations = [], [], []
    for index, step in enumerate(steps):
        if not isinstance(step, list) or len(step) not in (4, 6):
            raise ValueError("Use [low, high, activity, difficulty] with optional reasoning levels.")
        lo, hi, activity, difficulty = step[:4]
        check_minutes(lo, hi)
        if type(activity) is not int or activity not in range(5):
            raise ValueError("Activity must be an integer from 0 through 4.")
        profile = {"activity": activity}
        if isinstance(difficulty, list):
            if len(difficulty) != len(FACTORS) or any(
                    type(n) is not int or n not in range(1, 6) for n in difficulty):
                raise ValueError("Use four integer difficulty ratings from 1 through 5.")
            profile["factors"] = dict(zip(FACTORS, difficulty))
            difficulty = max(difficulty)
        elif type(difficulty) is not int or difficulty not in range(1, 6):
            raise ValueError("Use a difficulty from 1 through 5 or a four-factor profile.")
        phase = [lo, hi, INTENSITIES[activity][difficulty - 1]]
        profile["difficulty"] = difficulty
        if activity == 0:
            if index or len(step) != 4:
                raise ValueError("Orientation may appear only as a four-field first step.")
            orient, orientation_profile = phase, profile
            continue
        if len(step) == 6:
            if any(type(n) is not int or n not in range(4) for n in step[4:]):
                raise ValueError("Reasoning levels must be integers from 0 through 3.")
            profile.update(integration=step[4], judgment=step[5])
        work.append(phase)
        profiles.append(profile)
        operations.append(activity)
    if not work:
        raise ValueError("Orientation alone is not a serving.")
    return orient, orientation_profile, work, profiles, operations


def display_number(value, digits=0):
    """Round nonnegative estimates half up without hiding small amounts."""
    scale = 10 ** digits
    units = int(Fraction(str(value)) * scale + Fraction(1, 2))
    if units == 0 and value > 0:
        return "<" + format(1 / scale, "g")
    return str(units) if digits == 0 else f"{units / scale:.{digits}f}"


def display_range(lo, hi, digits=0):
    a, b = display_number(lo, digits), display_number(hi, digits)
    return a if a == b else a + "–" + b


def is_complex_reasoning(profile):
    return profile["activity"] in (2, 3, 4) and profile["difficulty"] >= 3


def reasoning_summary(work, profiles, orientation):
    """Aggregate complex reasoning across the serving, including separate stretches."""
    # Twice the midpoint, so the ratio is independent of headline rounding.
    minutes = calories = Fraction(0)
    total = sum(Fraction(str(v)) for v in orientation[:2]) * Fraction(str(orientation[2]))
    for (lo, hi, rate), profile in zip(work, profiles):
        duration = Fraction(str(lo)) + Fraction(str(hi))
        effort = duration * Fraction(str(rate))
        total += effort
        if is_complex_reasoning(profile):
            minutes += duration
            calories += effort
    minutes /= 2
    share = 100 * calories / total
    duration_text = ("<1" if 0 < minutes < 1 else display_number(minutes))
    pct = ("<1" if 0 < share < 1 else ">99" if 99 < share < 100 else display_number(share))
    return dict(minutes=round(float(minutes), 4), calorie_share_pct=round(float(share), 4),
                display=f"{duration_text} min total · {pct}% of calories")


def reading_metrics(data, phases, profiles, summary, style, width):
    """Normalize unrounded midpoint work, without changing the reading path."""
    words = data.get("words")
    if "words" in data and (type(words) is not int or words <= 0):
        raise ValueError("Supply a positive whole word count or omit words.")
    ratings = data.get("long_form")
    levels = ("Unknown", "Low", "Moderate", "High")
    if "long_form" in data and (not isinstance(ratings, list) or len(ratings) != 2
            or any(type(x) is not int or x not in range(4) for x in ratings)):
        raise ValueError("Use [continuity, resumption] with integer ratings 0–3.")
    minutes = complex_minutes = Fraction(0)
    weights = [Fraction(0) for _ in OPERATIONS]
    for (lo, hi, rate), profile in zip(phases, profiles):
        duration = (Fraction(str(lo)) + Fraction(str(hi))) / 2
        minutes += duration
        weights[profile["activity"]] += duration * Fraction(str(rate))
        if is_complex_reasoning(profile):
            complex_minutes += duration
    cost = sum(weights)
    if words:
        summary["calories_per_1000_words"] = float(cost * 1000 / words)
    if ratings is None:
        return
    if minutes < SERVING:
        raise ValueError("Use a whole-work label for readings under 30 midpoint minutes.")
    scale = SERVING / minutes
    headline = int(cost * scale + Fraction(1, 2))
    summary["long_form"] = dict(
        headline=headline, strip=effort_strip(weights, headline, style, width),
        complex_minutes=round(float(complex_minutes * scale), 4),
        words=words, words_per_30=round(float(words * scale)) if words else None,
        servings=round(float(minutes / SERVING), 3),
        continuity=levels[ratings[0]], resumption=levels[ratings[1]])


def evaluate(data):
    allowed = {"words", "long_form", "steps", "orientation", "work", "insight_after", "operations", "style", "width"}
    if not isinstance(data, dict) or set(data) - allowed:
        raise ValueError("Unknown model field.")
    if ("words" in data or "long_form" in data) and "steps" not in data:
        raise ValueError("Reading metrics require rated steps.")
    style, width = data.get("style", 0), data.get("width", 15)
    if type(style) is not int or style not in range(len(MARKS)):
        raise ValueError("Use style 0 (color), 1 (mono) or 2 (ASCII).")
    if type(width) is not int or width not in (15, 30):
        raise ValueError("Use 15 or 30 marks per row.")
    if "steps" in data:
        if {"work", "orientation", "operations"}.intersection(data):
            raise ValueError("Do not mix steps with legacy fields.")
        orient, orientation_profile, work, profiles, operations = matrix_steps(data["steps"])
    else:
        if ("style" in data or "width" in data) and "operations" not in data:
            raise ValueError("A visual strip needs operations.")
        orient = data.get("orientation", [0, 0, 5])
        orientation_profile = {}
        work = data.get("work")
        if not isinstance(work, list) or not work:
            raise ValueError("Supply at least one substantive phase.")
        check_phase(orient)
        work, profiles = zip(*(work_phase(p) for p in work))
        operations = data.get("operations")
        if "operations" in data and operations is None:
            raise ValueError("Expected a list of operations.")
    insight = data.get("insight_after")
    if "insight_after" in data and (type(insight) is not int or not 1 <= insight <= len(work)):
        raise ValueError("insight_after must be a 1-based work index.")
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
        if all("integration" in profile for profile in profiles):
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
         **(profiles[i - 1] if i else orientation_profile),
         "minutes": [low, high], "rate": rate,
         "calories": [round(low * rate, 4), round(high * rate, 4)]}
        for i, (low, high, rate) in enumerate(phases)
    ]
    result = {"shorter": tidy(fast), "longer": tidy(slow),
              "composition": composition,
              "reference": REFERENCE, "serving_minutes": SERVING}
    if operations is not None:
        result["label"] = nutrition_label(phases, operations, style, width)
        if "steps" in data:
            summary = result["label"]
            summary["complex_reasoning"] = reasoning_summary(work, profiles, orient)
            mean = (fast["total_calories"] + slow["total_calories"]) / (
                fast["total_minutes"] + slow["total_minutes"])
            summary["mean_rate"] = round(mean, 4)
            summary["intensity"] = intensity(mean)
            summary["rate_text"] = rate_text(mean)
            for row, name in zip(summary["breakdown"], DISPLAY):
                row["display"] = name
            summary["density"] = ("Light", "Accessible", "Substantial", "Technical",
                                  "Dense", "Intensive")[sum(
                mean >= threshold for threshold in (7.5, 12.5, 17.5, 22.5, 27.5))]
            summary["reference_share"] = display_number(summary["reference_pct"]) + "%"
            summary["servings"] = display_range(fast["serving_equivalents"],
                                                 slow["serving_equivalents"], 1)
            summary["range"] = display_range(fast["total_calories"], slow["total_calories"])
            if "words" in data or "long_form" in data:
                reading_metrics(data, phases, [orientation_profile, *profiles], summary, style, width)
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(evaluate(json.load(sys.stdin)), indent=2, allow_nan=False, ensure_ascii=False))
    except (ValueError, TypeError, OverflowError, RecursionError) as exc:
        sys.exit("Invalid model: " + str(exc))
