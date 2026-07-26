#!/usr/bin/env python3
"""
Headshot Style Transfer

Transfers the style (lighting, colors, composition) from a reference image
to a person's photo while preserving their exact identity.

Uses Gemini 3.1 Flash Image API with multi-image input.
"""

import os
import sys
import json
import base64
import argparse
import requests
from datetime import datetime
from pathlib import Path

# ============================================================================
# API CONFIGURATION
# ============================================================================
# These settings connect to Google's Gemini API for image generation
API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL_NAME = "gemini-3.1-flash-image-preview"

# Default output location - images save to Desktop for easy access
DEFAULT_OUTPUT_DIR = Path.home() / "Desktop" / "headshot-outputs"

# Available resolution options (higher = better quality but slower)
RESOLUTIONS = ["1K", "2K", "4K"]


def _load_dotenv():
    """Load .env file if python-dotenv is installed (optional)."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass


def get_api_key():
    """
    Get Gemini API key from environment variables.

    Checks (in order): GOOGLE_API_KEY → GEMINI_API_KEY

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
            "Headshot Style Transfer needs a Gemini API key.\n\n"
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


def load_image_as_base64(image_path: str) -> tuple:
    """
    Load an image file and convert it to base64 format for the API.

    Args:
        image_path: Path to the image file (supports jpg, png, gif, webp)

    Returns:
        tuple: (base64_encoded_string, mime_type_string)

    Raises:
        FileNotFoundError: If the image file doesn't exist
    """
    import mimetypes

    # Convert to Path object for easier file handling
    path = Path(image_path)

    # Check if the file exists
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Detect the image type from file extension
    # This tells the API what kind of image we're sending
    mime_type = mimetypes.guess_type(image_path)[0] or "image/png"

    # Read the image file and encode as base64
    # Base64 is a way to represent binary data (like images) as text
    with open(path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    return image_data, mime_type


def build_style_transfer_prompt(strict_mode: bool = False, keep_expression: bool = False, match_pose: bool = False, bald: bool = False) -> str:
    """
    Build the prompt that tells the AI what to do with both images.

    This is the core of the style transfer - the prompt carefully instructs
    the AI to extract style from the reference and apply it to the person
    while preserving their identity.

    Args:
        strict_mode: If True, adds extra emphasis on identity preservation

    Returns:
        str: The complete prompt for the API
    """

    # Base prompt that explains the task
    prompt = """I'm providing TWO images for a headshot style transfer:

**IMAGE 1 (Reference Style)**: This image shows the STYLE I want. Analyze it for:
- Lighting setup (direction, softness, shadows)
- Color grading and color palette
- Background style and treatment
- Composition and framing
- Overall photographic mood and atmosphere
- Professional quality and finish

**IMAGE 2 (Person to Transform)**: This is the PERSON whose identity must be preserved.

**YOUR TASK**: Generate a new professional headshot/portrait that:

"""

    # Identity preservation section - this is CRITICAL
    # The more specific we are, the better the AI preserves identity
    identity_section = """
MUST PRESERVE EXACTLY FROM IMAGE 2 (CRITICAL):
- The person's EXACT face shape - do not alter
- Their EXACT eyes (shape, color, spacing)
- Their EXACT nose (shape, size, angle)
- Their EXACT mouth and lips
- Their EXACT ears and ear position
- Their EXACT hair (style, color, texture, length)
- Their EXACT skin tone and complexion
- Their EXACT facial hair (if any)
- All unique identifying features and characteristics
- The person must be IMMEDIATELY recognizable as the same individual

"""

    # Style transfer section - FULL style transfer including pose, clothing
    if keep_expression:
        style_section = """
APPLY FROM IMAGE 1 (Style) - RECREATE EVERYTHING EXCEPT EXPRESSION:
- The POSE and body position (how the person is standing/sitting, arm positions, gestures)
- The CLOTHING style (recreate similar outfit, colors, accessories like hats, jewelry)
- The lighting setup and direction
- The color grading and tonal treatment
- The background style (recreate the same or similar background)
- The composition and framing approach
- The overall photographic mood and atmosphere
- The professional quality and finish

CRITICAL - KEEP THE EXPRESSION FROM IMAGE 2:
- PRESERVE the person's SMILE from Image 2 (do NOT make them serious)
- Keep their natural, happy expression
- The person should look like themselves, smiling naturally
- Do NOT transfer the expression from Image 1

Essentially, RECREATE Image 1's photographic setup but with Image 2's FACE AND SMILE.

"""
    else:
        style_section = """
APPLY FROM IMAGE 1 (Style) - RECREATE EVERYTHING:
- The POSE and body position (how the person is standing/sitting, arm positions, gestures)
- The CLOTHING style (recreate similar outfit, colors, accessories like hats, jewelry)
- The EXPRESSION ENERGY (capture the same mood - playful, serious, professional, etc.)
- The lighting setup and direction
- The color grading and tonal treatment
- The background style (recreate the same or similar background)
- The composition and framing approach
- The overall photographic mood and atmosphere
- The professional quality and finish

Essentially, RECREATE Image 1 entirely but with Image 2's FACE.

"""

    # Final instruction
    final_instruction = """
The result should look like IMAGE 1 was recreated with IMAGE 2's person in it.
Same pose, same clothing style, same expression energy, same background, same lighting - but with IMAGE 2's EXACT face and facial features.

Think of it as: "What would IMAGE 2's person look like if they were in IMAGE 1's photoshoot wearing similar clothes, doing the same pose?"

Generate a high-quality, professional result."""

    # In strict mode, add extra identity preservation emphasis
    if strict_mode:
        strict_addition = """

EXTRA IDENTITY PROTECTION (STRICT MODE ENABLED):
This is a STRICT identity preservation request. The person's face must be
PIXEL-PERFECT identical to IMAGE 2. Do NOT modify, enhance, smooth, age,
or alter ANY facial features. The ONLY changes allowed are:
- Lighting/shadows on the face
- Color grading applied uniformly
- Background replacement
- Composition/cropping

Any alteration to actual facial features is NOT acceptable.

"""
        identity_section = strict_addition + identity_section

    # Bald preservation - critical for identity
    if bald:
        bald_addition = """

CRITICAL - BALD HEAD PRESERVATION:
The person in IMAGE 2 is BALD. This MUST be preserved exactly:
- Do NOT add any hair to the head
- Keep the EXACT bald/shaved head appearance
- The scalp and head shape must remain identical
- Do NOT give them the reference image's hair
- Being bald is a KEY identity feature - preserve it exactly

"""
        identity_section = bald_addition + identity_section

    # Match pose from reference while keeping expression
    if match_pose and keep_expression:
        pose_addition = """

POSE + EXPRESSION COMBINATION:
- MATCH the POSE from IMAGE 1 (head angle, body position, shoulders, how they're facing)
- But KEEP the EXPRESSION (smile) from IMAGE 2
- The person should be in the same POSITION as IMAGE 1 but with IMAGE 2's SMILE
- Think: "Same body language and pose as reference, but smiling like in person photo"

"""
        style_section = pose_addition + style_section

    return prompt + identity_section + style_section + final_instruction


def style_transfer(
    reference_path: str,
    person_path: str,
    output_path: str = None,
    resolution: str = "2K",
    strict_mode: bool = False,
    keep_expression: bool = False,
    match_pose: bool = False,
    bald: bool = False
) -> dict:
    """
    Perform headshot style transfer.

    This is the main function that:
    1. Loads both images
    2. Builds the prompt
    3. Sends everything to the API
    4. Saves and returns the result

    Args:
        reference_path: Path to the reference image (style source)
        person_path: Path to the person's image (identity to preserve)
        output_path: Where to save the result (optional, auto-generated if not provided)
        resolution: Output resolution - "1K", "2K", or "4K" (default: 2K)
        strict_mode: Extra emphasis on identity preservation

    Returns:
        dict with 'success', 'path', 'prompt_used', and optionally 'error'
    """

    # Get API credentials
    api_key = get_api_key()
    api_url = f"{API_BASE}/{MODEL_NAME}:generateContent"

    # Validate resolution
    if resolution not in RESOLUTIONS:
        return {"success": False, "error": f"Invalid resolution. Use one of: {RESOLUTIONS}"}

    # ========================================================================
    # STEP 1: Load both images
    # ========================================================================
    print("Loading images...")

    try:
        # Load the reference image (for style)
        ref_data, ref_mime = load_image_as_base64(reference_path)
        print(f"  Reference loaded: {reference_path} ({ref_mime})")

        # Load the person image (for identity)
        person_data, person_mime = load_image_as_base64(person_path)
        print(f"  Person loaded: {person_path} ({person_mime})")

    except FileNotFoundError as e:
        return {"success": False, "error": str(e)}
    except Exception as e:
        return {"success": False, "error": f"Failed to load images: {str(e)}"}

    # ========================================================================
    # STEP 2: Build the prompt
    # ========================================================================
    prompt = build_style_transfer_prompt(strict_mode=strict_mode, keep_expression=keep_expression, match_pose=match_pose, bald=bald)
    mode_desc = []
    if strict_mode:
        mode_desc.append("strict mode")
    if keep_expression:
        mode_desc.append("keep expression")
    if match_pose:
        mode_desc.append("match pose")
    if bald:
        mode_desc.append("bald preserved")
    print(f"Prompt built ({', '.join(mode_desc) if mode_desc else 'standard mode'})")

    # ========================================================================
    # STEP 3: Build API request with BOTH images
    # ========================================================================
    # The key insight: Gemini can receive multiple images in one request!
    # We send: text prompt + reference image + person image
    parts = [
        {"text": prompt},
        {
            "inline_data": {
                "mime_type": ref_mime,
                "data": ref_data
            }
        },
        {
            "inline_data": {
                "mime_type": person_mime,
                "data": person_data
            }
        }
    ]

    # Build the complete request body
    request_body = {
        "contents": {
            "parts": parts
        },
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
            "imageConfig": {
                "aspectRatio": "1:1",  # Square for headshots
                "imageSize": resolution
            }
        }
    }

    # ========================================================================
    # STEP 4: Call the API
    # ========================================================================
    print("Generating styled headshot... (this may take 30-60 seconds)")

    try:
        response = requests.post(
            f"{api_url}?key={api_key}",
            headers={"Content-Type": "application/json"},
            json=request_body,
            timeout=120  # 2 minute timeout for image generation
        )
        response.raise_for_status()
        result = response.json()

    except requests.exceptions.RequestException as e:
        return {"success": False, "error": f"API request failed: {str(e)}"}

    # ========================================================================
    # STEP 5: Extract the generated image from the response
    # ========================================================================
    try:
        candidates = result.get("candidates", [])
        if not candidates:
            return {"success": False, "error": "No image generated", "response": result}

        parts = candidates[0].get("content", {}).get("parts", [])
        image_data = None
        text_response = None

        # Find the image in the response parts
        for part in parts:
            if "inlineData" in part:
                image_data = part["inlineData"]["data"]
                mime_type = part["inlineData"].get("mimeType", "image/png")
            elif "text" in part:
                text_response = part["text"]

        if not image_data:
            return {"success": False, "error": "No image in response", "text": text_response}

    except (KeyError, IndexError) as e:
        return {"success": False, "error": f"Failed to parse response: {str(e)}", "response": result}

    # ========================================================================
    # STEP 6: Save the result
    # ========================================================================

    # Determine output path
    if not output_path:
        # Create default output directory if it doesn't exist
        DEFAULT_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ext = "png" if "png" in mime_type else "jpg"
        output_path = DEFAULT_OUTPUT_DIR / f"styled_{timestamp}.{ext}"

    # Ensure output directory exists
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Decode and save the image
    try:
        image_bytes = base64.b64decode(image_data)
        with open(output_path, "wb") as f:
            f.write(image_bytes)
    except Exception as e:
        return {"success": False, "error": f"Failed to save image: {str(e)}"}

    # ========================================================================
    # STEP 7: Return success result
    # ========================================================================
    return {
        "success": True,
        "path": str(output_path.absolute()),
        "resolution": resolution,
        "strict_mode": strict_mode,
        "keep_expression": keep_expression,
        "match_pose": match_pose,
        "bald": bald,
        "text_response": text_response
    }


def main():
    """
    Command-line interface for the style transfer script.

    Usage:
        python3 style_transfer.py reference.jpg person.jpg
        python3 style_transfer.py reference.jpg person.jpg -o output.png
        python3 style_transfer.py reference.jpg person.jpg --strict
    """

    parser = argparse.ArgumentParser(
        description="Transfer headshot style from a reference image to a person's photo",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 style_transfer.py reference.jpg me.jpg
  python3 style_transfer.py reference.jpg me.jpg -o ~/Desktop/new_headshot.png
  python3 style_transfer.py reference.jpg me.jpg --strict -r 4K
        """
    )

    # Required arguments
    parser.add_argument(
        "reference",
        help="Path to reference image (style source)"
    )
    parser.add_argument(
        "person",
        help="Path to person's image (identity to preserve)"
    )

    # Optional arguments
    parser.add_argument(
        "-o", "--output",
        help=f"Output file path (default: {DEFAULT_OUTPUT_DIR}/styled_TIMESTAMP.png)"
    )
    parser.add_argument(
        "-r", "--resolution",
        choices=RESOLUTIONS,
        default="2K",
        help="Output resolution (default: 2K)"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Extra emphasis on identity preservation"
    )
    parser.add_argument(
        "--keep-smile",
        action="store_true",
        help="Keep the person's expression/smile instead of transferring from reference"
    )
    parser.add_argument(
        "--match-pose",
        action="store_true",
        help="Match the pose/body position from reference while keeping person's expression"
    )
    parser.add_argument(
        "--bald",
        action="store_true",
        help="Emphasize preserving bald/shaved head (prevents AI from adding hair)"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output result as JSON"
    )

    args = parser.parse_args()

    # Run the style transfer
    result = style_transfer(
        reference_path=args.reference,
        person_path=args.person,
        output_path=args.output,
        resolution=args.resolution,
        strict_mode=args.strict,
        keep_expression=args.keep_smile,
        match_pose=args.match_pose,
        bald=args.bald
    )

    # Output results
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["success"]:
            print(f"\n Styled headshot saved!")
            print(f"   Path: {result['path']}")
            print(f"   Resolution: {result['resolution']}")
            modes = []
            if result.get("strict_mode"):
                modes.append("Strict identity protection")
            if result.get("keep_expression"):
                modes.append("Expression preserved")
            if result.get("match_pose"):
                modes.append("Pose matched")
            if result.get("bald"):
                modes.append("Bald preserved")
            if modes:
                print(f"   Mode: {', '.join(modes)}")
            if result.get("text_response"):
                print(f"   Model notes: {result['text_response']}")
        else:
            print(f"\n Error: {result['error']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
