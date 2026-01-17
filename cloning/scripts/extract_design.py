#!/usr/bin/env python3
"""
Design Token Extraction Script

Provides JavaScript snippets for extracting design tokens from websites.
These scripts are injected via claude-in-chrome's javascript_tool.

Usage:
    # Get the extraction script
    from extract_design import get_extraction_script
    script = get_extraction_script()

    # Then use with claude-in-chrome:
    # mcp__claude-in-chrome__javascript_tool(script=script)
"""


# =============================================================================
# Main Extraction Script
# =============================================================================

DESIGN_EXTRACTION_SCRIPT = """
(function extractDesignTokens() {
    const result = {
        // Colors
        colors: {
            text: new Set(),
            background: new Set(),
            border: new Set(),
            accent: new Set()
        },

        // Typography
        typography: {
            fonts: new Set(),
            sizes: new Set(),
            weights: new Set(),
            lineHeights: new Set(),
            letterSpacings: new Set()
        },

        // Spacing
        spacing: {
            margins: new Set(),
            paddings: new Set(),
            gaps: new Set()
        },

        // Visual Effects
        effects: {
            shadows: new Set(),
            borderRadius: new Set(),
            opacity: new Set(),
            blur: new Set()
        },

        // Animations
        animations: [],
        transitions: [],
        keyframes: [],

        // Raw CSS
        cssRules: [],

        // Meta
        meta: {
            viewportWidth: window.innerWidth,
            viewportHeight: window.innerHeight,
            pageWidth: document.body.scrollWidth,
            pageHeight: document.body.scrollHeight,
            title: document.title,
            url: window.location.href
        }
    };

    // Helper: Check if color is meaningful (not transparent/inherit)
    function isValidColor(color) {
        if (!color) return false;
        if (color === 'transparent') return false;
        if (color === 'inherit') return false;
        if (color === 'initial') return false;
        if (color === 'rgba(0, 0, 0, 0)') return false;
        if (color === 'currentcolor') return false;
        return true;
    }

    // Helper: Normalize spacing value
    function normalizeSpacing(value) {
        if (!value || value === '0px' || value === 'auto') return null;
        return value;
    }

    // =========================================================================
    // Extract from all elements
    // =========================================================================
    const allElements = document.querySelectorAll('*');
    console.log(`[Clone] Analyzing ${allElements.length} elements...`);

    allElements.forEach(el => {
        try {
            const s = getComputedStyle(el);

            // --- Colors ---
            if (isValidColor(s.color)) {
                result.colors.text.add(s.color);
            }
            if (isValidColor(s.backgroundColor)) {
                result.colors.background.add(s.backgroundColor);
            }
            ['borderTopColor', 'borderRightColor', 'borderBottomColor', 'borderLeftColor'].forEach(prop => {
                if (isValidColor(s[prop])) {
                    result.colors.border.add(s[prop]);
                }
            });
            if (isValidColor(s.outlineColor)) {
                result.colors.accent.add(s.outlineColor);
            }

            // --- Typography ---
            if (s.fontFamily) {
                result.typography.fonts.add(s.fontFamily.split(',')[0].trim().replace(/['"]/g, ''));
            }
            if (s.fontSize && s.fontSize !== '0px') {
                result.typography.sizes.add(s.fontSize);
            }
            if (s.fontWeight && s.fontWeight !== 'normal') {
                result.typography.weights.add(s.fontWeight);
            }
            if (s.lineHeight && s.lineHeight !== 'normal') {
                result.typography.lineHeights.add(s.lineHeight);
            }
            if (s.letterSpacing && s.letterSpacing !== 'normal') {
                result.typography.letterSpacings.add(s.letterSpacing);
            }

            // --- Spacing ---
            const margin = normalizeSpacing(s.margin);
            if (margin) result.spacing.margins.add(margin);

            const padding = normalizeSpacing(s.padding);
            if (padding) result.spacing.paddings.add(padding);

            const gap = normalizeSpacing(s.gap);
            if (gap) result.spacing.gaps.add(gap);

            // --- Effects ---
            if (s.boxShadow && s.boxShadow !== 'none') {
                result.effects.shadows.add(s.boxShadow);
            }
            if (s.borderRadius && s.borderRadius !== '0px') {
                result.effects.borderRadius.add(s.borderRadius);
            }
            if (s.opacity && s.opacity !== '1') {
                result.effects.opacity.add(s.opacity);
            }
            if (s.filter && s.filter !== 'none' && s.filter.includes('blur')) {
                result.effects.blur.add(s.filter);
            }

            // --- Animations ---
            if (s.animation && s.animation !== 'none') {
                result.animations.push({
                    element: el.tagName.toLowerCase(),
                    classes: el.className,
                    animation: s.animation,
                    animationName: s.animationName,
                    animationDuration: s.animationDuration,
                    animationTimingFunction: s.animationTimingFunction
                });
            }

            // --- Transitions ---
            if (s.transition && s.transition !== 'all 0s ease 0s' && s.transition !== 'none') {
                result.transitions.push({
                    element: el.tagName.toLowerCase(),
                    classes: el.className,
                    transition: s.transition,
                    transitionProperty: s.transitionProperty,
                    transitionDuration: s.transitionDuration,
                    transitionTimingFunction: s.transitionTimingFunction
                });
            }

        } catch (e) {
            // Skip elements that cause errors
        }
    });

    // =========================================================================
    // Extract from stylesheets
    // =========================================================================
    console.log(`[Clone] Extracting from ${document.styleSheets.length} stylesheets...`);

    Array.from(document.styleSheets).forEach(sheet => {
        try {
            if (!sheet.cssRules) return;

            Array.from(sheet.cssRules).forEach(rule => {
                try {
                    // Store raw rule
                    result.cssRules.push(rule.cssText);

                    // Extract keyframes
                    if (rule.type === CSSRule.KEYFRAMES_RULE) {
                        result.keyframes.push({
                            name: rule.name,
                            cssText: rule.cssText
                        });
                    }

                    // Look for :hover, :focus, :active rules
                    if (rule.selectorText && (
                        rule.selectorText.includes(':hover') ||
                        rule.selectorText.includes(':focus') ||
                        rule.selectorText.includes(':active')
                    )) {
                        // Already captured in cssRules
                    }

                } catch (e) {
                    // Skip problematic rules
                }
            });

        } catch (e) {
            // CORS blocked - can't access this stylesheet
            console.log('[Clone] Stylesheet blocked by CORS:', sheet.href);
        }
    });

    // =========================================================================
    // Convert Sets to Arrays and deduplicate
    // =========================================================================
    const finalResult = {
        colors: {
            text: [...result.colors.text].slice(0, 30),
            background: [...result.colors.background].slice(0, 30),
            border: [...result.colors.border].slice(0, 20),
            accent: [...result.colors.accent].slice(0, 10)
        },
        typography: {
            fonts: [...result.typography.fonts].slice(0, 10),
            sizes: [...result.typography.sizes].slice(0, 15),
            weights: [...result.typography.weights],
            lineHeights: [...result.typography.lineHeights].slice(0, 10),
            letterSpacings: [...result.typography.letterSpacings].slice(0, 5)
        },
        spacing: {
            margins: [...result.spacing.margins].slice(0, 20),
            paddings: [...result.spacing.paddings].slice(0, 20),
            gaps: [...result.spacing.gaps].slice(0, 10)
        },
        effects: {
            shadows: [...result.effects.shadows].slice(0, 10),
            borderRadius: [...result.effects.borderRadius].slice(0, 10),
            opacity: [...result.effects.opacity],
            blur: [...result.effects.blur]
        },
        animations: result.animations.slice(0, 20),
        transitions: result.transitions.slice(0, 30),
        keyframes: result.keyframes.slice(0, 20),
        cssRules: result.cssRules.slice(0, 500),  // Limit to prevent token overflow
        meta: result.meta
    };

    // Also create flattened versions for the API prompt
    finalResult.colors_flat = [
        ...finalResult.colors.text,
        ...finalResult.colors.background,
        ...finalResult.colors.border,
        ...finalResult.colors.accent
    ].filter((v, i, a) => a.indexOf(v) === i);

    finalResult.fonts_flat = finalResult.typography.fonts;
    finalResult.fontSizes_flat = finalResult.typography.sizes;
    finalResult.spacing_flat = [
        ...finalResult.spacing.margins,
        ...finalResult.spacing.paddings,
        ...finalResult.spacing.gaps
    ].filter((v, i, a) => a.indexOf(v) === i);

    finalResult.shadows_flat = finalResult.effects.shadows;
    finalResult.borderRadius_flat = finalResult.effects.borderRadius;

    console.log('[Clone] Extraction complete!');
    console.log(`  Colors: ${finalResult.colors_flat.length}`);
    console.log(`  Fonts: ${finalResult.fonts_flat.length}`);
    console.log(`  Animations: ${finalResult.animations.length}`);
    console.log(`  CSS Rules: ${finalResult.cssRules.length}`);

    return JSON.stringify(finalResult, null, 2);
})();
"""


# =============================================================================
# HTML Extraction Script
# =============================================================================

HTML_EXTRACTION_SCRIPT = """
(function extractHTML() {
    // Clone the document
    const html = document.documentElement.outerHTML;

    // Create a temporary element to clean it
    const parser = new DOMParser();
    const doc = parser.parseFromString(html, 'text/html');

    // Remove scripts that are tracking/analytics
    const scriptsToRemove = doc.querySelectorAll(
        'script[src*="analytics"], ' +
        'script[src*="gtag"], ' +
        'script[src*="tracking"], ' +
        'script[src*="pixel"], ' +
        'script[src*="hotjar"], ' +
        'script[src*="intercom"], ' +
        'script[src*="drift"], ' +
        'script[src*="hubspot"], ' +
        'noscript'
    );
    scriptsToRemove.forEach(s => s.remove());

    // Remove inline event handlers
    doc.querySelectorAll('*').forEach(el => {
        const attrs = el.attributes;
        for (let i = attrs.length - 1; i >= 0; i--) {
            const attr = attrs[i];
            if (attr.name.startsWith('on')) {
                el.removeAttribute(attr.name);
            }
        }
    });

    return doc.documentElement.outerHTML;
})();
"""


# =============================================================================
# Interactive Elements Detection Script
# =============================================================================

INTERACTIVE_ELEMENTS_SCRIPT = """
(function findInteractiveElements() {
    const elements = [];

    // Buttons
    document.querySelectorAll('button, [role="button"], .btn, .button').forEach((el, i) => {
        const rect = el.getBoundingClientRect();
        if (rect.width > 0 && rect.height > 0) {
            elements.push({
                type: 'button',
                id: el.id || `button-${i}`,
                text: el.textContent.trim().slice(0, 50),
                x: rect.x + rect.width / 2,
                y: rect.y + rect.height / 2,
                action: 'hover'
            });
        }
    });

    // Dropdowns and menus
    document.querySelectorAll(
        'select, ' +
        '[role="menu"], ' +
        '[role="listbox"], ' +
        '.dropdown, ' +
        '.menu-trigger, ' +
        '[data-dropdown], ' +
        '[aria-haspopup="true"], ' +
        '[aria-expanded]'
    ).forEach((el, i) => {
        const rect = el.getBoundingClientRect();
        if (rect.width > 0 && rect.height > 0) {
            elements.push({
                type: 'dropdown',
                id: el.id || `dropdown-${i}`,
                text: el.textContent.trim().slice(0, 50),
                x: rect.x + rect.width / 2,
                y: rect.y + rect.height / 2,
                action: 'click'
            });
        }
    });

    // Navigation items with submenus
    document.querySelectorAll('nav a, nav button, .nav-item').forEach((el, i) => {
        const rect = el.getBoundingClientRect();
        const hasSubmenu = el.querySelector('ul, .submenu') ||
                          el.closest('li')?.querySelector('ul');
        if (rect.width > 0 && rect.height > 0 && hasSubmenu) {
            elements.push({
                type: 'nav-submenu',
                id: el.id || `nav-${i}`,
                text: el.textContent.trim().slice(0, 50),
                x: rect.x + rect.width / 2,
                y: rect.y + rect.height / 2,
                action: 'hover'
            });
        }
    });

    // Cards with hover effects
    document.querySelectorAll('.card, [class*="card"], article').forEach((el, i) => {
        const style = getComputedStyle(el);
        const hasHoverTransition = style.transition && style.transition !== 'none';
        const rect = el.getBoundingClientRect();

        if (rect.width > 0 && rect.height > 0 && hasHoverTransition) {
            elements.push({
                type: 'card',
                id: el.id || `card-${i}`,
                text: (el.querySelector('h2, h3, h4')?.textContent || '').trim().slice(0, 50),
                x: rect.x + rect.width / 2,
                y: rect.y + rect.height / 2,
                action: 'hover'
            });
        }
    });

    // Limit to most important elements
    return JSON.stringify(elements.slice(0, 30), null, 2);
})();
"""


# =============================================================================
# Public API
# =============================================================================

def get_extraction_script():
    """Get the main design token extraction script."""
    return DESIGN_EXTRACTION_SCRIPT


def get_html_script():
    """Get the HTML extraction script."""
    return HTML_EXTRACTION_SCRIPT


def get_interactive_elements_script():
    """Get the interactive elements detection script."""
    return INTERACTIVE_ELEMENTS_SCRIPT


def get_all_scripts():
    """Get all extraction scripts as a dictionary."""
    return {
        "design_tokens": DESIGN_EXTRACTION_SCRIPT,
        "html": HTML_EXTRACTION_SCRIPT,
        "interactive_elements": INTERACTIVE_ELEMENTS_SCRIPT
    }


# =============================================================================
# CLI for Testing
# =============================================================================

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        script_type = sys.argv[1]
        scripts = get_all_scripts()

        if script_type in scripts:
            print(scripts[script_type])
        else:
            print(f"Unknown script type: {script_type}")
            print(f"Available: {', '.join(scripts.keys())}")
            sys.exit(1)
    else:
        print("Design Token Extraction Scripts")
        print("================================")
        print()
        print("Available scripts:")
        print("  design_tokens       - Extract colors, fonts, animations, etc.")
        print("  html                - Extract cleaned HTML structure")
        print("  interactive_elements - Find buttons, dropdowns, menus")
        print()
        print("Usage: python extract_design.py <script_type>")
