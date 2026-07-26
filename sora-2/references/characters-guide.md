# Characters API Guide

Create and use reusable character identities for visual consistency across multiple Sora 2 videos.

---

## What Is the Characters API?

The Characters API lets you save a character's visual identity from a reference video clip. Once saved, you can reference that character in future generations, and Sora will maintain consistent appearance (shape, color, proportions, textures).

---

## Important Limitation

**The Characters API currently works with non-human subjects only via the API:**
- Mascots and cartoon characters
- Products and branded objects
- Animated characters
- Animals (stylized)
- Logos in motion

For **human character consistency**, use sora.com's Cameos feature (web-only, not available via API).

> **Note (March 2026):** The image-to-video API now accepts human face images as input references, and frame chaining + Extensions API both work with human faces. The Characters API may also have relaxed this restriction — test with your use case.

---

## Creating a Character

### Step 1: Generate a Reference Clip

Create a 2-4 second video that clearly shows your character:

```bash
# Generate a reference clip of your mascot
python scripts/sora_generate.py generate "A friendly robot mascot with blue eyes and silver body, standing in a neutral pose, white background, full body visible, slow 360 rotation" -d 4 --wait
```

**Tips for good reference clips:**
- Use a **neutral background** (white, gray)
- Show the character from **multiple angles** if possible (slow rotation)
- Keep it **2-4 seconds** — longer clips don't help
- Make the character **clearly visible** and well-lit

### Step 2: Save the Character

```bash
python scripts/sora_generate.py character-create VIDEO_ID
```

This returns a character ID you can reuse in future generations.

### Step 3: List Your Characters

```bash
python scripts/sora_generate.py character-list
```

---

## Using Characters in Generation

Pass character IDs when generating new videos:

```bash
# Single character
python scripts/sora_generate.py generate "The robot mascot dances on a stage with colorful lights" --characters CHAR_ID_1 --wait

# Two characters (maximum)
python scripts/sora_generate.py generate "The robot mascot and the cat mascot high-five in a park" --characters CHAR_ID_1 CHAR_ID_2 --wait
```

---

## Rules and Limits

| Rule | Detail |
|------|--------|
| Max characters per generation | 2 |
| Reference clip length | 2-4 seconds |
| Subject types | Non-human only (via API) |
| Character persistence | Saved until you delete them |
| Works with Extensions | Yes — character maintained through extensions |

---

## Use Cases

### Brand Mascot Across Campaign

```bash
# Create mascot once
python scripts/sora_generate.py generate "Cute owl mascot with graduation cap, warm friendly expression, white background" -d 4 --wait
python scripts/sora_generate.py character-create VIDEO_ID
# → CHAR_owl_123

# Use in different scenarios
python scripts/sora_generate.py generate "The owl mascot reads a book in a cozy library" --characters CHAR_owl_123 --wait
python scripts/sora_generate.py generate "The owl mascot celebrates with confetti" --characters CHAR_owl_123 --wait
python scripts/sora_generate.py generate "The owl mascot waves goodbye at sunset" --characters CHAR_owl_123 --wait
```

### Product Consistency

```bash
# Create product character
python scripts/sora_generate.py generate "Red sneaker shoe rotating slowly on white background" -d 4 --wait
python scripts/sora_generate.py character-create VIDEO_ID
# → CHAR_shoe_456

# Same shoe in different environments
python scripts/sora_generate.py generate "The red sneaker lands on a basketball court with dramatic dust" --characters CHAR_shoe_456 --wait
python scripts/sora_generate.py generate "The red sneaker sits on a forest trail with morning dew" --characters CHAR_shoe_456 --wait
```

### Two Characters Interacting

```bash
# Create both characters first, then use together
python scripts/sora_generate.py generate "The owl mascot and the red sneaker appear together in a playful commercial scene" --characters CHAR_owl_123 CHAR_shoe_456 --wait
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Character looks different | Use a cleaner, better-lit reference clip |
| Character creation fails | Ensure reference is 2-4 seconds with clear subject |
| "Too many characters" error | Maximum 2 per generation |
| Human character rejected | API is non-human only — use sora.com Cameos for humans |
| Character not appearing | Make sure you reference the character in your prompt text too |
