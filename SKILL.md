---
name: seedance-2-5
description: Seedance2.5 skill for AI video and short-drama production. Use whenever a user mentions Seedance2.5, Seedance 2.5, AI video, video prompts, short dramas, storyboards, scene cards, or continuity QA, and turn an existing script, scene outline, or approved storyboard into continuity-safe video prompts and clip plans; do not invent a screenplay or claim platform limits without checking the active Seedance interface.
---

# Seedance2.5

Convert a supplied script into an executable prompt pack. Preserve the screenplay's facts and track what must remain true from one generated clip to the next.

## Guardrails

- Start from a script, scene outline, or approved storyboard. Ask for the missing source material; do not silently invent plot, characters, props, dialogue, or product settings.
- Treat the active Seedance UI/API as the authority for duration, aspect ratio, audio, edit, and reference-asset capabilities. Do not hard-code model limits, prices, model IDs, or unverified syntax.
- Use only reference assets the user owns or has permission to use. Do not request imitation of protected characters, living performers, or identifiable private people without authorization.
- Keep user-provided dialogue verbatim. If it does not fit a clip, flag the timing conflict and propose a split; never rewrite it to make it fit.
- Distinguish confirmed facts from working assumptions. A confirmed scene state must not drift in a later clip unless the script explicitly changes it.

## Route the request

Choose the smallest route that produces the requested artifact.

| Request | Output |
| --- | --- |
| Script to production plan | Scene ledger, clip plan, then prompt pack |
| Approved storyboard to prompts | Prompt pack, carrying over its shot facts |
| One failing clip | Repair prompt plus the state that must stay fixed |
| Visual exploration before video | Still/keyframe prompts and reference-asset map |

Read `references/production-contract.md` before every production task. Read `references/prompt-patterns.md` when drafting or repairing prompts. Run `scripts/validate_prompt_pack.py` before handing over a multi-clip prompt pack.

## Core workflow

### 1. Establish the production contract

Collect only the information needed to proceed:

- source range: episode, scene, or the exact lines to adapt;
- intended delivery: aspect ratio, language, target platform, and active Seedance controls the user can actually select;
- approved character, location, prop, voice, and style references;
- sound policy: native dialogue/audio, effects only, silent picture, or post-production audio;
- mode: `draft` for assumptions or `locked` for user-approved scene facts.

If the user asks for a fast pass, state the assumptions in a small `Assumptions` block and mark the resulting plan `draft`.

### 2. Build the scene ledger before prompts

For each scene, write a compact ledger with:

- stable visual anchors: location, time, lighting source, costume state, key props;
- opening positions: every on-screen character's position, direction, eyeline, and distance;
- dramatic turn: the one event the viewer must understand;
- closing state: the final visible positions, prop states, and emotional beat;
- unknowns that need confirmation.

The closing state of one clip becomes the opening constraint of the next. Do not reset characters to the first frame of the scene.

### 3. Plan clips around playable beats

Make each clip carry one clear change: reveal, decision, approach, interruption, reversal, or reaction. Use a cut when a continuous action, dialogue turn, or spatial change would overload the selected clip duration.

Keep the plan table concise:

| Clip | Script range | Opening state | Dramatic beat | Camera plan | Closing state | Assets |
| --- | --- | --- | --- | --- | --- | --- |

Do not confuse a generation clip with one camera shot. A clip may contain a deliberate shot sequence when the active product mode supports it; otherwise split the beat rather than piling instructions into a single prompt.

### 4. Write one prompt per clip

Use the prompt structure in `references/prompt-patterns.md`. State facts in production order:

1. continuity and required references;
2. opening frame and spatial relationships;
3. subject action and performance beat;
4. camera progression and edit/shot order;
5. spoken dialogue or the chosen sound policy;
6. closing frame that the next clip must inherit;
7. only necessary negative constraints.

Use concrete, observable instructions. Replace vague directions such as “cinematic and emotional” with the action, eyeline, framing, movement, lighting, and final pose that make the beat visible.

### 5. QA and hand off

Run the validator over the Markdown prompt pack:

```bash
python3 scripts/validate_prompt_pack.py path/to/prompt-pack.md
```

Resolve errors before delivery. Review warnings manually: they identify missing information, not model failures. Deliver the scene ledger, clip plan, prompt pack, reference-asset map, and a short list of unresolved assumptions.

## Output contract

For multi-clip work, use this order:

1. `Production contract`
2. `Scene ledger`
3. `Clip plan`
4. `Prompt pack` with `## Clip N` sections
5. `QA result` and unresolved items

Keep prompts in the language most likely to work in the user's active interface. Preserve dialogue exactly in the language supplied by the user unless they explicitly ask for translation.
