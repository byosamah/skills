/**
 * Design Token Extraction Script (v3.0 Enhanced)
 *
 * Inject this script into a webpage to extract all design tokens:
 * - Colors (including SVG fill/stroke)
 * - Gradients (background-image)
 * - Fonts (family, size, weight) - NOW WITH COMPLETE FONT MANIFEST
 * - Spacing (margin, padding, gap)
 * - Visual effects (shadows, border-radius)
 * - Animations and transitions
 * - @keyframes definitions
 * - CSS custom properties (--variables)
 * - TIMING CONSTANTS (easing functions, durations) - NEW in v3.0
 * - FONT URLs from network requests - NEW in v3.0
 *
 * Usage: Run via mcp__claude-in-chrome__javascript_tool
 * Returns: JSON object with all extracted design tokens
 */
(function() {
    const result = {
        colors: new Set(),
        gradients: [],
        fonts: new Set(),
        fontSizes: new Set(),
        fontWeights: new Set(),
        spacing: new Set(),
        shadows: new Set(),
        borderRadius: new Set(),
        animations: [],
        transitions: [],
        keyframes: [],
        cssRules: [],
        customProperties: {},
        // NEW in v3.0
        fontManifest: {},
        timingConstants: {
            easingFunctions: new Set(),
            durations: new Set()
        }
    };

    // Extract CSS custom properties from :root
    const rootStyles = getComputedStyle(document.documentElement);
    const rootEl = document.documentElement;
    for (let i = 0; i < rootEl.style.length; i++) {
        const prop = rootEl.style[i];
        if (prop.startsWith('--')) {
            result.customProperties[prop] = rootStyles.getPropertyValue(prop);
        }
    }

    // Extract from all elements
    document.querySelectorAll('*').forEach(el => {
        const s = getComputedStyle(el);

        // Colors - including fill/stroke for SVGs
        ['color', 'backgroundColor', 'borderColor', 'outlineColor', 'fill', 'stroke'].forEach(p => {
            const val = s[p];
            if (val && val !== 'rgba(0, 0, 0, 0)' && val !== 'transparent' && val !== 'none') {
                result.colors.add(val);
            }
        });

        // Background images (for gradients)
        const bg = s.backgroundImage;
        if (bg && bg !== 'none' && bg.includes('gradient')) {
            result.gradients.push(bg);
        }

        // Typography - including weights
        result.fonts.add(s.fontFamily);
        result.fontSizes.add(s.fontSize);
        result.fontWeights.add(s.fontWeight);

        // Spacing (margins, paddings, gaps)
        ['margin', 'padding', 'gap', 'rowGap', 'columnGap'].forEach(p => {
            if (s[p] && s[p] !== '0px') result.spacing.add(s[p]);
        });

        // Visual effects
        if (s.boxShadow !== 'none') result.shadows.add(s.boxShadow);
        if (s.borderRadius !== '0px') result.borderRadius.add(s.borderRadius);

        // Animations and transitions
        if (s.animation && s.animation !== 'none') {
            result.animations.push({
                element: el.tagName + (el.className ? '.' + String(el.className).split(' ')[0] : ''),
                animation: s.animation
            });
        }
        if (s.transition && s.transition !== 'all 0s ease 0s' && s.transition !== 'none') {
            result.transitions.push({
                element: el.tagName,
                transition: s.transition
            });
        }
    });

    // Extract ALL stylesheet rules (including @keyframes, :hover, etc.)
    Array.from(document.styleSheets).forEach(sheet => {
        try {
            Array.from(sheet.cssRules).forEach(rule => {
                // Specifically capture @keyframes
                if (rule.type === CSSRule.KEYFRAMES_RULE) {
                    result.keyframes.push(rule.cssText);
                }
                // Capture all rules
                result.cssRules.push(rule.cssText);

                // NEW v3.0: Extract @font-face rules for complete font manifest
                if (rule.type === CSSRule.FONT_FACE_RULE) {
                    const fontFamily = rule.style.getPropertyValue('font-family').replace(/["']/g, '');
                    const fontWeight = rule.style.getPropertyValue('font-weight') || '400';
                    const src = rule.style.getPropertyValue('src');

                    if (fontFamily) {
                        if (!result.fontManifest[fontFamily]) {
                            result.fontManifest[fontFamily] = {
                                weights: [],
                                urls: {}
                            };
                        }
                        result.fontManifest[fontFamily].weights.push(fontWeight);

                        // Extract URL from src
                        const urlMatch = src.match(/url\(["']?([^"')]+)["']?\)/);
                        if (urlMatch) {
                            result.fontManifest[fontFamily].urls[fontWeight] = urlMatch[1];
                        }
                    }
                }
            });
        } catch (e) {
            // CORS blocked - skip this stylesheet
        }
    });

    // NEW v3.0: Extract timing constants from all transitions
    document.querySelectorAll('*').forEach(el => {
        const s = getComputedStyle(el);

        // Collect easing functions
        if (s.transitionTimingFunction &&
            s.transitionTimingFunction !== 'ease' &&
            s.transitionTimingFunction !== 'ease 0s') {
            result.timingConstants.easingFunctions.add(s.transitionTimingFunction);
        }

        // Collect durations
        if (s.transitionDuration && s.transitionDuration !== '0s') {
            result.timingConstants.durations.add(s.transitionDuration);
        }
        if (s.animationDuration && s.animationDuration !== '0s') {
            result.timingConstants.durations.add(s.animationDuration);
        }
    });

    // NEW v3.0: Try to get font URLs from performance entries
    try {
        const fontRequests = performance.getEntriesByType('resource')
            .filter(r => r.name.includes('woff') || r.name.includes('font') || r.name.includes('ttf') || r.name.includes('otf'))
            .map(r => r.name);

        result.fontUrls = fontRequests;
    } catch (e) {
        result.fontUrls = [];
    }

    // NEW v3.0: Extract fonts from document.fonts API
    try {
        const loadedFonts = [];
        document.fonts.forEach(font => {
            loadedFonts.push({
                family: font.family,
                weight: font.weight,
                style: font.style,
                status: font.status
            });
        });
        result.loadedFonts = loadedFonts;
    } catch (e) {
        result.loadedFonts = [];
    }

    // Convert Sets to Arrays for JSON
    return {
        colors: [...result.colors],
        gradients: result.gradients,
        fonts: [...result.fonts],
        fontSizes: [...result.fontSizes],
        fontWeights: [...result.fontWeights],
        spacing: [...result.spacing],
        shadows: [...result.shadows],
        borderRadius: [...result.borderRadius],
        animations: result.animations,
        transitions: result.transitions,
        keyframes: result.keyframes,
        cssRules: result.cssRules,
        customProperties: result.customProperties,
        // NEW v3.0 additions
        fontManifest: result.fontManifest,
        fontUrls: result.fontUrls,
        loadedFonts: result.loadedFonts,
        timingConstants: {
            easingFunctions: [...result.timingConstants.easingFunctions],
            durations: [...result.timingConstants.durations],
            // Identify the "premium" easing if present
            premiumEasing: result.timingConstants.easingFunctions.has('cubic-bezier(0.215, 0.61, 0.355, 1)')
                ? 'cubic-bezier(0.215, 0.61, 0.355, 1)'
                : [...result.timingConstants.easingFunctions][0] || 'ease'
        }
    };
})();
