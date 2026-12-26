from datetime import date, datetime

from wsd import onboarding, report, stuck, tickets


def rows():
    return stuck.load("data/workshop.csv")


def test_step_three_is_worst():
    worst = stuck.rewrite_list(rows())[0]
    assert worst["step_no"] == 3
    assert worst["gave_up"] == 2


def test_easy_steps_not_listed():
    nos = [s["step_no"] for s in stuck.rewrite_list(rows())]
    assert 1 not in nos and 2 not in nos


def test_help_counts_half():
    s = {x["step_no"]: x for x in stuck.step_scores(rows())}
    assert s[1]["stuck"] == 0.125  # one of four needed help
    assert s[4]["stuck"] == 0.125


def test_gave_up_reason_differs_from_helped():
    s = {x["step_no"]: x for x in stuck.step_scores(rows())}
    assert "gave up" in stuck.reason(s[3])
    assert "unclear" in stuck.reason({"gave_up": 0, "helped": 3})


def test_hours_to_answer():
    t = tickets.load("data/tickets.csv")
    assert tickets.hours_to_answer(t[0]) == 0.8
    assert tickets.hours_to_answer(t[2]) == 7.0
    assert tickets.hours_to_answer(t[7]) is None


def test_slow_includes_unanswered_and_late():
    t = tickets.load("data/tickets.csv")
    ids = [x[0] for x in tickets.slow(t, datetime(2026, 12, 26, 12, 0))]
    assert "t3" in ids and "t8" in ids and "t1" not in ids


def test_guide_gaps_split_by_guide():
    gaps = {g["cause"]: g for g in tickets.guide_gaps(tickets.load("data/tickets.csv"))}
    assert gaps["cannot find uploaded document"]["action"] == "write a guide"
    assert gaps["assistant ignores instruction"]["action"].startswith("rewrite")
    assert "user cannot log in" not in gaps  # only two tickets


def test_onboarding_next_and_behind():
    o = onboarding.load("data/onboarding.csv")
    assert onboarding.next_step(o["Kommune A"]) is None
    assert onboarding.next_step(o["Region D"]) == "admin_named"
    assert "first_assistant_built" in onboarding.behind(o["Kommune B"], date(2026, 12, 26))
    assert onboarding.behind(o["Kommune A"], date(2026, 12, 26)) == []


def test_report_runs():
    text = report.build("data", date(2026, 12, 26))
    assert "STEPS TO REWRITE" in text and "add your own documents" in text
