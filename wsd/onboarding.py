"""A kickoff checklist per customer and the first thing to do next."""
import csv
from datetime import date

STEPS = [
    "kickoff_held",
    "admin_named",
    "users_loaded",
    "first_assistant_built",
    "data_rules_agreed",
    "admin_trained",
    "first_workshop_held",
    "followup_after_workshop",
]
# Anything not finished this many days after kickoff is behind.
BEHIND_AFTER_DAYS = {"admin_named": 7, "users_loaded": 14, "first_assistant_built": 21,
                     "data_rules_agreed": 21, "admin_trained": 28, "first_workshop_held": 42,
                     "followup_after_workshop": 56}


def load(path):
    rows = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["kickoff"] = date.fromisoformat(r["kickoff"])
            r["done"] = {s for s in r["done"].split(";") if s}
            rows[r["customer"]] = r
    return rows


def next_step(row):
    for s in STEPS:
        if s not in row["done"]:
            return s
    return None


def behind(row, today):
    age = (today - row["kickoff"]).days
    return [s for s, days in BEHIND_AFTER_DAYS.items() if s not in row["done"] and age > days]
