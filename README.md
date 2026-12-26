# AI Skills

My personal AI agent skills, written once in the open
[Agent Skills](https://agentskills.io/specification) format and loaded by
**Claude Code, Codex, Cursor and Antigravity**.

Each skill is a folder with a `SKILL.md`. The frontmatter (`name` + `description`)
tells an agent what the skill does and when to use it. The body is the
instructions. Other people are welcome to reuse them (MIT).

## Skills

| Skill | What it does |
|---|---|
| [write-agent-brief](write-agent-brief/SKILL.md) | Turns a rough task description or voice note into a strong first message for any AI agent: the whole job, why, context, worries, and a checkable "done". Also fixes a first message after a bad answer, so you edit instead of arguing. |
| [design-full-product](design-full-product/SKILL.md) | Turns a project folder into a complete product design: every screen listed and approved, then a design system, web and mobile screens, prototype and handoff. Works on a Claude Design canvas or as HTML in any agent, and a script checks that no listed screen was missed. |

## Install

```bash
git clone <this-repo> ~/code/AI-Skills
cd ~/code/AI-Skills
./install.sh
```

`install.sh` symlinks every skill folder into each agent's user-level skills
directory, so `git pull` updates every agent at once. Re-run it after adding a skill.

| Agent | Directory | Notes |
|---|---|---|
| Claude Code | `~/.claude/skills/` | Symlinks officially supported. |
| Codex | `~/.agents/skills/` | Codex's user-level path (not `~/.codex/skills`). |
| Cursor | (none needed) | Cursor reads `~/.agents/skills/` and `~/.claude/skills/`, so it's covered. It may list a skill twice. |
| Antigravity | `~/.gemini/config/skills/` | `~/.gemini/antigravity/skills/` is the older path. |

The script only creates or replaces symlinks. It never overwrites real files or
folders, it skips links that point somewhere else, and it removes broken links.
To use other directories: `SKILL_TARGETS="dir1 dir2" ./install.sh`.

### Use in the Claude app

Zip one skill folder, for example `zip -r design-full-product.zip design-full-product`,
then upload it in Claude under Plugins > Add > Upload plugin. Code execution must be on.
On Team and Enterprise plans you can share it with your organisation.

## Add a new skill

1. Create a folder at the repo root, named after the skill in lowercase-with-hyphens
   (e.g. `dbt-model-review`). Create it **only when you are adding a real skill**.
   No category folders and no placeholders: agents look one level deep.
2. Add `SKILL.md`:
   ```markdown
   ---
   name: dbt-model-review          # must match the folder name
   description: <What it does>. Use when <situations>, or when the user says "<words you'd actually type>".
   license: MIT
   ---
   # Instructions...
   ```
   The description decides whether the skill ever triggers, so include both
   *what* it does and *when* to use it, with real trigger phrases (max 1024 chars).
3. Keep `SKILL.md` short (under 500 lines). Put long checklists or examples in
   `references/`, scripts in `scripts/` and templates in `assets/`, all inside the
   skill folder.
4. Run `python3 validate.py` and then `./install.sh`.

`validate.py` checks that the frontmatter is valid and uses only spec fields, that
the name matches the folder, that the description is present and ≤ 1024 chars,
and that the root holds only skill folders. It runs in CI on every push.

## Sanitization rules (this repo is public)

- **No client or employer names**, internal hostnames, URLs, file paths, schemas
  or table names. Use generic stand-ins (`orders`, `analytics_db`, `example.com`).
- **No credentials** of any kind: API keys, tokens, passwords, connection strings.
  Skills should tell agents to read secrets from environment variables.
- **No personal data** about other people.
- Generic conventions are fine (e.g. "dbt models use `stg_` / `int_` / `fct_`
  prefixes"). Anything specific to one employer is not.
- Secret scanning runs as a safety net: **gitleaks** runs in CI on every push.
  For a local check before each commit: `brew install pre-commit && pre-commit install`.
  If a secret is ever committed, **rotate it first**. Deleting it from history
  doesn't make it safe again.

## Private / client-specific skills

Keep them in a **separate private repo** with the same flat layout
(e.g. `AI-Skills-private`), and install both together:

```bash
./install.sh ~/code/AI-Skills-private
```

A gitignored `private/` folder works as a fallback, but it's one `git add -f`
away from leaking. Prefer the separate repo.
