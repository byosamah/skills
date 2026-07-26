---
name: sora-2
description: |
  Generate professional-quality videos using OpenAI's Sora 2 and Sora 2 Pro APIs. This skill handles the complete video generation workflow from prompt crafting to downloading final videos. Use when: (1) User wants to create AI-generated videos, (2) User mentions Sora, text-to-video, or video generation, (3) User needs help writing video prompts, (4) User wants to generate Arabic or English video content, (5) User asks about video styles like cinematic, UGC, social media, commercial, or documentary, (6) User wants to remix, edit, or iterate on existing videos, (7) User mentions video ad, motion design, product video, animated content, or promotional video, (8) User wants to extend existing videos or create long-form content, (9) User asks about content creation, social media video production, or video campaigns, (10) User wants consistent characters/subjects across multiple video clips.
---

# Sora 2 Video Generation

Generate videos with OpenAI's Sora 2 API, with intelligent prompt enhancement for any video style.

---

## API Key Setup (Required)

This skill requires an OpenAI API key with Sora access.

### Quick Setup

```bash
# Add to your shell profile (~/.zshrc or ~/.bashrc)
export OPENAI_API_KEY="your-key-here"

# Reload your shell
source ~/.zshrc
```

### Get a Key

1. Go to [OpenAI API Keys](https://platform.openai.com/api-keys)
2. Create a new API key
3. Ensure your account has Sora access enabled
4. Copy and set as shown above

---

## Quick Start

```bash
# Generate a video (waits for completion and downloads)
python scripts/sora_generate.py generate "Your prompt here" --wait

# Fast iteration (sora-2, $0.10/sec)
python scripts/sora_generate.py generate "A cat on a skateboard" -m sora-2 -d 4 --wait

# Production quality (sora-2-pro, $0.30/sec)
python scripts/sora_generate.py generate "Cinematic sunset over mountains" -m sora-2-pro -d 8 --wait

# Extend an existing video by 8 more seconds
python scripts/sora_generate.py extend VIDEO_ID "She continues walking toward the sunset" -d 8 --wait
```

**Output location:** `~/Desktop/sora-videos/`

## Model Selection

| Model | Best For | Resolutions | Cost |
|-------|----------|-------------|------|
| `sora-2` | Fast iteration, social media | 1280x720, 720x1280 | $0.10/sec |
| `sora-2-pro` | Production, cinematic | 1280x720, 720x1280 | $0.30/sec |
| `sora-2-pro` | Higher resolution | 1024x1792, 1792x1024 | $0.50/sec |
| `sora-2-pro` | Full 1080p production | 1920x1080, 1080x1920 | $0.70/sec |

**Duration options:** 4, 8, 12, 16, or 20 seconds

**Audio:** Sora automatically generates videos with synced audio. No separate audio parameter needed.

## Web-Only Features (sora.com)

These features are available on sora.com (Pro users) but **NOT available via API**:

| Feature | What It Does | API Support |
|---------|--------------|-------------|
| **Cameos** | Maintain human character appearance | Web only |
| **Storyboard** | Up to 25-second videos with scene control | Web only |
| **Stitching** | Native clip combining | Web only |

---

## Workflow

### 1. Detect Video Style

| User Says | Style | Enhancement Approach |
|-----------|-------|---------------------|
| "testimonial", "real", "authentic" | UGC | Smartphone aesthetic, natural lighting |
| "TikTok", "Reel", "vertical" | Social Media | Strong hook, centered, bold |
| "ad", "product", "brand" | Commercial | Clean, professional, product focus |
| "cinematic", "film", "movie" | Cinematic | Full technical details |
| "interview", "documentary" | Documentary | Natural, observational |

### 2. Enhance the Prompt

Transform user's basic idea into a complete video prompt. See [prompting-guide.md](references/prompting-guide.md) for templates.

**Basic enhancement (all styles):**
- Subject + action + setting
- Camera suggestion
- Duration recommendation

**Full enhancement (when user wants control):**
- Complete shot anatomy
- Technical camera/lighting details
- Audio design
- Beat-by-beat actions

### 3. Generate Video

```bash
python scripts/sora_generate.py generate "Enhanced prompt" --model sora-2 --seconds 4 --wait
```

**CLI Options:**
- `--model`, `-m`: sora-2 or sora-2-pro
- `--size`, `-s`: Resolution (e.g., 1280x720, 1920x1080)
- `--seconds`, `-d`: Duration (4, 8, 12, 16, 20)
- `--image`, `-i`: Image reference for first frame
- `--characters`, `-c`: Character IDs for consistent subjects (max 2)
- `--wait`, `-w`: Wait for completion and auto-download
- `--output`, `-o`: Custom output path

### 4. Iterate

Three ways to refine videos, each for a different purpose:

**Remix** — Creative changes (lighting, color, style). Anchored to original structure.
```bash
python scripts/sora_generate.py remix VIDEO_ID "Same shot, warmer lighting" --wait
```

**Edit** — Surgical fixes (remove object, fix artifact). Model auto-inferred.
```bash
python scripts/sora_generate.py edit VIDEO_ID "Remove the person in the background" --wait
```

**Extend** — Add more content seamlessly (up to 6 extensions, 120s total).
```bash
python scripts/sora_generate.py extend VIDEO_ID "The camera pulls back to reveal the cityscape" -d 8 --wait
```

---

## Extending Videos (Long-Form Content)

The Extensions API creates seamless continuations using the full video as context — dramatically better than manual frame chaining.

```bash
# Extend by 8 more seconds
python scripts/sora_generate.py extend VIDEO_ID "She continues walking toward the sunset" -d 8 --wait

# Chain multiple extensions (up to 6 = 120 seconds total)
python scripts/sora_generate.py extend VIDEO_ID "Next scene: close-up of her expression" -d 4 --wait
```

**Key facts:**
- Up to 6 extensions per video = 120 seconds maximum
- Uses full video as context (much better continuity than frame extraction)
- Same pricing as original generation
- Each extension can have its own prompt and duration

**For detailed guide:** See [references/extensions-guide.md](references/extensions-guide.md)

**For legacy frame-chaining workflow:** See [references/ugc-chaining-guide.md](references/ugc-chaining-guide.md) (use when you need different models/resolutions between clips)

---

## Characters (Consistent Non-Human Subjects)

Create reusable character identities from reference clips for consistency across multiple videos.

```bash
# Create character from a 2-4 second reference clip
python scripts/sora_generate.py character-create VIDEO_ID

# Use character(s) in generation (max 2)
python scripts/sora_generate.py generate "The mascot dances on stage" --characters CHAR_ID_1 --wait

# List saved characters
python scripts/sora_generate.py character-list
```

**Limitations:**
- Non-human subjects only via API (mascots, products, animated characters)
- Reference clip should be 2-4 seconds
- Max 2 character IDs per generation
- Human character consistency requires sora.com Cameos (web only)

**For detailed guide:** See [references/characters-guide.md](references/characters-guide.md)

---

## Remix Guide

Remix makes **controlled, targeted adjustments** while preserving structure.

**The Anchor Pattern** — Every remix prompt should follow:
```
Same [what to keep], [what to change]
```

| Goal | Example Prompt |
|------|----------------|
| Change camera | "Same composition, switch to 85mm shallow DOF" |
| Change lighting | "Same framing, golden hour warm lighting" |
| Change color | "Same shot, new palette: teal, coral, cream" |
| Change subject | "Same scene, the red car becomes blue" |

**Golden rules:**
- **ONE change at a time** — Multiple changes = unpredictable results
- **Always anchor** — Start with "Same shot..." or "Same framing..."
- **When NOT to remix** — Use `generate` if keeping <50% of original

**For comprehensive templates:** See [references/remix-guide.md](references/remix-guide.md)

---

## Using Image References

Anchor the first frame with an existing image:

```bash
python scripts/sora_generate.py generate "She turns and smiles" --image ~/photo.jpg --wait
```

**CRITICAL: Image dimensions must EXACTLY match target video resolution!**

| Size | Orientation | Models |
|------|-------------|--------|
| `720x1280` | Portrait (9:16) | sora-2, sora-2-pro |
| `1280x720` | Landscape (16:9) | sora-2, sora-2-pro |
| `1024x1792` | Tall portrait | sora-2-pro only |
| `1792x1024` | Wide landscape | sora-2-pro only |
| `1920x1080` | Full HD landscape | sora-2-pro only |
| `1080x1920` | Full HD portrait | sora-2-pro only |

**Check and resize (macOS):**
```bash
sips -g pixelWidth -g pixelHeight your_image.png
sips -z 1280 720 input.jpg --out resized.jpg  # Landscape 1280x720
sips -z 720 1280 input.jpg --out resized.jpg   # Portrait 720x1280
```

**Requirements:** JPEG, PNG, or WebP. No faces of real people (rejected by API).

---

## Arabic Content

For Arabic-themed videos or dialogue, see [references/arabic-prompting.md](references/arabic-prompting.md).

**Quick tips:**
- Specify region: Gulf, Levantine, Egyptian, Maghreb
- Keep Arabic dialogue short (3-5 words per beat)
- Use **vowel elongation** (`مراااا` not `مرررة`) for natural Arabic sound
- Add voice performance cues per scene for authentic delivery

**For voice performance techniques, elongation rules, and the "magic line":** See the Arabic Voice Performance section in [references/arabic-prompting.md](references/arabic-prompting.md).

## Dialogue & Lip Sync

For lip sync prompting techniques (dialogue format, multilingual examples, timing tips): See [references/lip-sync-guide.md](references/lip-sync-guide.md).

**Quick rule:** Include dialogue in both original language AND English translation, with timing cues per scene.

---

## API Commands Reference

```bash
# Generate a video
python scripts/sora_generate.py generate "prompt" -m sora-2 -d 8 --wait

# Extend a video
python scripts/sora_generate.py extend VIDEO_ID "continuation prompt" -d 8 --wait

# Edit a video (surgical changes)
python scripts/sora_generate.py edit VIDEO_ID "remove the background person" --wait

# Remix a video (creative changes)
python scripts/sora_generate.py remix VIDEO_ID "Same shot, warmer lighting" --wait

# Check status
python scripts/sora_generate.py status VIDEO_ID

# Download completed video / thumbnail / spritesheet
python scripts/sora_generate.py download VIDEO_ID
python scripts/sora_generate.py download VIDEO_ID --variant thumbnail

# List your videos
python scripts/sora_generate.py list

# Delete a video
python scripts/sora_generate.py delete VIDEO_ID

# Show models and pricing
python scripts/sora_generate.py models

# Extract last frame for manual chaining
python scripts/sora_generate.py extract-frame VIDEO_PATH --resize 720x1280

# Character management
python scripts/sora_generate.py character-create VIDEO_ID
python scripts/sora_generate.py character-list
```

---

## Prompt Templates by Style

### UGC / Authentic
```
[Platform]-style UGC video shot on smartphone.
[Person] in [everyday setting].
Framing: selfie angle, natural composition
Feel: relatable, casual, genuine
Action: [natural behavior]
DIALOGUE: '[Script in original language]' ([English translation])
Audio: room tone, no music
```

### Social Media / Vertical
```
Vertical [platform] video with strong hook.
[Bold visual] positioned center-frame.
Hook (0-2s): [Attention-grabbing moment]
Pace: punchy, dynamic
DIALOGUE (if speaking): '[Script]' ([Translation])
Audio: [trending sound style or SFX]
```

### Cinematic
```
Style: [film reference], [camera/lens].
[Setting with atmosphere].
[Subject with wardrobe details].
Camera: [shot type], [movement]
Lighting: [setup]
Mood: [emotional tone]
Actions: [beats]
DIALOGUE (if speaking): '[Script]' ([Translation])
Audio: [soundscape]
```

### Commercial
```
[Brand tone] commercial for [product].
[Setting that elevates product].
Product: [description]
Hero moment: [showcase]
Camera: [movement for reveal]
Sequence: [shots]
DIALOGUE (if speaking): '[Script]' ([Translation])
Audio: [brand-appropriate]
```

## Cost Estimation

**Standard resolutions (1280x720, 720x1280):**

| Duration | sora-2 | sora-2-pro |
|----------|--------|------------|
| 4 sec | $0.40 | $1.20 |
| 8 sec | $0.80 | $2.40 |
| 12 sec | $1.20 | $3.60 |
| 16 sec | $1.60 | $4.80 |
| 20 sec | $2.00 | $6.00 |

**Higher resolutions (1024x1792, 1792x1024) — sora-2-pro only:**

| Duration | sora-2-pro |
|----------|------------|
| 4 sec | $2.00 |
| 8 sec | $4.00 |
| 12 sec | $6.00 |
| 16 sec | $8.00 |
| 20 sec | $10.00 |

**Full 1080p (1920x1080, 1080x1920) — sora-2-pro only:**

| Duration | sora-2-pro |
|----------|------------|
| 4 sec | $2.80 |
| 8 sec | $5.60 |
| 12 sec | $8.40 |
| 16 sec | $11.20 |
| 20 sec | $14.00 |

## Human Character Notes

**Face images are now accepted as input references** — the API no longer blocks human faces in image-to-video or frame chaining workflows. This means:
- Image-to-video with face photos works
- Frame chaining across clips preserves reasonable face consistency
- Extensions API continues seamlessly from human face videos

**Consistency tips for multi-clip work:**
- Use Extensions API first (best continuity — full video context)
- Frame chaining with extracted last frame also works well
- Keep lighting/wardrobe descriptions identical across prompts
- For guaranteed consistency, sora.com Cameos (web only) is still the gold standard

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Inpaint image must match..." | Resize image to exact target resolution using `sips -z HEIGHT WIDTH` |
| Lip sync drift | Shorten dialogue, add timing cues, reduce camera motion |
| Floaty physics | Add weight descriptors, material properties |
| Wrong framing | Specify shot type explicitly |
| Cluttered audio | Use "subtle" or "distant" modifiers |
| Rejected content | Check guardrails: no public figures, copyrighted content, or 18+ |

## Guardrails

The API enforces:
- No 18+ content
- No copyrighted characters/music
- No public figures (politicians, celebrities)
- Face images of regular people ARE accepted as input (changed from earlier restrictions)

## Resources

- **Prompting guide:** [references/prompting-guide.md](references/prompting-guide.md)
- **Extensions guide:** [references/extensions-guide.md](references/extensions-guide.md)
- **Characters guide:** [references/characters-guide.md](references/characters-guide.md)
- **Lip sync guide:** [references/lip-sync-guide.md](references/lip-sync-guide.md)
- **Remix guide:** [references/remix-guide.md](references/remix-guide.md)
- **UGC chaining guide (legacy):** [references/ugc-chaining-guide.md](references/ugc-chaining-guide.md)
- **Arabic content guide:** [references/arabic-prompting.md](references/arabic-prompting.md)
- **Python script:** [scripts/sora_generate.py](scripts/sora_generate.py)
