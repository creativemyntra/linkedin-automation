# Changelog

All notable changes to this plugin. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

## [0.2.0]

### Added

- `/setup` wizard (`setup-wizard` skill, `setup_wizard.py`): profile,
  connectors, voice, story bank, blocked names, pillars, workflow plan,
  routines and a `doctor` health check. Resumable and re-runnable per section.
- Per-user `profile.json` with templates in `config/templates/`.
- Typed settings lines recorded by the approval hook: `rule <group> on|off`,
  `gate plan|learnings on|off`, `hashtags <min> <max>`.
- Workflow memory (`workflow-memory` skill, `memory_cli.py`, `/memory`):
  digest injected at session start, rebuilt after each turn, search and notes
  with `<private>` stripping.
- Marketplace entry, install, usage, configuration and routines guides,
  licence, contributing, security and acknowledgements files.

### Changed

- No personal names, voice or settings ship in the plugin; everything personal
  lives in the local state folder.
- The ledger guard protects `profile.json` and every file inside the installed
  plugin, while still allowing the plugin's own scripts to run.
- The plan gate and learnings gate can be switched off by the owner; the text
  gate can't.

## [0.1.0]

### Added

- Stage agents (reach analyst, release watcher, trend scout, content
  strategist, post and long-form writers, visual designer, compliance
  reviewer, publisher), method skills, the rule check, and hooks for the
  approval ledger, publish guard, ledger guard and draft linting.
