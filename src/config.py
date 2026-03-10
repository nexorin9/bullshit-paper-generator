"""
Configuration module for Bullshit Paper Generator.
Handles environment variable loading and validation.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Get the base directory (project root)
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env file
load_dotenv()


class Config:
    """Application configuration."""

    def __init__(self):
        """Load configuration values from environment."""
        self.OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
        self.PORT: int = int(os.getenv("PORT", "8000"))
        self.DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
        self.LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
        self.PAPER_EXPIRY_DAYS: int = int(os.getenv("PAPER_EXPIRY_DAYS", "30"))

    def validate(self) -> tuple[bool, list[str]]:
        """
        Validate required configuration values.

        Returns:
            Tuple of (is_valid, list_of_missing_or_error_messages)
        """
        missing = []

        # Check required environment variables
        if not self.OPENAI_API_KEY or self.OPENAI_API_KEY == "your-openai-api-key-here":
            missing.append("OPENAI_API_KEY is not set. Please create a .env file with your OpenAI API key.")

        return len(missing) == 0, missing

    def get_port(self) -> int:
        """Get the server port."""
        return self.PORT

    def is_debug(self) -> bool:
        """Check if debug mode is enabled."""
        return self.DEBUG


def load_config() -> Config:
    """
    Load and validate configuration.

    Returns:
        Config instance if valid, raises ValueError if invalid.

    Raises:
        ValueError: If required configuration values are missing.
    """
    config = Config()
    is_valid, errors = config.validate()

    if not is_valid:
        error_msg = "Configuration validation failed:\n"
        error_msg += "\n".join(f"  - {error}" for error in errors)
        raise ValueError(error_msg)

    return config


# Global configuration instance
_config: Config | None = None


def get_config() -> Config:
    """
    Get or create the global configuration instance.

    Returns:
        Config instance.
    """
    global _config
    if _config is None:
        _config = load_config()
    return _config
