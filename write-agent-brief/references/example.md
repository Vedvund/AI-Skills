# Worked example: meeting prep

## The one-liner

> Help me prepare for my meeting tomorrow.

Sent as is, this gets a generic checklist: "review the agenda, set goals, prepare
questions..."

## The raw voice note (after Step 1)

> So tomorrow I've got a meeting with the head of the analytics team, they're the main
> consumer of the pipeline we're migrating. I want them to sign off on the new cutover
> date, which slipped three weeks. Honestly I'm worried they'll push back on the timeline
> because they've got a quarter-end report riding on it. I'll be reading this in the car
> on the way in, so it has to be short. I've got the migration status doc and the old plan.

## Gap check (Step 2)

| Item | Status |
|---|---|
| What | Clear: a meeting briefing |
| Why | Clear: get sign-off on the new cutover date |
| Context | Partial: the audience is known; the status doc exists but isn't attached yet |
| Target agent | Missing |
| Constraints | Partial: it has to be short |
| Worries | Clear: pushback on the timeline |
| Done | Partial: readable in the car, but the contents aren't defined |
| Checkpoints | Not needed: the output is cheap and private |

## Questions (Step 3, one round)

```
1. What should the briefing contain beyond the key points? (This defines "done" so you can check it.)
   a) Their 3 most likely questions with my answers (Recommended)
   b) A short talk track for the first two minutes
   c) Something else: ...

2. Which agent will get this brief? (This decides whether it can read your status doc directly.)
   a) A chat assistant, with the doc pasted in or attached (Recommended)
   b) A coding agent with access to the repo
   c) Something else: ...

3. Is there anything you must not say or promise in the meeting? (So the briefing can warn you.)
   a) Don't commit to a date earlier than the new plan (Recommended)
   b) Nothing specific
   c) Something else: ...
```

Answers: 1a, 2a, 3a.

## The brief (Step 4–5)

```text
WHAT I WANT
Write me a one-page briefing for a meeting tomorrow with the head of the analytics team.

WHY
I need them to sign off on our new pipeline cutover date, which slipped three weeks.
They're the main consumer of the pipeline, so their agreement unblocks the migration.

CONTEXT
I lead the migration. I've attached the current status doc and the original plan.
The new cutover date is [fill in: date]. Their quarter-end report depends on this
pipeline and is due [fill in: date].

CONSTRAINTS AND WORRIES
- I expect them to push back on the timeline because of their quarter-end report.
  Lead with how the new date protects that report, and give one concrete fallback
  if they still object.
- Use only facts from the attached docs. If something I'd need is missing, list it
  at the end under "Gaps" instead of guessing.
- Include one line I should NOT say: don't offer any date earlier than the new plan.

WHAT "DONE" LOOKS LIKE
- One page, readable in five minutes in the car: short bullets, no tables.
- Sections: my goal in one sentence; three key points; their 3 most likely questions
  with my answer to each in two sentences or fewer; the one line not to say; Gaps.
```

Choices I made: I recommended the "3 likely questions" format and a chat assistant
as the target. The two dates are left as `[fill in]`.

---

# Worked example: fixing a first message after a bad answer

## The original first message

> Write an email to Sam rescheduling our Thursday call.

## The answer that missed

A polite but vague email: "I'm afraid I need to move our call. Could we find
another time that works?" It gave no new time and didn't sound like the user.

## What the answer shows was missing

| Gap | Checklist item |
|---|---|
| The new day and time | Context (a fact the agent can't know) |
| The user's normal tone | Show style: paste examples |
| A check that the time is actually in the email | Done / self-check |

## Question (one round)

```
1. What should the email propose for the new call time? (The first draft was vague because it had no time to offer.)
   a) One specific new day and time: [you give it] (Recommended)
   b) Two or three options for Sam to choose from
   c) Something else: ...
```

The user answers "1a, Monday 10:00" and pastes two of their own recent emails.

## The rewritten first message

```text
WHAT I WANT
Write a short email to Sam moving our Thursday call to Monday at 10:00.

WHY
Something came up on Thursday. I want to lock in the new time in one email,
not start a back-and-forth.

CONTEXT
Two emails I've written recently are below. Match their tone and length.
[pasted email 1]
[pasted email 2]

CONSTRAINTS AND WORRIES
- Don't over-apologise or explain the reason. One short line is enough.

WHAT "DONE" LOOKS LIKE
- Under 80 words, with a subject line.
- Before you reply, check that it gives the new day and time and sounds like the
  two emails above.
```

Tip given to the user: edit the original message and replace it with this,
instead of replying "no, add a time". The first reply should be usable as is.
