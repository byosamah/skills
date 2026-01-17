# Gemini Prompt Template v3.0

This template shows exactly how to structure prompts for Gemini when cloning websites.

## Why This Template Matters

The quality of Gemini's output depends heavily on how we structure the prompt:
- **Context-first**: Gemini needs to understand WHAT animation library to use
- **Specificity**: Exact CSS values produce exact results
- **Structure**: Clear component boundaries prevent merged code

---

## Template Structure

```
=== SYSTEM CONTEXT ===
You are cloning a website with 100% visual fidelity.
Generate production-ready Next.js + Tailwind CSS code.

=== FILES TO CREATE ===
[List all expected output files]

=== ANIMATION LIBRARY ===
[Specify exactly which library to use]

=== TIMING CONSTANTS ===
[Provide exact easing and duration values]

=== HOVER STATES ===
[Include complete hover matrix]

=== SCROLL TRIGGERS ===
[When each animation fires]

=== FONT MANIFEST ===
[All fonts with weights and URLs]

=== DESIGN TOKENS ===
[Colors, spacing, shadows]

=== HTML STRUCTURE ===
[Cleaned HTML source]

=== VISUAL CONTEXT ===
[Screenshots attached as images]
[Video attached if available]
```

---

## Full Prompt Example

```markdown
# CLONE REQUEST: escape.cafe

You are cloning a website with 100% visual fidelity.
Generate complete, production-ready Next.js 14 + Tailwind CSS code.

## FILES TO CREATE

Create these SEPARATE component files (do NOT combine):
- app/page.tsx (main page, imports components)
- app/layout.tsx (root layout with fonts)
- app/globals.css (global styles, @font-face, animations)
- components/Header.tsx
- components/Hero.tsx
- components/Collections.tsx
- components/BrandStory.tsx
- components/NeverRunOut.tsx
- components/Footer.tsx
- tailwind.config.ts (custom colors, fonts)

## ANIMATION LIBRARY

This site uses: **GSAP v3.12.5 + ScrollTrigger**

CRITICAL INSTRUCTIONS:
- Use GSAP for ALL scroll animations
- Do NOT use Framer Motion
- Do NOT use CSS-only animations for scroll effects
- Install: npm install gsap

Implementation pattern:
```tsx
"use client";
import { useLayoutEffect, useRef } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

if (typeof window !== "undefined") {
  gsap.registerPlugin(ScrollTrigger);
}

export default function Component() {
  const ref = useRef(null);

  useLayoutEffect(() => {
    const ctx = gsap.context(() => {
      gsap.from(".animate-element", {
        y: 50,
        opacity: 0,
        duration: 0.6,
        stagger: 0.12,
        ease: "power2.out",
        scrollTrigger: {
          trigger: ref.current,
          start: "top 80%",
          toggleActions: "play none none none"
        }
      });
    });
    return () => ctx.revert();
  }, []);

  return <div ref={ref}>...</div>;
}
```

## TIMING CONSTANTS

Use these EXACT values throughout:
- Premium easing: cubic-bezier(0.215, 0.61, 0.355, 1)
- Stagger delay: 0.12s
- Hover transition: 0.3s - 0.4s
- Reveal animation: 0.6s - 0.8s
- Hero animation: 1.0s

Common Tailwind equivalents:
- duration-300 (0.3s)
- duration-500 (0.5s)
- ease-[cubic-bezier(0.215,0.61,0.355,1)]

## HOVER STATES

Implement these EXACT hover changes:

### Product Cards (.product-card)
- Background: #EBE9E6 → #D5D3D0
- Transition: 0.4s cubic-bezier(0.215, 0.61, 0.355, 1)

### Buttons (.btn)
- Background: transparent → #151515
- Color: #151515 → #ffffff
- Transition: 0.6s cubic-bezier(0.215, 0.61, 0.355, 1)

### Social Icons (.social-icon)
- Transform: none → scale(1.1)
- Background: transparent → white (on dark bg)
- Color: white → #151515 (on dark bg)
- Transition: 0.4s cubic-bezier(0.215, 0.61, 0.355, 1)

### Navigation Links (.nav-link)
- Underline animation: width 0 → 100%
- Transition: 0.3s cubic-bezier(0.215, 0.61, 0.355, 1)

### Arrow Icons (.arrow-icon)
- Transform: none → translateY(-3px)
- Transition: 0.3s cubic-bezier(0.215, 0.61, 0.355, 1)

## SCROLL TRIGGERS

### Hero Section
- Title lines: stagger in from bottom (y: 100 → 0)
- Badge: slide in from left (x: -30 → 0)
- Shop button: fade in (opacity: 0 → 1)
- Trigger: on page load (no scroll trigger)

### Product Cards
- Cards: stagger in from bottom (y: 40 → 0)
- Trigger: top 90%
- Stagger: 0.15s

### Brand Story Section
- Polaroid photos: parallax effect (yPercent with scrub)
- Text: reveal on scroll
- Trigger: top 80%

### Footer
- Columns: stagger in (y: 30 → 0)
- Social icons: bounce in with ease: "back.out(1.7)"
- Trigger: top 90%

## FONT MANIFEST

### Primary Font: TWK Lausanne
Weights: 200, 300, 350, 400
```css
@font-face {
  font-family: 'TWK Lausanne';
  src: url('https://escape.cafe/cdn/shop/t/9/assets/twklausanne-200-webfont.woff2') format('woff2');
  font-weight: 200;
  font-display: swap;
}
/* Repeat for 300, 350, 400 */
```

### Heading Font: Garaje
Weights: 700
```css
@font-face {
  font-family: 'Garaje';
  src: url('https://escape.cafe/cdn/shop/t/9/assets/garaje-bold-webfont.woff2') format('woff2');
  font-weight: 700;
  font-display: swap;
}
```

### Accent Font: Molitor
Weights: 400, 700
```css
@font-face {
  font-family: 'Molitor';
  src: url('https://escape.cafe/cdn/shop/t/9/assets/molitor-displayregular-webfont.woff2') format('woff2');
  font-weight: 400;
  font-display: swap;
}
```

Tailwind config:
```ts
fontFamily: {
  garaje: ['Garaje', 'sans-serif'],
  molitor: ['Molitor', 'sans-serif'],
  lausanne: ['TWK Lausanne', 'sans-serif'],
}
```

## DESIGN TOKENS

### Colors
- Background: #F5F4F2 (warm white)
- Background alt: #EBE9E6 (light grey)
- Text: #151515 (near black)
- Accent: #ff2300 (red, sparingly)
- Card hover: #D5D3D0

### Spacing
- Page padding: 52px (desktop), 20px (mobile)
- Section gaps: 80px - 120px
- Card padding: 20px - 24px

### Border Radius
- Buttons: 0 (sharp)
- Cards: 0 (sharp)
- Images: 0 (sharp)

## HTML STRUCTURE

[Attach cleaned HTML here - remove scripts, tracking, inline handlers]

## VISUAL CONTEXT

[Attach screenshots as images]
[If video available, note: "Watch attached video for scroll animations"]
```

---

## How to Send to Gemini API

```python
import google.generativeai as genai
import base64
from pathlib import Path

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-3-pro-preview")

# Load all context files
prompt = Path("prompt.md").read_text()
screenshots = [Path(f).read_bytes() for f in glob("screenshots/*.png")]

# Build multimodal content
content = [prompt]
for i, img in enumerate(screenshots):
    content.append({
        "mime_type": "image/png",
        "data": base64.b64encode(img).decode()
    })

# Add video if available
if Path("scroll-recording.webm").exists():
    video = Path("scroll-recording.webm").read_bytes()
    content.append({
        "mime_type": "video/webm",
        "data": base64.b64encode(video).decode()
    })

# Generate
response = model.generate_content(
    content,
    generation_config={
        "temperature": 0.2,
        "max_output_tokens": 65536
    }
)
```

---

## Expected Output Quality

With this complete template, Gemini should produce:

| Aspect | Without Template | With v3.0 Template |
|--------|------------------|-------------------|
| Animation library | Random (CSS/Framer) | Correct (GSAP) |
| Hover colors | Approximate | Exact hex values |
| Timing functions | Generic ease | Exact cubic-bezier |
| Font weights | Missing thin/light | All weights present |
| Component structure | Merged files | Separate components |
| Scroll triggers | Missing | Correctly positioned |

**Target: 90-95% visual fidelity without manual polish**
