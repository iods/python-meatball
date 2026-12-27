"""Summarize the fortune cookie collection without changing the raw data."""

import json
from collections import Counter
from pathlib import Path


def format_counts(counts):
    """Show frequent values first, breaking ties by name or number."""
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return ", ".join(f"{value} ({count})" for value, count in ranked)


def summarize(fortunes):
    lines = [f"Fortunes: {len(fortunes)}"]
    if not fortunes:
        return lines[0]

    for label, field in (("Colors", "color"), ("Restaurants", "restaurant"),
                         ("Conditions", "condition")):
        counts = Counter(row[field] for row in fortunes)
        lines.append(f"{label}: {format_counts(counts)}")

    numbers = Counter()
    with_numbers = 0
    for row in fortunes:
        # The collection uses an empty string for a slip without numbers.
        if row["numbers"]:
            with_numbers += 1
            numbers.update(set(row["numbers"]))

    lines.append(f"With lucky numbers: {with_numbers}/{len(fortunes)}")
    if numbers:
        peak = max(numbers.values())
        leaders = {n: count for n, count in numbers.items() if count == peak}
        lines.append(f"Most common lucky numbers: {format_counts(leaders)}")
    return "\n".join(lines)


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[2] / "data" / "fortune.json"
    with path.open(encoding="utf-8") as source:
        print(summarize(json.load(source)["fortunes"]["fortune"]))
