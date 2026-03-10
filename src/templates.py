"""
Academic paper templates and randomization logic for generating 'meaningless but sophisticated' papers.
"""

import random

try:
    from . import cache as paper_cache
except ImportError:
    import cache as paper_cache


def get_cached_phrases() -> dict:
    """Get academic phrases from cache (populates on first call if empty)."""
    return paper_cache.get_academic_phrases()


# Standard academic phrases organized by section
ACADEMIC_PHRASES = {
    "opening": [
        "In recent years, there has been increasing interest in the intersection of",
        "The rapid advancement of",
        "Recent studies have demonstrated that",
        "A growing body of literature suggests that",
        "The convergence of",
        "Emerging evidence indicates that",
        "The relationship between",
        "Current research trends highlight the importance of",
    ],
    "methodology": [
        "We employed a mixed-methods approach to ensure comprehensive analysis",
        "Our methodology was designed to address the following research questions",
        "Data collection utilized a multi-stage sampling procedure",
        "Quantitative analysis was performed using standard statistical software",
        "Qualitative data were analyzed through thematic coding",
        "The experimental design consisted of three phases",
        "We controlled for potential confounding variables using multiple regression",
    ],
    "results": [
        "Our findings revealed a significant correlation between",
        "The results indicate that",
        "Notably, we observed unexpected patterns in the data",
        "These results suggest a complex relationship among",
        "Statistical analysis showed that",
        "The magnitude of the effect was surprising",
        "Interestingly, the data exhibited non-linear trends",
    ],
    "conclusion": [
        "These findings contribute to a deeper understanding of",
        "Our study highlights the need for further investigation into",
        "The implications of our results are far-reaching",
        "Future research should explore the following directions",
        "This paper advances the current knowledge by",
        "Our conclusions are supported by robust empirical evidence",
    ],
}

# Citation patterns (fake citations) - IEEE format
CITATION_PATTERNS = [
    "[1] Smith et al., 2023, Journal of Advanced Studies",
    "[2] Johnson & Lee, 2022, International Review of Academia",
    "[3] Chen, 2024, Modern Research Methods",
    "[4] Williams et al., 2021, Journal of Interdisciplinary Science",
    "[5] Brown, 2023, Contemporary Educational Research",
    "[6] Davis & Miller, 2022, Quarterly Journal of Academic Research",
    "[7] Anderson, 2024, Transactions on Modern Theory",
    "[8] Thompson et al., 2023, Applied Science Review",
]

# APA-style citation patterns
CITATION_PATTERNS_APA = [
    "Smith, J. (2023). Journal of Advanced Studies.",
    "Johnson, R., & Lee, M. (2022). International Review of Academia.",
    "Chen, L. (2024). Modern Research Methods.",
    "Williams, K., et al. (2021). Journal of Interdisciplinary Science.",
    "Brown, P. (2023). Contemporary Educational Research.",
    "Davis, A., & Miller, S. (2022). Quarterly Journal of Academic Research.",
    "Anderson, B. (2024). Transactions on Modern Theory.",
    "Thompson, D., et al. (2023). Applied Science Review.",
]

# Chicago-style citation patterns
CITATION_PATTERNS_CHICAGO = [
    "Smith, John. 2023. Journal of Advanced Studies.",
    "Johnson, Robert, and Mary Lee. 2022. International Review of Academia.",
    "Chen, Linda. 2024. Modern Research Methods.",
    "Williams, Kevin, et al. 2021. Journal of Interdisciplinary Science.",
    "Brown, Peter. 2023. Contemporary Educational Research.",
    "Davis, Andrew, and Sarah Miller. 2022. Quarterly Journal of Academic Research.",
    "Anderson, Brian. 2024. Transactions on Modern Theory.",
    "Thompson, David, et al. 2023. Applied Science Review.",
]

# MLA-style citation patterns
CITATION_PATTERNS_MLA = [
    "Smith, John et al. 'Journal of Advanced Studies.' 2023.",
    "Johnson, Robert and Mary Lee. 'International Review of Academia.' 2022.",
    "Chen, Linda. 'Modern Research Methods.' 2024.",
    "Williams, Kevin et al. 'Journal of Interdisciplinary Science.' 2021.",
    "Brown, Peter. 'Contemporary Educational Research.' 2023.",
    "Davis, Andrew and Sarah Miller. 'Quarterly Journal of Academic Research.' 2022.",
    "Anderson, Brian. 'Transactions on Modern Theory.' 2024.",
    "Thompson, David et al. 'Applied Science Review.' 2023.",
]

# Fake citation references for in-text citations
CITATION_REFERENCES = [
    "Smith et al. (2023) demonstrated that",
    "Johnson & Lee (2022) found evidence of",
    "Chen (2024) suggests a connection between",
    "Williams et al. (2021) established the relationship among",
    "Brown (2023) provides a comprehensive analysis of",
    "Davis & Miller (2022) identified key factors in",
    "Anderson (2024) argues that",
    "Thompson et al. (2023) validated the impact of",
]

# Nonsense/absurd phrases for intentional nonsense content
NONSENSE_PHRASES = [
    "Our algorithm leverages quantum-entangled neural pathways",
    "The system utilizes hyper-dimensional matrix multiplication",
    "We implemented a chaos-based optimization strategy",
    "Our approach employs fractal-based data processing",
    "The model demonstrates quantum coherence in training",
    "We used non-Euclidean distance metrics for optimization",
    "Our methodology incorporates topological data analysis",
    "The algorithm exhibits emergent behavior through recursive self-reference",
]

# Topic categories and sample topics
TOPIC_CATEGORIES = {
    "technology": [
        "Artificial Intelligence in Software Development",
        "Blockchain Technology for Data Security",
        "Quantum Computing Applications",
        "Machine Learning for Predictive Analytics",
        "Deep Learning Neural Networks",
        "Natural Language Processing Systems",
        "Computer Vision Algorithms",
        "Edge Computing Solutions",
        "Cybersecurity in Cloud Environments",
        "DevOps Automation Frameworks",
    ],
    "education": [
        "Online Learning Effectiveness",
        "Gamification in STEM Education",
        "Flipped Classroom Methodology",
        "AI-Powered Tutoring Systems",
        "Remote Learning Challenges",
        "Student Engagement Metrics",
        "Curriculum Development Strategies",
        "Educational Technology Adoption",
        "Assessment and Evaluation Methods",
        "Learning Analytics Frameworks",
    ],
    "healthcare": [
        "Telemedicine Patient Outcomes",
        "AI Diagnostics in Radiology",
        "Personalized Medicine Approaches",
        "Wearable Health Monitoring Devices",
        "Mental Health Digital Interventions",
        "Electronic Health Records Analysis",
        "Drug Discovery using Machine Learning",
        "Precision Oncology Treatments",
        "Robotic Surgery Systems",
        "Public Health Data Analytics",
    ],
    "business": [
        "Digital Transformation Strategies",
        "E-commerce User Behavior",
        "Financial Market Prediction Models",
        "Supply Chain Optimization Algorithms",
        "Corporate Innovation Frameworks",
        "Brand Sentiment Analysis",
        "Customer Churn Prediction Systems",
        "Investment Portfolio Optimization",
        "Risk Management in Financial Technology",
        "Sustainable Business Practices",
    ],
    "social_sciences": [
        "Social Media Impact on Youth",
        "Political Opinion Formation Models",
        "Urbanization Patterns in Developing Countries",
        "Migration and Integration Studies",
        "Cultural Preservation in Digital Age",
        "Gender Equality Metrics",
        "Income Inequality Analysis",
        "Education Access and Equity",
        "Community Resilience Frameworks",
        "Environmental Policy Impact Studies",
    ],
    "environment": [
        "Climate Change Modeling Approaches",
        "Renewable Energy Integration Strategies",
        "Carbon Footprint Optimization",
        "Biodiversity Conservation Methods",
        "Water Resource Management Systems",
        "Air Quality Prediction Models",
        "Sustainable Agriculture Techniques",
        "Urban Green Space Analysis",
        "Waste Management Innovation",
        "Eco-friendly Material Development",
    ],
    "psychology": [
        "Cognitive Bias in Decision Making",
        "Emotional Intelligence Training Programs",
        "Memory Enhancement Techniques",
        "Stress Reduction Interventions",
        "Sleep Quality and Productivity",
        "Social Influence Mechanisms",
        "Motivation Theories Application",
        "Personality Assessment Methods",
        "Addiction Recovery Frameworks",
        "Mental Health first Aid Protocols",
    ],
    "physics": [
        "Quantum Entanglement Experiments",
        "Dark Matter Detection Methods",
        "Plasma Confinement in Fusion Reactors",
        "Gravitational Wave Analysis",
        "Superconducting Materials Research",
        "Nanotechnology Applications",
        "Optical Computing Development",
        "Thermodynamic Optimization Studies",
        "Particle Accelerator Experiments",
        "Astrophysical Data Analysis",
    ],
    "chemistry": [
        "Catalytic Reaction Mechanisms",
        "Polymer Synthesis Methods",
        "Spectroscopic Analysis Techniques",
        "Chemical Kinetics Modeling",
        "Electrochemical Battery Systems",
        "Organic Semiconductor Development",
        "Nanomaterial Characterization",
        "Environmental Pollutant Analysis",
        "Drug Molecule Design",
        "Green Chemistry Approaches",
    ],
    "biology": [
        "Genomic Data Analysis Methods",
        "Protein Folding Simulations",
        "Microbiome Research Applications",
        "Evolutionary Phylogenetics",
        "Cell Signal Transduction Pathways",
        "Ecosystem Modeling Approaches",
        "Bioremediation Strategies",
        "Crop Genetic Modification",
        "Neural Network Biology Applications",
        "Bioinformatics Tool Development",
    ],
}

# Academic section templates
SECTION_TEMPLATES = {
    "abstract": """
This study investigates {topic} through a comprehensive analysis of {aspect}.
Using a combination of {methodology} and {analysisTechnique}, we examined
{researchFocus}. Our findings suggest that {keyFinding1} and {keyFinding2}.
These results contribute to the growing body of literature on {relatedTopic}
and provide new insights into {specificAspect}. The implications of our research
are discussed in relation to {implicationArea}.
""",
    "introduction": """
The field of {field} has experienced significant growth in recent years. As
highlighted by Smith et al. (2023), the relationship between {variable1} and
{variable2} has become a focal point for researchers. Johnson & Lee (2022)
further established that {previousFinding}, laying the groundwork for our
current investigation.

Our study seeks to address the following research questions: (1) How does
{researchQuestion1}? (2) What is the relationship between {factor1} and
{factor2}? (3) What are the implications of {phenomenon} for {applicationArea}?

The remainder of this paper is structured as follows. Section 2 presents our
methodology, Section 3 details the results, Section 4 discusses the findings,
and Section 5 concludes with future research directions.
""",
    "literature_review": """
Previous research has established several key findings in the area of {topic}.
Chen (2024) demonstrated that {finding1}, while Williams et al. (2021) found
evidence of {finding2}. Brown (2023) provides a comprehensive review of the
current state of research, identifying three main theoretical frameworks.

However, several gaps remain in the literature. First, most studies focus on
{limitedAspect} rather than the broader implications. Second, there is limited
research on {understudiedArea}. Third, the interaction between {factor1} and
{factor2} has not been thoroughly investigated.

Our study aims to address these gaps by examining {novelApproach}, thereby
contributing to both theoretical understanding and practical applications.
""",
}

# Citation style patterns (for different formats)
CITATION_STYLES = {
    "ieee": {
        "in_text": "[{number}]",
        "reference": "[{number}] {author}, '{title}', {journal}, {year}.",
    },
    "apa": {
        "in_text": "({author}, {year})",
        "reference": "{author} ({year}). {title}. {journal}. https://doi.org/{doi}",
    },
    "chicago": {
        "in_text": "{author}{comma}{year}",
        "reference": "{author}. {year}. {title}. {journal}.",
    },
    "mla": {
        "in_text": "({author} {number})",
        "reference": "{author}. '{title}'. {journal}, {year}.",
    },
}

# Paper structure templates
PAPER_SECTIONS = [
    "Introduction",
    "Literature Review",
    "Methodology",
    "Results",
    "Discussion",
    "Conclusion",
    "References",
]

# Academic buzzwords for adding sophistication
BUZZWORDS = [
    "comprehensive",
    "systematic",
    "rigorous",
    "empirical",
    "quantitative",
    "qualitative",
    "multidisciplinary",
    "interdisciplinary",
    "holistic",
    "integrative",
    "dynamic",
    "evolutionary",
    "adaptive",
    "complex",
    "nonlinear",
    "paradigm",
    "framework",
    "modelling",
    "simulation",
    "optimization",
]

# Common academic terms
ACADEMIC_TERMS = [
    "analysis",
    "investigation",
    "examination",
    "evaluation",
    "assessment",
    "measurement",
    "correlation",
    "relationship",
    "association",
    "connection",
    "interaction",
    "influence",
    "impact",
    "effect",
    "mechanism",
    "process",
    "structure",
    "dynamics",
]


def generate_fake_citation(index: int = 1) -> str:
    """
    Generate a fake citation in the format [1], [2], etc.

    Args:
        index: The citation number.

    Returns:
        A formatted citation string.
    """
    return f"[{index}]"


def get_random_academic_phrase(category: str) -> str:
    """
    Get a random academic phrase from a category.

    Args:
        category: The category of phrases (e.g., 'opening', 'methodology').

    Returns:
        A random phrase from the specified category.
    """
    if category not in ACADEMIC_PHRASES:
        category = "opening"

    # Cache the phrase lookup
    cache_key = f"phrase:{category}"
    cached = paper_cache.global_cache.get(cache_key)
    if cached is not None:
        return random.choice(cached)

    phrases = ACADEMIC_PHRASES[category]
    paper_cache.global_cache.set(cache_key, phrases, ttl=3600)
    return random.choice(phrases)


def get_random_citation_reference() -> str:
    """Get a random in-text citation reference."""
    return random.choice(CITATION_REFERENCES)


def get_citation_patterns(style: str = "ieee") -> list:
    """
    Get citation patterns for a specific style.

    Args:
        style: Citation style ('ieee', 'apa', 'chicago', 'mla')

    Returns:
        List of citation patterns in the specified style
    """
    styles = {
        "ieee": CITATION_PATTERNS,
        "apa": CITATION_PATTERNS_APA,
        "chicago": CITATION_PATTERNS_CHICAGO,
        "mla": CITATION_PATTERNS_MLA,
    }
    return styles.get(style.lower(), CITATION_PATTERNS)


def generate_citation_with_style(
    index: int = 1,
    style: str = "ieee",
    author: str = None,
    title: str = None,
    journal: str = None,
    year: int = None
) -> tuple[str, dict]:
    """
    Generate a citation in the specified style.

    Args:
        index: Citation number
        style: Citation style ('ieee', 'apa', 'chicago', 'mla')
        author: Author name(s)
        title: Paper title
        journal: Journal name
        year: Publication year

    Returns:
        Tuple of (in_text_citation, reference_entry)
    """
    if author is None:
        author = f"Author {index}"
    if title is None:
        title = f"Paper Title {index}"
    if journal is None:
        journal = f"Journal Name {index}"
    if year is None:
        year = 2020 + index

    style_config = CITATION_STYLES.get(style.lower(), CITATION_STYLES["ieee"])

    # Generate in-text citation
    in_text = style_config["in_text"].format(
        author=author,
        number=index,
        year=year,
        comma="," if style == "chicago" else "",
    )

    # Generate reference entry
    ref = style_config["reference"].format(
        author=author,
        number=index,
        title=title,
        journal=journal,
        year=year,
        doi=f"10.1234/paper{index}",
    )

    return in_text, ref


def get_random_nonsense_phrase() -> str:
    """
    Get a random nonsense/absurd phrase for intentional nonsense content.
    Use the nonsense_marker parameter to include these in output.
    """
    return random.choice(NONSENSE_PHRASES)


def get_random_buzzword() -> str:
    """Get a random academic buzzword."""
    return random.choice(BUZZWORDS)


def get_random_academic_term() -> str:
    """Get a random academic term."""
    return random.choice(ACADEMIC_TERMS)


def generate_citation_chain(num_citations: int = 5) -> list[str]:
    """
    Generate a chain of fake citations.

    Args:
        num_citations: Number of citations to generate.

    Returns:
        List of citation strings.
    """
    return [generate_fake_citation(i + 1) for i in range(num_citations)]


def get_random_topic(category: str = None) -> tuple[str, str]:
    """
    Get a random topic from the topic categories.

    Args:
        category: Optional specific category. If None, random category is chosen.

    Returns:
        Tuple of (topic, category).
    """
    if category and category in TOPIC_CATEGORIES:
        selected_category = category
    else:
        selected_category = random.choice(list(TOPIC_CATEGORIES.keys()))
    topic = random.choice(TOPIC_CATEGORIES[selected_category])
    return topic, selected_category


def get_all_topics() -> list[str]:
    """Get all topics across all categories."""
    all_topics = []
    for category in TOPIC_CATEGORIES.values():
        all_topics.extend(category)
    return all_topics


def get_random_nonsense_marker() -> bool:
    """
    Generate a random decision to include nonsense content.
    Use this to intentionally add absurd content when needed.
    """
    return random.random() < 0.3  # 30% chance of nonsense marker


def combine_sections(
    sections: dict,
    citations: list[str] = None,
    nonsense_marker: bool = False
) -> str:
    """
    Combine all paper sections into a single document.

    Args:
        sections: Dictionary containing paper sections (abstract, introduction, etc.)
        citations: List of citation strings to insert
        nonsense_marker: If True, include intentional nonsense content

    Returns:
        Complete paper as a formatted string.
    """
    if citations is None:
        citations = generate_citation_chain(5)

    paper_parts = []

    # Title (generated from abstract topic)
    abstract_lines = sections.get("abstract", "").split()
    topic_words = [w for w in abstract_lines if len(w) > 4][:3]
    title = f"{' '.join(topic_words).title()}: A Study of {get_random_buzzword().title()}"

    paper_parts.append(f"# {title}\n")

    # Abstract
    paper_parts.append("## Abstract\n")
    paper_parts.append(sections.get("abstract", ""))
    paper_parts.append("\n")

    # Keywords
    keywords = [get_random_buzzword() for _ in range(5)]
    paper_parts.append(f"**Keywords:** {', '.join(keywords)}\n")

    # Introduction
    paper_parts.append("## Introduction\n")
    intro = sections.get("introduction", "")
    if nonsense_marker:
        intro += " " + get_random_nonsense_phrase()
    paper_parts.append(intro)

    # Literature Review (if available, otherwise generate)
    paper_parts.append("\n## Literature Review\n")
    lit_review = sections.get("literature_review", "")
    if lit_review:
        paper_parts.append(lit_review)
    else:
        paper_parts.append(
            f"This section reviews existing literature on {get_random_topic()[0]}. "
            f"Previous work by {get_random_citation_reference()} has established "
            f"foundational concepts in this area."
        )

    # Methodology
    paper_parts.append("\n## Methodology\n")
    methodology = sections.get("methodology", "")
    if nonsense_marker:
        methodology += " " + get_random_nonsense_phrase()
    paper_parts.append(methodology)

    # Results
    paper_parts.append("\n## Results\n")
    results = sections.get("results", "")
    paper_parts.append(results)
    if not results:
        paper_parts.append(
            f"Our analysis revealed {get_random_buzzword()} patterns in the data. "
            f"As shown by {get_random_citation_reference()}, these findings align "
            f"with previous research."
        )

    # Discussion
    paper_parts.append("\n## Discussion\n")
    discussion = sections.get("discussion", "")
    if not discussion:
        discussion = (
            f"The results suggest that {get_random_academic_term()} plays a crucial "
            f"role in {get_random_topic()[0]}."
        )
    if nonsense_marker:
        discussion += " " + get_random_nonsense_phrase()
    paper_parts.append(discussion)

    # Conclusion
    paper_parts.append("\n## Conclusion\n")
    conclusion = sections.get("conclusion", "")
    if not conclusion:
        conclusion = (
            f"This study contributes to the understanding of {get_random_topic()[0]} "
            f"through our {get_random_buzzword()} approach."
        )
    if nonsense_marker:
        conclusion += " " + get_random_nonsense_phrase()
    paper_parts.append(conclusion)

    # References
    paper_parts.append("\n## References\n")
    for i, citation in enumerate(citations):
        paper_parts.append(f"{citation} Author Name{i+1}, 'Sample Paper Title', "
                         f"Journal Name, year {i+2020}.")

    return "\n".join(paper_parts)


def get_section_template(section_name: str) -> str:
    """
    Get a template string for a specific section.

    Args:
        section_name: Name of the section (e.g., 'abstract', 'introduction')

    Returns:
        Template string with placeholders.
    """
    return SECTION_TEMPLATES.get(section_name, "")
