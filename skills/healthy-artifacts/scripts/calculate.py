"""Healthy Artifacts v1.0. Read one numerical model from stdin and print JSON."""
import json
import math
import sys

RATES = (5, 10, 15, 20, 25, 30)
REFERENCE = 2000
SERVING = 30


def check_phase(p):
    if not isinstance(p, list) or len(p) != 3:
        raise ValueError("Each phase needs [low minutes, high minutes, intensity].")
    lo, hi, rate = p
    if not all(type(n) in (float, int) and 0 <= n <= 1e9 and math.isfinite(n)
               for n in p) or lo > hi or rate not in RATES:
        raise ValueError("Use ordered nonnegative times and a rate of 5,10,15,20,25 or 30.")


def evaluate(data):
    if not isinstance(data, dict) or set(data) - {"orientation", "work"}:
        raise ValueError("Use only orientation and work.")
    orient = data.get("orientation", [0, 0, 5])
    work = data.get("work")
    if not isinstance(work, list) or not work:
        raise ValueError("Supply at least one substantive phase.")
    phases = [orient] + work
    for p in phases:
        check_phase(p)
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
        return dict(orientation_minutes=orient[i], total_minutes=duration,
                    substantive_progress_at_30_pct=100 * fraction,
                    serving_equivalents=duration / SERVING,
                    total_calories=cost, reference_pct=100 * cost / REFERENCE,
                    mean_rate=cost / duration, calories_first_30=spent)

    def tidy(values):
        return {key: round(value, 4) for key, value in values.items()}

    fast, slow = scenario(0), scenario(1)
    composition = [
        {"index": i, "phase": "orientation" if i == 0 else "work",
         "minutes": [low, high], "rate": rate,
         "calories": [round(low * rate, 4), round(high * rate, 4)]}
        for i, (low, high, rate) in enumerate(phases)
    ]
    return {"shorter": tidy(fast), "longer": tidy(slow),
            "composition": composition,
            "reference": REFERENCE, "serving_minutes": SERVING}


if __name__ == "__main__":
    try:
        print(json.dumps(evaluate(json.load(sys.stdin)), indent=2, allow_nan=False))
    except (ValueError, TypeError, OverflowError, RecursionError) as exc:
        sys.exit("Invalid model: " + str(exc))
