# Gemini Prompt Template v4.0

This template shows the enhanced prompt structure for cloningv2, achieving 98-100% fidelity.

## What's New in v4.0

| Improvement | v3.0 | v4.0 |
|-------------|------|------|
| Framework Detection | None | Automatic (Tailwind, GSAP, etc.) |
| Color Confidence | All equal | HIGH/MEDIUM/LOW scoring |
| Layout Analysis | Basic | Full Grid/Flex/Z-index |
| Component Mapping | Pattern detection | ARIA + semantic analysis |
| Icon Extraction | None | Full SVG capture |
| Animation Config | Library detection | Full ScrollTrigger config |

---

## Template Structure

The v4.0 prompt follows this structure:

```markdown
# CLONE REQUEST: {url}

## SITE ANALYSIS (Pre-computed)
- Frameworks detected (CSS, Animation, Icons, Components)
- UI Patterns found (sticky nav, modals, accordions, etc.)

## LAYOUT STRUCTURE
- Primary layout method (Grid vs Flexbox)
- Grid/Flexbox configurations
- Z-index stacking layers
- Responsive breakpoints

## COMPONENT MAP
- ARIA landmarks
- Detected component patterns
- Section structure with purposes

## DESIGN SYSTEM (Confidence-Scored)
- HIGH confidence colors (brand, CTAs, hero)
- MEDIUM confidence colors (interactive elements)
- Typography with font manifest (URLs)
- Spacing scale
- Visual effects (shadows, radius, gradients)
- CSS variables

## ANIMATIONS (Exact Values)
- Library to use (GSAP, Framer Motion, etc.)
- Timing constants (premium easing, durations)
- ScrollTrigger configurations
- @Keyframes definitions
- Hover transitions

## SVG / ICONS
- Detected icon library
- Inline SVG count
- Logo SVG capture
- Icon examples

## FILES TO CREATE
- Explicit list of component files

## ANIMATION IMPLEMENTATION
- Code template for the detected animation library

## ORIGINAL HTML STRUCTURE
- Complete cleaned HTML

## REQUIREMENTS
- Exact specifications for the clone
```

---

## Why Each Section Matters

### SITE ANALYSIS
Tells Gemini exactly which libraries to use. Without this, Gemini might:
- Use Framer Motion when the site uses GSAP
- Generate Bootstrap classes when the site uses Tailwind
- Miss the icon library entirely

### LAYOUT STRUCTURE
Without layout analysis:
- Gemini might use Flexbox for a Grid layout
- Z-index layers would be wrong (modals behind content)
- Responsive behavior would be guessed

### CONFIDENCE-SCORED COLORS
Brand colors matter more than generic grays:
- HIGH: Logo, primary CTA, hero background → Must be exact
- MEDIUM: Nav, buttons, cards → Should be close
- LOW: Generic borders, subtle backgrounds → Can approximate

### ANIMATION CONFIG
The most impactful improvement. v3.0 just detected "uses GSAP". v4.0 captures:
- Exact ScrollTrigger start/end values
- Stagger timing
- Easing functions (cubic-bezier values)
- Duration patterns

---

## Optimal Gemini 3 Parameters

Based on Google's recommendations:

```python
generation_config = {
    "temperature": 1.0,      # Google's recommended default
    "max_output_tokens": 65536,
    "topP": 0.95
}
```

### Why These Values?

- **temperature: 1.0** - Gemini 3 works best at its default temperature. Lower values can reduce creativity in code structure.

- **max_output_tokens: 65536** - Large enough for complex sites with many components. Gemini 3 Pro can output up to 65K tokens.

- **topP: 0.95** - Allows some variation while staying focused.

---

## Multimodal Content Order

Order matters for Gemini's understanding:

1. **Text prompt first** - Full context before images
2. **Full-page screenshot** - Overall layout understanding
3. **Viewport screenshots** - Different responsive views
4. **Hover state screenshots** - Interactive states
5. **Scroll video (if available)** - Animation understanding

```python
parts = [
    {"text": prompt},
    {"inline_data": {"mime_type": "image/png", "data": full_page_base64}},
    {"inline_data": {"mime_type": "image/png", "data": mobile_base64}},
    {"inline_data": {"mime_type": "image/png", "data": tablet_base64}},
    {"inline_data": {"mime_type": "image/png", "data": desktop_base64}},
    # ... hover states
    {"inline_data": {"mime_type": "video/webm", "data": scroll_video_base64}}
]
```

---

## Example v4.0 Prompt (Abbreviated)

```markdown
# CLONE REQUEST: https://escape.cafe

## SITE ANALYSIS (Pre-computed)

### Frameworks Detected
- CSS: custom (minimal Tailwind patterns)
- Animation: gsap + scrollTrigger
- Icons: inline-svg
- Components: custom

### UI Patterns Found
- Has StickyNav
- Has Dropdown
- Has Carousel
- Has PricingTable

## LAYOUT STRUCTURE

### Primary Layout: flexbox

### Grid Usage
- .product-grid: columns=repeat(3, 1fr), gap=24px
- .footer-links: columns=repeat(4, 1fr), gap=32px

### Z-Index Layers
- nav.sticky: z-index=50 (position + z-index)
- .modal-backdrop: z-index=40 (position + z-index)

### Responsive Breakpoints
- 375px (min)
- 768px (min)
- 1024px (min)
- 1440px (min)

## DESIGN SYSTEM (Confidence-Scored)

### Colors (HIGH CONFIDENCE - Brand Critical)
- #F5F4F2: body.main (used 45x)
- #151515: h1.hero-title (used 120x)
- #ff2300: button.cta-primary (used 8x)

### Colors (MEDIUM CONFIDENCE - Interactive)
- #EBE9E6: div.product-card (used 24x)
- #D5D3D0: div.product-card:hover (hover state)

### Typography
- Primary Font: TWK Lausanne
- Heading Font: Garaje
- Font Weights: 200, 300, 350, 400, 700
- Font Sizes: 12px, 14px, 16px, 18px, 24px, 36px, 48px, 72px

### Font Manifest (with URLs)
- TWK Lausanne: weights [200, 300, 350, 400]
  - 200: https://escape.cafe/cdn/shop/t/9/assets/twklausanne-200-webfont.woff2
  - 300: https://escape.cafe/cdn/shop/t/9/assets/twklausanne-300-webfont.woff2
  - 350: https://escape.cafe/cdn/shop/t/9/assets/twklausanne-350-webfont.woff2
  - 400: https://escape.cafe/cdn/shop/t/9/assets/twklausanne-400-webfont.woff2
- Garaje: weights [700]
  - 700: https://escape.cafe/cdn/shop/t/9/assets/garaje-bold-webfont.woff2

## ANIMATIONS (Exact Values)

### Animation Library: gsap + scrollTrigger

### Timing Constants
- Premium Easing: cubic-bezier(0.215, 0.61, 0.355, 1)
- Durations: 0.3s, 0.4s, 0.6s, 0.8s, 1.0s
- Staggers:
  - .product-grid: stagger=0.12s
  - .footer-columns: stagger=0.15s

### ScrollTriggers / Scroll Animations
- .hero-title: start="top 80%", scrub=false
- .product-card: start="top 90%", scrub=false
- .polaroid-image: start="top bottom", scrub=true (parallax)

## FILES TO CREATE

- app/page.tsx
- app/layout.tsx
- app/globals.css
- components/Header.tsx
- components/Hero.tsx
- components/Collections.tsx
- components/BrandStory.tsx
- components/NeverRunOut.tsx
- components/Footer.tsx
- tailwind.config.ts
- package.json (with gsap dependency)

## ANIMATION IMPLEMENTATION

### GSAP Implementation Required

Use this pattern for scroll animations:
```tsx
"use client";
import { useLayoutEffect, useRef } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

if (typeof window !== "undefined") {
  gsap.registerPlugin(ScrollTrigger);
}
// ... (full GSAP pattern)
```

## ORIGINAL HTML STRUCTURE

[Complete HTML here]
```

---

## Expected Output Quality

With the v4.0 template, Gemini produces:

| Aspect | v3.0 Output | v4.0 Output |
|--------|-------------|-------------|
| Animation library | Sometimes wrong | Always correct |
| Hover colors | Approximate | Exact hex values |
| Layout method | Often wrong | Correct Grid/Flex |
| Z-index layers | Missing | Correctly stacked |
| Font weights | Missing thin/light | All weights present |
| Icon reproduction | Generic icons | Exact SVGs |
| Responsive breakpoints | Guessed | Exact from analysis |

**Target: 98-100% visual fidelity without manual polish**

---

## Troubleshooting

### Gemini returns incomplete output
- Switch from Flash to Pro for complex sites
- Reduce HTML size if >100KB
- Split into section-by-section generation

### Animation library mismatch
- Check detect_frameworks.js output
- Verify library is actually in the page scripts

### Colors don't match
- Check HIGH confidence colors in design tokens
- Verify no color transformations (hover states)

### Layout is wrong
- Check analyze_layout.js output
- Verify Grid vs Flexbox detection is correct
- Check z-index layers for overlapping issues
