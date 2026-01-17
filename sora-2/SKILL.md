---
name: sora-2
description: |
  Generate professional-quality videos using OpenAI's Sora 2 and Sora 2 Pro APIs. This skill handles the complete video generation workflow from prompt crafting to downloading final videos. Use when: (1) User wants to create AI-generated videos, (2) User mentions Sora, text-to-video, or video generation, (3) User needs help writing video prompts, (4) User wants to generate Arabic or English video content, (5) User asks about video styles like cinematic, UGC, social media, commercial, or documentary, (6) User wants to remix or iterate on existing videos.
context: fork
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
```

**Output location:** `~/Desktop/sora-videos/`

## Model Selection

| Model | Best For | Resolutions | Cost |
|-------|----------|-------------|------|
| `sora-2` | Fast iteration, exploration, social media | 1280x720, 720x1280 | $0.10/sec |
| `sora-2-pro` | Production, cinematic, high fidelity | 1280x720, 720x1280 | $0.30/sec |
| `sora-2-pro` | Higher resolution production | 1024x1792, 1792x1024 | $0.50/sec |

**Duration options:** 4, 8, or 12 seconds

**🔊 Audio:** Sora automatically generates videos with synced audio. No separate audio parameter needed.

## New Features (sora.com Only)

These features are available on sora.com (Pro users) but **NOT available via API**:

| Feature | What It Does | API Support |
|---------|--------------|-------------|
| **Cameos** | Record yourself once, maintain appearance | ❌ Web only |
| **Storyboard** | Up to 25-second videos with scene control | ❌ Web only |
| **Stitching** | Native clip combining | ❌ Web only |

⚠️ **For API users:** These features cannot be accessed programmatically. Use the chaining workflow below instead.

## Workflow

### 1. Detect Video Style
Before generating, identify the intended style from user request:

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
- `--size`, `-s`: Resolution (e.g., 1280x720)
- `--seconds`, `-d`: Duration (4, 8, 12)
- `--image`, `-i`: Image reference for first frame
- `--wait`, `-w`: Wait for completion and auto-download
- `--output`, `-o`: Custom output path

### 4. Iterate with Remix

Remix makes **controlled, targeted adjustments** to existing videos while preserving structure and composition. Think of it as "nudging" rather than regenerating.

**For comprehensive templates and examples:** See [references/remix-guide.md](references/remix-guide.md)

```bash
# Basic remix
python scripts/sora_generate.py remix VIDEO_ID "Same shot, change the cat to orange" --wait

# With specific model
python scripts/sora_generate.py remix VIDEO_ID "Same scene, warmer lighting" -m sora-2-pro --wait
```

**The Anchor Pattern** - Every remix prompt should follow:
```
Same [what to keep], [what to change]
```

| Goal | Example Prompt |
|------|----------------|
| Change camera | "Same composition, switch to 85mm shallow DOF" |
| Change lighting | "Same framing, golden hour warm lighting" |
| Change color | "Same shot, new palette: teal, coral, cream" |
| Change subject | "Same scene, the red car becomes blue" |
| Change speed | "Same action, slow motion at the jump" |

**Golden rules:**
- **ONE change at a time** - Multiple changes = unpredictable results
- **Always anchor** - Start with "Same shot..." or "Same framing..."
- **Chain for complex changes** - Remix → Remix → Remix sequentially
- **When NOT to remix** - Use `generate` if keeping <50% of original

**Troubleshooting:**

| Issue | Solution |
|-------|----------|
| Too much changed | Add stronger anchor: "Keep exact same composition and lighting..." |
| Nothing changed | Be more specific about what to change |
| Weird artifacts | Try smaller change, or generate fresh |

## API Commands Reference

```bash
# Check status of a job
python scripts/sora_generate.py status VIDEO_ID

# Download completed video
python scripts/sora_generate.py download VIDEO_ID

# Download thumbnail or spritesheet
python scripts/sora_generate.py download VIDEO_ID --variant thumbnail

# List your videos
python scripts/sora_generate.py list

# Delete a video
python scripts/sora_generate.py delete VIDEO_ID

# Show models and pricing
python scripts/sora_generate.py models

# Extract last frame for chaining
python scripts/sora_generate.py extract-frame VIDEO_PATH --resize 720x1280
```

## UGC Chaining Workflow (Videos > 12 Seconds)

For UGC testimonials, product demos, or story ads longer than 12 seconds, use the **Generate → Polish → Chain** workflow.

**For complete guide with templates:** See [references/ugc-chaining-guide.md](references/ugc-chaining-guide.md)

### Quick Workflow

1. **Plan scenes** with timing (Scene 1: 0-8s, Scene 2: 8-16s, etc.)
2. **Generate** each scene with `--wait`
3. **Polish** with Remix (one change at a time)
4. **Extract** last frame: `extract-frame VIDEO_PATH --resize 720x1280`
5. **Generate next** scene with `--image last_frame.jpg`
6. **Concatenate** with ffmpeg

### Cost for Chained Videos (Standard Resolutions)

| Length | Clips | sora-2 | sora-2-pro |
|--------|-------|--------|------------|
| 24 sec | 3 × 8s | $2.40 | $7.20 |
| 30 sec | 3 × 10s | $3.00 | $9.00 |
| 48 sec | 4 × 12s | $4.80 | $14.40 |

*Note: For higher resolutions (1024x1792, 1792x1024), multiply sora-2-pro costs by ~1.67.*

### ⚠️ Human Character Limitation

**The API cannot maintain human face consistency across clips.** Each generation creates a different person.

**Workarounds:**
- Stay under 12 seconds (single clip)
- Use silhouettes/backs to hide faces
- Post-production face swap (Roop, DeepFaceLab)
- For consistent humans, use sora.com web interface with Cameos (not API)

## Using Image References

Anchor the first frame with an existing image:

```bash
python scripts/sora_generate.py generate "She turns and smiles" --image ~/photo.jpg --wait
```

**⚠️ CRITICAL: Image dimensions must EXACTLY match target video resolution!**

If you see: `"Inpaint image must match the requested width and height"` → your image dimensions don't match.

**Allowed resolutions:**

| Size | Orientation | Models |
|------|-------------|--------|
| `720x1280` | Portrait (9:16) | sora-2, sora-2-pro |
| `1280x720` | Landscape (16:9) | sora-2, sora-2-pro |
| `1024x1792` | Tall portrait | sora-2-pro only |
| `1792x1024` | Wide landscape | sora-2-pro only |

**Check your image dimensions:**
```bash
sips -g pixelWidth -g pixelHeight your_image.png
```

**Resize to exact dimensions (macOS):**
```bash
# Portrait 720x1280
sips -z 1280 720 input.jpg --out resized.jpg

# Landscape 1280x720
sips -z 720 1280 input.jpg --out resized.jpg
```

**Other requirements:**
- Formats: JPEG, PNG, WebP
- No faces of real people (rejected by API)

## Arabic Content

For Arabic-themed videos or dialogue, see [arabic-prompting.md](references/arabic-prompting.md).

**Quick tips:**
- Specify region: Gulf, Levantine, Egyptian, Maghreb
- Keep Arabic dialogue short (3-5 words per beat)
- Include cultural markers appropriate to region
- Describe modern OR traditional aesthetic

**Example:**
```
Gulf modern: A young Emirati woman in designer abaya presents at a tech conference...
```

### 🔊 Arabic Voice Performance (CRITICAL for Natural Sound)

*ℹ️ Note: This section covers prompt engineering techniques. Sora generates audio automatically based on your prompt—there are no separate voice or dialect API parameters.*

**Problem:** Arabic text like `مرررة` gets read as separate sounds ("R-R-R-A") instead of stretched.

**Solution:** Use vowel elongation + explicit performance cues.

#### Add Global Voice Direction Block

Include this near the top of your prompt:

```
AUDIO & VOICE PERFORMANCE (CRITICAL):
- Natural Saudi Najdi/Gulf Arabic female voice
- Expressive, emotional, conversational UGC tone (NOT robotic, NOT neutral)
- Uses elongated sounds (مدّ) naturally when excited or frustrated
- Rolls and stretches letters emotionally (especially ر، ا، ي)
- Dynamic pitch variation: frustration → excitement → relief
- Casual spoken Arabic, like TikTok/Snapchat storytelling
- Slight breath, laughs, and vocal texture allowed
- Avoid clipped syllables; words should flow and stretch naturally
```

#### Elongation Technique

| ❌ Wrong | ✅ Correct | Why |
|----------|-----------|-----|
| `مرررة` | `مراااا` | Use vowel stretching, not consonant repetition |
| `جوعاننن` | `جوعاااانة` | Stretch vowels for natural مدّ |
| `أخيرررا` | `أخيييييرًا` | Extend the ي for emotional stretch |

#### Performance Cues Per Scene

Add emotional direction WITH each dialogue line:

```
SCENE 1 (0-3s):
She speaks with frustration, dragging words slightly, sighing mid-sentence.
Dialogue: "والله إني جوعاااانة… ومراااا تايهة، وش أبي آكُل؟"
Performance: Stretch "جوعاااانة", slight pause after "والله", tired/annoyed tone.

SCENE 2 (3-7s):
She suddenly lights up, speaks faster, excited, smiling, eyes wide.
Dialogue: "لين حلولو قالت لي: روحي هنااا! شاورما الكل يمدحها مراااا!"
Performance: "هنااا" stretched with excitement, "مراااا" playful with rolled ر, rising pitch, almost laughing.
```

#### Magic Line (Add at End)

```
The Arabic dialogue should sound like a real Saudi influencer speaking casually to her phone camera, not like a voiceover artist.
```

#### Voice Performance Checklist

| ✅ Use | ❌ Avoid |
|--------|---------|
| Vowel elongation: ااا / يي / وو | Consonant repetition: ررر / ننن |
| Emotional cues: *sighs*, *laughs* | Neutral "TV commercial" voice |
| Spoken dialect (عامية) | Perfect formal Arabic (فصحى) |
| Performance notes per scene | Just text without delivery direction |

## Adding Dialogue/Script for Lip Sync

*ℹ️ Note: This section covers prompt engineering techniques for better lip sync results. The API doesn't have specific dialogue or voice parameters—you write the script directly in your prompt.*

**CRITICAL:** When your video includes a person speaking, you MUST include the dialogue script directly in the prompt. This ensures:
- Proper lip movements that match speech timing
- Natural facial expressions during dialogue
- Correct pacing for voiceover sync in post-production

### Dialogue Format

Include the script in both the **original language** AND **English translation** for each scene:

```
SCENE X (TIME):
[Visual description]. Character speaks to camera: '[ORIGINAL LANGUAGE DIALOGUE]' ([English translation]).
[Rest of scene description].
```

### Example: Arabic UGC Video

```
SCENE 1 (0-3 seconds):
Close-up of young Saudi woman looking frustrated at camera. She speaks directly to camera saying 'والله إني جوعانة... وتايهة وش أبي آكل' (I'm starving and lost on what to eat). Coral backdrop, warm lighting, UGC selfie framing.

SCENE 2 (3-7 seconds):
Same woman, face transforms with joy. She speaks excitedly: 'لين حلولو قالت لي: روحي هنا!' (Halulu told me go here!). Teal backdrop, big smile.
```

### Example: English UGC Video

```
SCENE 1 (0-3 seconds):
Young woman looks at camera frustrated. She says 'Okay so I was STARVING and had no idea what to eat...' Hand on stomach, scrolling phone.

SCENE 2 (3-6 seconds):
Her face lights up. She exclaims 'Then this app told me exactly where to go!' Excited pointing at phone.
```

### Example: Spanish Commercial

```
SCENE 1 (0-4 seconds):
Chef in modern kitchen speaks to camera: '¿Quieres el secreto de una salsa perfecta?' (Want the secret to a perfect sauce?). Confident smile, warm lighting.
```

### Supported Languages

Sora handles dialogue in any language. Always include:
1. **Original script** in native characters (Arabic, Chinese, Korean, etc.)
2. **English translation** in parentheses for context
3. **Timing cues** to match scene duration

### Tips for Better Lip Sync

| Tip | Why |
|-----|-----|
| Keep dialogue short (3-7 words per beat) | Easier for AI to match lip movements |
| Add emotion cues | "speaks excitedly", "says with relief" |
| Match dialogue length to scene duration | 3 seconds ≈ 5-8 words |
| Include pauses | "pauses, then says..." for natural rhythm |

### Post-Production Workflow

1. Generate video with dialogue in prompt (for lip sync)
2. Record actual voiceover separately
3. Sync voiceover to video in editing software
4. The lip movements will match your recorded audio

---

## Long-Form Video Generation (Beyond 12 Seconds)

Sora's native limit is 12 seconds per generation.

### ⚠️ CRITICAL: Human Character Limitation

**Sora CANNOT maintain human character consistency across clips.**

| Subject Type | Frame Reference | Consistency Across Clips |
|--------------|-----------------|--------------------------|
| Products/Objects | ✅ Works | ✅ Consistent |
| Environments/Scenes | ✅ Works | ✅ Consistent |
| **Human Characters** | ❌ **BLOCKED** | ❌ **Different person each time** |

**Why?** Sora's moderation system blocks images containing human faces as input references. Text-based descriptions ("same woman from before") generate different people each generation.

### Workarounds for Human Characters (API)

1. **Stay under 12 seconds** - No chaining needed, single generation
2. **Post-production face swap** - Generate all clips, then use AI face swap tool (Roop, DeepFaceLab) to replace faces with consistent "hero" face
3. **Creative editing** - Use different characters as storytelling device, or cut between clips strategically
4. **Silhouettes/backs** - Show character from behind or in shadow to hide face inconsistency
5. **Use sora.com instead** - Cameos feature (web only) maintains character consistency, but requires manual workflow

---

### For Non-Human Content (Products, Environments)

For products, objects, or environmental shots, use the **last-frame reference technique**:

### How It Works

1. Generate first clip
2. Extract the last frame as an image
3. Use that frame as `--image` reference for the next clip
4. Sora maintains visual consistency from the reference
5. Concatenate all clips into one video

### Workflow

**Step 1: Generate first clip**
```bash
python scripts/sora_generate.py generate "Scene 1 prompt..." -d 4 --wait
```

**Step 2: Extract last frame**
```bash
ffmpeg -sseof -0.1 -i ~/Desktop/sora-videos/video1.mp4 -frames:v 1 -update 1 last_frame.jpg
```

**Step 3: Resize to match target resolution (CRITICAL)**

⚠️ The frame MUST exactly match Sora's expected resolution or generation will fail.

```bash
# For portrait 720x1280
sips -z 1280 720 last_frame.jpg --out last_frame_720x1280.jpg

# For landscape 1280x720
sips -z 720 1280 last_frame.jpg --out last_frame_1280x720.jpg
```

**Step 4: Generate next clip with frame reference**
```bash
python scripts/sora_generate.py generate "Scene 2 continues from previous..." --image last_frame_720x1280.jpg -d 4 --wait
```

**Step 5: Concatenate videos**
```bash
# Create file list
echo "file 'video1.mp4'" > filelist.txt
echo "file 'video2.mp4'" >> filelist.txt

# Merge into single video
ffmpeg -f concat -safe 0 -i filelist.txt -c copy final_video.mp4
```

### Tips for Visual Consistency

| Tip | Why |
|-----|-----|
| Match lighting/background | Keep color palette consistent across prompts |
| Extract frame at clean moment | Avoid motion blur, pick sharp frame |
| Same environment description | Describe setting consistently across scenes |
| Reference previous state | "The product continues rotating..." |

### Example: Chaining Product Shots

**Scene 1 prompt:**
```
Luxury perfume bottle rotating slowly on coral backdrop, studio lighting with soft reflections, editorial product photography.
```

**Scene 2 prompt (using last frame):**
```
Same perfume bottle from previous frame, continues rotating to reveal label, warm golden lighting transition, teal backdrop.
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

**Higher resolutions (1024x1792, 1792x1024) - sora-2-pro only:**

| Duration | sora-2-pro |
|----------|------------|
| 4 sec | $2.00 |
| 8 sec | $4.00 |
| 12 sec | $6.00 |

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Inpaint image must match..." | Resize image to exact target resolution (720x1280, 1280x720, etc.) using `sips -z HEIGHT WIDTH` |
| Lip sync drift | Shorten dialogue, add timing cues, reduce camera motion |
| Floaty physics | Add weight descriptors, material properties |
| Wrong framing | Specify shot type explicitly |
| Cluttered audio | Use "subtle" or "distant" modifiers |
| Rejected content | Check guardrails: no real people faces, copyrighted content, or 18+ |

## Guardrails

The API enforces:
- No 18+ content
- No copyrighted characters/music
- No real people (including public figures)
- No face images of humans as input

## Resources

- **Full prompting guide:** [references/prompting-guide.md](references/prompting-guide.md)
- **UGC chaining guide:** [references/ugc-chaining-guide.md](references/ugc-chaining-guide.md)
- **Remix mastery guide:** [references/remix-guide.md](references/remix-guide.md)
- **Arabic content guide:** [references/arabic-prompting.md](references/arabic-prompting.md)
- **Python script:** [scripts/sora_generate.py](scripts/sora_generate.py)
