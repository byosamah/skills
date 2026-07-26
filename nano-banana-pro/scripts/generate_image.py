#!/usr/bin/env python3
"""
Nano Banana Pro Image Generator
Generates images using Gemini 3 Pro Image (gemini-3-pro-image-preview)
"""

import os
import sys
import json
import base64
import argparse
import requests
from datetime import datetime
from pathlib import Path

# API Configuration
API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL_NAME = "gemini-3-pro-image-preview"

# Supported configurations
ASPECT_RATIOS = ["1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9"]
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
            "Nano Banana Pro needs a Gemini API key to generate images.\n\n"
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
    Load an image file and return (base64_data, mime_type).

    This function reads an image from disk and converts it to base64 format
    for sending to the Gemini API for image editing/transformation.

    Args:
        image_path: Path to the image file (supports jpg, png, gif, webp)

    Returns:
        tuple: (base64_encoded_string, mime_type_string)

    Raises:
        FileNotFoundError: If the image file doesn't exist
    """
    import mimetypes

    # Convert to Path object for easier handling
    path = Path(image_path)

    # Check if file exists
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Detect mime type from file extension
    # Common types: image/jpeg, image/png, image/gif, image/webp
    mime_type = mimetypes.guess_type(image_path)[0] or "image/png"

    # Read the image file and encode as base64
    with open(path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    return image_data, mime_type

def optimize_prompt(raw_prompt: str, context: dict = None) -> str:
    """
    Optimize a raw prompt for Nano Banana Pro.
    Adds structure and detail for better image generation.
    """
    context = context or {}
    
    # Build optimized prompt parts
    parts = []
    
    # Main subject/request
    parts.append(raw_prompt.strip())
    
    # Add style context if provided
    if context.get("style"):
        parts.append(f"Style: {context['style']}")
    
    # Add quality enhancers based on content type
    content_type = context.get("content_type", "general")
    
    quality_enhancers = {
        "photo": "high-quality, professional photography, sharp focus, natural lighting",
        "illustration": "clean lines, professional illustration, detailed artwork",
        "logo": "clean, minimalist, professional logo design, vector-style",
        "infographic": "clear layout, professional infographic, readable text, organized structure",
        "ui": "modern UI design, clean interface, professional mockup",
        "icon": "clean icon design, simple, recognizable, consistent style",
        "marketing": "professional marketing material, eye-catching, brand-appropriate",
        "diagram": "clear diagram, labeled components, professional technical illustration",
        "general": "high-quality, detailed, professional"
    }
    
    enhancer = quality_enhancers.get(content_type, quality_enhancers["general"])
    parts.append(enhancer)
    
    # Add color context if provided
    if context.get("colors"):
        parts.append(f"Color palette: {context['colors']}")
    
    # Add mood/atmosphere if provided
    if context.get("mood"):
        parts.append(f"Mood: {context['mood']}")
    
    return ". ".join(parts)

def determine_settings(prompt: str, context: dict = None) -> dict:
    """
    Determine optimal aspect ratio and resolution based on content.
    """
    context = context or {}
    prompt_lower = prompt.lower()
    
    # Get explicit settings or use defaults
    aspect_ratio = context.get("aspect_ratio") or "1:1"
    resolution = context.get("resolution") or "2K"
    
    # Auto-detect aspect ratio based on content type (only if not explicitly set)
    if not context.get("aspect_ratio"):
        if any(word in prompt_lower for word in ["banner", "header", "hero", "landscape", "panorama", "cover"]):
            aspect_ratio = "16:9"
        elif any(word in prompt_lower for word in ["story", "mobile", "phone", "vertical", "portrait", "poster"]):
            aspect_ratio = "9:16"
        elif any(word in prompt_lower for word in ["social", "instagram", "square", "icon", "logo", "avatar"]):
            aspect_ratio = "1:1"
        elif any(word in prompt_lower for word in ["pinterest", "pin"]):
            aspect_ratio = "2:3"
        elif any(word in prompt_lower for word in ["ultrawide", "cinema", "cinematic"]):
            aspect_ratio = "21:9"
    
    # Auto-detect resolution based on use case
    if not context.get("resolution"):
        if any(word in prompt_lower for word in ["4k", "high-res", "print", "poster", "large"]):
            resolution = "4K"
        elif any(word in prompt_lower for word in ["thumbnail", "icon", "small", "preview"]):
            resolution = "1K"
    
    return {
        "aspect_ratio": aspect_ratio,
        "resolution": resolution
    }

def generate_image(
    prompt: str,
    input_image: str = None,
    input_images: list = None,
    output_path: str = None,
    aspect_ratio: str = None,
    resolution: str = None,
    content_type: str = None,
    style: str = None,
    colors: str = None,
    mood: str = None,
    use_search: bool = False,
    raw_prompt: bool = False
) -> dict:
    """
    Generate or edit an image using Nano Banana Pro (Gemini 3 Pro Image).

    This function supports TWO modes:
    1. TEXT-TO-IMAGE: Just provide a prompt to generate a new image
    2. IMAGE EDITING: Provide both a prompt AND input image(s) to transform/reference

    Args:
        prompt: The image generation/editing prompt
        input_image: Path to a single input image (backward compatible)
        input_images: List of input image paths for multi-reference style guidance
        output_path: Where to save the image (optional, will auto-generate if not provided)
        aspect_ratio: Image aspect ratio (auto-detected if not provided)
        resolution: Image resolution - 1K, 2K, or 4K (auto-detected if not provided)
        content_type: Type of content (photo, illustration, logo, infographic, ui, icon, marketing, diagram)
        style: Style description to apply
        colors: Color palette to use
        mood: Mood/atmosphere for the image
        use_search: Enable Google Search grounding for real-time data
        raw_prompt: If True, use prompt as-is without optimization

    Returns:
        dict with 'success', 'path', 'prompt_used', and optionally 'error'

    Examples:
        # Text-to-image (generate new image)
        generate_image("A sunset over mountains")

        # Image editing (single image)
        generate_image("Transform into Superman", input_image="photo.jpg")

        # Multi-reference style (multiple images)
        generate_image("A village scene", input_images=["ref1.png", "ref2.png"])
    """
    api_key = get_api_key()
    api_url = f"{API_BASE}/{MODEL_NAME}:generateContent"
    
    # Build context
    context = {
        "content_type": content_type,
        "style": style,
        "colors": colors,
        "mood": mood,
        "aspect_ratio": aspect_ratio,
        "resolution": resolution
    }
    
    # Optimize prompt unless raw mode
    if raw_prompt:
        final_prompt = prompt
    else:
        final_prompt = optimize_prompt(prompt, context)
    
    # Determine settings
    settings = determine_settings(prompt, context)
    final_aspect_ratio = aspect_ratio or settings["aspect_ratio"]
    final_resolution = resolution or settings["resolution"]
    
    # Validate settings
    if final_aspect_ratio not in ASPECT_RATIOS:
        return {"success": False, "error": f"Invalid aspect ratio. Use one of: {ASPECT_RATIOS}"}
    if final_resolution not in RESOLUTIONS:
        return {"success": False, "error": f"Invalid resolution. Use one of: {RESOLUTIONS}"}

    # Build the parts list for the API request
    # This will contain text prompt and optionally input image(s)
    parts = [{"text": final_prompt}]

    # Consolidate all input images into a single list
    all_images = []
    if input_images:
        all_images.extend(input_images)
    elif input_image:
        all_images.append(input_image)

    # Load and add each input image to parts
    for img_path in all_images:
        try:
            image_base64, image_mime_type = load_image_as_base64(img_path)
            parts.append({
                "inline_data": {
                    "mime_type": image_mime_type,
                    "data": image_base64
                }
            })
            print(f"📷 Input image loaded: {img_path} ({image_mime_type})")
        except FileNotFoundError as e:
            return {"success": False, "error": str(e)}
        except Exception as e:
            return {"success": False, "error": f"Failed to load input image: {str(e)}"}

    # Build request body (matches Gemini SDK pattern)
    request_body = {
        "contents": {
            "parts": parts  # Now includes image if provided
        },
        "generationConfig": {
            "responseModalities": ["TEXT", "IMAGE"],
            "imageConfig": {
                "aspectRatio": final_aspect_ratio,
                "imageSize": final_resolution
            }
        }
    }

    # Add Google Search grounding if requested
    if use_search:
        request_body["tools"] = [{"google_search": {}}]
    
    # Make API request
    try:
        response = requests.post(
            f"{api_url}?key={api_key}",
            headers={"Content-Type": "application/json"},
            json=request_body,
            timeout=300
        )
        response.raise_for_status()
        result = response.json()
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": f"API request failed: {str(e)}"}
    
    # Extract image data
    try:
        candidates = result.get("candidates", [])
        if not candidates:
            return {"success": False, "error": "No image generated", "response": result}
        
        parts = candidates[0].get("content", {}).get("parts", [])
        image_data = None
        text_response = None
        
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
    
    # Determine output path
    if not output_path:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ext = "png" if "png" in mime_type else "jpg"
        output_path = f"generated_image_{timestamp}.{ext}"
    
    # Ensure directory exists
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save image
    try:
        image_bytes = base64.b64decode(image_data)
        with open(output_path, "wb") as f:
            f.write(image_bytes)
    except Exception as e:
        return {"success": False, "error": f"Failed to save image: {str(e)}"}
    
    return {
        "success": True,
        "path": str(output_path.absolute()),
        "prompt_used": final_prompt,
        "aspect_ratio": final_aspect_ratio,
        "resolution": final_resolution,
        "text_response": text_response
    }


def main():
    parser = argparse.ArgumentParser(
        description="Generate and edit images with Nano Banana Pro (Gemini 3 Pro Image)"
    )
    parser.add_argument("prompt", help="Image generation/editing prompt")
    parser.add_argument("-o", "--output", help="Output file path")

    # Input image(s) for editing/transformation mode (can specify multiple)
    parser.add_argument("-i", "--input-image", dest="input_images", action="append",
                       help="Input image to edit/transform (can specify multiple -i flags for style references)")

    parser.add_argument("-a", "--aspect-ratio", choices=ASPECT_RATIOS, help="Aspect ratio")
    parser.add_argument("-r", "--resolution", choices=RESOLUTIONS, default="2K", help="Resolution")
    parser.add_argument("-t", "--type", dest="content_type",
                       choices=["photo", "illustration", "logo", "infographic", "ui", "icon", "marketing", "diagram"],
                       help="Content type for prompt optimization")
    parser.add_argument("-s", "--style", help="Style to apply")
    parser.add_argument("-c", "--colors", help="Color palette")
    parser.add_argument("--mood", help="Mood/atmosphere")
    parser.add_argument("--search", action="store_true", help="Enable Google Search grounding")
    parser.add_argument("--raw", action="store_true", help="Use prompt as-is without optimization")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    
    args = parser.parse_args()
    
    result = generate_image(
        prompt=args.prompt,
        input_images=args.input_images,  # Supports multiple -i flags for style references
        output_path=args.output,
        aspect_ratio=args.aspect_ratio,
        resolution=args.resolution,
        content_type=args.content_type,
        style=args.style,
        colors=args.colors,
        mood=args.mood,
        use_search=args.search,
        raw_prompt=args.raw
    )
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["success"]:
            print(f"✅ Image saved: {result['path']}")
            print(f"   Prompt: {result['prompt_used']}")
            print(f"   Settings: {result['aspect_ratio']} @ {result['resolution']}")
            if result.get("text_response"):
                print(f"   Model notes: {result['text_response']}")
        else:
            print(f"❌ Error: {result['error']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
