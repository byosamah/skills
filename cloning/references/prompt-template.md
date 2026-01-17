# Cloning Prompt Template

This document contains the prompt template sent to Gemini for website cloning.

## The Magic Prompt

The prompt always starts with this exact phrase:

> **Build me an app with screens that look like this. You can hotlink images from the HTML. Clone it 100%.**

This instruction tells Gemini to:
1. Create an exact visual replica
2. Reuse images from the original site (hotlinking)
3. Aim for 100% fidelity

---

## Full Prompt Structure

```
Build me an app with screens that look like this. You can hotlink images from the HTML. Clone it 100%.

## Design System Extracted

The following design tokens were extracted from the original website:

### Colors
- rgb(0, 0, 0)
- rgb(255, 255, 255)
- rgb(59, 130, 246)
- [... more colors ...]

### Typography
Fonts: Inter, -apple-system, BlinkMacSystemFont, Segoe UI
Font Sizes: 16px, 14px, 24px, 32px, 12px, 48px

### Spacing & Layout
- 16px
- 24px
- 32px
- [... more spacing values ...]

### Visual Effects
Shadows:
- 0 1px 3px rgba(0,0,0,0.1)
- 0 10px 40px rgba(0,0,0,0.15)

Border Radius: 8px, 4px, 12px, 9999px

### Animations & Transitions
Animations: 5 found
Transitions: 23 found

### Raw CSS Rules (for reference)
```css
@keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
.button:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,0.15); }
/* ... more rules ... */
```

## Original HTML Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <title>Original Site</title>
    <!-- ... -->
</head>
<body>
    <header>
        <nav><!-- ... --></nav>
    </header>
    <main>
        <section class="hero"><!-- ... --></section>
        <section class="features"><!-- ... --></section>
    </main>
    <footer><!-- ... --></footer>
</body>
</html>
```

## Requirements

Generate a complete, production-ready Next.js application with:

1. **Framework**: Next.js 14+ with App Router
2. **Styling**: Tailwind CSS (configure custom colors/fonts from design tokens)
3. **Responsiveness**: Mobile-first, fully responsive
4. **Animations**: Implement all hover states, transitions, and animations
5. **Images**: Hotlink from original HTML src URLs
6. **Semantic HTML**: Use proper heading hierarchy, ARIA labels
7. **Components**: Break into reusable React components
8. **TypeScript**: Use TypeScript for all files

## Output Format

Provide the complete codebase with file paths. Format each file as:

```filepath:/path/to/file.tsx
// file content here
```

Include at minimum:
- package.json (with all dependencies)
- tailwind.config.ts (with custom theme from design tokens)
- next.config.js
- app/layout.tsx
- app/page.tsx
- app/globals.css
- All component files in app/components/

Make sure the clone is pixel-perfect and matches the original design exactly.
```

---

## Why This Works

### 1. Multimodal Input
Gemini receives:
- **Text**: The prompt above with design tokens and HTML
- **Images**: All screenshots of the original site

The combination gives Gemini both structural understanding (from HTML/CSS) and visual understanding (from screenshots).

### 2. Hotlinking Images
By telling Gemini to hotlink images, we avoid:
- Downloading/encoding images
- Storage concerns
- Broken image references

The cloned site uses the original image URLs directly.

### 3. Design Tokens for Accuracy
Extracted design tokens ensure:
- Exact color matching
- Correct typography
- Proper spacing
- Working animations

### 4. Clear Output Format
The `filepath:` format makes it easy to:
- Parse Gemini's response
- Create files in the correct locations
- Handle multiple files in one response

---

## Customization Options

You can modify the prompt for specific needs:

### Different Frameworks
```
1. **Framework**: React 18 with Vite (instead of Next.js)
2. **Styling**: CSS Modules (instead of Tailwind)
```

### Static Site
```
Generate a static HTML/CSS/JS website with no build step required.
Use vanilla JavaScript for interactivity.
```

### Component Library Only
```
Generate only the React components, not a full application.
Export components as a library that can be imported.
```

---

## Token Limits

Be aware of Gemini's context limits:
- **Max input tokens**: ~1M (with images)
- **Max output tokens**: 100K

For very large sites:
- Truncate HTML to first 50KB
- Limit CSS rules to 500
- Batch screenshots if > 20

The gemini_api.py script handles these limits automatically.
