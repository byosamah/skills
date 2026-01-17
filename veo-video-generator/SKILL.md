---
name: veo-video-generator
description: "Generate videos using Google VEO 3.1 (Standard or Fast). Use when Claude needs to create video content, animations, explainer videos, motion graphics, or any visual video content. IMPORTANT: Before generating, ALWAYS ask user which model to use - Standard ($0.40/sec, best quality) or Fast ($0.15/sec, quicker). Triggers on: (1) User requests a video/animation, (2) Creating explainer videos, (3) Motion graphics content, (4) Any task requiring generated video."
context: fork
---

# VEO Video Generator

Generate professional videos using Google VEO 3.1 API.

---

## API Key Setup (Required)

This skill requires a Gemini API key. Set it once and it works for all Gemini-powered skills.

### Quick Setup

```bash
# Add to your shell profile (~/.zshrc or ~/.bashrc)
export GEMINI_API_KEY="your-key-here"

# Reload your shell
source ~/.zshrc
```

### Get a Key

1. Go to [Google AI Studio](https://aistudio.google.com/apikey)
2. Click "Create API Key"
3. Copy and set as shown above

---

## CRITICAL: Ask Before Generating

**ALWAYS ask the user which model they prefer before starting generation:**

```
Which VEO model would you like to use?

1. **VEO 3.1 Standard** - Best quality, ~1-6 min generation
   - $0.40/second ($3.20 for 8-sec video)
   - Enhanced realism and narrative control

2. **VEO 3.1 Fast** - Good quality, ~30 sec generation
   - $0.15/second ($1.20 for 8-sec video)
   - Faster iteration and testing
```

If user specifies in their request (e.g., "use fast" or "best quality"), use that choice.

## ⚠️ Aspect Ratio & Audio: Use Prompt Workaround

**UPDATE:** The script bug has been fixed - CLI flags should now work. However, the prompt workaround is still recommended as a backup.

**If CLI flags don't work in your setup:**
- You request `-a 9:16` → Video comes out **16:9** (landscape)
- You request `--no-audio` → Video **still has audio**

### WORKAROUND: Include Format in PROMPT

Since CLI flags don't work, include specifications **IN THE PROMPT TEXT**:

```bash
python3 scripts/generate_video.py \
    "VERTICAL 9:16 PORTRAIT FORMAT. TikTok style vertical video. [rest of prompt]" \
    -o output.mp4
```

**Add these phrases to your prompt:**
| Desired Format | Add to Prompt |
|----------------|---------------|
| Vertical 9:16 | `"VERTICAL 9:16 PORTRAIT FORMAT"` |
| Landscape 16:9 | `"LANDSCAPE 16:9 FORMAT"` |
| Square 1:1 | `"SQUARE 1:1 FORMAT"` |
| No audio | `"silent video, no dialogue, no speech audio"` |

---

## ✅ Arabic Voiceover SUPPORTED!

**VEO CAN generate Arabic speech!** Include the Arabic script directly in your prompt.

### Example: Arabic UGC Video
```bash
python3 scripts/generate_video.py \
    "VERTICAL 9:16 PORTRAIT FORMAT. Young Arab woman speaking in ARABIC (Gulf dialect خليجي) to camera. She says: 'كل مرة نفتح خرائط جوجل وندور ساعة على مطعم... نعتمد على رقم التقييم ويطلع مش حقيقي!' Emotional, authentic UGC selfie-style." \
    -o arabic_video.mp4
```

### Dialect Options
| Dialect | Arabic | Best For |
|---------|--------|----------|
| Gulf (خليجي) | خليجي | Saudi, UAE, Kuwait, Qatar |
| Egyptian (مصري) | مصري | Egypt (widely understood) |
| Levantine (شامي) | شامي | Jordan, Lebanon, Syria |

**Tips for Arabic voiceover:**
1. Include full Arabic script in the prompt
2. Specify the dialect (e.g., "Gulf dialect خليجي")
3. Describe emotional tone (frustrated, excited, confident)
4. Works best with single speaker

---

## ⚠️ Consistency Limitation

**VEO CANNOT maintain the same person across separate video generations.**

**Problem:** If you generate 3 clips, you get 3 different-looking people.

**Solutions:**
| Approach | Pros | Cons |
|----------|------|------|
| **Single clip** | Consistent person | Max 8 seconds |
| **Accept inconsistency** | Can create longer content | Different people |
| **Real footage** | Full control | Requires shooting |
| **Post-production** | Professional | More work |

**Recommendation:** For character-driven content (UGC, testimonials), use a single clip or real footage.

---

## ⚠️ TEXT LIMITATIONS

**Arabic text does NOT render correctly!** VEO cannot display Arabic words properly in videos.

| Text Type | Supported |
|-----------|-----------|
| No text on screen | ✅ Best option |
| English text only | ✅ Works |
| Arabic text | ❌ Does NOT work |
| Arabic voiceover | ✅ Works great! |

**Recommendation:**
- Use voiceover for Arabic content (it works!)
- Keep videos text-free with visual storytelling
- If text is needed, use English only

## Two Models Available

| Model | Speed | Price/sec | 8-sec Cost | Best For |
|-------|-------|-----------|------------|----------|
| **Standard** | 1-6 min | $0.40 | $3.20 | Final production, high quality |
| **Fast** | ~30 sec | $0.15 | $1.20 | Testing, iteration, drafts |

## Quick Start

### Generate Video (CLI)
```bash
# Standard quality (default)
python3 scripts/generate_video.py "your prompt here" -o output.mp4

# Fast model (cheaper, quicker)
python3 scripts/generate_video.py "your prompt here" -o output.mp4 --fast

# With options
python3 scripts/generate_video.py "your prompt here" \
    -o output.mp4 \
    --duration 8 \
    --aspect-ratio 16:9 \
    --audio \
    --fast
```

### Generate Video (Python)
```python
from scripts.generate_video import generate_video

# Standard (best quality)
result = generate_video(
    prompt="A colorful animated character waves hello",
    output_path="output.mp4",
    model="standard",  # or "fast"
    duration=8,
    aspect_ratio="16:9",
    generate_audio=True
)

if result["success"]:
    print(f"Video saved: {result['path']}")
```

## CLI Options

| Option | Description | Default |
|--------|-------------|---------|
| `prompt` | Video generation prompt (required) | - |
| `-o, --output` | Output file path | `generated_video_[timestamp].mp4` |
| `--fast` | Use Fast model ($0.15/sec) | Standard ($0.40/sec) |
| `-d, --duration` | Video duration in seconds (4-8) | 8 |
| `-a, --aspect-ratio` | Aspect ratio | 16:9 |
| `--audio` / `--no-audio` | Generate native audio | True |
| `-i, --image` | Input image for image-to-video | None |
| `--json` | Output result as JSON | False |

## Aspect Ratios

Supported: `16:9`, `9:16`, `1:1`

| Ratio | Use Case |
|-------|----------|
| `16:9` | YouTube, landscape, presentations |
| `9:16` | TikTok, Reels, Stories, mobile |
| `1:1` | Instagram, social media square |

## Features

### Text-to-Video
```bash
python3 scripts/generate_video.py "A sunset over mountains with birds flying" -o sunset.mp4
```

### Image-to-Video (Animate an Image)
```bash
python3 scripts/generate_video.py "Animate this scene with gentle movement" \
    -i reference.jpg -o animated.mp4
```

### With Native Audio
```bash
python3 scripts/generate_video.py "Ocean waves crashing on beach" \
    -o beach.mp4 --audio
```

### Without Audio (for adding voiceover later)
```bash
python3 scripts/generate_video.py "Product showcase animation" \
    -o product.mp4 --no-audio
```

## Prompt Tips

For best results:
1. **Be specific** - Describe the scene, action, style clearly
2. **Mention style** - "2D animation", "motion graphics", "cinematic", "realistic"
3. **Include movement** - Describe what should move and how
4. **Specify mood** - "playful", "professional", "dramatic"

### Example Prompts

**Motion Graphics:**
```
"2D motion graphics animation: colorful geometric shapes bounce and transform
on a cream background, playful and energetic, flat design style"
```

**Cinematic:**
```
"Cinematic aerial shot of a modern city at golden hour, camera slowly panning
across skyscrapers with warm sunlight reflecting off glass buildings"
```

**Product Demo:**
```
"Sleek smartphone rotates slowly on a dark gradient background, dramatic
studio lighting highlighting the device's edges, professional product video"
```

## Pricing Reference

| Model | Per Second | 4-sec Video | 8-sec Video |
|-------|------------|-------------|-------------|
| Standard | $0.40 | $1.60 | $3.20 |
| Fast | $0.15 | $0.60 | $1.20 |

## API Key

Uses the same embedded API key as nano-banana-pro. Override with environment variable if needed:

```bash
export GEMINI_API_KEY=your_key_here
```

## Response Format

```python
{
    "success": True,
    "path": "/absolute/path/to/video.mp4",
    "prompt": "the prompt used",
    "model": "veo-3.1-generate-preview",  # or veo-3.1-fast-generate-preview
    "duration": 8,
    "aspect_ratio": "16:9",
    "generation_time": 73,  # seconds
    "cost_estimate": "$3.20"
}
```

## Error Handling

```python
result = generate_video(prompt="...", output_path="...")
if result["success"]:
    # Use result["path"]
else:
    # Handle result["error"]
```

## Limitations

- **Duration:** 4-8 seconds per video (NOT 20 seconds!)
- **Consistency:** Cannot maintain same person across separate generations
- **Generation time:** 30 sec (fast) to 6 min (standard)
- **File retention:** Videos must be downloaded within 2 days
- **Regional:** Some restrictions in EU/UK/MENA regions
- **Watermark:** All videos include invisible SynthID watermark
- **Aspect ratio bug:** CLI flags ignored, use prompt workaround

---

## UGC Video Prompting (Best Practices)

For user-generated content style videos, use detailed structured prompts:

### JSON-Style Prompt Structure

```json
{
  "video_format": {
    "orientation": "VERTICAL PORTRAIT",
    "aspect_ratio": "9:16",
    "style": "TikTok/Instagram Reels UGC selfie video"
  },
  "subject": {
    "person": "Young Arab woman",
    "age": "20s",
    "clothing": "casual modest",
    "framing": "close-up selfie, face fills frame"
  },
  "setting": {
    "location": "Cozy home interior or cafe",
    "lighting": "Warm natural golden hour"
  },
  "emotional_journey": {
    "0-2s": { "emotion": "frustration", "action": "scrolling phone" },
    "2-4s": { "emotion": "curiosity", "action": "leans in, eyes widen" },
    "4-6s": { "emotion": "impressed", "action": "smiles, nods" },
    "6-8s": { "emotion": "confident", "action": "points at viewer" }
  },
  "audio": {
    "language": "Arabic",
    "dialect": "Gulf (خليجي)",
    "script": "كل مرة نفتح خرائط جوجل..."
  }
}
```

### Complete UGC Prompt Example

```bash
python3 scripts/generate_video.py \
    "VERTICAL 9:16 PORTRAIT FORMAT smartphone selfie video for TikTok/Instagram Reels. Young Arab woman in her 20s, casual modest clothing, natural makeup, recording herself with front camera in selfie style. Close-up framing with face filling most of frame. Warm cozy home interior background with natural golden lighting. She is speaking in ARABIC (Gulf dialect خليجي) directly to camera like a UGC creator sharing a discovery. ARABIC VOICEOVER SCRIPT she says: 'كل مرة نفتح خرائط جوجل وندور ساعة على مطعم نعتمد على رقم التقييم ويطلع مش حقيقي'. EMOTIONAL JOURNEY: (0-2s) Frustrated tone, scrolling phone, furrowed eyebrows. (2-4s) Voice brightens with curiosity, leans in. (4-6s) Excited tone, genuine smile, nods. (6-8s) Confident voice, points at viewer. Authentic UGC creator style, raw and relatable, not polished commercial. Subtle natural handheld camera movement." \
    --fast \
    -o ugc_video.mp4
```

### Key UGC Prompt Elements

| Element | Purpose | Example |
|---------|---------|---------|
| Format declaration | Forces aspect ratio | `"VERTICAL 9:16 PORTRAIT FORMAT"` |
| Subject description | Defines person | `"Young Arab woman in her 20s"` |
| Camera style | Sets framing | `"selfie style, close-up, face fills frame"` |
| Setting | Background context | `"warm home interior, golden lighting"` |
| Language + dialect | Audio direction | `"ARABIC (Gulf dialect خليجي)"` |
| Emotional timeline | Scene progression | `"(0-2s) frustrated, (4-6s) excited"` |
| Style markers | Authenticity cues | `"UGC creator style, raw, relatable"` |
