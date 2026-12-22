"""Build a chapter comparison from local JSON. PDF rendering is opt-in."""
import argparse
import json
import math
import sys
from pathlib import Path

from calculate import evaluate, display_range, display_number

FIELDS = ("Summary", "What drives the effort?", "Creator", "Participant", "Facilitator")


def clean(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Supply nonempty text for titles and label fields.")
    return " ".join(value.split())


def measure(chapter):
    steps = chapter["steps"]
    out = evaluate({"steps": steps})
    if any(step[2] == 0 for step in steps):
        raise ValueError("Put orientation once at book level.")
    words = chapter.get("words")
    if words is not None and (type(words) is not int or words < 0):
        raise ValueError("Chapter words must be a nonnegative integer or null.")
    return dict(title=clean(chapter["title"]), words=words,
                minutes=display_range(out["shorter"]["total_minutes"],
                                      out["longer"]["total_minutes"], 1),
                rate=out["label"]["mean_rate"], calories=out["label"]["headline"],
                cost=sum(out[x]["total_calories"] for x in ("shorter", "longer")) / 2)


def assess(book):
    chapters = book["chapters"]
    if not chapters:
        raise ValueError("No chapters to measure.")
    rows = [measure(ch) for ch in chapters]
    steps = [step for ch in chapters for step in ch["steps"]]
    if "orientation" in book:
        if book["orientation"][2] != 0:
            raise ValueError("Orientation requires activity 0.")
        steps.insert(0, book["orientation"])
    data = dict(steps=steps, long_form=book["long_form"])
    if all(row["words"] is not None for row in rows):
        words = sum(row["words"] for row in rows)
        if words:
            data["words"] = words
    out = evaluate(data)
    label = out["label"]
    tagged = any("phases" in ch for ch in chapters)
    if tagged:
        from assess import phase_view
        if "orientation" in book:
            raise ValueError("Use chapter phases instead of legacy orientation.")
        phases = []
        for ch in chapters:
            if len(ch.get("phases", [])) != len(ch["steps"]):
                raise ValueError("Label each chapter step with one engagement phase.")
            phases.extend(ch["phases"])
        phase_view(out, phases, [[] for _ in phases])
        label["phases"] = out["phases"]
        label["long_form"]["strip"]["marks"] = label["long_form"]["strip"]["marks"][1:]
    parts = []
    if "parts" in book:
        start = 0
        for title, end in book["parts"]:
            if type(end) is not int or not start < end <= len(rows):
                raise ValueError("Part boundaries must be increasing chapter counts.")
            chunk = chapters[start:end]
            part = dict(title=title, steps=[s for ch in chunk for s in ch["steps"]])
            if all(r["words"] is not None for r in rows[start:end]):
                part["words"] = sum(r["words"] for r in rows[start:end])
            parts.append(measure(part))
            start = end
        if start != len(rows):
            raise ValueError("Parts must cover every chapter exactly once.")
    details = [(key, clean(book[key])) for key in FIELDS if key in book]
    if "Summary" not in book and "Purpose" in book:
        details.insert(0, ("Summary", clean(book["Purpose"])))
    if "Where to stop" in book and "Participant" not in book:
        details.append(("Participant", clean(book["Where to stop"])))
    coverage = book.get("coverage", "Unspecified")
    if coverage not in ("Complete", "Estimated", "Partial", "Unspecified"):
        raise ValueError("Use a scoped label when evidence is insufficient.")
    return dict(coverage=coverage, title=clean(book["title"]), author=clean(book["author"]),
                scope=clean(book["scope"]), details=details,
                rows=rows, parts=parts, label=label, serving=label["long_form"],
                time=display_range(out["shorter"]["total_minutes"],
                                   out["longer"]["total_minutes"], 1))


def scale_for(books):
    peak = max(row["rate"] for b in books for row in b["rows"] + b["parts"])
    return max(24, math.ceil(peak / 6) * 6)


def count(n):
    return "—" if n is None else f"{n:,}"


def peaks(rows):
    rate = max(r["rate"] for r in rows)
    cost = max(r["cost"] for r in rows)
    return {i for i, row in enumerate(rows) if row["rate"] == rate or row["cost"] == cost}


def facts(b):
    s, l = b["serving"], b["label"]
    normalized = l.get("calories_per_1000_words")
    phase_lines = [(name, f'{v["minutes"]:.1f} min / {v["calories"]:.1f} cal (included)')
                   for name,v in zip(("Getting oriented","Working","Reorienting","Resuming"),
                                     l.get("phases",{}).values()) if v["minutes"] and name != "Working"]
    return phase_lines + [
        ("Assessed portion" if b["coverage"] == "Partial" else "Full read", f'{count(s["words"])} words  /  {b["time"]} min  /  {l["servings"]} half hours  /  {l["range"]} cal'),
        ("Typical half hour", f'{count(s["words_per_30"])} words  /  {l["mean_rate"]:.1f} cal per min' +
         (f'  /  {display_number(normalized)} cal per 1,000 words' if normalized else "")),
    ]


def markdown(books, ascii_only=False):
    scale = scale_for(books)
    for b in books:
        label = b["label"]
        print("\n##", b["title"], "·", b["author"])
        print("Coverage ·", b["coverage"])
        unit = "assessed portion" if b["coverage"] == "Partial" else "whole work"
        print(f'\n# {count(b["serving"]["headline"])} cal per 30 min · {count(label["headline"])} cal for the {unit}')
        print(f'### {label["rate_text"]} cal/min · {label["intensity"]} intensity\n')
        strip = b["serving"]["strip"]
        if not ascii_only:
            print("  \n".join(strip["rows"]))
            extra = strip["extra_calories"]
            print("\n1 square = 10 calories" + (f" · +{extra} calories" if extra else "") + "\n")
        details = dict(b["details"])
        print(details.get("Summary", ""), b["scope"], "\n")
        for key, value in facts(b):
            print(f"**{key}** — {value}\n")
        print("### Cognitive Nutrition Facts\n\n| Where your effort goes (assessed scope) | Calories | Share |")
        print("|---|---:|---:|")
        for mark, r in zip(strip["marks"], label["breakdown"]):
            pct = "<1" if r["present"] and not r["percent"] else r["percent"]
            print("|", "" if ascii_only else mark, r["display"], "|", count(r["calories"]), "|", str(pct)+"% |")
        if "What drives the effort?" in details:
            print("\n**What drives the effort?**", details["What drives the effort?"], "\n")
        for title, rows in [("Parts", b["parts"]), ("Chapters", b["rows"])]:
            if not rows:
                continue
            print(f"### {title}\n\n| Section | Words | Minutes | Intensity | Cal/min | Calories |")
            print("|---|---:|---:|:---|---:|---:|")
            for row in rows:
                n = max(1, int(12 * row["rate"] / scale + .5))
                bar = ("#" if ascii_only else "█") * n + ("." if ascii_only else "░") * (12-n)
                print("|", row["title"].replace("|", r"\|"), "|", count(row["words"]),
                      "|", row["minutes"], "|", "`"+bar+"`", "|", f'{row["rate"]:.1f}',
                      "|", count(row["calories"]), "|")
            print(f"\nBars show 0–{scale} cal/min. Section totals round independently.\n")
            print("Highest rate —", max(rows, key=lambda r: r["rate"])["title"],
                  "· Largest total —", max(rows, key=lambda r: r["cost"])["title"])
        habits = [(k, v) for k, v in b["details"] if k in FIELDS[2:]]
        if habits:
            print("\n### Healthy habits\n")
            for k, v in habits:
                print(f"**{k}** — {v}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--ascii", action="store_true")
    args = parser.parse_args()
    try:
        items = [assess(x) for x in json.loads(args.input.read_text(encoding="utf8"))["books"]]
        if not items:
            raise ValueError("Supply at least one book.")
        if args.pdf:
            if args.pdf.suffix.lower() != ".pdf" or args.pdf.exists():
                raise ValueError("Choose a new .pdf filename.")
            from reading_pdf import render
            render(items, args.pdf)
        else:
            markdown(items, args.ascii)
    except (ValueError, KeyError, IndexError, TypeError, OSError, ImportError) as exc:
        sys.exit(f"Reading report: {exc}")
