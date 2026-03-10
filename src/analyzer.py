"""
Paper analysis and statistics module.
Provides functions to analyze generated papers for metrics like word count, reading time,
readability scores, and more.
"""

import re
from typing import Dict, List, Optional, Any
from collections import Counter


def count_words(text: str) -> int:
    """
    Count words in a text string.

    Args:
        text: The text to analyze

    Returns:
        Number of words in the text
    """
    if not text or not isinstance(text, str):
        return 0
    # Split on whitespace and filter empty strings
    words = [w for w in re.split(r'\s+', text.strip()) if w]
    return len(words)


def count_sentences(text: str) -> int:
    """
    Count sentences in a text string.

    Args:
        text: The text to analyze

    Returns:
        Number of sentences (periods, exclamation marks, question marks)
    """
    if not text or not isinstance(text, str):
        return 0
    # Split on sentence-ending punctuation
    sentences = re.split(r'[.!?]+', text.strip())
    # Filter empty sentences
    sentences = [s for s in sentences if s.strip()]
    return len(sentences) if sentences else 1


def count_paragraphs(text: str) -> int:
    """
    Count paragraphs in a text string.

    Args:
        text: The text to analyze

    Returns:
        Number of paragraphs (separated by blank lines or newlines)
    """
    if not text or not isinstance(text, str):
        return 0
    # Split on double newlines or multiple newlines
    paragraphs = re.split(r'\n\s*\n', text.strip())
    # Filter empty paragraphs
    paragraphs = [p for p in paragraphs if p.strip()]
    return len(paragraphs) if paragraphs else 1


def count_characters(text: str, include_spaces: bool = True) -> int:
    """
    Count characters in a text string.

    Args:
        text: The text to analyze
        include_spaces: Whether to include space characters

    Returns:
        Number of characters
    """
    if not text or not isinstance(text, str):
        return 0
    if include_spaces:
        return len(text)
    else:
        return len(re.sub(r'\s', '', text))


def count_syllables(word: str) -> int:
    """
    Estimate syllable count in a word.

    Args:
        word: The word to analyze

    Returns:
        Estimated number of syllables
    """
    if not word:
        return 0
    word = word.lower()

    # Count vowel groups
    vowels = "aeiouy"
    count = 0
    prev_was_vowel = False

    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_was_vowel:
            count += 1
        prev_was_vowel = is_vowel

    # Adjust for silent e
    if word.endswith('e') and count > 1:
        count -= 1

    # Adjust for silent -es, -ed endings
    if word.endswith('le') and len(word) > 2 and word[-3] not in vowels:
        count += 1

    return max(count, 1)


def total_syllables(text: str) -> int:
    """
    Count total syllables in a text string.

    Args:
        text: The text to analyze

    Returns:
        Total number of syllables
    """
    if not text or not isinstance(text, str):
        return 0

    words = re.split(r'\s+', text.strip())
    total = 0
    for word in words:
        # Remove punctuation from word start/end
        clean_word = re.sub(r'^[^a-z]+|[^a-z]+$', '', word.lower())
        if clean_word:
            total += count_syllables(clean_word)

    return total


def calculate_reading_time(word_count: int, wpm: int = 200) -> float:
    """
    Calculate reading time in minutes based on word count and reading speed.

    Args:
        word_count: Number of words
        wpm: Words per minute (default 200 is average adult reading speed)

    Returns:
        Reading time in minutes
    """
    if word_count <= 0:
        return 0.0
    return word_count / wpm


def calculate_flesch_kincaid_grade(text: str) -> Dict[str, float]:
    """
    Calculate Flesch-Kincaid readability score and grade level.

    FK Grade formula: 0.39 * (words/sentences) + 11.8 * (syllables/words) - 15.59
    Higher scores = more complex text

    Args:
        text: The text to analyze

    Returns:
        Dictionary with score, grade_level, and components
    """
    if not text or not isinstance(text, str):
        return {
            "score": 0.0,
            "grade_level": 0.0,
            "words_per_sentence": 0.0,
            "syllables_per_word": 0.0
        }

    words = count_words(text)
    sentences = count_sentences(text)
    syllables = total_syllables(text)

    if sentences == 0 or words == 0:
        return {
            "score": 0.0,
            "grade_level": 0.0,
            "words_per_sentence": 0.0,
            "syllables_per_word": 0.0
        }

    words_per_sentence = words / sentences
    syllables_per_word = syllables / words

    # Flesch-Kincaid formula
    score = 0.39 * words_per_sentence + 11.8 * syllables_per_word - 15.59

    # Convert to grade level (clamped to reasonable range)
    grade_level = max(0, min(20, round(score)))

    return {
        "score": round(score, 2),
        "grade_level": grade_level,
        "words_per_sentence": round(words_per_sentence, 2),
        "syllables_per_word": round(syllables_per_word, 2)
    }


def calculate_readability_score(text: str) -> Dict[str, Any]:
    """
    Calculate multiple readability scores for a text.

    Args:
        text: The text to analyze

    Returns:
        Dictionary with Flesch Reading Ease, FK Grade, and interpretation
    """
    if not text or not isinstance(text, str):
        return {
            "flesch_reading_ease": 0,
            "flesch_kincaid": calculate_flesch_kincaid_grade(text),
            "interpretation": "Unable to analyze"
        }

    # Flesch Reading Ease formula: 206.835 - 1.015 * (words/sentences) - 84.6 * (syllables/words)
    words = count_words(text)
    sentences = count_sentences(text)
    syllables = total_syllables(text)

    if sentences == 0 or words == 0:
        return {
            "flesch_reading_ease": 0,
            "flesch_kincaid": calculate_flesch_kincaid_grade(text),
            "interpretation": "Insufficient text for analysis"
        }

    words_per_sentence = words / sentences
    syllables_per_word = syllables / words

    flesch_reading_ease = 206.835 - 1.015 * words_per_sentence - 84.6 * syllables_per_word
    flesch_reading_ease = max(0, min(100, round(flesch_reading_ease)))

    # Interpretation based on Flesch Reading Ease score
    if flesch_reading_ease >= 90:
        interpretation = "Very Easy - 5th grader can understand"
    elif flesch_reading_ease >= 80:
        interpretation = "Easy - Regular reader can understand"
    elif flesch_reading_ease >= 70:
        interpretation = "Fairly Easy - Average adult can understand"
    elif flesch_reading_ease >= 60:
        interpretation = "Moderate - Some effort needed"
    elif flesch_reading_ease >= 50:
        interpretation = "Fairly Difficult - Better educated adults"
    elif flesch_reading_ease >= 30:
        interpretation = "Difficult - College level"
    else:
        interpretation = "Very Difficult - Graduate level"

    return {
        "flesch_reading_ease": flesch_reading_ease,
        "flesch_kincaid": calculate_flesch_kincaid_grade(text),
        "interpretation": interpretation
    }


def analyze_paper(paper_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Analyze a complete paper and return comprehensive metrics.

    Args:
        paper_data: Dictionary containing paper data (title, abstract, sections, etc.)

    Returns:
        Dictionary with analysis results
    """
    # Extract text components
    title = paper_data.get("title", "")
    abstract = paper_data.get("abstract", "")
    introduction = paper_data.get("introduction", "")
    methodology = paper_data.get("methodology", "")
    sections = paper_data.get("sections", {})

    # Combine all text for overall analysis
    all_text = f"{title} {abstract} {introduction} {methodology}"
    for section_name, section_text in sections.items():
        all_text += f" {section_text}"

    # Calculate basic metrics
    total_words = count_words(all_text)
    total_sentences = count_sentences(all_text)
    total_syllables_count = total_syllables(all_text)

    # Reading time estimates (average 200 wpm for reading, 120 wpm for speaking)
    reading_time_minutes = calculate_reading_time(total_words, 200)
    speaking_time_minutes = calculate_reading_time(total_words, 120)

    # Readability scores
    readability = calculate_readability_score(all_text)

    # Section analysis
    section_analysis = {}

    if abstract:
        section_analysis["abstract"] = {
            "words": count_words(abstract),
            "sentences": count_sentences(abstract),
            "characters": count_characters(abstract, include_spaces=False)
        }

    if introduction:
        section_analysis["introduction"] = {
            "words": count_words(introduction),
            "sentences": count_sentences(introduction),
            "characters": count_characters(introduction, include_spaces=False)
        }

    if methodology:
        section_analysis["methodology"] = {
            "words": count_words(methodology),
            "sentences": count_sentences(methodology),
            "characters": count_characters(methodology, include_spaces=False)
        }

    for section_name, section_text in sections.items():
        section_analysis[section_name] = {
            "words": count_words(section_text),
            "sentences": count_sentences(section_text),
            "characters": count_characters(section_text, include_spaces=False)
        }

    # Average word length
    words = [w for w in re.split(r'\s+', all_text.strip()) if w and re.match(r'^[a-zA-Z]+$', w)]
    avg_word_length = sum(len(w) for w in words) / len(words) if words else 0

    # Vocabulary richness (unique words / total words)
    unique_words = set(re.findall(r'\b[a-zA-Z]+\b', all_text.lower()))
    vocabulary_richness = len(unique_words) / len(words) if words else 0

    return {
        "total_words": total_words,
        "total_sentences": total_sentences,
        "total_syllables": total_syllables_count,
        "reading_time_minutes": round(reading_time_minutes, 1),
        "speaking_time_minutes": round(speaking_time_minutes, 1),
        "readability": readability,
        "section_analysis": section_analysis,
        "average_word_length": round(avg_word_length, 2),
        "vocabulary_richness": round(vocabulary_richness, 3),
        "unique_words_count": len(unique_words)
    }


def generate_statistics_page(papers: List[Dict]) -> Dict[str, Any]:
    """
    Generate statistics page data from a list of papers.

    Args:
        papers: List of paper data dictionaries

    Returns:
        Dictionary with aggregated statistics
    """
    if not papers:
        return {
            "total_papers": 0,
            "total_words": 0,
            "average_words_per_paper": 0,
            "total_sections": 0,
            "papers_with_ratings": 0,
            "overall_avg_rating": 0
        }

    # Aggregate metrics
    total_words = sum(p.get("words", 0) for p in papers)
    total_sentences = sum(p.get("sentences", 0) for p in papers)

    # Calculate average word count
    avg_words_per_paper = total_words / len(papers) if papers else 0

    # Count papers with ratings
    papers_with_ratings = sum(1 for p in papers if p.get("rating_count", 0) > 0)

    # Overall average rating
    total_rating_sum = sum(p.get("rating_sum", 0) for p in papers)
    total_rating_count = sum(p.get("rating_count", 0) for p in papers)
    overall_avg_rating = total_rating_sum / total_rating_count if total_rating_count > 0 else 0

    # Section statistics
    section_word_counts = []
    for paper in papers:
        sections = paper.get("sections_analysis", {})
        for section_name, section_data in sections.items():
            if isinstance(section_data, dict):
                section_word_counts.append(section_data.get("words", 0))

    avg_section_words = sum(section_word_counts) / len(section_word_counts) if section_word_counts else 0

    return {
        "total_papers": len(papers),
        "total_words": total_words,
        "average_words_per_paper": round(avg_words_per_paper, 1),
        "total_sentences": total_sentences,
        "total_sections": sum(len(p.get("sections_analysis", {})) for p in papers),
        "papers_with_ratings": papers_with_ratings,
        "overall_avg_rating": round(overall_avg_rating, 2),
        "avg_section_words": round(avg_section_words, 1)
    }


# Convenience functions for module import compatibility
def get_paper_word_count(paper_data: Dict) -> int:
    """Get word count from a paper data dict."""
    analysis = analyze_paper(paper_data)
    return analysis.get("total_words", 0)


def get_reading_time_minutes(paper_data: Dict) -> float:
    """Get reading time in minutes from a paper data dict."""
    analysis = analyze_paper(paper_data)
    return analysis.get("reading_time_minutes", 0.0)


if __name__ == "__main__":
    # Test the analyzer with sample content
    sample_paper = {
        "title": "Artificial Intelligence in Software Development",
        "abstract": "This paper explores AI applications in software development. Our research examines how machine learning techniques can improve code quality and developer productivity.",
        "introduction": "The field of software engineering has evolved significantly over the past decades. Recent advances in artificial intelligence have opened new possibilities for automating complex tasks.",
        "methodology": "We conducted a series of experiments using various ML models on real-world codebases. Our approach combines static analysis with dynamic testing to validate results.",
        "sections": {
            "results": "The results show significant improvements in defect detection rates. Our model achieved 95% accuracy on the test dataset.",
            "discussion": "These findings suggest that AI-powered tools can significantly enhance software development workflows."
        }
    }

    result = analyze_paper(sample_paper)
    print("Paper Analysis Results:")
    print(f"Total words: {result['total_words']}")
    print(f"Reading time: {result['reading_time_minutes']} minutes")
    print(f"Flesch Reading Ease: {result['readability']['flesch_reading_ease']}")
    print(f"Readability interpretation: {result['readability']['interpretation']}")
