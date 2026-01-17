# Known Limitations (v2.0)

*Documented from visitors.now cloning test on 2026-01-12*

## Middle Section Problem

V2.0 testing revealed an accuracy pattern:

| Section | Accuracy | Status |
|---------|----------|--------|
| Hero | ~95% | ✅ Works well |
| Footer | ~95% | ✅ Works well |
| Middle sections | ~40% | ⚠️ Often missing |

**Root cause:** Single-pass generation loses details for pages > 5,000px tall. Gemini processes the entire page at once and tends to focus on the beginning and end.

## V3.0 Solution (Planned)

- Section-by-section generation
- Break page into 5-6 viewport-sized chunks
- Generate each section separately
- Combine into final output

## V2.0 Test Results vs V1.0

| Metric | V1.0 | V2.0 Expected | V2.0 Actual |
|--------|------|---------------|-------------|
| Overall | 40-50% | 75-85% | **65-70%** |
| Hero | ~45% | ~90% | **95%** ✅ |
| Middle | ~30% | ~70% | **~40%** ❌ |
| Footer | ~50% | ~85% | **95%** ✅ |

## Key V2.0 Improvements That Worked

1. **No HTML truncation** - Full structure preserved
2. **No CSS limits** - All rules extracted
3. **Enhanced design tokens** - Gradients, keyframes, CSS variables
4. **Playwright for screenshots** - Reliable disk-based capture

## What Still Needs Work (V3.0 Roadmap)

1. Section-by-section generation for long pages
2. Better 3D/WebGL component handling
3. Interactive element state capture
4. Animation timing preservation

## Complex Components

The skill detects but cannot fully replicate:
- Three.js / WebGL 3D graphics
- D3.js charts
- Canvas-based visualizations
- Map widgets (Mapbox, Leaflet, Google Maps)
- Lottie animations

These are flagged with TODO comments for manual implementation.
