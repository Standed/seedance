# Prompt patterns

Use the active Seedance 2.5 interface's supported reference and control syntax. This structure describes content, not platform-specific parameters.

## Clip prompt template

```markdown
## Clip [number]: [short beat name]

### References
- Characters: [approved references or none]
- Location and props: [approved references or none]
- Style: [approved visual direction]

### Start state
[First visible frame: set anchors, each on-screen character's position, direction,
eyeline, costume state, held props, and lighting.]

### Camera and action
[Shot scale and framing.] [Camera movement or intentional cut order.] [Observable
action and performance beat.] [Keep each instruction chronological.]

### Dialogue and sound
[Verbatim dialogue, or the selected sound policy.]

### End state
[Last visible frame: final positions, prop states, eyelines, and emotional beat.]

### Constraints
[Only constraints required to protect the story: e.g. no on-screen captions, no extra
characters, do not change the approved wardrobe.]
```

## Repair prompt pattern

For a failed generation, do not resend the original prompt unchanged. Identify one failure, lock the scene facts, and ask for one correction:

```markdown
Keep fixed: [reference assets and scene facts that must not change].
Correct: [one visible error, described precisely].
Preserve ending: [the inherited end state].
```

Examples of precise corrections:

- "The woman remains at the window; the man stops one step inside the doorway. Do not swap their positions."
- "The blue envelope stays in her right hand from the opening to the final frame."
- "Keep the existing daylight from the left window; do not change the scene to night."

## Prompt writing rules

- Name the subject before the action when two or more characters are present.
- Use one direction of movement per sentence where possible.
- Specify a cutaway only when it tells the story or makes dialogue playable.
- Keep negative constraints short and factual; long generic negative prompt lists hide the actual direction.
- Do not claim a sound, edit, duration, reference count, or control is supported until it is visible in the user's active interface.
