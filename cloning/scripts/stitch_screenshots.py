#!/usr/bin/env python3
"""
Screenshot Stitching Script

Combines multiple scroll screenshots into one tall full-page image.
This helps Gemini understand the complete page layout at once.

Usage:
    python stitch_screenshots.py <screenshot_folder> <output_path> [--overlap 0.2]

Example:
    python stitch_screenshots.py /tmp/screenshots/ /tmp/fullpage.png --overlap 0.2
"""

import argparse
import os
import sys

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install with: pip install Pillow")
    sys.exit(1)


def stitch_screenshots(screenshot_folder: str, output_path: str, overlap_percent: float = 0.2) -> str:
    """
    Stitch multiple scroll screenshots into one tall image.

    Args:
        screenshot_folder: Folder containing numbered screenshots
        output_path: Where to save the stitched image
        overlap_percent: How much screenshots overlap (default 20%)

    Returns:
        Path to the stitched image
    """
    # Get all scroll screenshots (not hover/interaction ones)
    files = sorted([
        f for f in os.listdir(screenshot_folder)
        if f.endswith(('.png', '.jpg', '.jpeg')) and ('scroll' in f.lower() or f[0].isdigit())
    ])

    if not files:
        print(f"No scroll screenshots found in {screenshot_folder}")
        return None

    print(f"Found {len(files)} screenshots to stitch")

    # Load all images
    images = [Image.open(os.path.join(screenshot_folder, f)) for f in files]

    # Calculate total height accounting for overlap
    width = images[0].width
    viewport_height = images[0].height
    overlap = int(viewport_height * overlap_percent)

    total_height = viewport_height + (len(images) - 1) * (viewport_height - overlap)

    print(f"Creating stitched image: {width}x{total_height}px")

    # Create stitched image
    stitched = Image.new('RGB', (width, total_height))

    y = 0
    for i, img in enumerate(images):
        stitched.paste(img, (0, y))
        print(f"  Pasted screenshot {i+1}/{len(images)} at y={y}")
        y += viewport_height - overlap

    stitched.save(output_path)
    print(f"Saved stitched image to: {output_path}")

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Stitch scroll screenshots into a single full-page image"
    )
    parser.add_argument("screenshot_folder", help="Folder containing screenshots")
    parser.add_argument("output_path", help="Output path for stitched image")
    parser.add_argument(
        "--overlap",
        type=float,
        default=0.2,
        help="Overlap percentage between screenshots (default: 0.2)"
    )

    args = parser.parse_args()

    if not os.path.isdir(args.screenshot_folder):
        print(f"Error: {args.screenshot_folder} is not a directory")
        sys.exit(1)

    result = stitch_screenshots(args.screenshot_folder, args.output_path, args.overlap)
    if not result:
        sys.exit(1)


if __name__ == "__main__":
    main()
