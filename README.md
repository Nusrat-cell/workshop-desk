# workshop-desk

A small toolkit for the part of customer success that happens in a room: getting a new customer started, running a workshop with people who are not technical, and then working out what to fix. I wrote it after reading how a company that sells a secure AI platform to municipalities and schools describes the job: onboarding, workshops at the customer, support, and guides that mean people can help themselves.

The data in `data/` is made up.

    python -m wsd.report data 2026-12-26
    python -m pytest

## What is in it

- `wsd/stuck.py` reads the sheet filled in during a workshop exercise (one row per person per step: alone, helped, gave up) and lists the steps to rewrite, worst first. Giving up counts as a full failure and needing help as half, because the people who give up are the ones who never tell you.
- `wsd/tickets.py` takes support tickets with a root cause and lists the causes that come back three times or more. If a guide exists the advice is to rewrite it, since people did not find the answer in it. If no guide exists, write one. It also lists tickets answered late (four hours) or not at all.
- `wsd/onboarding.py` keeps a kickoff checklist per customer (admin named, users loaded, first assistant built, data rules agreed, admin trained, workshop held, follow up) and says what is next and what is behind.
- `docs/workshop_plan.md` is a 90 minute workshop plan with the reason for each block, and `docs/guide_example.md` is one user guide written the way I think they should be: five steps, one sentence about data, one about what to do when it fails.

## Choices and limits

Giving up counts as a full failure and needing help as half. If every request for help counted as a failure, almost every step in a first workshop would look broken and the list would be useless. In the sample data only step three, adding your own documents, comes out, and the notes next to it show the real question (does this send our files out of the house?), which is a worry and not a button problem.

What it cannot do: it does not know why someone gave up. The note field is the most useful column and the one people skip. The data is made up, so the limits (30% stuck, three repeat tickets, four hours to answer) are starting points to set from real workshops.
