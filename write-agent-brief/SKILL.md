---
name: write-agent-brief
description: Turns a rough, rambling description of a task (often a dictated voice note) into a strong first message for an AI agent, or fixes a first message that got a bad answer. The brief hands over the whole job and covers what you want, why, context, constraints and worries, and what "done" looks like. It asks only about the gaps, then writes the brief in your voice. Use when the user wants to write, draft, improve or fix a prompt, brief, kickoff message or first message for Claude, ChatGPT, Codex, Cursor, Antigravity, Gemini or any AI agent. Also use when they say "help me brief an agent", "turn this voice note into a prompt", "write me a prompt for...", "how should I ask the agent to...", "it keeps getting this wrong", "that's not what I wanted", or paste a messy brain dump or a bad AI answer and want it fixed.
license: MIT
metadata:
  author: vedvund
  version: "1.0"
---

# Write an agent brief

A precise brief isn't a fancy prompt. It's what you'd tell a capable new colleague
on their first day: **what you want, why you want it, and what "done" looks like**.
The same model gives a generic answer to a one-liner and a tailored one to a
one-minute brief.

Two habits matter most:

- **Hand over the whole job, not a single question.** Say what you want built
  and what decision it should help you make; let the agent work out how.
  "Sort this signup sheet" is a question. "Group these signups by what people
  want to learn, build a one-page summary, and tell me who to reply to first" is a job.
- **Fix the first message instead of arguing.** A bad answer usually shows what
  the first message was missing. Edit the original message and add it, rather
  than replying "no, not like that". Wrong drafts left in the chat muddle the next try.

## Step 1: Get the raw description

If the user brings a first message plus an answer that missed, go to
[Fixing a brief after a bad answer](#fixing-a-brief-after-a-bad-answer).

If the user has already described the task in some detail, skip to Step 2.
Otherwise, ask:

> Describe the task in your own words, as long and rough as you like. A dictated
> voice note is perfect: people explain more out loud than they type.

If they reply with only a one-liner, or ask you to just ask questions, go on to
Step 2 with what you have.

## Step 2: Check for gaps

Rate each item as clear, partial or missing. Count an item as covered if the
user clearly implied it. Don't ask about it.

| Item | What you need to know |
|---|---|
| What | The task and the deliverable |
| Why | The goal behind it and what it's for |
| Whole job | Is this one step of a bigger job? What will the user do with the answer? |
| Context | Who the user is, the audience, and existing material (files, notes, links, past attempts) |
| Target agent | Which tool gets the brief (chat app, coding agent, IDE). This decides what it can see and do. |
| Constraints | Deadlines, length, format, tools, must and must-not |
| Worries | What could go wrong, and what agents usually get wrong here |
| Done | A concrete output the user could check off |
| Checkpoints | Where the agent should stop and confirm: before anything expensive, slow, irreversible or outward-facing |

## Step 3: Ask only about the gaps

- At most **4 questions per round** and **2 rounds**. Skip round 2 if round 1 closed the gaps.
- **Always ask about worries and done** unless they are already clear.
- If the request looks like one step of a bigger job, use one question to offer
  handing over the whole job, with the bigger version as the recommended option.
- If tone or style matters (emails, posts, docs in their voice), ask whether they
  can paste 1–2 examples of their own writing.
- Each question must make sense on its own. Name the part of the task it's
  about, and add a few words on why you're asking.
- Give 2–4 options based on what the user said. Put the recommended one first,
  marked "(Recommended)". Always allow a free answer.
- Anything still unknown after round 2 becomes `[fill in: ...]` in the brief.

**How to ask:** if your environment has a multiple-choice question tool (for
example, AskUserQuestion in Claude Code), use it. Otherwise, ask in plain text:

```
1. <question>? (<why I'm asking>)
   a) <option> (Recommended)
   b) <option>
   c) Something else: ...
```

Tell them they can reply briefly, for example "1a, 2b, 3: <own answer>".

## Step 4: Write the brief

- **Write in the user's voice**: first person and plain language, the way they'd
  talk to a colleague. No "You are an expert..." framing, no hype, no prompt jargon.
- **Use these sections, in order:** `WHAT I WANT` / `WHY` / `CONTEXT` /
  `CONSTRAINTS AND WORRIES` / `WHAT "DONE" LOOKS LIKE`.
- **Turn each worry into an instruction.** For example, "I'm worried it'll make up
  numbers" becomes "Only use figures from the attached report. If one is missing,
  say so instead of estimating."
- **Describe the outcome, not the steps.** Say what to produce and what decision
  it supports; leave the how to the agent unless the user has a required method.
- **Make "done" checkable**: say the format, length, required contents and where
  it goes, so someone could tick each point off.
- **End with a self-check** built from "done", for the agent to run before it
  answers. Example: "Before you reply, check that it gives the new day and time
  and sounds like the two emails above."
- **Show style, don't describe it.** If the user pasted examples of their own
  writing, include them and point to them. If style matters and they didn't,
  add `[fill in: paste 1–2 examples of your own writing]`.
- For a long job, say the agent can keep working without checking in, except at
  the checkpoints.
- **Add a checkpoint** for anything expensive, slow, irreversible or
  outward-facing. Example: "Before you <X>, stop and show me <Y>."
- **Fit the brief to the target agent.** A coding agent needs the repo, the files
  and how to run the tests. A chat assistant needs the material pasted or attached.
- **Never invent facts** such as names, dates, numbers, files or decisions. Mark
  every unknown as `[fill in: ...]`.
- **Never include secrets** such as passwords, API keys, tokens, connection
  strings or private data the agent doesn't need. If the user's notes contain
  one, leave it out, put `[fill in: share via a secure method]` in its place, and
  say so.
- Make the brief as long as it needs to be and no longer. 150–400 words is typical.

## Step 5: Deliver

1. Put the brief in **one fenced code block** so it copies cleanly. Put nothing
   else inside the block.
2. Below the block, add **at most 2–3 lines** on choices you made for the user:
   assumptions, options picked for them, and what's left as `[fill in]`.
3. Offer **one round of edits**: "Want changes? Tell me and I'll do one
   revision." Deliver the revision the same way.
4. Add one tip line: "If the answer misses, edit this first message instead of
   replying with corrections, and bring the answer back here so we can find
   what was missing."

## Fixing a brief after a bad answer

1. Get the original first message and the answer, or a description of what was
   wrong with it.
2. Name what the answer shows was missing. It is usually one of these: a fact (the
   new time), an example (their style), a definition of done or a self-check, or a
   scope that was too small. Map each one to the Step 2 checklist.
3. Ask only about those gaps, using the Step 3 rules. One round is usually enough.
4. Rewrite the **whole first message** with the gaps filled and a self-check
   added (Step 4). Don't write a follow-up correction.
5. Deliver it as in Step 5, and tell the user to **edit their original message**
   and replace it with this (Claude, ChatGPT and Gemini have an edit button). If
   their tool can't edit or rewind, they should start a fresh conversation, not
   reply in the old one.

Worked examples, a one-liner turned into a brief and a bad answer fixed by
editing the first message, are in [references/example.md](references/example.md).
