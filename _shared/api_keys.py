#!/usr/bin/env python3
"""
Shared API key management for Claude skills.

This module provides secure access to API keys via environment variables.
No hardcoded keys - each user sets their own.

Usage:
    from _shared.api_keys import get_gemini_key, get_openai_key

    api_key = get_gemini_key()  # Raises ValueError if not set

Environment Variables:
    GEMINI_API_KEY - For Gemini/Google AI services
    GOOGLE_API_KEY - Alternative for Gemini (takes precedence)
    OPENAI_API_KEY - For OpenAI services
"""

import os
from typing import Optional


def _load_dotenv() -> None:
    """
    Attempt to load .env file if python-dotenv is installed.

    This is optional - the module works without python-dotenv.
    Users who want .env support can: pip install python-dotenv
    """
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass  # python-dotenv is optional


def get_gemini_key() -> str:
    """
    Get Gemini API key from environment variables.

    Checks (in order of precedence per Google's documentation):
    1. GOOGLE_API_KEY - General Google API key
    2. GEMINI_API_KEY - Gemini-specific key

    Returns:
        str: The API key

    Raises:
        ValueError: If no API key is configured, with clear setup instructions

    Example:
        >>> api_key = get_gemini_key()
        >>> # Use api_key for Gemini API calls
    """
    _load_dotenv()

    key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")

    if not key:
        raise ValueError(
            "\n"
            "============================================================\n"
            "  GEMINI API KEY REQUIRED\n"
            "============================================================\n\n"
            "This skill needs a Gemini API key to work.\n\n"
            "SETUP (choose one):\n\n"
            "  1. Quick (temporary, current session only):\n"
            "     export GEMINI_API_KEY='your-key-here'\n\n"
            "  2. Permanent (add to shell profile):\n"
            "     echo 'export GEMINI_API_KEY=\"your-key\"' >> ~/.zshrc\n"
            "     source ~/.zshrc\n\n"
            "  3. Project .env file:\n"
            "     echo 'GEMINI_API_KEY=your-key' > .env\n"
            "     pip install python-dotenv  # enables .env support\n\n"
            "GET A KEY:\n"
            "  https://aistudio.google.com/apikey\n\n"
            "============================================================\n"
        )

    return key


def get_openai_key() -> str:
    """
    Get OpenAI API key from environment variables.

    Returns:
        str: The API key

    Raises:
        ValueError: If OPENAI_API_KEY is not set
    """
    _load_dotenv()

    key = os.environ.get("OPENAI_API_KEY")

    if not key:
        raise ValueError(
            "\n"
            "=" * 60 + "\n"
            "  OPENAI API KEY REQUIRED\n"
            "=" * 60 + "\n\n"
            "This skill needs an OpenAI API key to work.\n\n"
            "SETUP:\n"
            "  export OPENAI_API_KEY='your-key-here'\n\n"
            "Or add to ~/.zshrc for persistence.\n\n"
            "GET A KEY:\n"
            "  https://platform.openai.com/api-keys\n\n"
            "=" * 60 + "\n"
        )

    return key


def get_api_key(service: str) -> str:
    """
    Generic function to get API key for any service.

    Args:
        service: The service name (e.g., "gemini", "openai")

    Returns:
        str: The API key

    Raises:
        ValueError: If the corresponding env var is not set
    """
    service_map = {
        "gemini": get_gemini_key,
        "openai": get_openai_key,
    }

    getter = service_map.get(service.lower())
    if not getter:
        # For unknown services, try {SERVICE}_API_KEY pattern
        _load_dotenv()
        env_var = f"{service.upper()}_API_KEY"
        key = os.environ.get(env_var)
        if not key:
            raise ValueError(f"{env_var} environment variable not set")
        return key

    return getter()
