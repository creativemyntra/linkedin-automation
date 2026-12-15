# Sealquill: marketplace

Sealquill was called LinkedIn Content Workflow up to version 0.5.1. If you
installed it under the old name, run
`/plugin uninstall linkedin-content-workflow@creativemyntra-linkedin` and
`/plugin marketplace remove creativemyntra-linkedin`, then install again as
below. Your `linkedin-state/` folder is not touched.

This repository is Amar Singh's Claude plugin marketplace. It lists one
plugin, Sealquill, which lives in its own repository:
[creativemyntra/sealquill](https://github.com/creativemyntra/sealquill).

Sealquill runs your LinkedIn posting as a weekly workflow:
research, plan, write in your voice, design, check, and schedule only after
you approve.

## Install

```text
/plugin marketplace add creativemyntra/linkedin-automation
/plugin install sealquill@creativemyntra
```

Claude Code reads the marketplace file here and installs the plugin from
creativemyntra/sealquill, so you always get the current
release. Installing straight from the plugin repository gives the same code:

```text
/plugin marketplace add creativemyntra/sealquill
/plugin install sealquill@sealquill
```

Start a new session so the hooks load, then type `/setup`. In the Claude
desktop app, on the web or on mobile, add it under Customize > Plugins.

Both repositories are private for now, so these lines work only for GitHub
accounts with access to them until they are made public.

## What's in this repository

| Path | What it is |
| --- | --- |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | The marketplace entry that points at the plugin repository |
| [`.github/`](.github/) | Checks that run on every pull request |

Version 0.5.0 and everything before it were built in the
`linkedin-content-workflow/` folder of this repository. That history is kept
here, and the plugin repository carries the same history from its first
commit.

## Licence

MIT, see [LICENSE](LICENSE).

This plugin isn't made by, endorsed by or connected with LinkedIn.
