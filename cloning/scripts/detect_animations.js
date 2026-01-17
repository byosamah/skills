/**
 * Animation Library Detection & Scroll Trigger Mapping (v3.0)
 *
 * Purpose: Identify which animation library the site uses and map
 * when/how scroll animations trigger.
 *
 * This gives Gemini the exact context needed to implement animations
 * using the CORRECT library (not generic CSS).
 *
 * Detects:
 * - GSAP (GreenSock Animation Platform) + ScrollTrigger
 * - Framer Motion (React animation library)
 * - AOS (Animate On Scroll)
 * - Lenis / Locomotive Scroll (smooth scroll libraries)
 * - CSS-only animations
 *
 * Also maps:
 * - Scroll trigger points (when animations fire)
 * - Stagger patterns (which elements animate in sequence)
 * - Animation types (fade, slide, scale, etc.)
 */

(function() {
  const result = {
    libraries: {},
    scrollTriggers: [],
    animatedElements: [],
    timingConstants: {},
    recommendations: []
  };

  // ============================================
  // 1. ANIMATION LIBRARY DETECTION
  // ============================================

  // Check for GSAP
  if (typeof window.gsap !== 'undefined') {
    result.libraries.gsap = {
      detected: true,
      version: window.gsap.version || 'unknown',
      plugins: []
    };

    // Check for common GSAP plugins
    if (window.ScrollTrigger) {
      result.libraries.gsap.plugins.push('ScrollTrigger');
    }
    if (window.ScrollSmoother) {
      result.libraries.gsap.plugins.push('ScrollSmoother');
    }
    if (window.SplitText) {
      result.libraries.gsap.plugins.push('SplitText');
    }
    if (window.Flip) {
      result.libraries.gsap.plugins.push('Flip');
    }

    result.recommendations.push(
      'Use GSAP with ScrollTrigger for scroll animations. ' +
      'npm install gsap'
    );
  }

  // Check for Framer Motion (React)
  if (window.__FRAMER_MOTION__ || document.querySelector('[data-framer-component-type]')) {
    result.libraries.framerMotion = {
      detected: true,
      version: 'detected (version not exposed)'
    };
    result.recommendations.push(
      'Use Framer Motion for animations. ' +
      'npm install framer-motion'
    );
  }

  // Check for AOS (Animate On Scroll)
  if (typeof window.AOS !== 'undefined' || document.querySelector('[data-aos]')) {
    result.libraries.aos = {
      detected: true,
      attributesFound: document.querySelectorAll('[data-aos]').length
    };
    result.recommendations.push(
      'Use AOS for scroll animations. ' +
      'npm install aos'
    );
  }

  // Check for Lenis (smooth scroll)
  if (typeof window.Lenis !== 'undefined') {
    result.libraries.lenis = {
      detected: true
    };
    result.recommendations.push(
      'Use Lenis for smooth scrolling. ' +
      'npm install @studio-freight/lenis'
    );
  }

  // Check for Locomotive Scroll
  if (typeof window.LocomotiveScroll !== 'undefined') {
    result.libraries.locomotiveScroll = {
      detected: true
    };
    result.recommendations.push(
      'Use Locomotive Scroll for smooth scrolling + parallax. ' +
      'npm install locomotive-scroll'
    );
  }

  // Check for anime.js
  if (typeof window.anime !== 'undefined') {
    result.libraries.animejs = {
      detected: true,
      version: window.anime.version || 'unknown'
    };
    result.recommendations.push(
      'Use anime.js for animations. ' +
      'npm install animejs'
    );
  }

  // Check for Motion One
  if (typeof window.Motion !== 'undefined') {
    result.libraries.motionOne = {
      detected: true
    };
    result.recommendations.push(
      'Use Motion One for animations. ' +
      'npm install motion'
    );
  }

  // If no library detected, it's probably CSS-only
  if (Object.keys(result.libraries).length === 0) {
    result.libraries.cssOnly = {
      detected: true
    };
    result.recommendations.push(
      'Site uses CSS-only animations. Implement with Tailwind CSS classes + @keyframes.'
    );
  }

  // ============================================
  // 2. SCROLL TRIGGER MAPPING
  // ============================================

  // Find elements that look animated (common patterns)
  const animatedSelectors = [
    '[data-animate]',
    '[data-aos]',
    '[data-scroll]',
    '[data-inview]',
    '.animate-on-scroll',
    '.fade-in',
    '.slide-up',
    '.reveal',
    // Common class patterns for animated elements
    '[class*="animate"]',
    '[class*="reveal"]',
    '[class*="fade"]',
  ];

  const animatedEls = document.querySelectorAll(animatedSelectors.join(', '));

  animatedEls.forEach(el => {
    const rect = el.getBoundingClientRect();
    const style = getComputedStyle(el);

    result.animatedElements.push({
      selector: getSelector(el),
      classes: el.className,
      dataAttributes: getDataAttributes(el),
      position: {
        top: rect.top + window.scrollY,
        viewportTrigger: estimateTriggerPoint(rect)
      },
      currentAnimation: style.animation !== 'none' ? style.animation : null,
      currentTransform: style.transform !== 'none' ? style.transform : null,
      currentOpacity: style.opacity
    });
  });

  // ============================================
  // 3. EXTRACT TIMING CONSTANTS
  // ============================================

  // Common timing functions used across the site
  const timingFunctions = new Set();
  const durations = new Set();

  document.querySelectorAll('*').forEach(el => {
    const style = getComputedStyle(el);

    // Collect transition timing
    if (style.transitionTimingFunction && style.transitionTimingFunction !== 'ease') {
      timingFunctions.add(style.transitionTimingFunction);
    }

    // Collect durations
    if (style.transitionDuration && style.transitionDuration !== '0s') {
      durations.add(style.transitionDuration);
    }
    if (style.animationDuration && style.animationDuration !== '0s') {
      durations.add(style.animationDuration);
    }
  });

  result.timingConstants = {
    timingFunctions: [...timingFunctions],
    durations: [...durations],
    // Common premium timing function
    premiumEasing: timingFunctions.has('cubic-bezier(0.215, 0.61, 0.355, 1)')
      ? 'cubic-bezier(0.215, 0.61, 0.355, 1)'
      : [...timingFunctions][0] || 'ease'
  };

  // ============================================
  // 4. DETECT STAGGER PATTERNS
  // ============================================

  // Look for parent-child animation patterns (stagger indicators)
  const staggerPatterns = [];

  document.querySelectorAll('ul, ol, .grid, .flex, [class*="cards"], [class*="items"]').forEach(parent => {
    const children = parent.children;
    if (children.length >= 3) {
      // Check if children have animation delays
      const delays = [];
      Array.from(children).forEach((child, i) => {
        const style = getComputedStyle(child);
        delays.push({
          index: i,
          delay: style.animationDelay || style.transitionDelay || '0s'
        });
      });

      // If there are staggered delays, record the pattern
      const hasStagger = delays.some(d => d.delay !== '0s');
      if (hasStagger) {
        staggerPatterns.push({
          parentSelector: getSelector(parent),
          childCount: children.length,
          delays: delays
        });
      }
    }
  });

  result.staggerPatterns = staggerPatterns;

  // ============================================
  // HELPER FUNCTIONS
  // ============================================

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

  function getDataAttributes(el) {
    const data = {};
    Array.from(el.attributes).forEach(attr => {
      if (attr.name.startsWith('data-')) {
        data[attr.name] = attr.value;
      }
    });
    return data;
  }

  function estimateTriggerPoint(rect) {
    // Estimate when this element would trigger (as percentage of viewport)
    const viewportHeight = window.innerHeight;
    const elementTop = rect.top;

    if (elementTop < viewportHeight * 0.5) return 'top 50%';
    if (elementTop < viewportHeight * 0.8) return 'top 80%';
    if (elementTop < viewportHeight) return 'top 100%';
    return 'top 90%'; // Default GSAP ScrollTrigger pattern
  }

  // ============================================
  // SUMMARY FOR GEMINI
  // ============================================

  result.summary = {
    primaryLibrary: Object.keys(result.libraries)[0] || 'cssOnly',
    hasScrollAnimations: result.animatedElements.length > 0,
    hasStaggerAnimations: result.staggerPatterns.length > 0,
    recommendedImplementation: result.recommendations[0] || 'Use CSS animations',
    // Key timing to use
    easing: result.timingConstants.premiumEasing,
    commonDuration: result.timingConstants.durations[0] || '0.6s'
  };

  // Add specific GSAP implementation hint if GSAP detected
  if (result.libraries.gsap) {
    result.summary.gsapImplementation = `
// Install: npm install gsap
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

// Example scroll animation
gsap.from('.element', {
  y: 50,
  opacity: 0,
  duration: 0.6,
  ease: '${result.timingConstants.premiumEasing}',
  scrollTrigger: {
    trigger: '.element',
    start: 'top 80%',
    toggleActions: 'play none none none'
  }
});
`;
  }

  return result;
})();
