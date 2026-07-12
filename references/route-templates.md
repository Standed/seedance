# Route templates

Fill the route brief first. Then prepend the route prompt block to the universal clip structure in `prompt-patterns.md`. Keep only sections that affect the requested video.

## AI short video

```markdown
## Audience
[Who should stop and why]

## Hook
[First visible result, tension, or question]

## Proof
[Real asset, demonstration, or concrete visual evidence]

## Payoff
[What the viewer understands, feels, or can do by the end]

### Prompt preamble
Create a short social video for [audience]. The opening makes [hook] visible immediately.
Use [proof] as the evidence beat. End on [payoff]. Keep every clip focused on one
visible change; do not add a claim, person, or product detail that was not supplied.
```

## Marketing / product video

```markdown
## Approved facts and assets
[Product name, approved claims, brand/product references, prohibited claims]

## Audience problem
[Specific use case or friction]

## Proof
[What can be visibly demonstrated or shown with a supplied asset]

## Action
[Approved next step or CTA; write `No CTA approved` if none is approved]

### Prompt preamble
Create a product video for [audience problem]. Show the approved product reference in
[setting]. Demonstrate [proof] through a visible interaction. Use only these approved
claims: [claims]. End with [action or visual resolution]. Do not invent packaging,
features, prices, results, testimonials, or logos.
```

## Talking-head video

```markdown
## Source script
[Verbatim line(s) or timestamped transcript segment]

## B-roll and evidence
[Supplied visual evidence, screen recording, product shot, or approved illustration]

## Edit purpose
[Clarify, punctuate, or give the speaker breathing room]

### Prompt preamble
Create supporting B-roll for this supplied talking-head segment: [source script].
Visualize [evidence] at the moment it is discussed. Keep the speaker's original
language and persona intact. Do not create a replacement avatar, synthetic voice,
or visual proof for a claim that the source material does not support.
```

## Product demo / explainer

```markdown
## Feature facts
[Only confirmed feature names, behavior, and limits]

## Viewer question
[What the audience needs to understand]

## Demo action
[One visible interaction that answers the question]

## Proof
[The observable result or supplied screen/product evidence]

### Prompt preamble
Create a concise product demonstration. Start with [viewer question]. Show [demo action]
using the approved product reference, then make [proof] visible. Use exact supplied
feature facts only. Do not fabricate UI text, specifications, benchmarks, or outcomes.
```

## Narrative / short drama

```markdown
## Scene ledger
[Opening state, stable anchors, dramatic beat, closing state]

## Clip plan
[One playable change per clip]

### Prompt preamble
Create the next narrative clip from the confirmed scene ledger. Preserve [anchors] and
start from [opening state]. Show [dramatic beat] through observable action and camera
choices. End on [closing state] so the following clip can inherit it. Keep dialogue verbatim.
```

## Repair / continuation

```markdown
## Keep fixed
[Approved assets and scene facts]

## Correct
[One visible failure]

## Preserve ending
[Required final frame]

### Prompt preamble
Keep fixed: [facts]. Correct only: [failure]. Preserve ending: [final frame].
```
