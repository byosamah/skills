#!/usr/bin/env python3
"""
Gemini API Integration for Website Cloning

Sends screenshots, HTML, and design tokens to Gemini 3 Pro/Flash
to generate a complete Next.js + Tailwind clone of a website.

Usage:
    python3 gemini_api.py --screenshots /path/to/screenshots/ \
                          --html /path/to/source.html \
                          --tokens /path/to/design-tokens.json \
                          --output /path/to/output/ \
                          --model pro

    # Or import as module:
    from gemini_api import send_to_gemini
    result = send_to_gemini(screenshots, html, tokens, model="pro")
"""

import argparse
import base64
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Optional

try:
    import requests
except ImportError:
    print("Installing requests...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests", "-q"])
    import requests


# =============================================================================
# Configuration
# =============================================================================


def _load_dotenv() -> None:
    """Load .env file if python-dotenv is installed (optional)."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass


def get_api_key() -> str:
    """
    Get Gemini API key from environment variables.

    Checks (in order): GOOGLE_API_KEY → GEMINI_API_KEY

    Returns:
        str: The API key

    Raises:
        ValueError: If no API key is configured
    """
    _load_dotenv()
    key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")

    if not key:
        raise ValueError(
            "\n"
            "============================================================\n"
            "  GEMINI API KEY REQUIRED\n"
            "============================================================\n\n"
            "The cloning skill needs a Gemini API key.\n\n"
            "SETUP:\n"
            "  export GEMINI_API_KEY='your-key-here'\n\n"
            "Or add to ~/.zshrc for persistence:\n"
            "  echo 'export GEMINI_API_KEY=\"your-key\"' >> ~/.zshrc\n"
            "  source ~/.zshrc\n\n"
            "GET A KEY:\n"
            "  https://aistudio.google.com/apikey\n\n"
            "============================================================\n"
        )
    return key


# API key loaded from environment (no hardcoded keys!)
API_KEY = get_api_key()
API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"

# Available models
MODELS = {
    "pro": "gemini-3-pro-preview",      # Best quality, slower
    "flash": "gemini-3-flash-preview"   # Faster, good for simpler sites
}

# Request configuration
MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds
REQUEST_TIMEOUT = 300  # 5 minutes for large generations


# =============================================================================
# Prompt Template
# =============================================================================

# v2.0 Enhanced prompt template with component pre-identification
CLONE_PROMPT_TEMPLATE = """Build me an app with screens that look like this. Clone it 100%.

## Pre-Identified Components

I've analyzed the page and identified these components:
{component_list}

### ⚠️ Complex Components Detected:
{complex_components}

For complex components (3D, charts, maps), you MUST:
1. Install the required library (three, d3, chart.js, etc.)
2. Create a basic placeholder that loads the library
3. Add TODO comment for manual implementation

## Design System Extracted

### Colors (ALL extracted, including gradients)
{colors}

### Gradients
{gradients}

### Typography
Fonts: {fonts}
Font Sizes: {font_sizes}
Font Weights: {font_weights}

### Visual Effects
Shadows: {shadows}
Border Radius: {border_radius}

### Animations & Keyframes
{animations}

### Full CSS Rules (untruncated)
```css
{css_rules}
```

## Original HTML Structure (COMPLETE)

```html
{html_content}
```

## Requirements

Generate a complete Next.js 14+ / Tailwind clone with:

1. **Exact Component Structure**: Create these files:
{component_files}

2. **Pixel-Perfect Styling**: Match colors, fonts, spacing exactly
3. **All Animations**: Implement hover states, transitions, @keyframes
4. **Image Hotlinking**: Use original image URLs from HTML
5. **TypeScript**: All files .tsx with proper types
6. **Responsive**: Mobile-first approach

## Output Format

```filepath:/path/to/file.tsx
// content
```

Include: package.json, tailwind.config.ts, app/layout.tsx, app/page.tsx, app/globals.css, all components.
"""


# =============================================================================
# Helper Functions
# =============================================================================

def identify_components(html_content: str) -> dict:
    """
    v2.0: Pre-identify components from HTML structure.
    This helps Gemini understand what sections to create rather than guessing.

    Returns dict with component names and detection info.
    """
    components = {
        "navigation": [],
        "hero": [],
        "features": [],
        "pricing": [],
        "testimonials": [],
        "faq": [],
        "footer": [],
        "complex": []  # Three.js, D3, Canvas, etc.
    }

    # Detect complex components requiring special libraries
    # These need explicit warnings so Gemini knows to add library dependencies
    complex_patterns = [
        (r'three\.js|THREE\.|WebGLRenderer|three/|@react-three', 'Three.js 3D'),
        (r'd3\.js|d3\.|d3-|from ["\']d3["\']', 'D3.js Charts'),
        (r'<canvas|getContext\(["\']2d|getContext\(["\']webgl', 'Canvas/WebGL'),
        (r'mapbox|leaflet|google\.maps|GoogleMap|@react-google-maps', 'Map Widget'),
        (r'lottie|bodymovin|@lottiefiles', 'Lottie Animation'),
        (r'chart\.js|recharts|victory|@nivo|apexcharts', 'Charting Library'),
        (r'globe|earth|planet|OrbitControls', 'Globe/3D Earth'),
    ]

    for pattern, name in complex_patterns:
        if re.search(pattern, html_content, re.IGNORECASE):
            components["complex"].append(name)

    # Detect semantic sections by HTML tags and class names
    section_patterns = [
        (r'<nav[^>]*>.*?</nav>', 'navigation'),
        (r'<header[^>]*>.*?</header>', 'navigation'),
        (r'class="[^"]*hero[^"]*"', 'hero'),
        (r'class="[^"]*feature[^"]*"', 'features'),
        (r'class="[^"]*pricing[^"]*"', 'pricing'),
        (r'class="[^"]*testimonial[^"]*"', 'testimonials'),
        (r'class="[^"]*review[^"]*"', 'testimonials'),
        (r'class="[^"]*faq[^"]*"', 'faq'),
        (r'<footer[^>]*>.*?</footer>', 'footer'),
        (r'id="[^"]*hero[^"]*"', 'hero'),
        (r'id="[^"]*pricing[^"]*"', 'pricing'),
        (r'id="[^"]*faq[^"]*"', 'faq'),
    ]

    for pattern, section in section_patterns:
        matches = re.findall(pattern, html_content, re.IGNORECASE | re.DOTALL)
        if matches and section not in [s for s, _ in components.items() if components.get(s)]:
            components[section] = [f"Detected ({len(matches)} match(es))"]

    return components


def load_image_as_base64(image_path: str) -> tuple[str, str]:
    """
    Load an image file and convert to base64.

    Args:
        image_path: Path to the image file

    Returns:
        Tuple of (base64_data, mime_type)
    """
    path = Path(image_path)

    # Determine MIME type from extension
    mime_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".gif": "image/gif",
        ".webp": "image/webp"
    }
    mime_type = mime_types.get(path.suffix.lower(), "image/png")

    # Read and encode
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")

    return data, mime_type


def build_prompt(html_content: str, design_tokens: dict) -> str:
    """
    v2.0: Build the complete prompt with component identification.

    KEY CHANGES from v1.0:
    - NO LIMITS on colors, fonts, CSS rules (Gemini 3 Pro has 1M+ context)
    - Pre-identifies components so Gemini knows what to create
    - Detects complex components (Three.js, D3, etc.) and warns about them
    - Includes gradients and CSS variables

    Args:
        html_content: The raw HTML of the page
        design_tokens: Extracted design tokens dictionary

    Returns:
        Formatted prompt string
    """
    # v2.0: Identify components FIRST
    components = identify_components(html_content)

    # Format component list for the prompt
    component_list = []
    component_files = []
    for name, matches in components.items():
        if matches and name != "complex":
            component_list.append(f"- **{name.title()}**: {matches[0] if matches else 'detected'}")
            component_files.append(f"   - app/components/{name.title()}.tsx")

    # Format complex components warning
    complex_comps = components.get("complex", [])
    if complex_comps:
        complex_str = "\n".join(f"- ⚠️ {c} - Requires external library!" for c in complex_comps)
    else:
        complex_str = "None detected"

    # v2.0: NO LIMITS on colors, fonts, CSS
    # Gemini 3 Pro has 1M+ token context window
    colors = "\n".join(f"- {c}" for c in design_tokens.get("colors", []))
    gradients = "\n".join(f"- {g}" for g in design_tokens.get("gradients", []))
    fonts = ", ".join(design_tokens.get("fonts", []))
    font_sizes = ", ".join(design_tokens.get("fontSizes", []))
    font_weights = ", ".join(str(w) for w in design_tokens.get("fontWeights", []))
    spacing = "\n".join(f"- {s}" for s in design_tokens.get("spacing", []))
    shadows = "\n".join(f"- {s}" for s in design_tokens.get("shadows", []))
    border_radius = ", ".join(design_tokens.get("borderRadius", []))

    # Animations with full detail
    animations_list = design_tokens.get("animations", [])
    transitions_list = design_tokens.get("transitions", [])
    keyframes_list = design_tokens.get("keyframes", [])
    animations = f"Animations: {len(animations_list)} found\nTransitions: {len(transitions_list)} found\nKeyframes: {len(keyframes_list)} found"

    # v2.0: NO TRUNCATION of CSS rules
    css_rules = "\n".join(design_tokens.get("cssRules", []))

    # v2.0: NO TRUNCATION of HTML
    # Gemini 3 Pro can handle large HTML content

    return CLONE_PROMPT_TEMPLATE.format(
        component_list="\n".join(component_list) or "No semantic sections detected",
        complex_components=complex_str,
        component_files="\n".join(component_files) or "   - app/components/*.tsx",
        colors=colors or "No colors extracted",
        gradients=gradients or "No gradients detected",
        fonts=fonts or "System fonts",
        font_sizes=font_sizes or "Various",
        font_weights=font_weights or "400, 500, 600, 700",
        spacing=spacing or "Standard spacing",
        shadows=shadows or "None",
        border_radius=border_radius or "0px",
        animations=animations,
        css_rules=css_rules or "/* No CSS rules extracted */",
        html_content=html_content
    )


def parse_generated_code(response_text: str) -> dict[str, str]:
    """
    Parse Gemini's response to extract file paths and contents.

    Expects format like:
    ```filepath:/path/to/file.tsx
    // content
    ```

    Args:
        response_text: Raw text response from Gemini

    Returns:
        Dictionary mapping file paths to contents
    """
    files = {}

    # Pattern to match code blocks with filepath
    pattern = r"```(?:filepath:)?([^\n`]+)\n(.*?)```"
    matches = re.findall(pattern, response_text, re.DOTALL)

    for filepath, content in matches:
        filepath = filepath.strip()
        content = content.strip()

        # Clean up filepath (remove language hints like 'tsx', 'json' if at start)
        if "/" not in filepath and "." not in filepath:
            continue  # Skip pure language identifiers

        # Normalize path
        if not filepath.startswith("/") and not filepath.startswith("./"):
            filepath = f"./{filepath}"

        files[filepath] = content

    # If no filepath-prefixed blocks found, try to infer from content
    if not files:
        # Look for standard code blocks and try to identify files
        code_blocks = re.findall(r"```(\w+)?\n(.*?)```", response_text, re.DOTALL)

        for lang, content in code_blocks:
            if "package.json" in content or '"name":' in content:
                files["./package.json"] = content.strip()
            elif "export default function" in content and "layout" in content.lower():
                files["./app/layout.tsx"] = content.strip()
            elif "export default function" in content:
                files["./app/page.tsx"] = content.strip()
            elif "@tailwind" in content:
                files["./app/globals.css"] = content.strip()

    return files


# =============================================================================
# Main API Function
# =============================================================================

def send_to_gemini(
    screenshot_paths: list[str],
    html_content: str,
    design_tokens: dict,
    model: str = "pro",
    output_path: Optional[str] = None
) -> dict:
    """
    Send all artifacts to Gemini and get generated code.

    Args:
        screenshot_paths: List of paths to screenshot images
        html_content: Raw HTML content of the page
        design_tokens: Extracted design tokens dictionary
        model: "pro" or "flash" - which Gemini model to use
        output_path: Optional path to save generated files

    Returns:
        Dictionary with:
        - success: bool
        - files: dict mapping paths to contents (if successful)
        - raw_response: str (the raw API response text)
        - error: str (if failed)
    """
    # Validate model
    if model not in MODELS:
        return {
            "success": False,
            "error": f"Invalid model '{model}'. Choose 'pro' or 'flash'."
        }

    model_name = MODELS[model]

    # Build the prompt
    prompt = build_prompt(html_content, design_tokens)

    # Build parts array (text + images)
    parts = [{"text": prompt}]

    # Add screenshots as base64
    for screenshot_path in screenshot_paths:
        try:
            base64_data, mime_type = load_image_as_base64(screenshot_path)
            parts.append({
                "inline_data": {
                    "mime_type": mime_type,
                    "data": base64_data
                }
            })
        except Exception as e:
            print(f"Warning: Could not load screenshot {screenshot_path}: {e}")

    # Build request body
    request_body = {
        "contents": {
            "parts": parts
        },
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 100000,
            "topP": 0.95
        }
    }

    # Make API request with retries
    api_url = f"{API_BASE}/{model_name}:generateContent"

    for attempt in range(MAX_RETRIES):
        try:
            print(f"Sending request to Gemini ({model_name})...")
            print(f"  - {len(screenshot_paths)} screenshots")
            print(f"  - {len(html_content)} chars of HTML")
            print(f"  - {len(design_tokens.get('cssRules', []))} CSS rules")

            response = requests.post(
                f"{api_url}?key={API_KEY}",
                headers={"Content-Type": "application/json"},
                json=request_body,
                timeout=REQUEST_TIMEOUT
            )

            # Check for errors
            if response.status_code != 200:
                error_msg = response.text
                print(f"API Error (attempt {attempt + 1}): {response.status_code}")
                print(f"  {error_msg[:500]}")

                if response.status_code == 429:  # Rate limit
                    time.sleep(RETRY_DELAY * (attempt + 1))
                    continue
                elif response.status_code >= 500:  # Server error
                    time.sleep(RETRY_DELAY)
                    continue
                else:
                    return {
                        "success": False,
                        "error": f"API Error {response.status_code}: {error_msg}"
                    }

            # Parse response
            result = response.json()

            # Extract text from response
            candidates = result.get("candidates", [])
            if not candidates:
                return {
                    "success": False,
                    "error": "No candidates in response",
                    "raw_response": json.dumps(result, indent=2)
                }

            content = candidates[0].get("content", {})
            parts = content.get("parts", [])

            response_text = ""
            for part in parts:
                if "text" in part:
                    response_text += part["text"]

            if not response_text:
                return {
                    "success": False,
                    "error": "No text in response",
                    "raw_response": json.dumps(result, indent=2)
                }

            # Parse generated code
            files = parse_generated_code(response_text)

            # Save files if output path provided
            if output_path and files:
                output_dir = Path(output_path)
                output_dir.mkdir(parents=True, exist_ok=True)

                for filepath, content in files.items():
                    # Clean filepath
                    clean_path = filepath.lstrip("./")
                    full_path = output_dir / clean_path
                    full_path.parent.mkdir(parents=True, exist_ok=True)
                    full_path.write_text(content)
                    print(f"  Created: {full_path}")

            return {
                "success": True,
                "files": files,
                "raw_response": response_text,
                "model_used": model_name,
                "screenshots_sent": len(screenshot_paths)
            }

        except requests.exceptions.Timeout:
            print(f"Request timeout (attempt {attempt + 1})")
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY)
                continue
            return {
                "success": False,
                "error": "Request timed out after multiple attempts"
            }

        except Exception as e:
            print(f"Error (attempt {attempt + 1}): {e}")
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_DELAY)
                continue
            return {
                "success": False,
                "error": str(e)
            }

    return {
        "success": False,
        "error": "Max retries exceeded"
    }


# =============================================================================
# CLI Interface
# =============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Generate website clone using Gemini API"
    )
    parser.add_argument(
        "--screenshots", "-s",
        required=False,  # v2.0: Screenshots now optional (HTML is primary)
        help="Path to folder containing screenshots (optional)"
    )
    parser.add_argument(
        "--html",  # Removed -h flag (conflicts with --help)
        required=True,
        help="Path to source.html file"
    )
    parser.add_argument(
        "--tokens", "-t",
        required=True,
        help="Path to design-tokens.json file"
    )
    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Output folder for generated project"
    )
    parser.add_argument(
        "--model", "-m",
        choices=["pro", "flash"],
        default="pro",
        help="Gemini model to use (default: pro)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output result as JSON"
    )

    args = parser.parse_args()

    # Load screenshots
    screenshots_dir = Path(args.screenshots)
    screenshot_paths = sorted(
        str(p) for p in screenshots_dir.glob("*.png")
    ) + sorted(
        str(p) for p in screenshots_dir.glob("*.jpg")
    )

    if not screenshot_paths:
        print(f"Error: No screenshots found in {args.screenshots}")
        sys.exit(1)

    # Load HTML
    html_path = Path(args.html)
    if not html_path.exists():
        print(f"Error: HTML file not found: {args.html}")
        sys.exit(1)
    html_content = html_path.read_text()

    # Load design tokens
    tokens_path = Path(args.tokens)
    if not tokens_path.exists():
        print(f"Error: Design tokens file not found: {args.tokens}")
        sys.exit(1)
    design_tokens = json.loads(tokens_path.read_text())

    # Send to Gemini
    result = send_to_gemini(
        screenshot_paths=screenshot_paths,
        html_content=html_content,
        design_tokens=design_tokens,
        model=args.model,
        output_path=args.output
    )

    # Output result
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["success"]:
            print(f"\n{'='*50}")
            print(f"SUCCESS! Generated {len(result['files'])} files")
            print(f"{'='*50}")
            print(f"\nFiles created in: {args.output}")
            for filepath in result["files"]:
                print(f"  - {filepath}")
            print(f"\nNext steps:")
            print(f"  cd {args.output}")
            print(f"  npm install")
            print(f"  npm run dev")
        else:
            print(f"\nERROR: {result['error']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
