#!/usr/bin/env python3
"""
Sora 2 Video Generation Script
==============================
Generate professional-quality videos using OpenAI's Sora 2 API.

Usage:
    python sora_generate.py generate "A cat on a motorcycle" --model sora-2 --seconds 4
    python sora_generate.py status video_abc123
    python sora_generate.py download video_abc123 --output ~/Desktop/my_video.mp4
    python sora_generate.py remix video_abc123 "Change the cat to orange"
    python sora_generate.py extract-frame ~/video.mp4 --resize 720x1280
    python sora_generate.py list
    python sora_generate.py delete video_abc123
"""

import os
import sys
import time
import json
import argparse
import base64
from pathlib import Path
from datetime import datetime

# --- Configuration ---


def _load_dotenv():
    """Load .env file if python-dotenv is installed (optional)."""
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass


def get_api_key():
    """
    Get OpenAI API key from environment variables.

    Raises:
        ValueError: If OPENAI_API_KEY is not set
    """
    _load_dotenv()
    key = os.environ.get("OPENAI_API_KEY")

    if not key:
        raise ValueError(
            "\n"
            "============================================================\n"
            "  OPENAI API KEY REQUIRED\n"
            "============================================================\n\n"
            "Sora-2 video generator needs an OpenAI API key.\n\n"
            "SETUP:\n"
            "  export OPENAI_API_KEY='your-key-here'\n\n"
            "Or add to ~/.zshrc for persistence:\n"
            "  echo 'export OPENAI_API_KEY=\"your-key\"' >> ~/.zshrc\n"
            "  source ~/.zshrc\n\n"
            "GET A KEY:\n"
            "  https://platform.openai.com/api-keys\n\n"
            "============================================================\n"
        )
    return key


# API key loaded from environment (no hardcoded keys!)
OPENAI_API_KEY = get_api_key()

# Default output directory for generated videos
DEFAULT_OUTPUT_DIR = Path.home() / "Desktop" / "sora-videos"

# API Base URL
API_BASE = "https://api.openai.com/v1"

# --- Model Configuration ---
MODELS = {
    "sora-2": {
        "name": "sora-2",
        "description": "Fast iteration, good quality ($0.10/sec)",
        "resolutions": ["1280x720", "720x1280"],
        "price_per_second": 0.10,
    },
    "sora-2-pro": {
        "name": "sora-2-pro",
        "description": "Production quality, highest fidelity ($0.30-0.50/sec)",
        "resolutions": ["1280x720", "720x1280", "1024x1792", "1792x1024"],
        "price_per_second": 0.30,  # Base price for standard resolutions
        # Higher resolutions (1024x1792, 1792x1024) cost $0.50/sec
        "price_by_resolution": {
            "1280x720": 0.30,
            "720x1280": 0.30,
            "1024x1792": 0.50,
            "1792x1024": 0.50,
        },
    },
}

# Valid durations in seconds
VALID_DURATIONS = ["4", "8", "12"]


def ensure_output_dir():
    """Create the output directory if it doesn't exist."""
    DEFAULT_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return DEFAULT_OUTPUT_DIR


def get_headers():
    """Get the API request headers."""
    return {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }


def get_multipart_headers():
    """Get headers for multipart form data (used with image uploads)."""
    return {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
    }


def api_request(method, endpoint, data=None, files=None, stream=False):
    """
    Make an API request to OpenAI.

    Args:
        method: HTTP method (GET, POST, DELETE)
        endpoint: API endpoint (e.g., /videos)
        data: JSON data for POST requests
        files: File data for multipart uploads
        stream: Whether to stream the response

    Returns:
        Response data (dict) or binary content for downloads
    """
    import urllib.request
    import urllib.error
    import ssl

    # Create SSL context that handles macOS certificate issues
    ssl_context = ssl.create_default_context()
    try:
        import certifi
        ssl_context.load_verify_locations(certifi.where())
    except ImportError:
        # If certifi not available, use unverified context (less secure but works)
        ssl_context = ssl._create_unverified_context()

    url = f"{API_BASE}{endpoint}"

    if files:
        # Handle multipart form data for image uploads
        import mimetypes
        boundary = "----WebKitFormBoundary" + str(int(time.time() * 1000))

        body = b""
        for key, value in data.items():
            body += f"--{boundary}\r\n".encode()
            body += f'Content-Disposition: form-data; name="{key}"\r\n\r\n'.encode()
            body += f"{value}\r\n".encode()

        if files.get("input_reference"):
            file_path = files["input_reference"]
            mime_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
            filename = os.path.basename(file_path)

            body += f"--{boundary}\r\n".encode()
            body += f'Content-Disposition: form-data; name="input_reference"; filename="{filename}"\r\n'.encode()
            body += f"Content-Type: {mime_type}\r\n\r\n".encode()

            with open(file_path, "rb") as f:
                body += f.read()
            body += b"\r\n"

        body += f"--{boundary}--\r\n".encode()

        headers = get_multipart_headers()
        headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"

        req = urllib.request.Request(url, data=body, headers=headers, method=method)
    else:
        headers = get_headers()

        if data:
            body = json.dumps(data).encode("utf-8")
            req = urllib.request.Request(url, data=body, headers=headers, method=method)
        else:
            req = urllib.request.Request(url, headers=headers, method=method)

    try:
        with urllib.request.urlopen(req, timeout=300, context=ssl_context) as response:
            if stream:
                return response.read()
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        try:
            error_data = json.loads(error_body)
            error_msg = error_data.get("error", {}).get("message", error_body)
        except:
            error_msg = error_body
        raise Exception(f"API Error ({e.code}): {error_msg}")


def generate_video(
    prompt: str,
    model: str = "sora-2",
    size: str = "1280x720",
    seconds: str = "4",
    image_reference: str = None,
) -> dict:
    """
    Generate a new video from a text prompt.

    Args:
        prompt: The text prompt describing the video
        model: Model to use (sora-2 or sora-2-pro)
        size: Video resolution (e.g., 1280x720, 720x1280)
        seconds: Video duration (4, 8, or 12)
        image_reference: Optional path to an image to use as the first frame

    Returns:
        dict with video job info including 'id' and 'status'

    Example:
        >>> result = generate_video("A cat riding a skateboard", model="sora-2", seconds="8")
        >>> print(result["id"])  # video_abc123
    """
    # Validate model
    if model not in MODELS:
        raise ValueError(f"Invalid model. Choose from: {list(MODELS.keys())}")

    # Validate resolution for the model
    if size not in MODELS[model]["resolutions"]:
        raise ValueError(
            f"Invalid size for {model}. Choose from: {MODELS[model]['resolutions']}"
        )

    # Validate duration
    if seconds not in VALID_DURATIONS:
        raise ValueError(f"Invalid duration. Choose from: {VALID_DURATIONS}")

    data = {
        "model": model,
        "prompt": prompt,
        "size": size,
        "seconds": seconds,
    }

    if image_reference:
        # Use multipart form data for image upload
        files = {"input_reference": image_reference}
        return api_request("POST", "/videos", data=data, files=files)
    else:
        return api_request("POST", "/videos", data=data)


def check_status(video_id: str) -> dict:
    """
    Check the status of a video generation job.

    Args:
        video_id: The ID of the video job

    Returns:
        dict with current status, progress, and other info

    Status values:
        - queued: Job is waiting to start
        - in_progress: Video is being generated
        - completed: Video is ready to download
        - failed: Generation failed (check 'error' field)
    """
    return api_request("GET", f"/videos/{video_id}")


def wait_for_completion(video_id: str, poll_interval: int = 10, timeout: int = 600) -> dict:
    """
    Wait for a video generation to complete.

    Args:
        video_id: The ID of the video job
        poll_interval: Seconds between status checks (default: 10)
        timeout: Maximum seconds to wait (default: 600 = 10 minutes)

    Returns:
        dict with final status

    Raises:
        TimeoutError if the video doesn't complete within timeout
        Exception if the generation fails
    """
    start_time = time.time()

    while True:
        status = check_status(video_id)

        # Print progress
        progress = status.get("progress", 0)
        status_text = status.get("status", "unknown")

        bar_length = 30
        filled = int((progress / 100) * bar_length)
        bar = "=" * filled + "-" * (bar_length - filled)

        print(f"\r[{bar}] {progress}% - {status_text}", end="", flush=True)

        if status_text == "completed":
            print()  # New line after progress bar
            return status

        if status_text == "failed":
            print()
            error = status.get("error", {}).get("message", "Unknown error")
            raise Exception(f"Video generation failed: {error}")

        # Check timeout
        elapsed = time.time() - start_time
        if elapsed > timeout:
            print()
            raise TimeoutError(f"Video generation timed out after {timeout} seconds")

        time.sleep(poll_interval)


def download_video(video_id: str, output_path: str = None, variant: str = "video") -> str:
    """
    Download a completed video.

    Args:
        video_id: The ID of the completed video
        output_path: Where to save the file (default: ~/Desktop/sora-videos/{video_id}.mp4)
        variant: What to download - "video", "thumbnail", or "spritesheet"

    Returns:
        Path to the downloaded file
    """
    ensure_output_dir()

    if output_path is None:
        # Generate filename based on timestamp and video ID
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        ext_map = {"video": "mp4", "thumbnail": "webp", "spritesheet": "jpg"}
        ext = ext_map.get(variant, "mp4")

        output_path = DEFAULT_OUTPUT_DIR / f"sora_{timestamp}_{video_id[:8]}.{ext}"

    output_path = Path(output_path)

    # Download the content
    endpoint = f"/videos/{video_id}/content"
    if variant != "video":
        endpoint += f"?variant={variant}"

    content = api_request("GET", endpoint, stream=True)

    # Save to file
    with open(output_path, "wb") as f:
        f.write(content)

    print(f"Downloaded: {output_path}")
    return str(output_path)


def remix_video(video_id: str, new_prompt: str) -> dict:
    """
    Remix an existing video with modifications.

    This reuses the original video's structure while applying changes
    from the new prompt. Best for single, focused modifications.

    Args:
        video_id: The ID of the completed video to remix
        new_prompt: Description of the change (e.g., "Change the cat to orange")

    Returns:
        dict with new video job info

    Tips:
        - Make ONE change at a time for best results
        - Be specific: "same shot, change palette to teal and rust"
        - Reference what to keep: "same lighting, new action: character waves"
    """
    return api_request("POST", f"/videos/{video_id}/remix", data={"prompt": new_prompt})


def list_videos(limit: int = 20, after: str = None, order: str = "desc") -> dict:
    """
    List your generated videos.

    Args:
        limit: Maximum number of videos to return (default: 20)
        after: Video ID to start after (for pagination)
        order: Sort order - "asc" or "desc" (default: desc = newest first)

    Returns:
        dict with 'data' array of video objects
    """
    params = f"?limit={limit}&order={order}"
    if after:
        params += f"&after={after}"

    return api_request("GET", f"/videos{params}")


def delete_video(video_id: str) -> dict:
    """
    Delete a video from OpenAI's storage.

    Args:
        video_id: The ID of the video to delete

    Returns:
        dict confirming deletion
    """
    return api_request("DELETE", f"/videos/{video_id}")


def estimate_cost(model: str, seconds: str, resolution: str = None) -> float:
    """
    Estimate the cost of a video generation.

    Args:
        model: Model name (sora-2 or sora-2-pro)
        seconds: Duration in seconds (4, 8, or 12)
        resolution: Optional resolution (e.g., "1280x720") for accurate pricing

    Returns:
        Estimated cost in USD
    """
    if model not in MODELS:
        raise ValueError(f"Invalid model: {model}")

    model_info = MODELS[model]

    # Check for resolution-based pricing (sora-2-pro has different prices for different resolutions)
    if resolution and "price_by_resolution" in model_info:
        price_per_sec = model_info["price_by_resolution"].get(
            resolution, model_info["price_per_second"]
        )
    else:
        price_per_sec = model_info["price_per_second"]

    return price_per_sec * int(seconds)


def extract_frame(video_path: str, output_path: str = None, resize: str = None) -> str:
    """
    Extract the last frame from a video for chaining.

    This is essential for creating videos longer than 12 seconds by using
    the last frame as the first frame reference of the next clip.

    Args:
        video_path: Path to the source video
        output_path: Where to save the frame (default: same directory as video)
        resize: Optional resize to Sora resolution (e.g., "720x1280", "1280x720")

    Returns:
        Path to the extracted frame

    Requires:
        - ffmpeg (for frame extraction)
        - sips (macOS, for resizing)
    """
    import subprocess

    video_path = Path(video_path).expanduser().resolve()

    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    # Default output path
    if output_path is None:
        output_path = video_path.parent / f"{video_path.stem}_last_frame.jpg"
    else:
        output_path = Path(output_path).expanduser().resolve()

    # Extract last frame using ffmpeg
    # -sseof -0.1 seeks to 0.1 seconds before end of file
    cmd = [
        "ffmpeg", "-y",  # -y to overwrite
        "-sseof", "-0.1",
        "-i", str(video_path),
        "-frames:v", "1",
        "-update", "1",
        str(output_path)
    ]

    print(f"Extracting last frame from: {video_path.name}")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        raise Exception(f"ffmpeg failed: {result.stderr}")

    print(f"Frame saved: {output_path}")

    # Resize if requested
    if resize:
        # Parse resize format (WIDTHxHEIGHT)
        try:
            width, height = resize.lower().split("x")
            width, height = int(width), int(height)
        except ValueError:
            raise ValueError(f"Invalid resize format. Use WIDTHxHEIGHT (e.g., 720x1280)")

        # sips uses height, width order for -z
        resize_cmd = [
            "sips", "-z", str(height), str(width),
            str(output_path),
            "--out", str(output_path)
        ]

        print(f"Resizing to {width}x{height}...")
        result = subprocess.run(resize_cmd, capture_output=True, text=True)

        if result.returncode != 0:
            raise Exception(f"sips failed: {result.stderr}")

        print(f"Resized to: {width}x{height}")

    return str(output_path)


def print_models():
    """Print available models and their specifications."""
    print("\n=== Available Sora 2 Models ===\n")

    for model_id, info in MODELS.items():
        print(f"Model: {model_id}")
        print(f"  {info['description']}")
        print(f"  Resolutions: {', '.join(info['resolutions'])}")

        # Show tiered pricing if available
        if "price_by_resolution" in info:
            print("  Pricing by resolution:")
            for res, price in info["price_by_resolution"].items():
                print(f"    {res}: ${price:.2f}/second")
        else:
            print(f"  Price: ${info['price_per_second']:.2f}/second")
        print()

    print("Durations: 4, 8, or 12 seconds")
    print("\nCost examples (standard resolutions 1280x720, 720x1280):")
    for model in MODELS:
        for duration in ["4", "8", "12"]:
            cost = estimate_cost(model, duration, "1280x720")
            print(f"  {model}, {duration}s: ${cost:.2f}")

    print("\nCost examples (higher resolutions 1024x1792, 1792x1024 - sora-2-pro only):")
    for duration in ["4", "8", "12"]:
        cost = estimate_cost("sora-2-pro", duration, "1024x1792")
        print(f"  sora-2-pro, {duration}s: ${cost:.2f}")


# --- CLI Interface ---

def main():
    parser = argparse.ArgumentParser(
        description="Sora 2 Video Generation CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Generate a video:
    python sora_generate.py generate "A cat on a motorcycle" --model sora-2 --seconds 8

  Generate with image reference:
    python sora_generate.py generate "She turns and smiles" --image ~/photo.jpg

  Check status:
    python sora_generate.py status video_abc123

  Download when ready:
    python sora_generate.py download video_abc123

  Remix an existing video:
    python sora_generate.py remix video_abc123 "Change the color to blue"

  List your videos:
    python sora_generate.py list

  Show available models:
    python sora_generate.py models
"""
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Generate command
    gen_parser = subparsers.add_parser("generate", help="Generate a new video")
    gen_parser.add_argument("prompt", help="Text prompt for the video")
    gen_parser.add_argument("--model", "-m", default="sora-2", choices=list(MODELS.keys()),
                           help="Model to use (default: sora-2)")
    gen_parser.add_argument("--size", "-s", default="1280x720",
                           help="Resolution (default: 1280x720)")
    gen_parser.add_argument("--seconds", "-d", default="4", choices=VALID_DURATIONS,
                           help="Duration in seconds (default: 4)")
    gen_parser.add_argument("--image", "-i", help="Path to image for first frame reference")
    gen_parser.add_argument("--wait", "-w", action="store_true",
                           help="Wait for completion and download")
    gen_parser.add_argument("--output", "-o", help="Output path (only with --wait)")

    # Status command
    status_parser = subparsers.add_parser("status", help="Check video generation status")
    status_parser.add_argument("video_id", help="Video ID to check")

    # Download command
    dl_parser = subparsers.add_parser("download", help="Download a completed video")
    dl_parser.add_argument("video_id", help="Video ID to download")
    dl_parser.add_argument("--output", "-o", help="Output file path")
    dl_parser.add_argument("--variant", "-v", default="video",
                          choices=["video", "thumbnail", "spritesheet"],
                          help="What to download (default: video)")

    # Remix command
    remix_parser = subparsers.add_parser("remix", help="Remix an existing video")
    remix_parser.add_argument("video_id", help="Video ID to remix")
    remix_parser.add_argument("prompt", help="Description of the change")
    remix_parser.add_argument("--wait", "-w", action="store_true",
                             help="Wait for completion and download")

    # List command
    list_parser = subparsers.add_parser("list", help="List your videos")
    list_parser.add_argument("--limit", "-l", type=int, default=20, help="Max videos to list")
    list_parser.add_argument("--after", "-a", help="Paginate after this video ID")

    # Delete command
    del_parser = subparsers.add_parser("delete", help="Delete a video")
    del_parser.add_argument("video_id", help="Video ID to delete")

    # Models command
    subparsers.add_parser("models", help="Show available models and pricing")

    # Extract frame command (for chaining)
    extract_parser = subparsers.add_parser("extract-frame", help="Extract last frame for chaining")
    extract_parser.add_argument("video_path", help="Path to the video file")
    extract_parser.add_argument("--output", "-o", help="Output path for the frame")
    extract_parser.add_argument("--resize", "-r",
                                help="Resize to Sora resolution (e.g., 720x1280, 1280x720)")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    try:
        if args.command == "generate":
            print(f"Generating video with {args.model}...")
            print(f"  Prompt: {args.prompt[:100]}{'...' if len(args.prompt) > 100 else ''}")
            print(f"  Size: {args.size}, Duration: {args.seconds}s")
            print(f"  Estimated cost: ${estimate_cost(args.model, args.seconds, args.size):.2f}")
            print()

            result = generate_video(
                prompt=args.prompt,
                model=args.model,
                size=args.size,
                seconds=args.seconds,
                image_reference=args.image,
            )

            video_id = result["id"]
            print(f"Video job started: {video_id}")
            print(f"Status: {result['status']}")

            if args.wait:
                print("\nWaiting for completion...")
                wait_for_completion(video_id)
                print("\nDownloading video...")
                path = download_video(video_id, args.output)
                print(f"\nDone! Video saved to: {path}")
            else:
                print(f"\nTo check status: python sora_generate.py status {video_id}")
                print(f"To download when ready: python sora_generate.py download {video_id}")

        elif args.command == "status":
            result = check_status(args.video_id)
            print(json.dumps(result, indent=2))

        elif args.command == "download":
            path = download_video(args.video_id, args.output, args.variant)
            print(f"Downloaded to: {path}")

        elif args.command == "remix":
            print(f"Remixing video {args.video_id}...")
            print(f"  Change: {args.prompt}")

            result = remix_video(args.video_id, args.prompt)
            new_id = result["id"]
            print(f"\nNew video job started: {new_id}")

            if args.wait:
                print("\nWaiting for completion...")
                wait_for_completion(new_id)
                print("\nDownloading remixed video...")
                path = download_video(new_id)
                print(f"\nDone! Video saved to: {path}")

        elif args.command == "list":
            result = list_videos(limit=args.limit, after=args.after)
            videos = result.get("data", [])

            if not videos:
                print("No videos found.")
            else:
                print(f"\n{'ID':<50} {'Status':<12} {'Model':<12} {'Created'}")
                print("-" * 90)
                for v in videos:
                    created = datetime.fromtimestamp(v.get("created_at", 0)).strftime("%Y-%m-%d %H:%M")
                    print(f"{v['id']:<50} {v.get('status', 'unknown'):<12} {v.get('model', 'unknown'):<12} {created}")

        elif args.command == "delete":
            result = delete_video(args.video_id)
            print(f"Deleted video: {args.video_id}")

        elif args.command == "models":
            print_models()

        elif args.command == "extract-frame":
            path = extract_frame(
                video_path=args.video_path,
                output_path=args.output,
                resize=args.resize,
            )
            print(f"\nFrame ready for chaining: {path}")
            print(f"\nNext step: python sora_generate.py generate \"Your prompt\" --image {path}")

    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
