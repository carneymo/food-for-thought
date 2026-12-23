"""Display helpers only. Never feed a rounded time back into an estimate."""
import math
from fractions import Fraction
from calculate import apportion, MARKS


def band(rate):
    index = sum(rate >= cutoff for cutoff in (12, 16, 25))
    return ("🟦", "🟩", "🟨", "🟥")[index], ("Low", "Moderate", "High", "Extreme")[index]


def public_label(label, style=0):
    """Allocate the whole composition to two rows. Keep small shares in the table."""
    entries = label["breakdown"]
    marks = list(MARKS[0][-len(entries):])
    weights = [Fraction(str(row["calories"])) for row in entries]
    counts = apportion(weights, 20)
    units = "".join(mark * n for mark, n in zip(marks, counts))
    strip = dict(rows=[] if style else [units[i:i+5]+" "+units[i+5:i+10] for i in (0,10)],
                 marks=marks, counts=counts)
    label["strip"] = strip
    if "long_form" in label:
        label["long_form"]["strip"] = strip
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
    """One intensity indicator beside the rate, with a non-color fallback."""
    heads = [first] + (["Words"] if words else []) + ["Approx. time","Cal/min","Calories"]
    lines = ["### "+title,"","| "+" | ".join(heads)+" |","|---|"+"---:|"*(len(heads)-1)]
    peak = max(r["rate"] for r in rows)
    largest = max(r["cost"] for r in rows)
    for r in rows:
        cells = [r["title"].replace("|",r"\|")]
        if words:
            cells.append(f'{r["words"]:,}' if r["words"] is not None else "—")
        for field, value in (("rate",r.get("text",f'{r["rate"]:.1f}')),("cost",f'{r["calories"]:,}')):
            high = r[field] == (peak if field == "rate" else largest)
            if field == "rate":
                icon, name = band(float(value))
                value = f"{name if plain else icon} {value}"
            cells.append(f"**{value}**" if high else value)
        cells.insert(-2,r["minutes"])
        lines.append("| "+" | ".join(cells)+" |")
    if total:
        lines.append(f'| **Total** | {time_for(total)} | {total["label"]["rate_text"]} | {total["label"]["headline"]:,} |')
    if not plain:
        lines.extend(["", "🟦 Low · 🟩 Moderate · 🟨 High · 🟥 Extreme"])
    return "\n".join(lines)
