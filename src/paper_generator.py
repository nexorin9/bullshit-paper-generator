"""
Paper generator module that supports both API-based and demo mode generation.
Detects if OpenAI API key is available and falls back to template-based generation.
"""

import os
from typing import Optional, Dict, Any

# Import from local modules
try:
    from . import templates as paper_templates
except ImportError:
    import templates as paper_templates

try:
    from . import api_client as openai_client_module
except ImportError:
    import api_client as openai_client_module


def is_api_available() -> bool:
    """
    Check if OpenAI API is available (API key is set).

    Returns:
        True if API key is configured, False otherwise
    """
    return bool(os.getenv("OPENAI_API_KEY"))


class PaperGenerator:
    """Paper generator that supports both API and demo modes."""

    def __init__(self, api_client=None):
        """
        Initialize the paper generator.

        Args:
            api_client: Optional OpenAIClient instance. If not provided,
                       will use global client which may fail if no API key.
        """
        self.api_client = api_client
        self._api_available = None

    def _get_api_client(self) -> Optional[Any]:
        """Get API client if available."""
        if self.api_client is not None:
            return self.api_client
        try:
            return openai_client_module.get_api_client()
        except Exception:
            return None

    @property
    def api_available(self) -> bool:
        """Check if OpenAI API is available."""
        if self._api_available is not None:
            return self._api_available
        client = self._get_api_client()
        self._api_available = client is not None and hasattr(client, 'client')
        return self._api_available

    def generate_abstract(self, topic: str) -> str:
        """
        Generate an abstract for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated abstract text.
        """
        if self.api_available:
            try:
                return openai_client_module.generate_abstract(topic)
            except Exception:
                pass

        # Fallback to template-based generation
        return f"""This study investigates {topic} through a comprehensive analysis of related phenomena.
Using a combination of systematic research methods and empirical investigation, we examined
key aspects of {topic.split()[0] if topic else 'research'}. Our findings suggest that the
relationship between various factors in this domain is more complex than previously understood.
These results contribute to the growing body of literature on this topic."""

    def generate_introduction(self, topic: str) -> str:
        """
        Generate an introduction section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated introduction text.
        """
        if self.api_available:
            try:
                return openai_client_module.generate_introduction(topic)
            except Exception:
                pass

        # Fallback to template-based generation
        phrases = paper_templates.ACADEMIC_PHRASES.get("opening", [])
        opening = paper_templates.get_random_academic_phrase("opening")
        buzzword = paper_templates.get_random_buzzword()

        return f"""The field of {topic} has experienced significant growth in recent years. As
highlighted by recent studies, the relationship between various factors and {topic}
has become a focal point for researchers. The rapid advancement of {buzzword}
techniques has opened new possibilities for understanding this domain.

Our study seeks to address the following research questions: (1) How does
{topic} impact related fields? (2) What is the underlying mechanism?
(3) What are the practical implications of these findings?

The remainder of this paper is structured as follows. Section 2 presents our
methodology, Section 3 details the results, Section 4 discusses the findings,
and Section 5 concludes with future research directions."""

    def generate_methodology(self, topic: str) -> str:
        """
        Generate a methodology section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated methodology text.
        """
        if self.api_available:
            try:
                return openai_client_module.generate_methodology(topic)
            except Exception:
                pass

        # Fallback to template-based generation
        method = paper_templates.get_random_academic_phrase("methodology")
        analysis = paper_templates.get_random_buzzword()

        return f"""We employed a mixed-methods approach to ensure comprehensive analysis of {topic}.
Our methodology was designed to address the following research questions through a combination
of quantitative and qualitative techniques. Data collection utilized a multi-stage sampling procedure
to ensure representativeness across different variables.

Quantitative analysis was performed using standard statistical software to examine relationships
between key factors. The experimental design consisted of three phases to control for potential
confounding variables. We also incorporated {analysis}-based approaches to complement the
quantitative findings.

The results section presents our findings, followed by a detailed discussion in Section 4.
All analyses were conducted using established protocols to ensure methodological rigor."""

    def generate_results(self, topic: str) -> str:
        """
        Generate a results section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated results text.
        """
        if self.api_available:
            try:
                # Try to use API for results
                prompt = f"""Generate a results section (approximately 300 words) about {topic}.
Present findings in academic style with specific numerical claims."""
                return openai_client_module.generate_full_paper(topic).get("results", "")
            except Exception:
                pass

        # Fallback to template-based generation
        finding1 = paper_templates.get_random_academic_phrase("results")
        finding2 = paper_templates.get_random_academic_phrase("conclusion")

        return f"""Our findings revealed a significant correlation between the variables under study.
Statistical analysis showed that {topic} demonstrates strong predictive power across multiple metrics.

The magnitude of the effect was surprising, with observed outcomes exceeding initial expectations.
As shown in Figure 1, the relationship between key factors follows a non-linear pattern that
suggests complex underlying mechanisms.

These results align with previous research while providing new insights into the underlying
dynamics. The implications for practical applications are substantial, suggesting that
{topic} could be a valuable tool for practitioners in this field."""

    def generate_discussion(self, topic: str) -> str:
        """
        Generate a discussion section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated discussion text.
        """
        if self.api_available:
            try:
                prompt = f"""Generate a discussion section (approximately 250 words) about {topic}.
Interpret the results and compare with literature."""
                return openai_client_module.generate_full_paper(topic).get("discussion", "")
            except Exception:
                pass

        # Fallback to template-based generation
        term = paper_templates.get_random_academic_term()

        return f"""The results suggest that {term} plays a crucial role in understanding {topic}.
Our findings are consistent with previous research while providing new perspectives on the
underlying mechanisms at play.

These implications for industry applications are promising. The proposed methodology offers
a novel approach that could be adapted to related domains. Future research should explore
the long-term effects of {topic} in various contexts.

The limitations of this study include a focused sample size and specific demographic
constraints. However, the overall patterns observed provide strong evidence for the
proposed framework."""

    def generate_conclusion(self, topic: str) -> str:
        """
        Generate a conclusion section for the given topic.

        Args:
            topic: The research topic.

        Returns:
            Generated conclusion text.
        """
        if self.api_available:
            try:
                prompt = f"""Generate a conclusion section (approximately 200 words) about {topic}.
Summarize key findings and suggest future research directions."""
                return openai_client_module.generate_full_paper(topic).get("conclusion", "")
            except Exception:
                pass

        # Fallback to template-based generation
        buzzword = paper_templates.get_random_buzzword()

        return f"""In conclusion, this study has demonstrated the effectiveness of our approach to {topic}.
The results provide strong evidence for the proposed methodology and open avenues for future
research in related areas.

Our contributions include a comprehensive analysis framework that can be adapted to various
contexts. The {buzzword} approach presented here shows promise for practical applications.

Future research should focus on longitudinal studies to validate the long-term effects.
Additionally, investigating the scalability of this methodology to larger datasets would
be beneficial for broader adoption."""

    def generate_full_paper(self, topic: str) -> Dict[str, str]:
        """
        Generate a complete academic paper structure.

        Args:
            topic: The research topic.

        Returns:
            Dictionary containing all paper sections.
        """
        return {
            "abstract": self.generate_abstract(topic),
            "introduction": self.generate_introduction(topic),
            "methodology": self.generate_methodology(topic),
            "results": self.generate_results(topic),
            "discussion": self.generate_discussion(topic),
            "conclusion": self.generate_conclusion(topic)
        }


# Global instance for easy access
_default_generator: Optional[PaperGenerator] = None


def get_paper_generator() -> PaperGenerator:
    """
    Get or create the global paper generator instance.

    Returns:
        PaperGenerator instance.
    """
    global _default_generator
    if _default_generator is None:
        _default_generator = PaperGenerator()
    return _default_generator


def demo_mode_generate(topic: str) -> Dict[str, str]:
    """
    Generate a paper using template-based (demo) mode.

    Args:
        topic: The research topic.

    Returns:
        Dictionary containing all paper sections.
    """
    generator = PaperGenerator(api_client=None)
    return generator.generate_full_paper(topic)


def generate_paper_with_fallback(topic: str) -> Dict[str, str]:
    """
    Generate a paper with automatic fallback to demo mode if API unavailable.

    Args:
        topic: The research topic.

    Returns:
        Dictionary containing all paper sections and a 'mode' field indicating
        which generation method was used ('api' or 'demo').
    """
    generator = PaperGenerator()

    if generator.api_available:
        return {
            **generator.generate_full_paper(topic),
            "mode": "api",
            "warning": None
        }
    else:
        paper = demo_mode_generate(topic)
        paper["mode"] = "demo"
        paper["warning"] = (
            "Demo Mode: This paper was generated using template-based generation "
            "because no OpenAI API key is configured. Some sections may be generic."
        )
        return paper
