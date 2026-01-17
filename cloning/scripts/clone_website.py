#!/usr/bin/env python3
"""
Website Cloning Orchestrator

This is a reference implementation showing how the cloning workflow works.
In practice, Claude orchestrates this workflow directly using the claude-in-chrome
MCP tools, with this script serving as documentation and fallback.

The workflow:
1. Navigate to URL and wait for load
2. Capture full-page screenshots (scrolling)
3. Capture interactive states (hovers, dropdowns)
4. Extract design tokens (colors, fonts, animations)
5. Extract HTML structure
6. Send everything to Gemini
7. Save generated code to output folder

Usage (reference only - normally Claude does this interactively):
    python3 clone_website.py https://example.com ./output-folder

Note: This script requires the claude-in-chrome browser extension to be running.
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

# Import our other scripts
from extract_design import get_extraction_script, get_html_script, get_interactive_elements_script
from gemini_api import send_to_gemini


# =============================================================================
# Configuration
# =============================================================================

# Temp folder for artifacts
TEMP_BASE = Path("/tmp/claude/cloning")

# Screenshot settings
SCROLL_OVERLAP = 0.2  # 20% overlap between screenshots
SCROLL_DELAY = 0.5    # Seconds to wait after scrolling
INTERACTION_DELAY = 0.3  # Seconds to wait after hover/click


# =============================================================================
# Workflow Steps (Documentation)
# =============================================================================

def document_workflow():
    """
    This function documents the workflow that Claude performs.
    It's not executed - it's here as a reference.
    """

    workflow = """
    =====================================================================
    WEBSITE CLONING WORKFLOW
    =====================================================================

    When the /cloning skill is invoked, Claude performs these steps:

    STEP 1: GATHER USER INPUT
    -------------------------
    Claude uses AskUserQuestion to ask:
    a) URL (if not provided in the command)
    b) Output location (where to save the cloned project)
    c) Gemini model choice (pro or flash)

    Example:
    ```
    AskUserQuestion:
      questions:
        - question: "Which Gemini model should I use?"
          header: "Model"
          options:
            - label: "gemini-3-pro-preview (Recommended)"
              description: "Best quality, slower"
            - label: "gemini-3-flash-preview"
              description: "Faster, good for simpler sites"
    ```


    STEP 2: LOAD BROWSER TOOLS
    --------------------------
    Claude loads the required MCP tools:
    ```
    MCPSearch: select:mcp__claude-in-chrome__tabs_context_mcp
    MCPSearch: select:mcp__claude-in-chrome__navigate
    MCPSearch: select:mcp__claude-in-chrome__computer
    MCPSearch: select:mcp__claude-in-chrome__javascript_tool
    MCPSearch: select:mcp__claude-in-chrome__get_page_text
    ```


    STEP 3: NAVIGATE TO URL
    -----------------------
    ```
    mcp__claude-in-chrome__tabs_context_mcp(createIfEmpty: true)
    → Returns tabId

    mcp__claude-in-chrome__navigate(url: "https://example.com", tabId: tabId)
    → Page loads
    ```


    STEP 4: CAPTURE SCREENSHOTS
    ---------------------------
    4a. Initial viewport:
    ```
    mcp__claude-in-chrome__computer(action: "screenshot")
    → Saves to /tmp/claude/cloning-{timestamp}/screenshots/01-viewport.png
    ```

    4b. Get page dimensions:
    ```
    mcp__claude-in-chrome__javascript_tool(script: `
        JSON.stringify({
            pageHeight: document.body.scrollHeight,
            viewportHeight: window.innerHeight
        })
    `)
    → Returns dimensions
    ```

    4c. Scroll and capture:
    ```
    scrollPosition = 0
    index = 2
    while scrollPosition < pageHeight:
        mcp__claude-in-chrome__computer(action: "scroll", direction: "down")
        mcp__claude-in-chrome__computer(action: "screenshot")
        → Saves to screenshots/{index:02d}-scroll-{scrollPosition}.png
        scrollPosition += viewportHeight * 0.8
        index += 1
    ```

    4d. Find interactive elements:
    ```
    mcp__claude-in-chrome__javascript_tool(script: INTERACTIVE_ELEMENTS_SCRIPT)
    → Returns list of buttons, dropdowns, menus with coordinates
    ```

    4e. Capture hover states:
    ```
    for element in interactive_elements:
        mcp__claude-in-chrome__computer(
            action: "move",
            coordinate: [element.x, element.y]
        )
        time.sleep(0.3)  # Wait for hover effect
        mcp__claude-in-chrome__computer(action: "screenshot")
        → Saves hover state

        if element.type == 'dropdown':
            mcp__claude-in-chrome__computer(
                action: "left_click",
                coordinate: [element.x, element.y]
            )
            time.sleep(0.3)
            mcp__claude-in-chrome__computer(action: "screenshot")
            → Saves expanded state
    ```


    STEP 5: EXTRACT DESIGN TOKENS
    -----------------------------
    ```
    mcp__claude-in-chrome__javascript_tool(script: DESIGN_EXTRACTION_SCRIPT)
    → Returns JSON with colors, fonts, animations, etc.

    Save to: /tmp/claude/cloning-{timestamp}/design-tokens.json
    ```


    STEP 6: EXTRACT HTML
    --------------------
    ```
    mcp__claude-in-chrome__javascript_tool(script: HTML_EXTRACTION_SCRIPT)
    → Returns cleaned HTML

    Save to: /tmp/claude/cloning-{timestamp}/source.html
    ```


    STEP 7: SEND TO GEMINI
    ----------------------
    Using the gemini_api.py script:
    ```python
    from gemini_api import send_to_gemini

    result = send_to_gemini(
        screenshot_paths=glob('/tmp/claude/cloning-{timestamp}/screenshots/*.png'),
        html_content=read('/tmp/claude/cloning-{timestamp}/source.html'),
        design_tokens=json.load('/tmp/claude/cloning-{timestamp}/design-tokens.json'),
        model='pro',  # or 'flash'
        output_path='/path/to/output/folder'
    )
    ```


    STEP 8: POST-PROCESSING
    -----------------------
    a) Copy artifacts to _cloning-artifacts/ in output folder
    b) Show summary to user:
       - List of generated files
       - Instructions to run: npm install && npm run dev
    c) Optionally verify by taking screenshot of running clone


    =====================================================================
    """
    return workflow


# =============================================================================
# Helper Functions
# =============================================================================

def create_session_folder():
    """Create a timestamped session folder for artifacts."""
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    session_folder = TEMP_BASE / f"session-{timestamp}"
    session_folder.mkdir(parents=True, exist_ok=True)

    # Create subfolders
    (session_folder / "screenshots").mkdir(exist_ok=True)

    return session_folder


def save_artifact(session_folder: Path, filename: str, content: str):
    """Save an artifact to the session folder."""
    filepath = session_folder / filename
    filepath.write_text(content)
    return filepath


def copy_artifacts_to_output(session_folder: Path, output_folder: Path):
    """Copy cloning artifacts to the output folder for reference."""
    artifacts_folder = output_folder / "_cloning-artifacts"
    artifacts_folder.mkdir(parents=True, exist_ok=True)

    # Copy screenshots
    screenshots_dest = artifacts_folder / "screenshots"
    screenshots_dest.mkdir(exist_ok=True)

    screenshots_src = session_folder / "screenshots"
    if screenshots_src.exists():
        import shutil
        for img in screenshots_src.glob("*.png"):
            shutil.copy(img, screenshots_dest / img.name)

    # Copy design tokens
    tokens_src = session_folder / "design-tokens.json"
    if tokens_src.exists():
        import shutil
        shutil.copy(tokens_src, artifacts_folder / "design-tokens.json")

    # Copy HTML
    html_src = session_folder / "source.html"
    if html_src.exists():
        import shutil
        shutil.copy(html_src, artifacts_folder / "source.html")

    return artifacts_folder


# =============================================================================
# Main Entry Point
# =============================================================================

def main():
    """
    CLI entry point (for reference/testing).

    In normal usage, Claude orchestrates this workflow directly
    using the instructions in SKILL.md.
    """
    parser = argparse.ArgumentParser(
        description="Clone a website's design (reference implementation)"
    )
    parser.add_argument(
        "url",
        help="URL of the website to clone"
    )
    parser.add_argument(
        "output",
        help="Output folder for the generated project"
    )
    parser.add_argument(
        "--model", "-m",
        choices=["pro", "flash"],
        default="pro",
        help="Gemini model to use (default: pro)"
    )
    parser.add_argument(
        "--artifacts", "-a",
        help="Path to existing artifacts folder (skip capture step)"
    )

    args = parser.parse_args()

    print("=" * 60)
    print("WEBSITE CLONING TOOL")
    print("=" * 60)
    print()
    print(f"URL: {args.url}")
    print(f"Output: {args.output}")
    print(f"Model: gemini-3-{args.model}-preview")
    print()

    if args.artifacts:
        # Use existing artifacts
        session_folder = Path(args.artifacts)
        print(f"Using existing artifacts from: {session_folder}")
    else:
        print("NOTE: This script is a reference implementation.")
        print("In normal usage, Claude captures screenshots interactively")
        print("using the claude-in-chrome browser extension.")
        print()
        print("To use this script, provide pre-captured artifacts with --artifacts")
        print()
        print("Expected artifacts structure:")
        print("  <folder>/")
        print("    screenshots/")
        print("      01-viewport.png")
        print("      02-scroll-500.png")
        print("      ...")
        print("    design-tokens.json")
        print("    source.html")
        sys.exit(1)

    # Validate artifacts
    screenshots_folder = session_folder / "screenshots"
    screenshots = sorted(screenshots_folder.glob("*.png"))
    tokens_file = session_folder / "design-tokens.json"
    html_file = session_folder / "source.html"

    if not screenshots:
        print(f"ERROR: No screenshots found in {screenshots_folder}")
        sys.exit(1)

    if not tokens_file.exists():
        print(f"ERROR: design-tokens.json not found in {session_folder}")
        sys.exit(1)

    if not html_file.exists():
        print(f"ERROR: source.html not found in {session_folder}")
        sys.exit(1)

    print(f"Found {len(screenshots)} screenshots")
    print(f"Found design-tokens.json ({tokens_file.stat().st_size} bytes)")
    print(f"Found source.html ({html_file.stat().st_size} bytes)")
    print()

    # Load data
    design_tokens = json.loads(tokens_file.read_text())
    html_content = html_file.read_text()

    # Send to Gemini
    print("Sending to Gemini API...")
    print("This may take several minutes for complex sites.")
    print()

    result = send_to_gemini(
        screenshot_paths=[str(s) for s in screenshots],
        html_content=html_content,
        design_tokens=design_tokens,
        model=args.model,
        output_path=args.output
    )

    if result["success"]:
        # Copy artifacts
        output_folder = Path(args.output)
        copy_artifacts_to_output(session_folder, output_folder)

        print()
        print("=" * 60)
        print("SUCCESS!")
        print("=" * 60)
        print()
        print(f"Generated {len(result['files'])} files in: {args.output}")
        print()
        print("Files created:")
        for filepath in sorted(result["files"].keys()):
            print(f"  {filepath}")
        print()
        print("Cloning artifacts saved to:")
        print(f"  {args.output}/_cloning-artifacts/")
        print()
        print("Next steps:")
        print(f"  cd {args.output}")
        print("  npm install")
        print("  npm run dev")
        print()
    else:
        print()
        print("=" * 60)
        print("ERROR")
        print("=" * 60)
        print()
        print(f"Failed: {result.get('error', 'Unknown error')}")
        print()
        if "raw_response" in result:
            print("Raw response:")
            print(result["raw_response"][:1000])
        sys.exit(1)


if __name__ == "__main__":
    main()
