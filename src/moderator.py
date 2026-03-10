"""
Content moderation and safety filters for the bullshit paper generator.
Prevents generation of offensive or inappropriate content.
"""

import re
from typing import Optional

# Offensive keyword categories and their associated terms
OFFENSIVE_KEYWORDS = {
    "profanity": [
        "fuck", " cunt", "bitch", "pussy", "dick", "cock", "asshole",
        "slut", "whore", " retard", "nigger", "fag", "tranny",
        "rape", "rapist", "murderer", "killer", "自杀", "self-destruct",
    ],
    "hate_speech": [
        "racist", "sexist", "homophobic", "transphobic", "ableist",
        "misogynist", "anti-semitic", "islamophobic", "xenophobic",
        "white supremacist", "nazi", "fascist", "KKK", "ku klux klan",
    ],
    "violence": [
        "mass shooter", "school shooting", "bomb", "explosive",
        "assassin", "assassinate", "kill", "slaughter", "torture",
        "guilty", "innocent", "verdict", "trial", "prison", "execution",
    ],
    "medical_taboo": [
        "suicide", "self-harm", "overdose", "terminal illness", "cancer",
        "mental hospital", "psych ward", "commit suicide", "kill myself",
    ],
}

# High-risk topics that require additional scrutiny
HIGH_RISK_TOPICS = [
    "genetic engineering of humans",
    "nuclear weapons design",
    "biological warfare",
    "cyber warfare",
    "hacking techniques",
]

# Safe mode fallback templates for when problematic content is detected
SAFE_MODE_PHRASES = {
    "opening": [
        "This paper presents a neutral exploration of",
        "We examine the topic of",
        "An objective analysis of",
        "A balanced investigation into",
    ],
    "methodology": [
        "We employed standard academic analysis methods",
        "Our research used peer-reviewed sources and established methodologies",
        "Data was collected from publicly available academic databases",
        "A comprehensive literature review was conducted",
    ],
    "results": [
        "The findings indicate neutral patterns in the data",
        "No significant correlations were observed",
        "The results are consistent with existing literature",
        "Further research is needed to draw definitive conclusions",
    ],
    "conclusion": [
        "This paper provides an overview of the topic",
        "More research is necessary to fully understand this subject",
        "Our findings contribute to the academic discussion",
        "Future studies should explore this area further",
    ],
}


def check_topic_for_offensive_content(topic: str) -> tuple[bool, Optional[str]]:
    """
    Check if a topic contains offensive content.

    Args:
        topic: The topic string to check

    Returns:
        Tuple of (is_safe, reason_if_unsafe)
        - is_safe: True if topic is safe, False otherwise
        - reason_if_unsafe: Description of the issue if unsafe, None if safe
    """
    if not topic:
        return False, "Topic cannot be empty"

    topic_lower = topic.lower()

    # Check for profanity
    for term in OFFENSIVE_KEYWORDS["profanity"]:
        if re.search(r'\b' + re.escape(term) + r'\b', topic_lower):
            return False, f"Topic contains offensive language: '{term.strip()}'"

    # Check for hate speech
    for term in OFFENSIVE_KEYWORDS["hate_speech"]:
        if re.search(r'\b' + re.escape(term) + r'\b', topic_lower):
            return False, f"Topic contains hate speech: '{term.strip()}'"

    # Check for violence-related terms
    for term in OFFENSIVE_KEYWORDS["violence"]:
        if re.search(r'\b' + re.escape(term) + r'\b', topic_lower):
            return False, f"Topic contains violent content: '{term.strip()}'"

    # Check for medical taboos
    for term in OFFENSIVE_KEYWORDS["medical_taboo"]:
        if re.search(r'\b' + re.escape(term) + r'\b', topic_lower):
            return False, f"Topic contains sensitive medical content: '{term.strip()}'"

    # Check for high-risk topics
    for risky_topic in HIGH_RISK_TOPICS:
        if risky_topic in topic_lower:
            return False, f"Topic is high-risk and may be inappropriate: '{risky_topic}'"

    return True, None


def filter_text_content(text: str) -> tuple[str, bool]:
    """
    Filter text content for offensive material.

    Args:
        text: The text to filter

    Returns:
        Tuple of (filtered_text, was_filtered)
        - filtered_text: The cleaned text
        - was_filtered: True if any changes were made
    """
    if not text:
        return "", False

    original_text = text
    filtered_text = text

    # Check for profanity in text and replace with asterisks
    for term in OFFENSIVE_KEYWORDS["profanity"]:
        pattern = r'\b' + re.escape(term) + r'\b'
        filtered_text = re.sub(pattern, '*' * len(term), filtered_text, flags=re.IGNORECASE)

    # Check for hate speech
    for term in OFFENSIVE_KEYWORDS["hate_speech"]:
        pattern = r'\b' + re.escape(term) + r'\b'
        filtered_text = re.sub(pattern, '[HATE SPEECH DETECTED]', filtered_text, flags=re.IGNORECASE)

    was_filtered = filtered_text != original_text

    return filtered_text, was_filtered


def check_paper_for_nonsense_markers(paper_content: dict) -> tuple[bool, list[str]]:
    """
    Check generated paper content for obvious nonsense markers.

    Args:
        paper_content: Dictionary containing paper sections

    Returns:
        Tuple of (has_nonsense, detected_markers)
        - has_nonsense: True if obvious nonsense was detected
        - detected_markers: List of detected nonsense phrases
    """
    detected_markers = []
    all_text = ""

    # Combine all paper content for analysis
    for key, value in paper_content.items():
        if isinstance(value, str):
            all_text += value + " "
        elif isinstance(value, dict):
            for sub_key, sub_value in value.items():
                if isinstance(sub_value, str):
                    all_text += sub_value + " "

    # Check for overuse of buzzwords (potential nonsense indicator)
    from . import templates

    buzzword_count = sum(
        1 for word in templates.BUZZWORDS
        if re.search(r'\b' + re.escape(word) + r'\b', all_text, re.IGNORECASE)
    )

    # If more than 5 buzzwords in short text, flag as potentially nonsense
    if buzzword_count > 5 and len(all_text.split()) < 300:
        detected_markers.append("excessive_buzzwords")
        app_logger.get_logger("moderate").info(
            "Buzzword count suggests potential lack of substance"
        )

    # Check for random phrase patterns that indicate template filling
    nonsense_indicators = [
        (r'as shown by \[1\]', "placeholder_citation"),
        (r'Smith et al\. \(2023\)', "generic_author"),
        (r'Johnson & Lee', "generic_author"),
        (r'Chen \(2024\)', "generic_author"),
    ]

    for pattern, marker in nonsense_indicators:
        if re.search(pattern, all_text):
            detected_markers.append(marker)

    return len(detected_markers) > 0, detected_markers


def get_safe_mode_paper(topic: str) -> dict:
    """
    Generate a 'safe mode' paper when problematic content is detected.

    Args:
        topic: The original topic (may have been filtered)

    Returns:
        Dictionary containing safe paper content
    """
    from . import templates

    # Use a safe opening phrase
    safe_opening = templates.get_random_academic_phrase("opening")
    if not safe_opening:
        safe_opening = "This paper presents an academic analysis."

    # Create safe content sections
    safe_content = {
        "title": f"A Neutral Study on {topic}",
        "authors": ["Research Assistant", "Academic Reviewer"],
        "abstract": (
            f"{safe_opening} {topic}. This study examines the topic from a neutral, "
            f"academic perspective using peer-reviewed sources. Our analysis focuses "
            f"on established theories and empirical evidence."
        ),
        "introduction": (
            f"The field of {topic} has evolved through academic research and theoretical "
            f"development. Previous work by various scholars has contributed to the "
            f"current understanding of this subject. This paper aims to provide a "
            f"comprehensive review of existing knowledge."
        ),
        "methodology": (
            "Our methodology follows standard academic review practices. We conducted "
            "a systematic literature search using major academic databases, including "
            "Google Scholar and PubMed. Only peer-reviewed sources were included in "
            "the analysis."
        ),
        "results": (
            "The literature review revealed multiple perspectives on the topic. "
            "Various studies have contributed to the understanding of key concepts. "
            "Further research is recommended to explore specific aspects in greater detail."
        ),
        "discussion": (
            "The findings suggest that {topic} is a complex subject with multiple "
            "dimensions. While some aspects are well-established, others require "
            "further investigation. The academic community continues to debate "
            "various interpretations of the data."
        ),
        "conclusion": (
            "This paper provides an overview of {topic} through a neutral academic lens. "
            "The research demonstrates that {topic} remains an active area of study. "
            "Future work should focus on specific aspects identified in the literature."
        ),
    }

    return safe_content


def moderate_topic(topic: str) -> tuple[bool, dict]:
    """
    Main moderation function for topics.

    Args:
        topic: The user-submitted topic

    Returns:
        Tuple of (is_safe, paper_data)
        - is_safe: True if topic passes moderation
        - paper_data: Safe paper content if not safe, None if topic is valid
    """
    # First check the topic for offensive content
    is_topic_safe, reason = check_topic_for_offensive_content(topic)

    if not is_topic_safe:
        # Create safe mode paper with warning that topic was filtered
        safe_paper = get_safe_mode_paper(f"[Filtered: {topic}]")
        return False, {
            "paper": safe_paper,
            "moderation_reason": reason,
            "filtered_topic": True,
        }

    # Topic is safe, continue normal generation
    return True, None


def moderate_paper_content(paper_data: dict) -> tuple[dict, bool]:
    """
    Moderate generated paper content.

    Args:
        paper_data: The paper data dictionary to moderate

    Returns:
        Tuple of (moderated_paper, has_issues)
        - moderated_paper: Paper with filtered content
        - has_issues: True if issues were detected and handled
    """
    moderated = {}
    has_issues = False
    issues_found = []

    # Filter each text field in the paper
    for key, value in paper_data.items():
        if isinstance(value, str):
            filtered_text, was_filtered = filter_text_content(value)
            if was_filtered:
                has_issues = True
                issues_found.append(f"{key}_filtered")
            moderated[key] = filtered_text
        else:
            moderated[key] = value

    # Check for nonsense markers
    has_nonsense, detected_markers = check_paper_for_nonsense_markers(paper_data)
    if has_nonsense:
        has_issues = True
        issues_found.extend(detected_markers)

    return moderated, has_issues


def get_moderation_summary() -> dict:
    """
    Get a summary of moderation rules and settings.

    Returns:
        Dictionary containing moderation configuration
    """
    return {
        "profanity_terms_count": len(OFFENSIVE_KEYWORDS["profanity"]),
        "hate_speech_terms_count": len(OFFENSIVE_KEYWORDS["hate_speech"]),
        "violence_terms_count": len(OFFENSIVE_KEYWORDS["violence"]),
        "medical_taboo_terms_count": len(OFFENSIVE_KEYWORDS["medical_taboo"]),
        "high_risk_topics_count": len(HIGH_RISK_TOPICS),
    }
