---
name: cloning
description: Clone any website's design system, UI, and UX using Gemini 3. Takes a URL, captures full-page screenshots (including dropdowns, hovers, all states), extracts CSS/animations/design tokens, saves HTML, and sends everything to Gemini to generate a complete Next.js + Tailwind clone. Use when user says "clone this website", "/cloning [URL]", "replicate this design", or "copy this website's design".
model: opus
context: fork
---

# Website Cloning Skill (v3.0)

Clone any website's design system with 90-95% fidelity using Gemini 3 Pro/Flash.

**v3.0 Goal:** Minimize post-generation polish through comprehensive pre-capture automation.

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

### Alternative: .env File

For project-specific keys:
```bash
echo 'GEMINI_API_KEY=your-key' > .env
pip install python-dotenv  # Optional, enables .env support
```

---

## Quick Start

```
/cloning https://example.com
```

## Workflow Overview

This skill follows an **8-step process** to clone websites:

1. **User Input** - URL + output location + model choice
2. **Screenshot Capture** - Full page scrolling + interactive states + **hover states**
3. **Animation Detection** - Identify animation library + capture timing values + **video recording** *(v3.0)*
4. **Hover Matrix Capture** - Automated capture of ALL hover state changes *(v3.0)*
5. **CSS Extraction** - Design tokens (v3.0 enhanced with font manifest + timing constants)
6. **HTML Capture** - Full page source with structure preserved
7. **Gemini Generation** - Send everything (including video) to Gemini for code generation
8. **Post-Generation Polish** - Manual refinement for edge cases *(minimized in v3.0)*

**v3.0 Key Improvement:** Steps 3-5 are now automated with new scripts, reducing the need for Step 8 polish from ~35% of work to ~5%.

---

## Step 1: Gather User Input

When the skill is invoked, use AskUserQuestion to gather:

### 1.1 URL (if not provided)
If user didn't include a URL, ask for it.

### 1.2 Output Location
Ask where to save the cloned project:
```
Where should I save the cloned project?
- ~/Desktop/cloned-sites/{site-name}/
- Current working directory
- Custom path (let me specify)
```

### 1.3 Gemini Model Selection
**ALWAYS ask this - never skip:**

**CRITICAL: Match model to site complexity (Learned 2026-01-12)**

| Site Complexity | Recommended Model | Reason |
|-----------------|-------------------|--------|
| Simple (1-3 sections) | gemini-3-flash-preview | Fast, cost-effective |
| Medium (4-6 sections) | gemini-3-pro-preview | Better section handling |
| Complex (7+ sections, 3D, interactive) | gemini-3-pro-preview | Required for completeness |

**Real-world example:** visitors.now has 12+ sections, 3D globe, pricing slider, FAQ accordion → **MUST use Pro**

⚠️ **WARNING:** Flash may generate incomplete output for complex sites (e.g., only 2 of 8 required files in our testing)

```
Which Gemini model should I use?

Option A: gemini-3-pro-preview (Recommended for most sites)
- Required for complex sites (7+ sections)
- Best for 3D elements, interactive components
- Generates complete file structure

Option B: gemini-3-flash-preview (Simple sites only)
- Only use for sites with 1-3 sections
- May produce incomplete output on complex sites
- Faster but risky for detailed designs
```

---

## Step 2: Screenshot Capture

Use Playwright or claude-in-chrome MCP tools to capture the website.

### ⚠️ IMPORTANT: Screenshots are REQUIRED (Learned 2026-01-12)

Screenshots are **NOT optional**. The visual screenshots are essential for Gemini to understand:
- Layout and spacing
- Color gradients and effects
- Component hierarchy
- Interactive states

Without screenshots, Gemini can only work from HTML/CSS which loses critical visual context.

### Screenshot Tool: Playwright

**Always use Playwright** for cloning screenshots because:
- Saves directly to disk (required for Gemini API)
- Runs headlessly without browser extension
- Consistent with video recording (`record_scroll.py`)

### 2.1 Playwright Setup

**Requirements:**
```bash
pip install playwright
playwright install chromium
```

**Basic pattern:**
```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    # ... screenshot capture ...
    browser.close()
```

### 2.2 Navigate to URL
```python
page.goto('https://example.com', wait_until='networkidle')
page.wait_for_timeout(2000)  # Let initial animations complete
```

### 2.3 Capture Full Page Screenshots
1. Take initial viewport screenshot
2. Get page height: `document.body.scrollHeight`
3. Scroll down in increments, taking screenshots at each position
4. Use 20% overlap between screenshots for continuity

### 2.4 Capture Interactive States

⚠️ **CRITICAL: Hover states are REQUIRED, not optional (Learned 2026-01-12 from escape.cafe)**

Without hover state screenshots, you CANNOT match exact hover colors, transforms, or transitions.

For each interactive element found:
- **Buttons**: Hover and capture (note color change, scale, shadow)
- **Dropdowns/Menus**: Click to open and capture expanded state
- **Navigation items**: Hover for any submenus
- **Cards/Tiles**: Hover for any transforms (scale, shadow, background change)
- **Links**: Hover for underline animations, color changes
- **Social icons**: Hover for color inversions, scale effects

Save screenshots to temp folder:
```
/tmp/claude/cloning-{timestamp}/screenshots/
├── 01-viewport-top.png
├── 02-scroll-500.png
├── 03-scroll-1000.png
├── 04-nav-dropdown-open.png
├── 05-button-hover.png
├── 06-card-hover.png          ← NEW: Card hover states
├── 07-social-icon-hover.png   ← NEW: Social icons
└── ...
```

### 2.5 Capture Special Decorative Elements (Learned 2026-01-12)

Look for and screenshot these often-missed elements:
- **Coordinate tags** (e.g., "48.8532° N — 66.0385° W")
- **Corner text overlays** on images
- **Badge/label designs** (e.g., "Montreal Specialty Coffee Company")
- **Decorative dividers** or ornamental elements
- **Custom cursor designs**

### 2.5 (Optional) Stitch Screenshots into Full Page

For better results, stitch scroll screenshots into ONE full-page image.

```bash
python3 scripts/stitch_screenshots.py /tmp/screenshots/ /tmp/fullpage.png
```

**Why:** Gemini sees complete page layout at once, better understanding of visual hierarchy.

---

## Step 3: Animation Detection (Learned 2026-01-12 from escape.cafe)

⚠️ **CRITICAL: Screenshots alone CANNOT capture animations**

Premium sites use scroll-triggered animations that create the "magic" feel. Without identifying these, your clone will feel flat.

### 3.1 Identify Animation Library

Check for these in the page source or Network tab:

| Library | Detection Method | Common Use |
|---------|------------------|------------|
| **GSAP + ScrollTrigger** | `gsap.min.js`, `ScrollTrigger.min.js` | Premium e-commerce, agencies |
| **Framer Motion** | `framer-motion` in bundle | React sites, SaaS |
| **AOS (Animate On Scroll)** | `aos.js`, `data-aos` attributes | Simple reveal effects |
| **Lenis/Locomotive Scroll** | `lenis.js`, `locomotive-scroll` | Smooth scroll + parallax |
| **CSS Only** | `@keyframes` in stylesheets | Simple transitions |

**Real example:** escape.cafe uses **GSAP + ScrollTrigger** for all scroll animations.

### 3.2 Observe Animation Patterns

Scroll through the page slowly and note:

| Pattern | What to Capture | Implementation |
|---------|-----------------|----------------|
| **Staggered reveals** | Delay between elements (0.12-0.15s typical) | `stagger: 0.12` in GSAP |
| **Text line reveals** | Each line animates separately | Split text into spans, animate each |
| **Parallax images** | Images move slower than scroll | `scrub: true` ScrollTrigger |
| **Scale on scroll** | Elements grow/shrink with scroll | `scale` + ScrollTrigger |
| **Bounce-in icons** | Elastic/spring effect | `ease: "back.out(1.7)"` |

### 3.3 Extract Animation Timing Values

Use DevTools to capture these exact values:

```javascript
// Common timing functions to look for:
cubic-bezier(0.215, 0.61, 0.355, 1)  // "easeOutCubic" - premium feel
cubic-bezier(0.77, 0, 0.175, 1)     // "easeInOutQuart" - smooth
ease-out                             // Standard deceleration

// Common durations:
0.3s - 0.4s  // Micro-interactions (hovers)
0.5s - 0.8s  // Element reveals
1.0s - 1.2s  // Hero animations
```

### 3.4 Record or Note Animation Sequence

For complex scroll animations, consider:
- **Screen recording** the scroll behavior (GIF or video)
- **Noting trigger points** ("starts when top of element hits 80% viewport")
- **Documenting stagger order** (which elements animate first)

---

## Step 4: Extract Design Tokens

### 3.1 Inject Extraction Script (v2.0 Enhanced)

Use `mcp__claude-in-chrome__javascript_tool` to run the extraction script:
```
Read and execute: scripts/extract_design_tokens.js
```

**What it extracts:**
- Colors (including SVG fill/stroke)
- Gradients, fonts, spacing, shadows, border-radius
- Animations, transitions, @keyframes
- CSS custom properties (--variables)

### 4.2 Font Weight Extraction (CRITICAL - Learned 2026-01-12)

⚠️ **Extract ALL font weights, not just the primary ones**

Premium sites use multiple font weights for visual hierarchy. Missing weights = wrong visual feel.

**How to extract:**
1. Open Network tab → Filter by "font" or "woff"
2. Note ALL font files downloaded
3. Check for weights: 200 (thin), 300 (light), 350 (book), 400 (regular), 500 (medium), 700 (bold)

**Real example from escape.cafe:**
```
TWK Lausanne 200 (thin)     ← Easy to miss!
TWK Lausanne 300 (light)    ← Easy to miss!
TWK Lausanne 350 (book)     ← Easy to miss!
TWK Lausanne 400 (regular)
Garaje 700 (bold)
Molitor 400, 700
```

**Template for font extraction:**
```json
{
  "fonts": {
    "primary": {
      "family": "TWK Lausanne",
      "weights": [200, 300, 350, 400],
      "urls": ["https://...200.woff2", "https://...300.woff2", ...]
    },
    "heading": {
      "family": "Garaje",
      "weights": [700],
      "urls": ["https://...bold.woff2"]
    }
  }
}
```

### 3.2 Save Design Tokens
```
/tmp/claude/cloning-{timestamp}/design-tokens.json
```

---

## Step 4: Save HTML Structure

### 4.1 Get Full HTML
Use JavaScript to get complete HTML:
```javascript
document.documentElement.outerHTML
```

### 4.2 Clean HTML
Remove:
- Analytics scripts (Google Analytics, etc.)
- Tracking pixels
- Inline event handlers that reference external scripts

Preserve:
- Semantic structure
- Class names
- Data attributes
- Image src URLs (for hotlinking)

### 4.3 Save HTML File
Save to:
```
/tmp/claude/cloning-{timestamp}/source.html
```

---

## Step 5: Generate Clone with Gemini

See `references/gemini-api-config.md` for API credentials and detailed configuration.

### 5.1 Build the Prompt
Start with: `Build me an app with screens that look like this. Clone it 100%.`

Include: design tokens JSON, HTML structure, requirements (Next.js, Tailwind, responsive)

### 5.2 Send Multimodal Request
- Text prompt (design tokens + HTML + instructions)
- All screenshots as base64 inline_data

### 6.3 Parse and Save
Gemini returns code blocks → Parse and save to output folder structure.

---

## Step 8: Post-Generation Polish (Learned 2026-01-12 from escape.cafe)

⚠️ **CRITICAL: Gemini output is 65-70% complete. Manual polish is REQUIRED for 100% fidelity.**

The Gemini-generated code needs manual refinement in these areas:

### 7.1 Animation Implementation

Gemini often misses scroll-triggered animations. Add these manually:

```bash
# Install GSAP if site uses it
npm install gsap
```

**Common implementations needed:**

| Animation Type | GSAP Implementation |
|----------------|---------------------|
| Staggered reveal | `gsap.to(elements, { y: 0, opacity: 1, stagger: 0.12 })` |
| Parallax image | `gsap.to(img, { yPercent: -20, scrollTrigger: { scrub: 1 } })` |
| Text line reveal | Split into spans, animate with stagger |
| Bounce-in | `ease: "back.out(1.7)"` |

### 7.2 Hover State Polish

Verify and fix ALL hover states:

```css
/* Use exact cubic-bezier from original */
.btn {
  transition: all 0.6s cubic-bezier(0.215, 0.61, 0.355, 1);
}

/* Common hover patterns */
.card:hover { background-color: #D5D3D0; }
.social-icon:hover { transform: scale(1.1); }
.arrow-icon { transition: transform 0.3s; }
.group:hover .arrow-icon { transform: translateY(-3px); }
```

### 7.3 Visual Verification Loop

**MANDATORY: Test in browser after each polish phase**

1. Run dev server: `npm run dev`
2. Open in Chrome (not Arc)
3. Scroll through entire page
4. Test ALL hover states
5. Compare against original screenshots
6. Iterate until matching

### 7.4 Common Polish Tasks Checklist

```
□ Hero animations play on load
□ Scroll animations trigger correctly
□ All hover states match original colors
□ Button transitions feel smooth (not jarring)
□ Social icons have proper hover effects
□ "Back to top" button animates
□ Product cards have hover background change
□ Font weights render correctly (check thin/light)
□ Special decorative elements present (coordinates, badges)
□ Parallax effects working on images
```

---

## Error Handling

| Issue | Solution |
|-------|----------|
| Page requires login | Ask user to log in manually in Chrome, then retry |
| JavaScript SPA not loaded | Wait longer for hydration (10+ seconds) |
| CORS blocks stylesheets | Use computed styles fallback |
| Gemini timeout | Retry with exponential backoff |
| Too many screenshots | Batch into multiple API calls |

---

## Usage Examples

### Basic Clone
```
User: /cloning https://stripe.com
Claude: [Asks for output location and model]
Claude: [Captures, extracts, generates]
Claude: Done! Your cloned project is at ~/Desktop/cloned-sites/stripe/
        Run: cd ~/Desktop/cloned-sites/stripe && npm install && npm run dev
```

### Clone with Specific Path
```
User: Clone linear.app and save to my projects folder
Claude: [Uses ~/projects/linear-clone/]
```

---

## Scripts Reference

| Script | Purpose | Version |
|--------|---------|---------|
| `gemini_api.py` | Gemini API integration (send screenshots + get code) | v1.0 |
| `extract_design.py` | Python-based design token extraction | v1.0 |
| `clone_website.py` | Main orchestrator | v1.0 |
| `extract_design_tokens.js` | Browser-injectable design token extraction (enhanced) | **v3.0** |
| `stitch_screenshots.py` | Combine scroll screenshots into full-page image | v1.0 |
| `capture_hover_matrix.js` | **NEW:** Automated hover state capture | **v3.0** |
| `record_scroll.py` | **NEW:** Playwright video recording of scroll animations | **v3.0** |
| `detect_animations.js` | **NEW:** Animation library detection + scroll trigger mapping | **v3.0** |

### New v3.0 Scripts Usage

**1. Hover Matrix Capture**
```bash
# Inject via browser tools or Playwright
# Returns JSON with all hover state changes
```

**2. Scroll Video Recording**
```bash
python3 scripts/record_scroll.py https://example.com /tmp/scroll.webm --duration 10
# Records 10-second scroll video for Gemini
```

**3. Animation Detection**
```bash
# Inject via browser tools
# Returns: animation library, timing constants, scroll triggers
```

See `references/gemini-prompt-template-v3.md` for how to structure Gemini prompts with this data.

---

## Known Limitations & Expected Accuracy

### v3.0 Expected Accuracy (with new automated capture)

| Metric | v2.0 (Old) | v3.0 (New) | Improvement |
|--------|------------|------------|-------------|
| Animation accuracy | ~20% | ~85% | +65% |
| Hover state accuracy | ~40% | ~95% | +55% |
| Component structure | ~60% | ~90% | +30% |
| Font rendering | ~70% | ~98% | +28% |
| **Overall** | **65-70%** | **90-95%** | **+25%** |

### Remaining Limitations

- **Very long pages (>10,000px):** May need section-by-section generation
- **Complex 3D elements:** WebGL/Three.js not fully captured
- **Custom cursors:** Not automatically detected
- **Sound/Video:** Media playback not cloned

### Why v3.0 is Better

1. **Video recording** lets Gemini "see" scroll animations
2. **Hover matrix** captures exact CSS changes, not approximations
3. **Animation library detection** tells Gemini exactly which library to use
4. **Font manifest** ensures ALL font weights are included
5. **Timing constants** provide exact cubic-bezier values

See `references/gemini-prompt-template-v3.md` for the enhanced prompt structure.

---

## Lessons Learned (Case Studies)

### escape.cafe Clone (2026-01-12)

**Site characteristics:**
- Premium coffee e-commerce
- Heavy GSAP + ScrollTrigger animations
- Multiple custom fonts (Garaje, Molitor, TWK Lausanne)
- Parallax polaroid photos
- Coordinate tags (48.8532° N — 66.0385° W)

**What worked:**
- ✅ Pre-captured screenshots in `_cloning-artifacts/`
- ✅ Manual font URL extraction from source
- ✅ Manual GSAP implementation post-generation
- ✅ Visual verification loop in Chrome

**What was missed initially:**
- ❌ Animation library detection (had to identify GSAP manually)
- ❌ Hover state screenshots (couldn't match exact hover colors)
- ❌ Font weight 200, 300, 350 (only got 400 initially)
- ❌ Coordinate tag decorative element
- ❌ Animation timing values (cubic-bezier)

**Result:** Achieved ~95% fidelity after manual polish phase.

**Key takeaway:** The 8-step workflow (including Animation Detection and Post-Generation Polish) is essential for premium sites with scroll animations. With v3.0 automation, the polish step is minimized but still available for edge cases.
