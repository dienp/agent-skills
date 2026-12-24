"""Recalculate the Claude solo and pair comparison from recorded API usage."""

import argparse
import json
from pathlib import Path

DATA = Path(__file__).with_name("observations.json")
FIELDS = ("input", "cache_read", "cache_write", "output")


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def calls(person):
    return [dict(zip(FIELDS, call[1:])) for call in person["calls"]]


def tokens(person):
    return {field: sum(call[field] for call in calls(person)) for field in FIELDS}


def context(call):
    return call["input"] + call["cache_read"] + call["cache_write"]


def adjusted(person, expiry=True, warm_start=True, startup=True):
    """Return calls after removing one or more cache and startup effects.

    expiry=False      reads context from cache that a later call wrote again
    warm_start=False  writes the whole first prompt, as a cold start would
    startup=False     removes the first prompt from every call
    """
    rows, start = calls(person), context(calls(person)[0])
    result, previous = [], 0
    for index, row in enumerate(rows):
        row = dict(row)
        size = context(row)
        if index and not expiry:
            missed = max(0, previous - row["cache_read"])
            row["cache_read"] += missed
            row["cache_write"] -= missed
        if not index and not warm_start:
            row["cache_write"] += row["cache_read"]
            row["cache_read"] = 0
        if not startup:
            if index:
                # Any part of the startup prompt missing from cache was written again.
                cached = min(start, row["cache_read"])
                row["cache_read"] -= cached
                row["cache_write"] -= start - cached
            else:
                row.update(input=0, cache_read=0, cache_write=0)
        result.append(row)
        # The few uncached input tokens are written to cache by the next call.
        previous = size - calls(person)[index]["input"]
    return result


def cost(person, rates, **options):
    price = rates[person["model"]]
    return sum(row[field] * price[field] for row in adjusted(person, **options) for field in FIELDS) / 1e6


def total(build, rates, **options):
    return sum(cost(person, rates, **options) for person in build["participants"])


SCENARIOS = {
    "As recorded": {},
    "Without the lead's cache expiry": {"expiry": False},
    "Same, all starting cold": {"expiry": False, "warm_start": False},
    "Same, without startup context": {"expiry": False, "startup": False},
}


def report(data):
    rates, solo, pair = data["usd_per_million"], data["builds"]["solo"], data["builds"]["pair"]
    change = lambda new, old: f"{(new / old - 1) * 100:+.1f}%"
    print("| Participant | Calls | Input | Cache read | Cache write | Output | Cost |")
    print("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for person in solo["participants"] + pair["participants"]:
        used = tokens(person)
        print("| " + " | ".join([person["role"], str(len(person["calls"])), *(f"{used[f]:,}" for f in FIELDS),
                                  f"${cost(person, rates):.2f}"]) + " |")
    print("\n| Accounting | Solo | Pair | Change | Lead saved | Worker cost |")
    print("| --- | ---: | ---: | ---: | ---: | ---: |")
    for name, options in SCENARIOS.items():
        one, two = total(solo, rates, **options), total(pair, rates, **options)
        lead, worker = (cost(person, rates, **options) for person in pair["participants"])
        print(f"| {name} | ${one:.2f} | ${two:.2f} | {change(two, one)} | ${one - lead:.2f} | ${worker:.2f} |")
    print(f"\nDelivery: {solo['delivered']} s solo, {pair['delivered']} s pair, {change(pair['delivered'], solo['delivered'])}")
    for name, build in data["builds"].items():
        moving = [run for run in build["runs"] if run["moving"]]
        print(f"{name}: {sum(c['pass'] for c in build['checks'])}/{len(build['checks'])} contract checks, "
              f"{sum(c['pass'] for c in build['run_checks'])}/{len(build['run_checks'])} run checks, "
              f"{sum(r['result'] == 'won' for r in moving)}/{len(moving)} moving wins")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    names = ("input", "cache_write", "cache_read", "output")
    parser.add_argument("--opus", nargs=4, type=float, metavar=names, help="USD per million tokens")
    parser.add_argument("--sonnet", nargs=4, type=float, metavar=names, help="USD per million tokens")
    args, data = parser.parse_args(), load()
    for model, rates in (("claude-opus-5-6", args.opus), ("claude-sonnet-5-6", args.sonnet)):
        if rates:
            data["usd_per_million"][model] = dict(zip(names, rates))
    report(data)
