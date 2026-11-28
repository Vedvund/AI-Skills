---
name: write-agent-brief
description: Turns a rough, rambling description of a task (often a dictated voice note) into a strong first message for an AI agent. The brief covers what you want, why, context, constraints and worries, and what "done" looks like. It asks only about the gaps, then writes the brief in your voice. Use when the user wants to write, draft, improve or fix a prompt, brief, kickoff message or first message for Claude, ChatGPT, Codex, Cursor, Antigravity, Gemini or any AI agent. Also use when they say "help me brief an agent", "turn this voice note into a prompt", "write me a prompt for...", "how should I ask the agent to...", or paste a messy brain dump and want it turned into a task for an agent.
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

## Step 1: Get the raw description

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
| Context | Who the user is, the audience, and existing material (files, notes, links, past attempts) |
| Target agent | Which tool gets the brief (chat app, coding agent, IDE). This decides what it can see and do. |
| Constraints | Deadlines, length, format, tools, must and must-not |
| Worries | What could go wrong, and what agents usually get wrong here |
| Done | A concrete output the user could check off |
| Checkpoints | Where the agent should stop and confirm: before anything expensive, slow, irreversible or outward-facing |

## Step 3: Ask only about the gaps

- At most **4 questions per round** and **2 rounds**. Skip round 2 if round 1 closed the gaps.
- **Always ask about worries and done** unless they are already clear.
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
- **Make "done" checkable**: say the format, length, required contents and where
  it goes, so someone could tick each point off.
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

For a full worked example (a one-liner turned into a tailored brief), see
[references/example.md](references/example.md).
