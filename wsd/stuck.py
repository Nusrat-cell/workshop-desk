"""Where do people get stuck in a workshop exercise?

Input is a simple sheet: one row per person per step, with what happened.
Output is the steps to rewrite, worst first, with a plain reason.
"""
import csv
from collections import defaultdict

# A step is a problem when this share of people did not manage it alone.
STUCK_SHARE = 0.30
# Needing the facilitator counts as half a failure, giving up counts as a full one.
HELP_WEIGHT = 0.5


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def step_scores(rows):
    per = defaultdict(lambda: {"people": 0, "alone": 0, "helped": 0, "gave_up": 0, "notes": []})
    for r in rows:
        s = per[(int(r["step_no"]), r["step"])]
        s["people"] += 1
        s[{"alone": "alone", "helped": "helped", "gave_up": "gave_up"}[r["result"]]] += 1
        if r["note"].strip():
            s["notes"].append(r["note"].strip())
    out = []
    for (no, name), s in sorted(per.items()):
        stuck = (s["gave_up"] + HELP_WEIGHT * s["helped"]) / s["people"]
        out.append({"step_no": no, "step": name, "people": s["people"], "stuck": round(stuck, 3),
                    "gave_up": s["gave_up"], "helped": s["helped"], "notes": s["notes"]})
    return out


def rewrite_list(rows):
    """Steps above the limit, worst first. A step where people gave up is worse than one where they asked."""
    scores = [s for s in step_scores(rows) if s["stuck"] >= STUCK_SHARE]
    return sorted(scores, key=lambda s: (-s["stuck"], s["step_no"]))


def reason(score):
    if score["gave_up"] >= score["helped"]:
        return "people gave up here: the step is probably missing a screenshot or uses a word they do not know"
    return "people could do it with help: the step probably works but the instruction is unclear"
