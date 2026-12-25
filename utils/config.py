"""
Configuration file for the Restaurant Menu Assistant.
Handles loading the system prompt from prompt.txt.
"""

from pathlib import Path


def load_system_prompt() -> str:
    """Load and return the system prompt."""
    prompt_path = Path(__file__).resolve().parent.parent / "prompt.txt"

    try:
        return prompt_path.read_text(encoding="utf-8").strip()
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"System prompt file not found: {prompt_path}"
        ) from exc
    except OSError as exc:
        raise RuntimeError(
            f"Unable to read system prompt file: {prompt_path}"
        ) from exc


def get_system_prompt() -> str:
    """Get the system prompt containing the user-query placeholder."""
    return load_system_prompt()


SYSTEM_PROMPT = get_system_prompt()
