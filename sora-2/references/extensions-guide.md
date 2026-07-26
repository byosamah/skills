# Extensions API Guide

Create seamless video continuations using the Sora 2 Extensions API.

---

## What Are Extensions?

Extensions let you add more content to an existing video. Unlike manual frame-chaining (extract last frame → generate new clip → stitch with ffmpeg), extensions use the **full video as context**, producing dramatically better continuity in motion, lighting, and composition.

---

## When to Use Extensions vs Other Methods

| Method | Best For | Continuity | Max Length |
|--------|----------|------------|------------|
| **Extensions API** | Seamless continuations | Excellent (full context) | 120 seconds (6 extensions) |
| **Frame chaining** | When you need different models/resolutions per clip | Good (single frame) | Unlimited |
| **Single generation** | Clips under 20 seconds | Perfect (one generation) | 20 seconds |

**Rule of thumb:** Use Extensions first. Fall back to frame chaining only if you need different models, resolutions, or aspect ratios between clips.

---

## How Extensions Work

1. You have a completed video (e.g., 8 seconds)
2. You call the Extensions API with a continuation prompt
3. Sora analyzes the ENTIRE original video for context
4. It generates a seamless continuation
5. The result is a new, longer video

```
Original (8s) → Extend +8s → 16 seconds total
                → Extend +8s → 24 seconds total
                → Extend +4s → 28 seconds total
                ...up to 6 extensions, 120s max
```

---

## Usage

### Basic Extension

```bash
# Extend by 8 seconds
python scripts/sora_generate.py extend VIDEO_ID "She continues walking toward the sunset, the camera pulling back to reveal the full landscape" -d 8 --wait
```

### Chaining Multiple Extensions

```bash
# Start with a 12-second base
python scripts/sora_generate.py generate "Opening scene..." -d 12 --wait

# Extend: add the middle section
python scripts/sora_generate.py extend VIDEO_ID "The story continues..." -d 12 --wait

# Extend again: add the finale
python scripts/sora_generate.py extend VIDEO_ID "The conclusion..." -d 8 --wait
# Total: 32 seconds of seamless video
```

---

## Limits

- **Maximum 6 extensions** per original video
- **Maximum 120 seconds** total duration
- Each extension can be 4, 8, 12, 16, or 20 seconds
- Extensions use the same model as the original generation
- Pricing is the same per-second rate as the original

---

## Prompt Tips for Extensions

The key to great extensions is writing prompts that flow naturally from the existing video:

### Do:
- **Reference the current state:** "The camera continues its slow pan to reveal..."
- **Describe transitions:** "The mood shifts from calm to energetic as..."
- **Be specific about pacing:** "Over the next 8 seconds, the subject slowly turns..."
- **Maintain consistency:** Repeat key visual elements (lighting, color palette)

### Don't:
- **Jump to a completely new scene** (use a new generation instead)
- **Change the fundamental style or aspect ratio**
- **Contradict what's already in the video**

### Example Prompts by Extension Number

**Extension 1 (continuation):**
```
The woman continues her walk down the cobblestone street, now passing a flower vendor. Same warm evening lighting. She pauses to smell the roses.
```

**Extension 2 (development):**
```
She picks up a bouquet of red roses, exchanges coins with the vendor, and continues walking with a subtle smile. The camera maintains its medium tracking shot.
```

**Extension 3 (climax):**
```
She arrives at a cozy restaurant entrance, warm light spilling from the doorway. She takes a breath, adjusts the flowers, and pushes the door open.
```

---

## Cost Comparison: Extensions vs Frame Chaining

For a 48-second video at standard resolution:

| Method | sora-2 | sora-2-pro |
|--------|--------|------------|
| **Extensions** (1 base + 3 ext) | $4.80 | $14.40 |
| **Frame chaining** (4 clips) | $4.80 + remix costs | $14.40 + remix costs |

Extensions are the same base cost but you save on remix iterations since continuity is built-in.

---

## API Notes

The Extensions endpoint uses a flat URL with the video reference as an object in the body:

```
POST /v1/videos/extensions
{
  "video": {"id": "video_xxx"},
  "prompt": "continuation description",
  "seconds": "8"
}
```

**Key details:**
- `video` is an **object** `{"id": "video_id"}`, not a bare string
- `seconds` is sent as a string, not integer
- The CLI script handles all of this — you just pass the video ID

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Extension doesn't match style | Repeat key visual descriptors from original prompt |
| Motion discontinuity at join | Add "seamlessly continuing the motion..." |
| Hit 6-extension limit | Start a new generation with frame reference from last frame |
| Extension seems to ignore context | Make prompt more specific about current video state |
| "Missing required parameter: video" | Ensure video is an object `{"id": "..."}`, not a string |
