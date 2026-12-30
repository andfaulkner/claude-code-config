# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Personal Claude Code configuration. The repo tracks:

- `ccc`: CLI entry point (run `./ccc --help` for subcommands)
- `config/spinnerVerbs.txt`: the custom spinner-verb list
- `scripts/add-spinner-verbs.py`: merges that list into `~/.claude/settings.json`

There is no README, package manager, lint, test, or build setup.

## Commands

- `python3 scripts/add-spinner-verbs.py`: append the verbs from `config/spinnerVerbs.txt` to `spinnerVerbs.verbs` in `~/.claude/settings.json`
- `python3 scripts/add-spinner-verbs.py <path>`: do the same with a different verbs file
- `python3 scripts/add-spinner-verbs.py --replace`: replace all existing spinner verbs with the ones from the config file (can combine with a custom path)

The script is idempotent. It writes nothing when no verbs are new. Before writing, it backs up settings to `~/.claude/settings.json.bak.<timestamp>`.

## How it fits together

- `config/spinnerVerbs.txt` is the source of truth. It has one verb per line, and blank lines and `#` lines are ignored. Keep the `# Custom spinner verbs` header. The entries are roughly alphabetical (case-insensitive), so insert new verbs in order.
- The script only appends verbs and dedupes them. It never removes or renames verbs that are already in settings. Deleting or rewording a line here leaves the old text in `~/.claude/settings.json`, so the user has to fix that by hand.
- The script sets `spinnerVerbs.mode` to `"append"` only when the key is missing. It leaves any other setting alone and writes the whole JSON back with 2-space indent.

## Code standards

- Python uses 2-space indentation and modern type hints (`Path | None`, `list[str]`), so it needs Python 3.10+. It uses only the standard library.
- Commit subjects are short and imperative (`Add another spinnerVerb`, `Fix typo`), sometimes with a `fix:` prefix. Make one logical change per commit.
- Base branch is `main`.

## Local-only files

A checkout may contain Sarban-installed files: `.sarban/`, plus agents, rules, and skills under `.claude/` and `.devin/`. They are excluded in `.git/info/exclude`. They are not part of this project and must never be committed.
