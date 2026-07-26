# UGC Chaining Guide: Videos Longer Than 20 Seconds

Create professional UGC content beyond Sora's single-clip limit using chaining workflows.

> **Recommended: Use the Extensions API first.** The Extensions API (`extend` command) creates seamless continuations using the full video as context — much better quality than manual frame chaining. See [extensions-guide.md](extensions-guide.md).
>
> **Use this manual chaining guide when:** you need different models/resolutions between clips, need to mix generated and real footage, or have hit the 6-extension / 120-second limit.

## Philosophy

**The Problem:** A single Sora generation is limited to 20 seconds max.

**The Solution:** Chain multiple clips using last-frame references or the Extensions API.

```
Scene 1 (Generate) → Remix (Polish) → Extract Frame → Scene 2 (Generate with frame) → ...
```

---

## When to Use Chaining

| Use Case | Recommended Approach |
|----------|---------------------|
| UGC testimonial (15-30 sec) | 2-3 clips, chain with frame reference |
| Product demo (30-60 sec) | 3-5 clips, scene-by-scene |
| Story-driven ad (20-40 sec) | Scene planning + chaining |
| Short interview | Single 12-sec clip (stay under limit) |

---

## Scene Planning Template

Before generating, plan your scenes with timing:

```
VIDEO: [Product/Campaign Name]
TOTAL DURATION: [Target length, e.g., 30 seconds]

SCENE 1 (0-8s): Hook
- Visual: [Description]
- Dialogue: "[Script]"
- Camera: [Shot type]
- Duration: 8 seconds

SCENE 2 (8-16s): Problem
- Visual: [Description]
- Dialogue: "[Script]"
- Camera: [Shot type]
- Duration: 8 seconds

SCENE 3 (16-24s): Solution
- Visual: [Description]
- Dialogue: "[Script]"
- Camera: [Shot type]
- Duration: 8 seconds

SCENE 4 (24-30s): CTA
- Visual: [Description]
- Dialogue: "[Script]"
- Camera: [Shot type]
- Duration: 6 seconds
```

---

## Complete Chaining Workflow

### Step 1: Generate First Clip

```bash
python scripts/sora_generate.py generate "Scene 1 prompt..." -d 8 --wait
```

**Output:** `~/Desktop/sora-videos/video_abc123.mp4`

### Step 2: Polish with Remix (Optional)

If the clip needs refinement:

```bash
python scripts/sora_generate.py remix video_abc123 "Same shot, warmer lighting" --wait
```

Repeat remix until satisfied (one change at a time).

### Step 3: Extract Last Frame

```bash
# Extract frame using the helper command
python scripts/sora_generate.py extract-frame ~/Desktop/sora-videos/video_abc123.mp4 --resize 720x1280

# Or manually with ffmpeg:
ffmpeg -sseof -0.1 -i ~/Desktop/sora-videos/video_abc123.mp4 -frames:v 1 last_frame.jpg
sips -z 1280 720 last_frame.jpg --out last_frame_720x1280.jpg
```

**Critical:** Frame dimensions MUST exactly match target resolution!

### Step 4: Generate Next Clip with Frame Reference

```bash
python scripts/sora_generate.py generate "Scene 2 continues from previous..." --image last_frame_720x1280.jpg -d 8 --wait
```

### Step 5: Repeat for Remaining Scenes

Continue the cycle:
- Generate → Polish → Extract → Generate with frame

### Step 6: Concatenate All Clips

```bash
# Create file list
cat > filelist.txt << EOF
file 'video1.mp4'
file 'video2.mp4'
file 'video3.mp4'
file 'video4.mp4'
EOF

# Merge into single video
cd ~/Desktop/sora-videos
ffmpeg -f concat -safe 0 -i filelist.txt -c copy final_video.mp4
```

---

## Resolution Quick Reference

| Orientation | Resolution | sips Command |
|-------------|------------|--------------|
| Portrait (9:16) | 720x1280 | `sips -z 1280 720 frame.jpg` |
| Landscape (16:9) | 1280x720 | `sips -z 720 1280 frame.jpg` |
| Tall Portrait | 1024x1792 | `sips -z 1792 1024 frame.jpg` (Pro only) |
| Wide Landscape | 1792x1024 | `sips -z 1024 1792 frame.jpg` (Pro only) |

---

## Human Character Consistency (Updated March 2026)

**Good news:** The API now accepts human face images as input references. Face chaining across clips works!

**What this means for chaining:**
- Extract last frame → use as image reference → next clip preserves reasonable face consistency
- Extensions API provides even better continuity (uses full video context, not just a frame)
- No more workarounds needed for basic face consistency

**Best practices for multi-clip human consistency:**
1. **Use Extensions API first** — best continuity, full video context
2. **Frame chaining** — extract last frame, use as `--image` for next clip
3. **Keep descriptions consistent** — same wardrobe, lighting, background across prompts
4. **Cameos** (sora.com, web only) — still the gold standard for guaranteed human consistency

---

## Cost Estimation

**Standard resolutions (1280x720, 720x1280):**

| Video Length | Clips | Seconds Each | sora-2 Cost | sora-2-pro Cost |
|--------------|-------|--------------|-------------|-----------------|
| 16 sec | 2 | 8 | $1.60 | $4.80 |
| 24 sec | 3 | 8 | $2.40 | $7.20 |
| 30 sec | 3 | 10 | $3.00 | $9.00 |
| 30 sec | 5 | 6 | $3.00 | $9.00 |
| 48 sec | 4 | 12 | $4.80 | $14.40 |

**Higher resolutions (1024x1792, 1792x1024) - sora-2-pro only @ $0.50/sec:**

| Video Length | Clips | Seconds Each | sora-2-pro Cost |
|--------------|-------|--------------|-----------------|
| 16 sec | 2 | 8 | $8.00 |
| 24 sec | 3 | 8 | $12.00 |
| 30 sec | 3 | 10 | $15.00 |
| 48 sec | 4 | 12 | $24.00 |

**Budget tip:** Use sora-2 for iteration, sora-2-pro only for final production.

---

## Real-World Case Studies

### GlobalGPT: 30-Second Anime Sword Fight
- **Approach:** 3 clips × 10 seconds
- **Technique:** Last-frame chaining with consistent environment description
- **Result:** Seamless action sequence with consistent visual style
- **Key learning:** Keep lighting and background descriptions identical across prompts

### n8n Automation: UGC at Scale
- **Workflow:** Automated scene generation + frame extraction + concatenation
- **Cost:** ~$1.50 per 30-second video
- **Throughput:** Batch process multiple videos
- **Key learning:** Automate the repetitive frame extraction step

---

## Prompt Continuity Tips

When chaining clips, use these phrases to maintain continuity:

| Transition Type | Prompt Phrase |
|-----------------|---------------|
| Same scene continues | "Continuing from the previous frame..." |
| Same character | "The same [character description]..." |
| Same environment | "Same [location] with identical lighting..." |
| Action continues | "The motion continues as..." |
| Emotional beat | "Their expression shifts to..." |

---

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Visual discontinuity | Background changed | Add "identical background" to prompt |
| Lighting mismatch | Different time of day implied | Specify exact lighting setup |
| Size/dimension error | Frame not resized | Use exact resolution with sips |
| Character looks different | Face blocked by API | Use Cameos or silhouette technique |
| Jarring transition | Motion blur in frame | Extract frame from stable moment |

---

## Quick Start Example

Creating a 24-second UGC testimonial:

```bash
# Scene 1: Hook (8 sec)
python scripts/sora_generate.py generate "Portrait UGC style. Young woman looks frustrated at camera, speaks: 'I was so tired of...' Natural selfie lighting, smartphone aesthetic." -d 8 -s 720x1280 --wait

# Polish Scene 1
python scripts/sora_generate.py remix VIDEO_ID_1 "Same shot, warmer skin tones" --wait

# Extract frame
python scripts/sora_generate.py extract-frame ~/Desktop/sora-videos/video1.mp4 --resize 720x1280

# Scene 2: Discovery (8 sec)
python scripts/sora_generate.py generate "Same woman, same background. Face lights up with excitement, speaks: 'Then I found this...' Same selfie angle, natural lighting." --image last_frame_720x1280.jpg -d 8 --wait

# Scene 3: CTA (8 sec)
python scripts/sora_generate.py generate "Same woman, same background. Confident smile, speaks: 'You need to try this!' Same selfie angle, warm lighting." --image last_frame_720x1280.jpg -d 8 --wait

# Concatenate
ffmpeg -f concat -safe 0 -i filelist.txt -c copy testimonial_24sec.mp4
```

---

## Alternative: Sora.com Web Interface

If you need features not available in the API, use sora.com directly:

| Feature | What It Does | API Support |
|---------|--------------|-------------|
| **Cameos** | Maintain human character consistency | ❌ Web only |
| **Storyboard** | Up to 25 seconds with scene control | ❌ Web only |
| **Stitching** | Native clip combining | ❌ Web only |

⚠️ **These features require manual workflow on sora.com** - they cannot be automated via API.
