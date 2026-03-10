"""
Performance optimization and caching module for Bullshit Paper Generator.
Provides in-memory caching for frequently used academic phrases and templates.
"""

import time
import threading
from typing import Dict, Any, Optional, List
from functools import wraps


class LRUCache:
    """
    Thread-safe LRU cache implementation with TTL support.

    Args:
        max_size: Maximum number of items to keep in cache
        default_ttl: Default time-to-live for entries in seconds
    """

    def __init__(self, max_size: int = 100, default_ttl: int = 3600):
        self.max_size = max_size
        self.default_ttl = default_ttl
        self._cache: Dict[str, Dict[str, Any]] = {}
        self._order: List[str] = []
        self._lock = threading.Lock()

    def get(self, key: str) -> Optional[Any]:
        """
        Get an item from the cache.

        Args:
            key: Cache key

        Returns:
            Cached value or None if not found or expired
        """
        with self._lock:
            if key not in self._cache:
                return None

            entry = self._cache[key]

            # Check TTL
            if time.time() > entry['expires_at']:
                del self._cache[key]
                self._order.remove(key)
                return None

            # Move to end (most recently used)
            if key in self._order:
                self._order.remove(key)
            self._order.append(key)

            return entry['value']

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """
        Add an item to the cache.

        Args:
            key: Cache key
            value: Value to cache
            ttl: Time-to-live in seconds (uses default if not specified)
        """
        with self._lock:
            ttl = ttl or self.default_ttl

            # Remove oldest entries if at capacity
            while len(self._cache) >= self.max_size:
                oldest_key = self._order.pop(0) if self._order else None
                if oldest_key and oldest_key in self._cache:
                    del self._cache[oldest_key]

            self._cache[key] = {
                'value': value,
                'created_at': time.time(),
                'expires_at': time.time() + ttl
            }

            if key not in self._order:
                self._order.append(key)

    def delete(self, key: str) -> bool:
        """
        Remove an item from the cache.

        Args:
            key: Cache key

        Returns:
            True if key was removed, False otherwise
        """
        with self._lock:
            if key in self._cache:
                del self._cache[key]
                if key in self._order:
                    self._order.remove(key)
                return True
            return False

    def clear(self) -> None:
        """Clear all cache entries."""
        with self._lock:
            self._cache.clear()
            self._order.clear()

    def size(self) -> int:
        """Return number of items in cache."""
        with self._lock:
            return len(self._cache)

    def cleanup_expired(self) -> int:
        """
        Remove all expired entries.

        Returns:
            Number of entries removed
        """
        current_time = time.time()
        removed = 0

        with self._lock:
            keys_to_remove = []

            for key, entry in self._cache.items():
                if current_time > entry['expires_at']:
                    keys_to_remove.append(key)

            for key in keys_to_remove:
                del self._cache[key]
                if key in self._order:
                    self._order.remove(key)
                removed += 1

        return removed


# Global cache instance
global_cache = LRUCache(max_size=200, default_ttl=1800)


def cached(ttl: int = 60, key_prefix: str = ""):
    """
    Decorator for caching function results.

    Args:
        ttl: Time-to-live in seconds
        key_prefix: Prefix for cache keys

    Returns:
        Decorator function
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key from function name and arguments
            cache_key = f"{key_prefix}:{func.__name__}:{str(args)}:{sorted(kwargs.items())}"

            # Try to get cached result
            cached_value = global_cache.get(cache_key)
            if cached_value is not None:
                return cached_value

            # Call function and cache result
            result = func(*args, **kwargs)
            global_cache.set(cache_key, result, ttl)
            return result

        return wrapper
    return decorator


def async_cached(ttl: int = 60, key_prefix: str = ""):
    """
    Decorator for caching async function results.

    Args:
        ttl: Time-to-live in seconds
        key_prefix: Prefix for cache keys

    Returns:
        Async decorator function
    """

    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Generate cache key from function name and arguments
            cache_key = f"{key_prefix}:{func.__name__}:{str(args)}:{sorted(kwargs.items())}"

            # Try to get cached result
            cached_value = global_cache.get(cache_key)
            if cached_value is not None:
                return cached_value

            # Call function and cache result
            result = await func(*args, **kwargs)
            global_cache.set(cache_key, result, ttl)
            return result

        return wrapper
    return decorator


# Predefined academic phrases for caching
ACADEMIC_PHRASES = {
    "intro_openers": [
        "The study of {topic} has emerged as a significant area of research in recent years.",
        "Recent advancements in {topic} have opened new avenues for exploration and discovery.",
  "Over the past decade, {topic} has become a focal point in academic discourse.",
        "Understanding the nuances of {topic} is crucial for advancing related fields.",
        "The intersection of {topic} with traditional methodologies presents fascinating opportunities."
    ],
    "methodology_phrases": [
        "Our methodology involves a comprehensive analysis of {topic} through multiple lenses.",
        "We employed a mixed-methods approach to examine the complexities of {topic}.",
        "Data collection for this study focused on {topic} using standardized protocols.",
        "The analytical framework applied to {topic} draws from both qualitative and quantitative traditions."
    ],
    "conclusion_phrases": [
        "In conclusion, our findings suggest that {topic} warrants further investigation.",
        "The implications of our research highlight the importance of {topic} in broader contexts.",
        "Future studies should continue to explore the multifaceted nature of {topic}."
    ]
}

# Cache these phrases with longer TTL
def get_academic_phrases() -> Dict[str, List[str]]:
    """Get cached academic phrases."""
    phrases = global_cache.get("academic_phrases")
    if phrases is not None:
        return phrases

    # Populate cache
    global_cache.set("academic_phrases", ACADEMIC_PHRASES, ttl=7200)  # 2 hours TTL
    return ACADEMIC_PHRASES


def get_section_template(section_type: str) -> Optional[str]:
    """
    Get a cached template for a paper section.

    Args:
        section_type: Type of section (abstract, introduction, methodology, etc.)

    Returns:
        Template string or None if not found
    """
    templates = {
        "abstract": "This paper explores {topic} in depth. Our analysis reveals significant patterns that challenge conventional wisdom.",
        "introduction": "Introduction to {topic}. The field has seen rapid growth recently. We present a comprehensive framework for understanding this phenomenon.",
        "methodology": "Our methodology involves analyzing {topic} through multiple lenses. We collected data from various sources and applied advanced analytical techniques.",
        "conclusion": "Conclusion: {topic} is fascinating and warrants further research."
    }

    template = global_cache.get(f"section_template:{section_type}")
    if template is not None:
        return template

    if section_type in templates:
        global_cache.set(f"section_template:{section_type}", templates[section_type], ttl=3600)
        return templates[section_type]

    return None


def cache_section_generation(section_type: str, topic: str, content: str) -> str:
    """
    Cache a generated section for future use.

    Args:
        section_type: Type of section
        topic: The topic being discussed
        content: Generated content

    Returns:
        The cached content
    """
    cache_key = f"section:{section_type}:{topic}"
    global_cache.set(cache_key, content, ttl=1800)  # 30 minutes TTL
    return content


def get_cached_section(section_type: str, topic: str) -> Optional[str]:
    """
    Get a cached section if available.

    Args:
        section_type: Type of section
        topic: The topic being discussed

    Returns:
        Cached content or None
    """
    cache_key = f"section:{section_type}:{topic}"
    return global_cache.get(cache_key)


def get_cache_stats() -> Dict[str, Any]:
    """
    Get current cache statistics.

    Returns:
        Dictionary with cache metrics
    """
    return {
        "size": global_cache.size(),
        "max_size": global_cache.max_size,
        "default_ttl": global_cache.default_ttl,
        "entries": list(global_cache._cache.keys())[:10]  # Show first 10 keys
    }


def clear_cache() -> None:
    """Clear the entire cache."""
    global_cache.clear()


def warmup_cache() -> int:
    """
    Pre-populate the cache with common phrases and templates.

    Returns:
        Number of entries cached
    """
    get_academic_phrases()

    # Cache some templates
    for section in ["abstract", "introduction", "methodology", "conclusion"]:
        get_section_template(section)

    return global_cache.size()
