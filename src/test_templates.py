"""
Test script for templates and topic_generator modules.
"""

import sys
sys.path.insert(0, '.')

from templates import (
    generate_fake_citation,
    generate_citation_chain,
    get_random_academic_phrase,
    get_random_citation_reference,
    get_random_nonsense_phrase,
    get_random_buzzword,
    combine_sections,
    get_all_topics as get_templates_topics,
)
from topic_generator import (
    get_all_topic_names,
    get_random_topic,
    get_categories,
    generate_topic_variations,
)


def test_generate_fake_citation():
    """Test fake citation generation."""
    print("Testing generate_fake_citation...")
    for i in range(1, 6):
        citation = generate_fake_citation(i)
        expected = f"[{i}]"
        assert citation == expected, f"Expected {expected}, got {citation}"
    print(f"  ✓ Generated citations: {[generate_fake_citation(i) for i in range(1, 4)]}")


def test_get_random_academic_phrase():
    """Test random academic phrase selection."""
    print("\nTesting get_random_academic_phrase...")
    categories = ["opening", "methodology", "results", "conclusion"]
    for cat in categories:
        phrase = get_random_academic_phrase(cat)
        print(f"  ✓ {cat}: {phrase[:50]}...")


def test_get_random_citation_reference():
    """Test random citation reference."""
    print("\nTesting get_random_citation_reference...")
    references = [get_random_citation_reference() for _ in range(3)]
    for ref in references:
        print(f"  ✓ {ref}")


def test_get_random_nonsense_phrase():
    """Test nonsense phrase generation."""
    print("\nTesting get_random_nonsense_phrase...")
    phrases = [get_random_nonsense_phrase() for _ in range(2)]
    for phrase in phrases:
        print(f"  ✓ {phrase}")


def test_combine_sections():
    """Test combining paper sections."""
    print("\nTesting combine_sections...")

    # Create sample sections
    sections = {
        "abstract": "This study examines AI in education.",
        "introduction": "AI has transformed educational approaches significantly.",
        "methodology": "We used mixed-methods approach with 100 participants.",
        "results": "Results showed significant improvement in learning outcomes.",
        "discussion": "These findings align with previous research.",
        "conclusion": "AI integration shows promise for future education."
    }

    paper = combine_sections(sections, citations=generate_citation_chain(5), nonsense_marker=False)
    print("  ✓ Paper generated without nonsense:")
    print(f"    - Has title: {'#' in paper[:20]}")
    print(f"    - Has Abstract section: {'## Abstract' in paper}")
    print(f"    - Has Introduction section: {'## Introduction' in paper}")

    # Test with nonsense marker
    paper_nonsense = combine_sections(sections, citations=generate_citation_chain(5), nonsense_marker=True)
    has_nonsense = any(get_random_nonsense_phrase() in paper_nonsense for _ in range(1))
    print("\n  ✓ Paper generated with nonsense marker:")
    print(f"    - Contains potential nonsense: {has_nonsense}")


def test_topic_generator():
    """Test topic generation."""
    print("\nTesting topic_generator...")

    # Get all topics
    all_topics = get_all_topic_names()
    print(f"  ✓ Total topics available: {len(all_topics)}")

    # Test category filtering
    categories = get_categories()
    print(f"  ✓ Categories available: {categories}")

    # Test random topic selection
    for _ in range(3):
        topic, category = get_random_topic()
        print(f"  ✓ Random topic: '{topic}' ({category})")

    # Test topic variations
    test_topic = "Machine Learning"
    variations = generate_topic_variations(test_topic)
    print(f"\n  ✓ Topic variations for '{test_topic}':")
    for v in variations:
        print(f"    - {v}")


def main():
    """Run all tests."""
    print("=" * 60)
    print("Testing templates and topic_generator modules")
    print("=" * 60)

    try:
        test_generate_fake_citation()
        test_get_random_academic_phrase()
        test_get_random_citation_reference()
        test_get_random_nonsense_phrase()
        test_combine_sections()
        test_topic_generator()

        print("\n" + "=" * 60)
        print("All tests passed!")
        print("=" * 60)
        return 0
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
