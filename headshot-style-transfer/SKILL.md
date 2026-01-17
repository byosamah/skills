---
name: headshot-style-transfer
description: "Apply headshot/portrait style from a reference image to a person's photo while preserving their exact face and features. Use when: (1) User has a reference photo they want to match, (2) User says 'make my photo like this', (3) User wants professional headshot style transfer, (4) User mentions 'match this style' or 'same lighting as', (5) User provides two images and wants style from one applied to another."
context: fork
---

# Headshot Style Transfer

Transfer the style, lighting, and composition from a reference headshot to a person's photo while **preserving their exact identity**.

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

## Quick Start

```bash
python3 scripts/style_transfer.py reference.jpg person.jpg
```

Output saved to: `~/Desktop/headshot-outputs/styled_TIMESTAMP.png`

## How It Works

1. You provide TWO images:
   - **Reference image**: The style you want (lighting, colors, background, mood)
   - **Person image**: The person to transform (their face stays EXACTLY the same)

2. The script sends both images to Gemini with a carefully crafted prompt

3. AI generates a new image combining:
   - Style from the reference
   - Identity from the person

## Usage Examples

### Basic Usage
```bash
# Reference first, then person
python3 scripts/style_transfer.py ~/Desktop/professional_headshot.jpg ~/Desktop/my_selfie.jpg
```

### Custom Output Path
```bash
python3 scripts/style_transfer.py reference.jpg me.jpg -o ~/Desktop/new_headshot.png
```

### With Extra Identity Protection
```bash
python3 scripts/style_transfer.py reference.jpg me.jpg --strict
```

## CLI Options

| Option | Description |
|--------|-------------|
| `reference` | Path to reference image (style source) |
| `person` | Path to person image (identity to preserve) |
| `-o, --output` | Custom output path (default: ~/Desktop/headshot-outputs/) |
| `-r, --resolution` | Output resolution: 1K, 2K, 4K (default: 2K) |
| `--strict` | Extra emphasis on identity preservation |
| `--json` | Output result as JSON |

## What Gets Transferred

**FROM REFERENCE (Style):**
- Lighting direction and quality
- Color grading and tones
- Background style
- Composition and framing
- Overall photographic mood

**PRESERVED FROM PERSON (Identity):**
- Exact face shape and features
- Eyes, nose, mouth, ears
- Hair style, color, texture
- Skin tone and complexion
- All identifying characteristics

## Tips for Best Results

1. **Reference image**: Use a high-quality professional headshot with the style you want
2. **Person image**: Use a clear, well-lit photo where your face is visible
3. **Similar angles**: Results are better when both images have similar face angles
4. **Resolution**: Use `--strict` flag if identity preservation is critical

## Output Location

Default: `~/Desktop/headshot-outputs/styled_YYYYMMDD_HHMMSS.png`

The script creates the output directory automatically if it doesn't exist.

## If Results Aren't Perfect

AI image generation may sometimes alter features slightly. If this happens:

1. Try again (results vary between runs)
2. Use `--strict` flag for stronger identity preservation
3. Use a different reference image with a similar angle to your photo
4. Ensure your person image has good lighting and is high resolution
