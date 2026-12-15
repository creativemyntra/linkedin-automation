# LinkedIn Content Workflow

A Claude Code plugin by Amar Singh that runs your LinkedIn posting as a
weekly workflow: research, plan, write in your voice, design, check, and
schedule only after you approve. Built for any professional who posts on
LinkedIn.

![Sample visuals drawn by the plugin from neutral example posts](linkedin-content-workflow/docs/assets/gallery.png)

## Install

```text
/plugin marketplace add creativemyntra/linkedin-automation
/plugin install linkedin-content-workflow@creativemyntra-linkedin
```

Start a new session so the hooks load, then type `/setup`. That is the only
install: agents, writing skills, visuals, hooks and the setup wizard all
ship in the one plugin.

In the Claude desktop app, on the web or on mobile, add it under
Customize > Plugins (no CLI or IDE needed). It works in Cowork and in chat;
chat makes drafts only and never schedules. See
[where it works](linkedin-content-workflow/docs/SURFACES.md).

The repository is private for now, so these lines work only for GitHub
accounts with access to it until it is made public.

## What's in this repository

| Path | What it is |
| --- | --- |
| [`linkedin-content-workflow/`](linkedin-content-workflow/) | The plugin: agents, skills, hooks, scripts, tests and docs |
| [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) | The marketplace entry Claude Code installs from |
| [`.github/`](.github/) | Checks that run on every pull request |

Your own posts, pictures and settings never live here. They stay in a
`linkedin-state` folder on your computer.

## Read next

- [How to use it on PC, desktop, web and mobile](linkedin-content-workflow/docs/GUIDE.md)
- [Plugin overview](linkedin-content-workflow/README.md)
- [Install and troubleshooting](linkedin-content-workflow/docs/INSTALL.md)
- [How the weekly loop works](linkedin-content-workflow/docs/USAGE.md)
- [Visuals, motion and voiceover](linkedin-content-workflow/docs/VISUALS.md)
- [Changelog](linkedin-content-workflow/CHANGELOG.md)

## Licence

MIT, see [LICENSE](LICENSE). Credits and third-party notices are in
[ACKNOWLEDGEMENTS.md](linkedin-content-workflow/ACKNOWLEDGEMENTS.md).

This plugin isn't made by, endorsed by or connected with LinkedIn.
