#!/usr/bin/env bash
# Symlink every skill folder (a root folder containing SKILL.md) into each
# agent's user-level skills directory.
#
#   ./install.sh                         # install skills from this repo
#   ./install.sh ~/code/AI-Skills-private  # also install from other repos
#
# Agent directories (checked against each tool's docs, 2026-11):
#   ~/.claude/skills         Claude Code
#   ~/.agents/skills         Codex (and Cursor, which also reads ~/.claude/skills)
#   ~/.gemini/config/skills  Antigravity
#
# Safe by design: only creates/replaces symlinks. Never touches real files or
# folders, never replaces a link that points somewhere outside the source repos.
# Also removes broken (dangling) symlinks in those directories.
# Override targets with: SKILL_TARGETS="dir1 dir2" ./install.sh
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
sources=("$repo_dir")
for arg in "$@"; do
  [[ -d "$arg" ]] || { echo "error: source repo not found: $arg" >&2; exit 1; }
  sources+=("$(cd "$arg" && pwd)")
done

read -r -a targets <<< "${SKILL_TARGETS:-$HOME/.claude/skills $HOME/.agents/skills $HOME/.gemini/config/skills}"

in_sources() {  # is path $1 inside one of the source repos?
  local s
  for s in "${sources[@]}"; do [[ "$1" == "$s"/* ]] && return 0; done
  return 1
}

skipped=0
for target in "${targets[@]}"; do
  echo "== $target"
  mkdir -p "$target"

  # Remove dangling symlinks (target no longer exists).
  for link in "$target"/*; do
    if [[ -L "$link" && ! -e "$link" ]]; then
      echo "   removed broken link $(basename "$link") -> $(readlink "$link")"
      rm "$link"
    fi
  done

  for src in "${sources[@]}"; do
    for skill in "$src"/*/; do
      skill="${skill%/}"
      [[ -f "$skill/SKILL.md" ]] || continue
      name="$(basename "$skill")"
      dest="$target/$name"
      if [[ -L "$dest" ]]; then
        current="$(readlink "$dest")"
        if [[ "$current" == "$skill" ]]; then
          echo "   ok      $name"
          continue
        elif ! in_sources "$current"; then
          echo "   SKIP    $name (existing link points to $current)"
          skipped=$((skipped + 1)); continue
        fi
      elif [[ -e "$dest" ]]; then
        echo "   SKIP    $name (a real file/folder already exists at $dest)"
        skipped=$((skipped + 1)); continue
      fi
      ln -sfn "$skill" "$dest"
      echo "   linked  $name -> $skill"
    done
  done
done

echo
if (( skipped > 0 )); then
  echo "Done with $skipped skipped item(s). Resolve them by hand if you want this repo's version."
else
  echo "Done. Restart or reload your agents to pick up new skills."
fi
