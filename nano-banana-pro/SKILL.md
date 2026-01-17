---
name: nano-banana-pro
description: "Generate AND EDIT images using Nano Banana Pro (Gemini 3 Pro Image). Use when Claude needs to create visuals, edit/transform existing images, apply style transfers, or create any visual content. Triggers on: (1) User requests an image/visual/graphic, (2) User wants to transform/edit an existing photo, (3) Building landing pages or websites needing imagery, (4) Creating marketing materials, (5) Any task requiring generated or edited visuals, (6) User requests specific custom/local fonts in image designs."
context: fork
---

# Nano Banana Pro Image Generator

Generate AND edit professional images using Gemini 3 Pro Image API.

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

## Two Modes of Operation

| Mode | Description | Command |
|------|-------------|---------|
| **Text-to-Image** | Generate new images from text prompts | `"prompt" -o output.png` |
| **Image Editing** | Transform existing images with text guidance | `"prompt" -i input.jpg -o output.png` |

## Quick Start

### Generate a New Image (Text-to-Image)
```bash
python3 scripts/generate_image.py "your prompt here" -o output.png
```

### Edit/Transform an Image (Image Editing)
```bash
python3 scripts/generate_image.py "Transform into Superman" -i photo.jpg -o superman.png
```

## Usage Patterns

### Basic Generation
```python
from scripts.generate_image import generate_image

result = generate_image(
    prompt="A modern tech startup office with plants",
    output_path="/path/to/output.png"
)
```

### With Context (Recommended)
```python
result = generate_image(
    prompt="Hero image for a SaaS landing page",
    content_type="marketing",  # photo, illustration, logo, infographic, ui, icon, marketing, diagram
    aspect_ratio="16:9",       # auto-detected if not specified
    resolution="2K",           # 1K, 2K, 4K
    style="modern minimalist",
    colors="blue and white",
    mood="professional and innovative"
)
```

### CLI Examples

#### Text-to-Image (Generate New Images)
```bash
# Simple generation
python3 scripts/generate_image.py "A friendly robot mascot" -o mascot.png

# Marketing banner
python3 scripts/generate_image.py "Summer sale banner" -t marketing -a 16:9 -o banner.png

# Logo
python3 scripts/generate_image.py "Logo for coffee shop called Bean Dream" -t logo -a 1:1 -o logo.png

# With Google Search grounding (for real-time data)
python3 scripts/generate_image.py "Current weather visualization for Tokyo" --search -o weather.png

# 4K high-res
python3 scripts/generate_image.py "Product photo of headphones" -r 4K -t photo -o product.png
```

#### Image Editing (Transform Existing Images)
```bash
# Transform person into superhero
python3 scripts/generate_image.py "Transform this person into Superman with cape flying" \
    -i photo.jpg -o superman.png

# Style transfer - convert to illustration
python3 scripts/generate_image.py "Convert to watercolor painting style" \
    -i photo.jpg -t illustration -o watercolor.png

# Change background
python3 scripts/generate_image.py "Place this person on a tropical beach at sunset" \
    -i portrait.jpg -o beach_portrait.png

# Add elements to image
python3 scripts/generate_image.py "Add sunglasses and a cowboy hat to this person" \
    -i face.jpg -o cowboy.png

# Professional headshot enhancement
python3 scripts/generate_image.py "Make this a professional corporate headshot with studio lighting" \
    -i selfie.jpg -t photo -o headshot.png
```

## Custom Font Workflow

When user requests a specific local/custom font not available online:

### Quick Method
```bash
# Step 1: Render text with custom font
python3 scripts/font_to_image.py "Your Text Here" \
    --font /path/to/CustomFont.otf \
    --color "#FF6B6B" \
    --size 120 \
    --bg "#FFF8F0" \
    --width 1080 --height 400 \
    -o text_render.png

# Step 2: Use image editing to build design around it
python3 scripts/generate_image.py "Add [design elements] around this text. KEEP THE TEXT EXACTLY AS IS." \
    -i text_render.png -o final_design.png
```

### When to Use
- User has local font files (.otf, .ttf, .woff, .woff2)
- Font isn't available as a web font (Google Fonts, etc.)
- Exact typography is critical (brand fonts, custom typefaces)

### Font Script Options
| Option | Description | Default |
|--------|-------------|---------|
| `--font`, `-f` | Path to font file (required) | - |
| `--color`, `-c` | Text color (hex) | #000000 |
| `--size`, `-s` | Font size in pixels | 72 |
| `--weight`, `-w` | Font weight (100-900) | 400 |
| `--bg` | Background color or 'transparent' | transparent |
| `--width` | Canvas width | 800 |
| `--height` | Canvas height | 200 |
| `--align` | Text alignment (left/center/right) | center |
| `--line-height` | Line height multiplier | 1.2 |
| `--padding` | Padding around text | 20 |

### Example: Arabic Brand Typography
```bash
# Render Arabic text with Teshrin font
python3 scripts/font_to_image.py "حلولو جوعان" \
    --font ~/project/fonts/Teshrin-Bold.otf \
    --color "#FF6B6B" \
    --size 120 \
    --bg "#FFF8F0" \
    --width 1080 --height 300 \
    -o arabic_text.png

# Add neobrutalist design elements
python3 scripts/generate_image.py "Add playful geometric shapes, teal circles, yellow question marks around this text. Keep text exactly as is." \
    -i arabic_text.png -t marketing -a 1:1 -o instagram_post.png
```

## Output Location Strategy

Determine output path based on context:

| Context | Output Path |
|---------|-------------|
| Landing page project | `./public/images/` or `./assets/` |
| Claude Code project | Project's image directory |
| General request | `/mnt/user-data/outputs/` |
| User specifies path | Use specified path |

## Prompt Optimization

The script auto-optimizes prompts. For best results, provide:

1. **Clear subject**: What to generate
2. **Content type**: Helps select quality enhancers
3. **Style**: Art direction if specific look needed
4. **Colors**: Brand colors or palette
5. **Mood**: Emotional tone

### Content Types & Auto-Enhancers

| Type | Adds |
|------|------|
| `photo` | professional photography, sharp focus, natural lighting |
| `illustration` | clean lines, professional illustration, detailed |
| `logo` | clean, minimalist, vector-style |
| `infographic` | clear layout, readable text, organized |
| `ui` | modern UI design, clean interface |
| `icon` | simple, recognizable, consistent style |
| `marketing` | eye-catching, brand-appropriate |
| `diagram` | labeled components, technical illustration |

## Auto-Detection

Aspect ratio detected from keywords:
- "banner", "header", "hero", "landscape" → 16:9
- "story", "mobile", "portrait", "poster" → 9:16
- "square", "icon", "logo", "avatar" → 1:1
- "pinterest" → 2:3
- "cinematic", "ultrawide" → 21:9

Resolution detected from keywords:
- "4k", "high-res", "print", "poster" → 4K
- "thumbnail", "icon", "small" → 1K

## API Key

Uses embedded API key by default. Override with `GEMINI_API_KEY` env var if needed.

```bash
# Optional: use your own key
export GEMINI_API_KEY=your_key_here
```

## Response Format

```python
{
    "success": True,
    "path": "/absolute/path/to/image.png",
    "prompt_used": "optimized prompt...",
    "aspect_ratio": "16:9",
    "resolution": "2K",
    "text_response": "optional model notes"
}
```

## Error Handling

Always check `result["success"]` before using the image path.

```python
result = generate_image(prompt="...", output_path="...")
if result["success"]:
    # Use result["path"]
else:
    # Handle result["error"]
```
