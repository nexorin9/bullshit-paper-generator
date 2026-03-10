"""
Structured logging module for Bullshit Paper Generator.
Provides file and console handlers with timestamp tracking.
"""

import os
import sys
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any

# Get the base directory (project root)
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory for logs
LOGS_DIR = BASE_DIR / "logs"
LOGS_DIR.mkdir(exist_ok=True)

# Metrics storage for tracking generation success/failure rates
_metrics: Dict[str, Any] = {
    "total_requests": 0,
    "successful_generations": 0,
    "failed_generations": 0,
    "api_failures": 0,
    "rate_limit_errors": 0,
}

# Timing storage for API response times
_api_timing: Dict[str, float] = {}


def get_logger(name: str = __name__, level: Optional[int] = None) -> logging.Logger:
    """
    Create and configure a logger with both file and console handlers.

    Args:
        name: Logger name (default: module name)
        level: Logging level (default: INFO or DEBUG based on environment)

    Returns:
        Configured logger instance.
    """
    if level is None:
        debug_mode = os.getenv("DEBUG", "false").lower() == "true"
        level = logging.DEBUG if debug_mode else logging.INFO

    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Remove existing handlers to avoid duplicates
    if logger.handlers:
        return logger

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    console_handler.setFormatter(console_format)

    # File handler (logs to file with rotation-like behavior via date suffix)
    log_file = LOGS_DIR / f"app_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(level)
    file_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s'
    )
    file_handler.setFormatter(file_format)

    # Add handlers to logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


def log_request(method: str, path: str, response_time_ms: Optional[float] = None):
    """
    Log an API request with timestamp and response time.

    Args:
        method: HTTP method (GET, POST, etc.)
        path: Request path
        response_time_ms: Response time in milliseconds (optional)
    """
    logger = get_logger("request")
    if response_time_ms is not None:
        logger.info(f"{method} {path} - {response_time_ms:.2f}ms")
    else:
        logger.info(f"{method} {path}")


def log_generation_success():
    """Track a successful paper generation."""
    _metrics["total_requests"] += 1
    _metrics["successful_generations"] += 1


def log_generation_failure(error_type: str = "unknown"):
    """
    Track a failed paper generation.

    Args:
        error_type: Type of failure (e.g., 'api_error', 'rate_limit', 'validation')
    """
    _metrics["total_requests"] += 1
    if error_type == "rate_limit":
        _metrics["rate_limit_errors"] += 1
    elif error_type == "api_error":
        _metrics["api_failures"] += 1
    else:
        _metrics["failed_generations"] += 1


def log_api_call(start_time: float, end_time: float):
    """
    Log an API call with timing information.

    Args:
        start_time: Start timestamp (from time.time())
        end_time: End timestamp (from time.time())
    """
    import time
    elapsed = (end_time - start_time) * 1000  # Convert to milliseconds
    _api_timing["last_call_ms"] = elapsed


def get_metrics() -> Dict[str, Any]:
    """
    Get current generation metrics.

    Returns:
        Dictionary with metric values.
    """
    total = _metrics["total_requests"]
    success_rate = (
        _metrics["successful_generations"] / total * 100
        if total > 0 else 0
    )
    return {
        "total_requests": total,
        "successful_generations": _metrics["successful_generations"],
        "failed_generations": _metrics["failed_generations"],
        "api_failures": _metrics["api_failures"],
        "rate_limit_errors": _metrics["rate_limit_errors"],
        "success_rate_percent": round(success_rate, 2)
    }


def reset_metrics():
    """Reset all metrics to zero."""
    global _metrics
    _metrics = {
        "total_requests": 0,
        "successful_generations": 0,
        "failed_generations": 0,
        "api_failures": 0,
        "rate_limit_errors": 0,
    }


def get_api_timing() -> Dict[str, Any]:
    """
    Get API timing information.

    Returns:
        Dictionary with timing data.
    """
    return {
        "last_call_ms": _api_timing.get("last_call_ms")
    }
