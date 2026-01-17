/**
 * Hover State Matrix Capture Script (v3.0)
 *
 * Automatically captures ALL hover state changes on a webpage.
 *
 * Purpose: Static screenshots can't show hover effects.
 * This script captures the EXACT CSS differences when hovering,
 * giving Gemini precise values to implement.
 *
 * Usage: Run via Playwright or mcp__claude-in-chrome__javascript_tool
 *
 * What it captures:
 * - Background color changes
 * - Text color changes
 * - Transform effects (scale, translate, rotate)
 * - Box shadow additions/changes
 * - Border changes
 * - Opacity changes
 * - Transition timing functions
 *
 * Output: JSON object with hover state matrix
 */

(function() {
  /**
   * Get a unique CSS selector for an element
   * This helps Gemini know exactly which element to target
   */
  function getSelector(el) {
    if (el.id) return `#${el.id}`;
    if (el.className && typeof el.className === 'string') {
      const classes = el.className.trim().split(/\s+/).filter(c => c);
      if (classes.length > 0) {
        return `${el.tagName.toLowerCase()}.${classes[0]}`;
      }
    }
    return el.tagName.toLowerCase();
  }

  /**
   * Properties we care about for hover states
   * These are the most commonly changed properties on hover
   */
  const HOVER_PROPERTIES = [
    'backgroundColor',
    'color',
    'opacity',
    'transform',
    'scale',
    'boxShadow',
    'borderColor',
    'borderWidth',
    'textDecoration',
    'textDecorationColor',
    'outline',
    'outlineColor',
    'filter',
    'cursor',
    // These are read from computed style
    'transitionDuration',
    'transitionTimingFunction',
    'transitionProperty'
  ];

  /**
   * Compare two computed style objects and return differences
   */
  function computeStyleDiff(before, after) {
    const changes = {};

    HOVER_PROPERTIES.forEach(prop => {
      const beforeVal = before[prop];
      const afterVal = after[prop];

      // Only record if there's an actual change
      if (beforeVal !== afterVal) {
        changes[prop] = {
          from: beforeVal,
          to: afterVal
        };
      }
    });

    return changes;
  }

  /**
   * Check if an element is visible and interactive
   */
  function isInteractive(el) {
    const rect = el.getBoundingClientRect();
    const style = getComputedStyle(el);

    // Skip invisible elements
    if (rect.width === 0 || rect.height === 0) return false;
    if (style.display === 'none') return false;
    if (style.visibility === 'hidden') return false;
    if (parseFloat(style.opacity) === 0) return false;

    // Skip elements way off-screen
    if (rect.bottom < 0 || rect.top > window.innerHeight * 3) return false;

    return true;
  }

  /**
   * Get the transition info from an element
   */
  function getTransitionInfo(el) {
    const style = getComputedStyle(el);
    return {
      duration: style.transitionDuration,
      timing: style.transitionTimingFunction,
      property: style.transitionProperty
    };
  }

  // Find all potentially interactive elements
  const interactiveSelectors = [
    'a',                     // Links
    'button',                // Buttons
    '[role="button"]',       // ARIA buttons
    'input[type="submit"]',  // Submit buttons
    '.card',                 // Common card class
    '.btn',                  // Common button class
    '[data-hover]',          // Explicitly marked hover elements
    '.product-card',         // Product cards
    '.nav-link',             // Navigation links
    '.social-icon',          // Social icons
    '[class*="hover"]',      // Any class containing "hover"
    'li > a',                // Menu links
    '.menu-item',            // Menu items
    '[class*="card"]',       // Any card-like element
    '[class*="link"]',       // Any link-like element
  ];

  const elements = document.querySelectorAll(interactiveSelectors.join(', '));
  const hoverMatrix = [];
  const seen = new Set(); // Avoid duplicates

  elements.forEach(el => {
    // Skip if not visible/interactive
    if (!isInteractive(el)) return;

    // Skip duplicates
    const selector = getSelector(el);
    if (seen.has(selector)) return;
    seen.add(selector);

    // Get current (non-hover) styles
    const beforeStyles = {};
    const computedBefore = getComputedStyle(el);
    HOVER_PROPERTIES.forEach(prop => {
      beforeStyles[prop] = computedBefore[prop];
    });

    // Get transition info (even before hover)
    const transitionInfo = getTransitionInfo(el);

    // Check if element has :hover styles defined in CSS
    // We do this by looking at cssRules
    let hasHoverRule = false;
    let hoverStyles = {};

    try {
      Array.from(document.styleSheets).forEach(sheet => {
        try {
          Array.from(sheet.cssRules).forEach(rule => {
            if (rule.selectorText && rule.selectorText.includes(':hover')) {
              // Check if this rule matches our element
              const baseSelector = rule.selectorText.replace(':hover', '');
              try {
                if (el.matches(baseSelector)) {
                  hasHoverRule = true;
                  // Extract the hover styles from the rule
                  for (let i = 0; i < rule.style.length; i++) {
                    const prop = rule.style[i];
                    const camelCase = prop.replace(/-([a-z])/g, (g) => g[1].toUpperCase());
                    hoverStyles[camelCase] = rule.style.getPropertyValue(prop);
                  }
                }
              } catch (e) {
                // matches() can throw for complex selectors
              }
            }
          });
        } catch (e) {
          // CORS blocked stylesheet
        }
      });
    } catch (e) {
      // Error accessing stylesheets
    }

    // If we found hover styles, record them
    if (hasHoverRule && Object.keys(hoverStyles).length > 0) {
      const changes = {};

      Object.keys(hoverStyles).forEach(prop => {
        if (HOVER_PROPERTIES.includes(prop) && beforeStyles[prop] !== hoverStyles[prop]) {
          changes[prop] = {
            from: beforeStyles[prop],
            to: hoverStyles[prop]
          };
        }
      });

      if (Object.keys(changes).length > 0) {
        hoverMatrix.push({
          selector: selector,
          element: el.tagName.toLowerCase(),
          classes: el.className || '',
          changes: changes,
          transition: transitionInfo.duration !== '0s' ? {
            duration: transitionInfo.duration,
            timing: transitionInfo.timing,
            property: transitionInfo.property
          } : null
        });
      }
    }
  });

  // Also extract any :hover rules we might have missed
  const allHoverRules = [];
  try {
    Array.from(document.styleSheets).forEach(sheet => {
      try {
        Array.from(sheet.cssRules).forEach(rule => {
          if (rule.selectorText && rule.selectorText.includes(':hover')) {
            allHoverRules.push({
              selector: rule.selectorText,
              styles: rule.cssText
            });
          }
        });
      } catch (e) {
        // CORS blocked
      }
    });
  } catch (e) {
    // Error
  }

  return {
    hoverStates: hoverMatrix,
    totalInteractiveElements: elements.length,
    totalCaptured: hoverMatrix.length,
    allHoverRules: allHoverRules,
    // Summary for Gemini
    summary: {
      hasScaleEffects: hoverMatrix.some(h =>
        h.changes.transform && h.changes.transform.to.includes('scale')
      ),
      hasColorChanges: hoverMatrix.some(h =>
        h.changes.backgroundColor || h.changes.color
      ),
      hasShadowEffects: hoverMatrix.some(h => h.changes.boxShadow),
      commonTimingFunction: hoverMatrix[0]?.transition?.timing || 'ease',
      commonDuration: hoverMatrix[0]?.transition?.duration || '0.3s'
    }
  };
})();
