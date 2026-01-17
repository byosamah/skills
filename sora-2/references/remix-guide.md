# Sora Remix Mastery Guide

Remix is Sora's feature for making **controlled, iterative refinements** to existing videos.

## Philosophy: Nudging, Not Gambling

Think of Remix like adjusting a photograph in Lightroom vs taking a new photo:
- **Generate** = New photoshoot (unpredictable, fresh)
- **Remix** = Post-processing (controlled, preserves structure)

Remix preserves the video's core DNA (composition, timing, subject positions) while letting you tweak specific elements.

---

## The Golden Rule: One Change at a Time

**Why this matters:** Sora's Remix works by reinterpreting your video through the lens of a new prompt. When you request multiple changes, results become unpredictable.

| Approach | Result |
|----------|--------|
| "Change the car to blue AND add rain AND switch to night" | Unpredictable chaos |
| "Same scene, change the car to blue" | Controlled, predictable |

**If you need multiple changes:** Chain remixes sequentially (see Iterative Workflow below).

---

## The Anchor Pattern

Every Remix prompt should follow this structure:

```
Same [what to keep], [what to change]
```

### Examples:

| Goal | Prompt |
|------|--------|
| Change camera | "Same composition and action, switch to 85mm lens with shallow depth of field" |
| Change lighting | "Same framing and subject, warmer golden hour lighting" |
| Change color | "Same shot, new palette: teal, sand, rust" |
| Change speed | "Same action, slow motion during the jump" |
| Change subject detail | "Same scene, the red dress becomes emerald green" |

**Key phrases to anchor:**
- "Same shot..."
- "Same framing..."
- "Same composition..."
- "Same lighting..."
- "Same action..."
- "Keep everything, but..."

---

## Prompt Templates by Category

### Camera & Lens

```bash
# Change lens/focal length
"Same composition, switch to 35mm wide angle lens"
"Same framing, telephoto compression with 200mm lens"

# Change camera movement
"Same shot, add subtle handheld camera shake"
"Same scene, smooth dolly push toward subject"
"Same framing, static locked-off shot instead of movement"

# Change focus
"Same composition, rack focus from foreground to background"
"Same shot, shallow depth of field with bokeh background"
```

### Lighting & Color

```bash
# Change time of day
"Same scene, golden hour warm sunset lighting"
"Same shot, harsh midday sun with strong shadows"
"Same framing, blue hour twilight atmosphere"

# Change color palette
"Same composition, desaturated muted tones"
"Same shot, new palette: coral, cream, gold"
"Same scene, high contrast black and white"

# Change lighting setup
"Same framing, dramatic Rembrandt side lighting"
"Same shot, soft diffused overcast lighting"
"Same composition, backlit silhouette effect"
```

### Subject & Object

```bash
# Change colors of objects
"Same scene, the blue car becomes cherry red"
"Same shot, her white dress becomes navy blue"

# Change materials/textures
"Same composition, wooden table becomes marble"
"Same framing, matte surfaces become glossy"

# Change quantities
"Same shot, single bird becomes a flock"
"Same scene, add falling autumn leaves"
```

### Timing & Speed

```bash
# Slow motion
"Same action, slow motion at the moment of impact"
"Same shot, 50% speed for the entire clip"

# Speed ramping
"Same scene, normal speed then slow motion at the climax"

# Freeze moments
"Same action, brief pause when she turns to camera"
```

### Style & Aesthetic

```bash
# Film styles
"Same shot, 35mm film grain and slight desaturation"
"Same scene, anamorphic lens flares and wide aspect ratio"
"Same composition, VHS tape aesthetic with scan lines"

# Genre shifts
"Same framing, more cinematic with dramatic shadows"
"Same shot, documentary naturalistic feel"
"Same scene, dreamy ethereal soft focus"
```

### Environment & Weather

```bash
# Weather changes
"Same scene, light rain starting to fall"
"Same shot, foggy misty atmosphere"
"Same composition, snow gently falling"

# Time shifts
"Same framing, transition from day to night"
"Same shot, autumn leaves instead of summer green"
```

---

## Iterative Workflow: Chaining Remixes

For complex transformations, use multiple sequential remixes:

**Example: Transform a daytime street scene into a moody night scene**

```bash
# Step 1: Original generation
python scripts/sora_generate.py generate "Woman walking down city street, daytime" --wait
# Output: video_abc123

# Step 2: Remix 1 - Change time of day
python scripts/sora_generate.py remix video_abc123 "Same scene, transition to evening blue hour lighting" --wait
# Output: video_def456

# Step 3: Remix 2 - Add atmosphere
python scripts/sora_generate.py remix video_def456 "Same shot, add light fog and wet pavement reflections" --wait
# Output: video_ghi789

# Step 4: Remix 3 - Final color grade
python scripts/sora_generate.py remix video_ghi789 "Same scene, cinematic teal and orange color grade" --wait
# Final output
```

**Pro tip:** Save the VIDEO_ID after each remix so you can branch in different directions.

---

## Common Mistakes & How to Avoid

| Mistake | Problem | Solution |
|---------|---------|----------|
| "Make it better" | Too vague | "Same shot, sharper focus on the subject's face" |
| "Change everything" | Destroys structure | Pick ONE element to change |
| "Add a dog and change weather and new camera" | Multiple changes | Chain 3 separate remixes |
| "Different scene" | Wrong tool | Use `generate` for new scenes, not remix |
| No anchor phrase | Sora may change too much | Start with "Same shot..." or "Same framing..." |
| Contradictory instructions | Confusing output | "Same lighting" + "make it darker" conflicts |

---

## When NOT to Use Remix

Use **Generate** instead when:

| Situation | Why |
|-----------|-----|
| Completely different scene | Remix preserves structure you don't want |
| Different subject/character | Remix anchors to existing subject |
| Different composition | Remix maintains framing |
| The original is fundamentally wrong | Fresh start is faster |
| You want maximum creativity | Remix constrains; generate explores |

**Rule of thumb:** If you'd keep less than 50% of the original, generate new instead of remixing.

---

## CLI Quick Reference

```bash
# Basic remix
python scripts/sora_generate.py remix VIDEO_ID "Same shot, new change" --wait

# Remix with specific model
python scripts/sora_generate.py remix VIDEO_ID "prompt" -m sora-2-pro --wait

# Check remix status
python scripts/sora_generate.py status VIDEO_ID

# Download remixed video
python scripts/sora_generate.py download VIDEO_ID
```

---

## Mental Model Summary

```
Original Video
     │
     ▼
┌─────────────┐
│   REMIX     │ ← "Same X, change Y"
│  (nudge)    │
└─────────────┘
     │
     ▼
Refined Video
     │
     ▼
┌─────────────┐
│   REMIX     │ ← "Same X, change Z"  (chain if needed)
│  (nudge)    │
└─────────────┘
     │
     ▼
Final Video
```

Think of each remix as a gentle push in one direction, not a complete transformation.
