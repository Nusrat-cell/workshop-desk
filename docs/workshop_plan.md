# 90 minute workshop: first assistant for your team

For people who are not technical and some of whom think AI is nonsense. That is fine, they are in the room for a reason.

| Time | What happens | Why |
|------|--------------|-----|
| 0 to 10 | Everyone says one task they repeat every week | The workshop is built on their tasks, not on mine |
| 10 to 20 | I show one finished assistant for one of those tasks, and what it got wrong | Seeing a mistake early makes it safe to try |
| 20 to 30 | Rules: what may go in, what may not, where the data lives, who is the administrator | The security question comes up anyway, better to answer it before they ask |
| 30 to 70 | Exercise in pairs: log in, pick a template, add your documents, write the instruction | Four steps, one facilitator for every six people |
| 70 to 80 | Each pair tests it with a real question and reads the answer aloud | |
| 80 to 90 | One next step per person, written on a card, and a date for my follow up | |

## After the workshop

Within two days I send the notes, the guide for the steps people got stuck on, and a short video if more than two people stopped at the same place. The sheet in `data/workshop.csv` is filled in during the exercise, and `python -m wsd.report` turns it into the list of steps to rewrite.

## If it goes badly

If half the room is stuck at step three, I stop the exercise and do it on the screen with everyone for five minutes. Pushing on only makes the quiet ones give up, and they will not tell me.
