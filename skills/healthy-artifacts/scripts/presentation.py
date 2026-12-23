"""Display helpers only. Never feed a rounded time back into an estimate."""
import math
from fractions import Fraction
from calculate import apportion, MARKS


def band(rate):
    index = (rate >= 12) + (rate >= 16) + (rate > 20)
    return ("🟦", "🟩🟩", "🟨🟨🟨", "🟥🟥🟥🟥")[index], ("Low", "Moderate", "High", "Extreme")[index]


def composition_strip(entries, calories, style):
    """Choose display size first, then apportion across the entire task."""
    marks = list(MARKS[0][-len(entries):])
    weights = [Fraction(str(row["calories"])) for row in entries]
    size = min(75, max(1, math.floor(calories / 10 + .5))) if calories else 0
    counts = apportion(weights, size) if size else [0] * len(entries)
    units = "".join(mark * n for mark, n in zip(marks, counts))
    rows = []
    if not style:
        for i in range(0, size, 15):
            row = units[i:i+15]
            rows.append(" ".join(row[j:j+5] for j in range(0, len(row), 5)))
    return dict(rows=rows, marks=marks, counts=counts)


def public_label(label, style=0):
    entries = label["breakdown"]
    label["strip"] = composition_strip(entries, label["headline"], style)
    if "long_form" in label:
        serving = label["long_form"]
        serving["strip"] = composition_strip(entries, serving["headline"], style)
    icon, name = band(float(label["rate_text"]))
    label["intensity"] = name
    label["intensity_mark"] = "" if style else icon


def duration(minutes):
    if not math.isfinite(minutes) or minutes < 0:
        raise ValueError("Invalid duration.")
    if not minutes:
        return "0 min"
    if minutes < .75:
        return "<15 sec" if minutes < .25 else "30 sec"
    quantum = 1 if minutes < 10 else 5 if minutes < 60 else 15
    n = math.floor(minutes/quantum + .5)*quantum
    hours, rest = divmod(n, 60)
    return " ".join(x for x in (f"{hours} hr" if hours else "", f"{rest} min" if rest else "") if x)


def time_for(result):
    return duration((result["shorter"]["total_minutes"]+result["longer"]["total_minutes"])/2)


def table(rows, title, first="Section", words=False, total=None, plain=False):
    """Use redundant color and length, or a band name in plain text."""
    heads = [first] + (["Words"] if words else []) + ["Time", "Intensity", "Cal/min", "Calories"]
    lines = ["### "+title, "", "| "+" | ".join(heads)+" |",
             "|---|" + ("---:|" if words else "") + "---:|:---|---:|---:|"]
    peak = max(r["rate"] for r in rows)
    largest = max(r["cost"] for r in rows)

    def indicator(value):
        icon, name = band(float(value))
        return name if plain else icon

    for r in rows:
        cells = [r["title"].replace("|",r"\|")]
        if words:
            cells.append(f'{r["words"]:,}' if r["words"] is not None else "—")
        rate = r.get("text", f'{r["rate"]:.1f}')
        cost = f'{r["calories"]:,}'
        cells.extend([r["minutes"], indicator(rate),
                      f"**{rate}**" if r["rate"] == peak else rate,
                      f"**{cost}**" if r["cost"] == largest else cost])
        lines.append("| "+" | ".join(cells)+" |")
    if total:
        rate = total["label"]["rate_text"]
        lines.append(f'| **Total** | {time_for(total)} | {indicator(rate)} | {rate} | {total["label"]["headline"]:,} |')
    return "\n".join(lines)
