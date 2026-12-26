"""python -m wsd.report data 2026-12-26"""
import sys
from datetime import date, datetime

from . import onboarding, stuck, tickets


def build(folder, today):
    out = [f"Customer success desk, {today.isoformat()}", ""]
    out.append("ONBOARDING")
    for name, row in onboarding.load(f"{folder}/onboarding.csv").items():
        b = onboarding.behind(row, today)
        nxt = onboarding.next_step(row)
        line = f"  {name}: next step {nxt or 'none, done'}"
        if b:
            line += f", behind on: {', '.join(b)}"
        out.append(line)
    out.append("")
    out.append("STEPS TO REWRITE AFTER THE WORKSHOP")
    rows = stuck.load(f"{folder}/workshop.csv")
    for s in stuck.rewrite_list(rows):
        out.append(f"  step {s['step_no']} {s['step']}: {s['stuck']*100:.0f}% stuck ({stuck.reason(s)})")
        for n in s["notes"][:2]:
            out.append(f"      said: {n}")
    out.append("")
    t = tickets.load(f"{folder}/tickets.csv")
    out.append("SUPPORT")
    now = datetime(today.year, today.month, today.day, 12, 0)
    for tid, cust, why in tickets.slow(t, now):
        out.append(f"  ticket {tid} ({cust}): {why}")
    out.append("")
    out.append("GUIDES TO WRITE OR FIX")
    for g in tickets.guide_gaps(t):
        out.append(f"  {g['cause']}: {g['count']} tickets from {', '.join(g['customers'])}, {g['action']}")
    return "\n".join(out)


def main(argv=None):
    argv = argv or sys.argv[1:]
    if len(argv) != 2:
        print("usage: python -m wsd.report <data folder> <YYYY-MM-DD>")
        return 2
    print(build(argv[0], date.fromisoformat(argv[1])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
