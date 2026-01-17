#!/usr/bin/env python3
"""
Screenshot Organization Script for spec-creator skill.

This script helps organize design reference screenshots into the proper
folder structure for SPEC.md documentation.

Usage:
    python organize_references.py --source <path> --dest <folder> --name <filename>

Example:
    python organize_references.py \
        --source ~/Desktop/stripe-pricing.png \
        --dest ~/Projects/my-app/screenshots/layout/ \
        --name stripe-pricing-page.png
"""

import argparse
import shutil
from pathlib import Path
from typing import Optional


# Valid screenshot categories
CATEGORIES = ['layout', 'colors', 'typography', 'interactions']


def create_screenshot_structure(project_path: str) -> dict:
    """
    Create the full screenshot folder structure for a project.

    Args:
        project_path: Path to the project folder

    Returns:
        Dictionary with paths to each category folder
    """
    base = Path(project_path) / 'screenshots'
    paths = {}

    for category in CATEGORIES:
        category_path = base / category
        category_path.mkdir(parents=True, exist_ok=True)
        paths[category] = str(category_path)
        print(f"✅ Created: {category_path}")

    return paths


def copy_screenshot(source: str, dest_folder: str, new_name: Optional[str] = None) -> str:
    """
    Copy a screenshot to the destination folder with optional renaming.

    Args:
        source: Path to the source screenshot
        dest_folder: Destination folder path
        new_name: Optional new filename (keeps extension from source if not provided)

    Returns:
        Path to the copied file (relative for markdown)
    """
    source_path = Path(source).expanduser().resolve()

    if not source_path.exists():
        raise FileNotFoundError(f"Source file not found: {source}")

    dest_path = Path(dest_folder).expanduser().resolve()
    dest_path.mkdir(parents=True, exist_ok=True)

    # Determine filename
    if new_name:
        # Keep original extension if new name doesn't have one
        if '.' not in new_name:
            new_name = f"{new_name}{source_path.suffix}"
        filename = new_name
    else:
        filename = source_path.name

    # Copy file
    destination = dest_path / filename
    shutil.copy2(source_path, destination)

    print(f"✅ Copied: {source_path.name} → {destination}")

    # Return relative path for markdown
    return f"./screenshots/{dest_path.name}/{filename}"


def get_markdown_reference(relative_path: str, description: str = "Reference") -> str:
    """
    Generate markdown image reference.

    Args:
        relative_path: Relative path to the image
        description: Alt text description

    Returns:
        Markdown image syntax
    """
    return f"![{description}]({relative_path})"


def main():
    parser = argparse.ArgumentParser(
        description='Organize design reference screenshots for SPEC.md'
    )

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Init command - create folder structure
    init_parser = subparsers.add_parser('init', help='Create screenshot folder structure')
    init_parser.add_argument('project_path', help='Path to project folder')

    # Copy command - copy and organize a screenshot
    copy_parser = subparsers.add_parser('copy', help='Copy screenshot to project')
    copy_parser.add_argument('--source', '-s', required=True, help='Source screenshot path')
    copy_parser.add_argument('--dest', '-d', required=True, help='Destination folder')
    copy_parser.add_argument('--name', '-n', help='New filename (optional)')
    copy_parser.add_argument('--description', help='Description for markdown')

    args = parser.parse_args()

    if args.command == 'init':
        print(f"\n📁 Creating screenshot structure in: {args.project_path}\n")
        create_screenshot_structure(args.project_path)
        print("\n✨ Done! Screenshot folders created.")
        print("\nFolder structure:")
        print("screenshots/")
        for cat in CATEGORIES:
            print(f"  └── {cat}/")

    elif args.command == 'copy':
        relative_path = copy_screenshot(args.source, args.dest, args.name)
        description = args.description or Path(args.source).stem
        markdown = get_markdown_reference(relative_path, description)
        print(f"\n📋 Markdown reference:")
        print(f"   {markdown}")

    else:
        parser.print_help()
        print("\n💡 Examples:")
        print("   # Create folder structure")
        print("   python organize_references.py init ~/Projects/my-app")
        print()
        print("   # Copy a screenshot")
        print("   python organize_references.py copy \\")
        print("       --source ~/Desktop/stripe.png \\")
        print("       --dest ~/Projects/my-app/screenshots/layout/ \\")
        print("       --name stripe-pricing.png")


if __name__ == '__main__':
    main()
