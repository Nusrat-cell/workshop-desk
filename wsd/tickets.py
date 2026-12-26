"""Turn support tickets into a to-do list for the guides."""
import csv
from collections import Counter, defaultdict
from datetime import datetime

# A cause that comes back this many times needs a guide, not another answer.
REPEAT_LIMIT = 3
# First answer should be inside this many hours on a working day.
ANSWER_HOURS = 4


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["opened"] = datetime.fromisoformat(r["opened"])
            r["first_answer"] = datetime.fromisoformat(r["first_answer"]) if r["first_answer"].strip() else None
            r["has_guide"] = r["has_guide"].strip().lower() == "yes"
            rows.append(r)
    return rows


def hours_to_answer(t):
    if t["first_answer"] is None:
        return None
    return round((t["first_answer"] - t["opened"]).total_seconds() / 3600, 1)


def slow(tickets, now):
    """Tickets with no answer or a late one."""
    out = []
    for t in tickets:
        h = hours_to_answer(t)
        if h is None:
            waited = round((now - t["opened"]).total_seconds() / 3600, 1)
            if waited > ANSWER_HOURS:
                out.append((t["id"], t["customer"], f"no answer for {waited} hours"))
        elif h > ANSWER_HOURS:
            out.append((t["id"], t["customer"], f"answered after {h} hours"))
    return out


def guide_gaps(tickets):
    """Causes that keep coming back. Split by whether a guide already exists:
    no guide means write one; a guide means the guide is not being found or is not clear."""
    by_cause = defaultdict(list)
    for t in tickets:
        by_cause[t["root_cause"]].append(t)
    gaps = []
    for cause, items in by_cause.items():
        if len(items) < REPEAT_LIMIT:
            continue
        customers = sorted({i["customer"] for i in items})
        has_guide = all(i["has_guide"] for i in items)
        action = "rewrite the guide, people do not find the answer in it" if has_guide else "write a guide"
        gaps.append({"cause": cause, "count": len(items), "customers": customers, "action": action})
    return sorted(gaps, key=lambda g: (-g["count"], g["cause"]))


def causes(tickets):
    return Counter(t["root_cause"] for t in tickets).most_common()
