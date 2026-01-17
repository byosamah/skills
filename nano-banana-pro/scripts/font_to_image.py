#!/usr/bin/env python3
"""
Font to Image - Render text with custom fonts
Creates screenshots of styled text using local font files.
"""

import os
import sys
import json
import argparse
import tempfile
import subprocess
from pathlib import Path


def get_font_format(font_path: str) -> str:
    """Determine CSS font format from file extension."""
    ext = Path(font_path).suffix.lower()
    formats = {
        '.otf': 'opentype',
        '.ttf': 'truetype',
        '.woff': 'woff',
        '.woff2': 'woff2'
    }
    return formats.get(ext, 'opentype')


def generate_html(
    text: str,
    font_path: str,
    color: str = "#000000",
    size: int = 72,
    weight: int = 400,
    bg_color: str = "transparent",
    width: int = 800,
    height: int = 200,
    align: str = "center",
    line_height: float = 1.2,
    padding: int = 20
) -> str:
    """Generate HTML with custom font styling."""

    font_format = get_font_format(font_path)
    font_name = Path(font_path).stem  # Use filename as font family name

    # Convert font to base64 for embedding (avoids file:// issues)
    with open(font_path, 'rb') as f:
        import base64
        font_base64 = base64.b64encode(f.read()).decode('utf-8')

    # Determine mime type
    mime_types = {
        '.otf': 'font/otf',
        '.ttf': 'font/ttf',
        '.woff': 'font/woff',
        '.woff2': 'font/woff2'
    }
    mime_type = mime_types.get(Path(font_path).suffix.lower(), 'font/otf')

    # Detect RTL text (Arabic, Hebrew, etc.)
    is_rtl = any('\u0600' <= char <= '\u06FF' or '\u0590' <= char <= '\u05FF' for char in text)
    direction = 'rtl' if is_rtl else 'ltr'

    html = f"""<!DOCTYPE html>
<html lang="{'ar' if is_rtl else 'en'}" dir="{direction}">
<head>
  <meta charset="UTF-8">
  <style>
    @font-face {{
      font-family: '{font_name}';
      src: url('data:{mime_type};base64,{font_base64}') format('{font_format}');
      font-weight: {weight};
      font-style: normal;
    }}

    * {{
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }}

    body {{
      width: {width}px;
      height: {height}px;
      background: {bg_color};
      display: flex;
      align-items: center;
      justify-content: {align};
      padding: {padding}px;
      overflow: hidden;
    }}

    .text {{
      font-family: '{font_name}', sans-serif;
      font-size: {size}px;
      font-weight: {weight};
      color: {color};
      line-height: {line_height};
      text-align: {align};
      white-space: pre-wrap;
      word-wrap: break-word;
    }}
  </style>
</head>
<body>
  <div class="text">{text}</div>
</body>
</html>"""

    return html


def render_with_puppeteer(html_path: str, output_path: str, width: int, height: int) -> bool:
    """Use puppeteer to screenshot the HTML."""

    # Create a simple Node.js script for puppeteer
    js_script = f"""
const puppeteer = require('puppeteer');

(async () => {{
  const browser = await puppeteer.launch({{ headless: true }});
  const page = await browser.newPage();
  await page.setViewport({{ width: {width}, height: {height} }});
  await page.goto('file://{html_path}', {{ waitUntil: 'networkidle0' }});
  await page.screenshot({{ path: '{output_path}', omitBackground: true }});
  await browser.close();
  console.log('Screenshot saved');
}})();
"""

    # Write temp JS file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
        f.write(js_script)
        js_path = f.name

    try:
        # Try running with npx puppeteer (auto-installs if needed)
        result = subprocess.run(
            ['node', js_path],
            capture_output=True,
            text=True,
            timeout=60,
            cwd=os.path.dirname(js_path)
        )

        if result.returncode != 0:
            # If puppeteer not found, try installing
            print("Installing puppeteer...")
            subprocess.run(['npm', 'install', 'puppeteer'], capture_output=True, timeout=120)
            result = subprocess.run(['node', js_path], capture_output=True, text=True, timeout=60)

        return result.returncode == 0

    except subprocess.TimeoutExpired:
        print("Error: Screenshot timed out")
        return False
    except FileNotFoundError:
        print("Error: Node.js not found. Please install Node.js.")
        return False
    finally:
        os.unlink(js_path)


def font_to_image(
    text: str,
    font_path: str,
    output_path: str = None,
    color: str = "#000000",
    size: int = 72,
    weight: int = 400,
    bg_color: str = "transparent",
    width: int = 800,
    height: int = 200,
    align: str = "center",
    line_height: float = 1.2,
    padding: int = 20
) -> dict:
    """
    Render text with a custom font to an image.

    Args:
        text: The text to render
        font_path: Path to font file (.otf, .ttf, .woff, .woff2)
        output_path: Where to save the image (auto-generated if not provided)
        color: Text color (hex)
        size: Font size in pixels
        weight: Font weight (100-900)
        bg_color: Background color (hex or 'transparent')
        width: Canvas width in pixels
        height: Canvas height in pixels
        align: Text alignment ('left', 'center', 'right')
        line_height: Line height multiplier
        padding: Padding around text in pixels

    Returns:
        dict with 'success', 'path', and optionally 'error'
    """

    # Validate font file exists
    font_path = Path(font_path).expanduser().resolve()
    if not font_path.exists():
        return {"success": False, "error": f"Font file not found: {font_path}"}

    # Validate font extension
    valid_extensions = ['.otf', '.ttf', '.woff', '.woff2']
    if font_path.suffix.lower() not in valid_extensions:
        return {"success": False, "error": f"Invalid font format. Use: {valid_extensions}"}

    # Generate output path if not provided
    if not output_path:
        output_path = f"font_render_{Path(font_path).stem}.png"

    output_path = Path(output_path).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Generate HTML
    html_content = generate_html(
        text=text,
        font_path=str(font_path),
        color=color,
        size=size,
        weight=weight,
        bg_color=bg_color,
        width=width,
        height=height,
        align=align,
        line_height=line_height,
        padding=padding
    )

    # Write temp HTML file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html_content)
        html_path = f.name

    try:
        # Render with puppeteer
        success = render_with_puppeteer(html_path, str(output_path), width, height)

        if success and output_path.exists():
            return {
                "success": True,
                "path": str(output_path),
                "width": width,
                "height": height
            }
        else:
            return {"success": False, "error": "Failed to render image"}

    finally:
        # Cleanup temp HTML
        os.unlink(html_path)


def main():
    parser = argparse.ArgumentParser(
        description="Render text with custom fonts to an image"
    )
    parser.add_argument("text", help="Text to render")
    parser.add_argument("--font", "-f", required=True, help="Path to font file (.otf, .ttf, .woff, .woff2)")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument("--color", "-c", default="#000000", help="Text color (hex)")
    parser.add_argument("--size", "-s", type=int, default=72, help="Font size in pixels")
    parser.add_argument("--weight", "-w", type=int, default=400, help="Font weight (100-900)")
    parser.add_argument("--bg", default="transparent", help="Background color (hex or 'transparent')")
    parser.add_argument("--width", type=int, default=800, help="Canvas width")
    parser.add_argument("--height", type=int, default=200, help="Canvas height")
    parser.add_argument("--align", choices=["left", "center", "right"], default="center", help="Text alignment")
    parser.add_argument("--line-height", type=float, default=1.2, help="Line height multiplier")
    parser.add_argument("--padding", type=int, default=20, help="Padding around text")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")

    args = parser.parse_args()

    result = font_to_image(
        text=args.text,
        font_path=args.font,
        output_path=args.output,
        color=args.color,
        size=args.size,
        weight=args.weight,
        bg_color=args.bg,
        width=args.width,
        height=args.height,
        align=args.align,
        line_height=args.line_height,
        padding=args.padding
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["success"]:
            print(f"✅ Text rendered: {result['path']}")
            print(f"   Size: {result['width']}x{result['height']}")
        else:
            print(f"❌ Error: {result['error']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
