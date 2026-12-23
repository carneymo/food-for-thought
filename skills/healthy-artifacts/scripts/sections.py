"""Render additive sections or independent workflows from locally assessed steps."""
import json
import sys
from reading import clean
from presentation import time_for, table
from calculate import evaluate


def breakdown(data, ascii_only=False, *, return_rows=False):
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
        rows.append(dict(title=clean(group["title"]),
                         minutes=time_for(out),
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
    if return_rows:
        return total, rows
    title = "Effort by workflow" if workflow else "Effort by section"
    text = table(rows, title, "Workflow" if workflow else "Section", total=None if workflow else total, plain=ascii_only)
    if workflow:
        text += "\n\nHeadline covers " + rows[index]["title"] + " only."
    return total, text


if __name__ == "__main__":
    result, table = breakdown(json.load(sys.stdin), "--ascii" in sys.argv)
    print(json.dumps(result, ensure_ascii=False))
    print(table)
