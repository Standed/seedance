# Seedance2.5

An independent Seedance2.5 skill for AI video production.

Turn supplied scripts, briefs, assets, footage notes, or approved storyboards into Seedance-ready plans, prompts, and QA.

## Supports

- AI short videos and narrative short dramas
- Marketing videos, product videos, and demos
- Talking-head B-roll and cutaway plans
- Storyboards, scene continuity, and failed-clip repair

Each route includes a fill-in production brief, a prompt preamble, and a lightweight Markdown validator.

It creates editable plans and prompts; it does not fabricate product claims, people, voices, or unavailable Seedance controls.

## Install

```bash
git clone https://github.com/Standed/Seedance2.5.git ~/.codex/skills/seedance-2-5
```

## Use

```text
Use $seedance-2-5 to turn this script into a Seedance2.5 shot plan and prompt pack.
```

The skill keeps scene state across clips, preserves supplied dialogue, and checks the prompt pack before handoff. It follows the active Seedance interface rather than assuming fixed model limits.

MIT licensed. Not affiliated with ByteDance or Seedance.
