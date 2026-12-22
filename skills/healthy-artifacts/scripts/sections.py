"""Render additive sections or independent workflows from locally assessed steps."""
import json
import sys
from reading import clean, count, scale_for
from calculate import evaluate, display_range


def breakdown(data, ascii_only=False):
    workflow = "workflows" in data
    if workflow == ("sections" in data):
        raise ValueError("Choose sections or workflows.")
    groups = data["workflows" if workflow else "sections"]
    if not groups:
        raise ValueError("Supply measured groups.")
    rows = []
    for group in groups:
        out = evaluate({"steps": group["steps"]})
        low, high = out["shorter"], out["longer"]
        label = out["label"]
        rows.append(dict(title=clean(group["title"]).replace("|", r"\|"),
                         minutes=display_range(low["total_minutes"], high["total_minutes"], 1),
                         rate=label["mean_rate"], text=label["rate_text"],
                         cost=(low["total_calories"] + high["total_calories"]) / 2,
                         calories=label["headline"]))
    if workflow:
        index = data["selected"]
        if type(index) is not int or not 0 <= index < len(groups):
            raise ValueError("Select a zero-based workflow.")
        steps = groups[index]["steps"]
    else:
        steps = [step for group in groups for step in group["steps"]]
    total = evaluate({"steps": steps})
    scale = scale_for([dict(rows=rows, parts=[])])
    lines = ["### Effort by " + ("workflow" if workflow else "section"), "",
             "| " + ("Workflow" if workflow else "Section") + " | Minutes | Intensity | Cal/min | Calories |",
             "|---|---:|:---|---:|---:|"]
    for row in rows:
        n = max(1, int(12 * row["rate"] / scale + .5))
        bar = ("#" if ascii_only else "█") * n + ("." if ascii_only else "░") * (12-n)
        lines.append(f'| {row["title"]} | {row["minutes"]} | `{bar}` | {row["text"]} | {count(row["calories"])} |')
    if workflow:
        lines.append("\nIndependent alternatives. Headline covers " + rows[index]["title"] + " only.")
    else:
        minutes = display_range(total["shorter"]["total_minutes"], total["longer"]["total_minutes"], 1)
        lines.append(f'| **Total** | {minutes} | | {total["label"]["rate_text"]} | {count(total["label"]["headline"])} |')
    lines.append(f'\nScale 0–{scale} cal/min. Rows round independently.')
    for key, name in [("rate", "Highest rate"), ("cost", "Largest total")]:
        peak = max(r[key] for r in rows)
        lines.append(name + " — " + ", ".join(r["title"] for r in rows if r[key] == peak))
    return total, "\n".join(lines)


if __name__ == "__main__":
    result, table = breakdown(json.load(sys.stdin), "--ascii" in sys.argv)
    print(json.dumps(result, ensure_ascii=False))
    print(table)
