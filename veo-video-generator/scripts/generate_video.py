#!/usr/bin/env python3
"""
VEO Video Generator
Generate videos using Google VEO 3.1 API (Standard or Fast)
"""

import os
import sys
import time
import json
import base64
import argparse
from datetime import datetime
from pathlib import Path

# API Configuration - loaded from environment (no hardcoded keys)


def _load_dotenv():
    """Load .env file if python-dotenv is installed (optional)."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass


# Model configurations
MODELS = {
    "standard": {
        "name": "veo-3.1-generate-preview",
        "price_per_sec": 0.40,
        "description": "Best quality, 1-6 min generation"
    },
    "fast": {
        "name": "veo-3.1-fast-generate-preview",
        "price_per_sec": 0.15,
        "description": "Good quality, ~30 sec generation"
    }
}

ASPECT_RATIOS = ["16:9", "9:16", "1:1"]
DURATIONS = [4, 5, 6, 7, 8]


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
            "VEO Video Generator needs a Gemini API key.\n\n"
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
    """Load an image file and return (base64_data, mime_type)"""
    import mimetypes

    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    mime_type = mimetypes.guess_type(image_path)[0] or "image/png"

    with open(path, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    return image_data, mime_type


def generate_video(
    prompt: str,
    output_path: str = None,
    model: str = "standard",
    duration: int = 8,
    aspect_ratio: str = "16:9",
    generate_audio: bool = True,
    input_image: str = None
) -> dict:
    """
    Generate a video using VEO 3.1 API.

    Args:
        prompt: The video generation prompt
        output_path: Where to save the video (optional)
        model: "standard" ($0.40/sec) or "fast" ($0.15/sec)
        duration: Video duration in seconds (4-8)
        aspect_ratio: "16:9", "9:16", or "1:1"
        generate_audio: Whether to generate native audio
        input_image: Path to input image for image-to-video (optional)

    Returns:
        dict with 'success', 'path', 'generation_time', 'cost_estimate', etc.
    """
    try:
        from google import genai
        from google.genai.types import GenerateVideosConfig
    except ImportError:
        return {
            "success": False,
            "error": "google-genai SDK not installed. Run: pip3 install google-genai"
        }

    # Validate inputs
    if model not in MODELS:
        return {"success": False, "error": f"Invalid model. Use: {list(MODELS.keys())}"}

    if duration not in DURATIONS:
        return {"success": False, "error": f"Invalid duration. Use 4-8 seconds."}

    if aspect_ratio not in ASPECT_RATIOS:
        return {"success": False, "error": f"Invalid aspect ratio. Use: {ASPECT_RATIOS}"}

    model_config = MODELS[model]
    model_name = model_config["name"]
    price_per_sec = model_config["price_per_sec"]

    print(f"🎬 Starting video generation...")
    print(f"   Model: {model_name} ({model_config['description']})")
    print(f"   Duration: {duration} seconds")
    print(f"   Aspect Ratio: {aspect_ratio}")
    print(f"   Audio: {'Yes' if generate_audio else 'No'}")
    print(f"   Estimated cost: ${price_per_sec * duration:.2f}")
    print(f"   Prompt: {prompt[:100]}{'...' if len(prompt) > 100 else ''}")

    api_key = get_api_key()
    client = genai.Client(api_key=api_key)

    # Handle image-to-video
    image_data = None
    if input_image:
        try:
            image_base64, mime_type = load_image_as_base64(input_image)
            print(f"   Input image: {input_image}")
            # For image-to-video, we need to pass the image differently
            # This will be handled by the SDK
        except FileNotFoundError as e:
            return {"success": False, "error": str(e)}

    start_time = time.time()

    try:
        # Start video generation
        print(f"\n⏳ Generating video...")

        if input_image:
            # Image-to-video mode
            image_base64, mime_type = load_image_as_base64(input_image)
            operation = client.models.generate_videos(
                model=model_name,
                prompt=prompt,
                image={
                    "image_bytes": base64.b64decode(image_base64),
                    "mime_type": mime_type
                }
            )
        else:
            # Text-to-video mode - pass config with aspect ratio, duration, and audio settings
            video_config = GenerateVideosConfig(
                aspect_ratio=aspect_ratio,
                duration_seconds=duration,
                generate_audio=generate_audio
            )
            operation = client.models.generate_videos(
                model=model_name,
                prompt=prompt,
                config=video_config
            )

        print(f"   Operation: {operation.name}")

        # Poll until complete
        poll_count = 0
        while not operation.done:
            elapsed = int(time.time() - start_time)
            poll_count += 1
            print(f"   ⏱️  Waiting... ({elapsed}s elapsed)")
            time.sleep(10)
            operation = client.operations.get(operation)

        generation_time = int(time.time() - start_time)
        print(f"\n✅ Generation complete! ({generation_time}s)")

        # Check for errors
        if operation.error:
            return {
                "success": False,
                "error": f"Generation failed: {operation.error}",
                "generation_time": generation_time
            }

        # Download video
        if operation.response and hasattr(operation.response, 'generated_videos'):
            videos = operation.response.generated_videos
            if videos:
                video = videos[0]
                print(f"\n📥 Downloading video...")

                # Determine output path
                if not output_path:
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    output_path = f"generated_video_{timestamp}.mp4"

                # Ensure directory exists
                output_path = Path(output_path)
                output_path.parent.mkdir(parents=True, exist_ok=True)

                # Download and save
                client.files.download(file=video.video)
                video.video.save(str(output_path))

                cost_estimate = price_per_sec * duration

                print(f"✅ Video saved: {output_path}")
                print(f"   Cost: ${cost_estimate:.2f}")

                return {
                    "success": True,
                    "path": str(output_path.absolute()),
                    "prompt": prompt,
                    "model": model_name,
                    "model_type": model,
                    "duration": duration,
                    "aspect_ratio": aspect_ratio,
                    "generate_audio": generate_audio,
                    "generation_time": generation_time,
                    "cost_estimate": f"${cost_estimate:.2f}"
                }

        return {
            "success": False,
            "error": "No video in response",
            "generation_time": generation_time
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "generation_time": int(time.time() - start_time)
        }


def main():
    parser = argparse.ArgumentParser(
        description="Generate videos with VEO 3.1 (Standard or Fast)"
    )
    parser.add_argument("prompt", help="Video generation prompt")
    parser.add_argument("-o", "--output", help="Output file path")
    parser.add_argument(
        "--fast",
        action="store_true",
        help="Use Fast model ($0.15/sec) instead of Standard ($0.40/sec)"
    )
    parser.add_argument(
        "-d", "--duration",
        type=int,
        choices=DURATIONS,
        default=8,
        help="Video duration in seconds (4-8)"
    )
    parser.add_argument(
        "-a", "--aspect-ratio",
        choices=ASPECT_RATIOS,
        default="16:9",
        help="Aspect ratio"
    )
    parser.add_argument(
        "--audio",
        action="store_true",
        default=True,
        help="Generate native audio (default)"
    )
    parser.add_argument(
        "--no-audio",
        action="store_true",
        help="Don't generate audio"
    )
    parser.add_argument(
        "-i", "--image",
        help="Input image for image-to-video"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output result as JSON"
    )

    args = parser.parse_args()

    # Determine model
    model = "fast" if args.fast else "standard"

    # Determine audio setting
    generate_audio = not args.no_audio

    result = generate_video(
        prompt=args.prompt,
        output_path=args.output,
        model=model,
        duration=args.duration,
        aspect_ratio=args.aspect_ratio,
        generate_audio=generate_audio,
        input_image=args.image
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        if result["success"]:
            print(f"\n🎉 SUCCESS!")
            print(f"   Video: {result['path']}")
            print(f"   Model: {result['model_type']} ({result['model']})")
            print(f"   Duration: {result['duration']}s")
            print(f"   Generation time: {result['generation_time']}s")
            print(f"   Cost: {result['cost_estimate']}")
        else:
            print(f"\n❌ FAILED: {result['error']}")
            sys.exit(1)


if __name__ == "__main__":
    main()
