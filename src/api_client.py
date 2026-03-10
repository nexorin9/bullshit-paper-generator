"""
OpenAI API client for generating academic paper content.
"""

import os
import hashlib
from typing import Optional
from openai import OpenAI, RateLimitError
from dotenv import load_dotenv

try:
    from . import cache as paper_cache
except ImportError:
    import cache as paper_cache

load_dotenv()

class OpenAIClient:
    """Client for interacting with OpenAI API."""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the OpenAI client.

        Args:
            api_key: OpenAI API key. If not provided, uses OPENAI_API_KEY env var.
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "OPENAI_API_KEY not found. Please set it as an environment variable "
                "or pass it to the constructor."
            )
        self.client = OpenAI(api_key=self.api_key)

    def _generate_text(self, prompt: str, model: str = "gpt-3.5-turbo") -> str:
        """
        Generate text using OpenAI API.

        Args:
            prompt: The prompt to send to the API.
            model: The model to use for generation.

        Returns:
            Generated text response from the API.

        Raises:
            RateLimitError: If rate limit is exceeded.
            Exception: For other API errors.
        """
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an academic paper generator. Generate professional, scholarly text."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except RateLimitError as e:
            raise RateLimitError(f"Rate limit exceeded: {e}") from e
        except Exception as e:
            raise Exception(f"OpenAI API error: {e}") from e

    def _generate_text_cached(self, prompt: str, model: str = "gpt-3.5-turbo", ttl: int = 1800) -> str:
        """
        Generate text using OpenAI API with caching support.

        Args:
            prompt: The prompt to send to the API.
            model: The model to use for generation.
            ttl: Time-to-live in seconds (default: 30 minutes).

        Returns:
            Generated text response from the API (cached if available).
        """
        # Generate cache key from prompt hash
        prompt_hash = hashlib.md5(prompt.encode()).hexdigest()
        cache_key = f"openai:{model}:{prompt_hash}"

        # Try cached result
        cached = paper_cache.global_cache.get(cache_key)
        if cached is not None:
            return cached

        # Generate and cache the result
        result = self._generate_text(prompt, model)
        paper_cache.global_cache.set(cache_key, result, ttl)
        return result

    def generate_abstract(self, topic: str) -> str:
        """
        Generate a 150-word academic abstract for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated abstract text.
        """
        prompt = f"""Generate an academic abstract (approximately 150 words) about {topic}.

Requirements:
- Use formal academic language
- Include: background, objective, methodology, key findings, conclusion
- Do not include citations or references
- Write in a single paragraph"""

        return self._generate_text(prompt)

    def generate_introduction(self, topic: str) -> str:
        """
        Generate a 300-word introduction section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated introduction text.
        """
        prompt = f"""Generate an academic introduction section (approximately 300 words) about {topic}.

Requirements:
- Include background and context
- State the research problem
- Present the purpose of the study
- Mention significance/relevance
- End with a brief overview of the paper structure
- Use formal academic language"""

        return self._generate_text(prompt)

    def generate_methodology(self, topic: str) -> str:
        """
        Generate a 500-word methodology section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated methodology text.
        """
        prompt = f"""Generate an academic methodology section (approximately 500 words) about {topic}.

Requirements:
- Describe research design and approach
- Explain data collection methods
- Detail analysis procedures
- Justify methodological choices
- Mention any tools or software used
- Include subsections: Research Design, Data Collection, Analysis, Limitations"""

        return self._generate_text(prompt)

    def generate_full_paper(self, topic: str) -> dict:
        """
        Generate a complete academic paper structure.

        Args:
            topic: The research topic.

        Returns:
            Dictionary containing all paper sections.
        """
        abstract = self.generate_abstract(topic)
        introduction = self.generate_introduction(topic)
        methodology = self.generate_methodology(topic)

        # Generate additional sections with fewer words
        prompt_results = f"""Generate a results section (approximately 400 words) related to {topic}.
Follow up on the methodology that was described. Present hypothetical findings in a professional academic tone."""
        results = self._generate_text(prompt_results)

        prompt_discussion = f"""Generate a discussion section (approximately 350 words) about {topic}.
Interpret the results, compare with literature, and discuss implications."""
        discussion = self._generate_text(prompt_discussion)

        prompt_conclusion = f"""Generate a conclusion section (approximately 200 words) about {topic}.
Summarize key findings and suggest future research directions."""
        conclusion = self._generate_text(prompt_conclusion)

        return {
            "abstract": abstract,
            "introduction": introduction,
            "methodology": methodology,
            "results": results,
            "discussion": discussion,
            "conclusion": conclusion
        }


# Global instance for easy access
_api_client: Optional[OpenAIClient] = None


def get_api_client() -> OpenAIClient:
    """
    Get or create the global API client instance.

    Returns:
        OpenAIClient instance.
    """
    global _api_client
    if _api_client is None:
        _api_client = OpenAIClient()
    return _api_client


def generate_abstract(topic: str) -> str:
    """Convenience function to generate an abstract with caching."""
    client = get_api_client()
    cache_key = f"abstract:{topic}"
    cached = paper_cache.global_cache.get(cache_key)
    if cached is not None:
        return cached
    result = client.generate_abstract(topic)
    paper_cache.global_cache.set(cache_key, result, ttl=1800)
    return result


def generate_introduction(topic: str) -> str:
    """Convenience function to generate an introduction with caching."""
    client = get_api_client()
    cache_key = f"introduction:{topic}"
    cached = paper_cache.global_cache.get(cache_key)
    if cached is not None:
        return cached
    result = client.generate_introduction(topic)
    paper_cache.global_cache.set(cache_key, result, ttl=1800)
    return result


def generate_methodology(topic: str) -> str:
    """Convenience function to generate a methodology section with caching."""
    client = get_api_client()
    cache_key = f"methodology:{topic}"
    cached = paper_cache.global_cache.get(cache_key)
    if cached is not None:
        return cached
    result = client.generate_methodology(topic)
    paper_cache.global_cache.set(cache_key, result, ttl=1800)
    return result
