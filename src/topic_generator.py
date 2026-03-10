"""
Topic generator for academic paper generation.
Contains 50+ sample topics across various fields for generating papers.
"""

import random

# Topic categories with their topics
TOPICS = {
    "technology": [
        ("Artificial Intelligence in Software Development", "Software Engineering"),
        ("Blockchain Technology for Data Security", "Cybersecurity"),
        ("Quantum Computing Applications", "Computing"),
        ("Machine Learning for Predictive Analytics", "Data Science"),
        ("Deep Learning Neural Networks", "AI Research"),
        ("Natural Language Processing Systems", "NLP"),
        ("Computer Vision Algorithms", "Image Processing"),
        ("Edge Computing Solutions", "Cloud Computing"),
        ("Cybersecurity in Cloud Environments", "Security"),
        ("DevOps Automation Frameworks", "Development"),
        ("IoT Architecture Design", "Internet of Things"),
        ("Microservices Communication Patterns", "Software Architecture"),
        ("Container Orchestration Systems", "DevOps"),
        ("Serverless Computing Models", "Cloud Services"),
        ("AI Ethics and Bias Mitigation", "Technology Policy"),
    ],
    "education": [
        ("Online Learning Effectiveness", "E-learning"),
        ("Gamification in STEM Education", "Educational Technology"),
        ("Flipped Classroom Methodology", "Teaching Methods"),
        ("AI-Powered Tutoring Systems", "Intelligent Tutoring"),
        ("Remote Learning Challenges", "Education Policy"),
        ("Student Engagement Metrics", "Learning Analytics"),
        ("Curriculum Development Strategies", "Education Design"),
        ("Educational Technology Adoption", "EdTech"),
        ("Assessment and Evaluation Methods", "Testing"),
        ("Learning Analytics Frameworks", "Data in Education"),
        ("Special Education Technology", "Inclusive Education"),
        ("Game-Based Learning Outcomes", "Educational Games"),
        ("Mobile Learning Applications", "M-learning"),
        ("Virtual Reality in Classrooms", "Immersive Learning"),
        ("Open Educational Resources Impact", "Resource Sharing"),
    ],
    "healthcare": [
        ("Telemedicine Patient Outcomes", "Remote Medicine"),
        ("AI Diagnostics in Radiology", "Medical Imaging"),
        ("Personalized Medicine Approaches", "Precision Medicine"),
        ("Wearable Health Monitoring Devices", "Health Tech"),
        ("Mental Health Digital Interventions", "Digital Therapeutics"),
        ("Electronic Health Records Analysis", "Health Informatics"),
        ("Drug Discovery using Machine Learning", "Pharmacology"),
        ("Precision Oncology Treatments", "Cancer Research"),
        ("Robotic Surgery Systems", "Surgical Technology"),
        ("Public Health Data Analytics", "Epidemiology"),
        ("Medical Decision Support Systems", "Clinical AI"),
        ("Genomic Medicine Applications", "Genetics"),
        ("Point-of-Care Diagnostics", "Diagnostic Tools"),
        ("Healthcare Resource Optimization", "Hospital Management"),
        ("Telepsychiatry Effectiveness", "Mental Health Tech"),
    ],
    "business": [
        ("Digital Transformation Strategies", "Business Innovation"),
        ("E-commerce User Behavior", "Online Retail"),
        ("Financial Market Prediction Models", "FinTech"),
        ("Supply Chain Optimization Algorithms", "Logistics"),
        ("Corporate Innovation Frameworks", "Innovation Management"),
        ("Brand Sentiment Analysis", "Marketing Analytics"),
        ("Customer Churn Prediction Systems", "Customer Analytics"),
        ("Investment Portfolio Optimization", "Finance"),
        ("Risk Management in Financial Technology", "Risk Assessment"),
        ("Sustainable Business Practices", "Green Business"),
        ("Remote Work Productivity Studies", "Organizational Behavior"),
        ("Diversity and Innovation Performance", "Workplace Diversity"),
        ("Mergers and Acquisition Success Factors", "Corporate Strategy"),
        ("Customer Lifetime Value Modeling", "Marketing"),
        ("Digital Marketing ROI Analysis", "Online Marketing"),
    ],
    "social_sciences": [
        ("Social Media Impact on Youth", "Media Studies"),
        ("Political Opinion Formation Models", "Political Science"),
        ("Urbanization Patterns in Developing Countries", "Urban Studies"),
        ("Migration and Integration Studies", "Immigration Research"),
        ("Cultural Preservation in Digital Age", "Digital Humanities"),
        ("Gender Equality Metrics", "Social Policy"),
        ("Income Inequality Analysis", "Economics"),
        ("Education Access and Equity", "Social Justice"),
        ("Community Resilience Frameworks", "Disaster Preparedness"),
        ("Environmental Policy Impact Studies", "Environmental Policy"),
        ("Aging Population Challenges", "Demographics"),
        ("Digital Divide Research", "Technology Access"),
        ("Consumer Behavior in Recession", "Economic Psychology"),
        ("Social Network Analysis Methods", "Network Science"),
        ("Public Opinion Polling Accuracy", "Political Analysis"),
    ],
    "environment": [
        ("Climate Change Modeling Approaches", "Climate Science"),
        ("Renewable Energy Integration Strategies", "Energy Systems"),
        ("Carbon Footprint Optimization", "Sustainability"),
        ("Biodiversity Conservation Methods", "Conservation Biology"),
        ("Water Resource Management Systems", "Water Management"),
        ("Air Quality Prediction Models", "Environmental Monitoring"),
        ("Sustainable Agriculture Techniques", "Agronomy"),
        ("Urban Green Space Analysis", "Urban Planning"),
        ("Waste Management Innovation", "Recycling Technology"),
        ("Eco-friendly Material Development", "Green Materials"),
        ("Ocean Acidification Impact Studies", "Marine Science"),
        ("Soil Degradation Prevention Methods", "Agricultural Science"),
        ("Renewable Energy Storage Solutions", "Battery Technology"),
        ("Wildfire Prediction Models", "Environmental Hazards"),
        ("Urban Heat Island Mitigation", "Climate Adaptation"),
    ],
    "psychology": [
        ("Cognitive Bias in Decision Making", "Cognitive Psychology"),
        ("Emotional Intelligence Training Programs", "Emotional Development"),
        ("Memory Enhancement Techniques", "Memory Research"),
        ("Stress Reduction Interventions", "Health Psychology"),
        ("Sleep Quality and Productivity", "Sleep Science"),
        ("Social Influence Mechanisms", "Social Psychology"),
        ("Motivation Theories Application", "Motivational Psychology"),
        ("Personality Assessment Methods", "Psychometrics"),
        ("Addiction Recovery Frameworks", "Substance Abuse"),
        ("Mental Health first Aid Protocols", "Crisis Intervention"),
        ("Learning Disability Diagnosis", "Educational Psychology"),
        ("Trauma Recovery Processes", "Clinical Psychology"),
        ("Creativity and Innovation Psychology", "Creative Psychology"),
        ("Digital Well-being Studies", "Technology and Psychology"),
        ("Cross-cultural Personality Differences", "Cross-cultural Psychology"),
    ],
    "physics": [
        ("Quantum Entanglement Experiments", "Quantum Mechanics"),
        ("Dark Matter Detection Methods", "Astrophysics"),
        ("Plasma Confinement in Fusion Reactors", "Nuclear Physics"),
        ("Gravitational Wave Analysis", "Relativity Research"),
        ("Superconducting Materials Research", "Condensed Matter"),
        ("Nanotechnology Applications", "Nano Science"),
        ("Optical Computing Development", "Photonics"),
        ("Thermodynamic Optimization Studies", "Thermodynamics"),
        ("Particle Accelerator Experiments", "High Energy Physics"),
        ("Astrophysical Data Analysis", "Astronomy"),
        ("Magnetic Field Generation Models", "Geophysics"),
        ("Acoustic Wave Propagation", "Wave Physics"),
        ("Optical Illusion Mechanisms", "Visual Perception"),
        ("Fractal Geometry Applications", "Mathematical Physics"),
        ("Cold Atom Physics Research", "Atomic Physics"),
    ],
    "chemistry": [
        ("Catalytic Reaction Mechanisms", "Organic Chemistry"),
        ("Polymer Synthesis Methods", "Materials Chemistry"),
        ("Spectroscopic Analysis Techniques", "Analytical Chemistry"),
        ("Chemical Kinetics Modeling", "Physical Chemistry"),
        ("Electrochemical Battery Systems", "Energy Chemistry"),
        ("Organic Semiconductor Development", "Materials Science"),
        ("Nanomaterial Characterization", "Nano Chemistry"),
        ("Environmental Pollutant Analysis", "Green Chemistry"),
        ("Drug Molecule Design", "Medicinal Chemistry"),
        ("Green Chemistry Approaches", "Sustainable Chemistry"),
        ("Photochemical Reaction Studies", " photochemistry"),
        ("Coordination Polymer Frameworks", "Inorganic Chemistry"),
        ("Chiral Catalyst Applications", "Stereochemistry"),
        ("Electrospinning Nanofiber Production", "Polymer Engineering"),
        ("Biomimetic Material Synthesis", "Biochemistry"),
    ],
    "biology": [
        ("Genomic Data Analysis Methods", "Genomics"),
        ("Protein Folding Simulations", "Structural Biology"),
        ("Microbiome Research Applications", "Microbial Ecology"),
        ("Evolutionary Phylogenetics", "Evolutionary Biology"),
        ("Cell Signal Transduction Pathways", "Cell Biology"),
        ("Ecosystem Modeling Approaches", "Ecology"),
        ("Bioremediation Strategies", "Environmental Biology"),
        ("Crop Genetic Modification", "Plant Biotechnology"),
        ("Neural Network Biology Applications", "Computational Biology"),
        ("Bioinformatics Tool Development", "Biology Software"),
        (" Stem Cell Differentiation Mechanisms", "Developmental Biology"),
        ("CRISPR Gene Editing Applications", "Genetic Engineering"),
        ("Cancer Cell Metabolism Research", "Cancer Biology"),
        ("Marine Organism Symbiosis Studies", "Marine Biology"),
        ("InsectChemical Communication Analysis", "Entomology"),
    ],
}

# Additional topics for variety
ADDITIONAL_TOPICS = [
    ("Smart City Infrastructure Development", "Urban Planning"),
    ("Renewable Energy Storage Solutions", "Energy Technology"),
    ("Cybersecurity in Internet of Things", "IoT Security"),
    ("Personalized Learning Pathways", "Education Technology"),
    ("Biometric Authentication Systems", "Security Technology"),
    ("Digital Archives Preservation", "Information Management"),
    ("Accessible Web Design Standards", "Web Accessibility"),
    ("Data Visualization Techniques", "Information Graphics"),
    ("Autonomous Vehicle Navigation", "Robotics"),
    ("Blockchain Supply Chain Tracking", "Supply Chain Tech"),
    ("Mental Health App Effectiveness", "Digital Health"),
    ("Climate-Resilient Crop Varieties", "Agricultural Science"),
    ("Advanced Water Purification Methods", "Environmental Engineering"),
    ("Wearable Fitness Tracker Accuracy", "Health Technology"),
    ("Virtual Collaboration Tools Analysis", "Workplace Technology"),
]


def get_all_topics() -> list[tuple[str, str]]:
    """
    Get all topics from the TOPICS dictionary.

    Returns:
        List of tuples containing (topic_name, category).
    """
    all_topics = []
    for topics in TOPICS.values():
        all_topics.extend(topics)
    return all_topics


def get_all_topic_names() -> list[str]:
    """Get just the topic names as a flat list."""
    all_topics = get_all_topics()
    return [topic[0] for topic in all_topics]


def get_random_topic(category: str = None) -> tuple[str, str]:
    """
    Get a random topic from the topic database.

    Args:
        category: Optional specific category. If None, random category is chosen.

    Returns:
        Tuple of (topic_name, category).
    """
    if category:
        if category in TOPICS:
            return random.choice(TOPICS[category])
        # Try to find partial match
        for cat, topics in TOPICS.items():
            if category.lower() in cat.lower():
                return random.choice(topics)

    # Random category selection
    selected_category = random.choice(list(TOPICS.keys()))
    topic = random.choice(TOPICS[selected_category])
    return topic


def get_topics_by_category(category: str) -> list[str]:
    """
    Get all topics from a specific category.

    Args:
        category: The category to filter by.

    Returns:
        List of topic names in the specified category.
    """
    if category in TOPICS:
        return [topic[0] for topic in TOPICS[category]]
    return []


def get_categories() -> list[str]:
    """Get all available categories."""
    return list(TOPICS.keys())


def get_topics_count() -> int:
    """Get total count of topics."""
    count = 0
    for topics in TOPICS.values():
        count += len(topics)
    return count


def get_additional_topic() -> tuple[str, str]:
    """
    Get a topic from the additional topics list.

    Returns:
        Tuple of (topic_name, category).
    """
    return random.choice(ADDITIONAL_TOPICS)


def generate_random_topic_set(count: int = 5, category: str = None) -> list[tuple[str, str]]:
    """
    Generate a set of random topics.

    Args:
        count: Number of topics to generate.
        category: Optional specific category.

    Returns:
        List of topic tuples.
    """
    if category:
        available_topics = TOPICS.get(category, [])
        if not available_topics:
            return []
        return random.sample(available_topics, min(count, len(available_topics)))

    all_topics = get_all_topics()
    return random.sample(all_topics, min(count, len(all_topics)))


def search_topics(keyword: str) -> list[tuple[str, str]]:
    """
    Search for topics containing a keyword.

    Args:
        keyword: Keyword to search for (case-insensitive).

    Returns:
        List of matching topic tuples.
    """
    keyword_lower = keyword.lower()
    all_topics = get_all_topics()
    return [
        topic for topic in all_topics
        if keyword_lower in topic[0].lower() or keyword_lower in topic[1].lower()
    ]


def get_topic_by_index(index: int) -> tuple[str, str]:
    """
    Get a topic by its index position.

    Args:
        index: The index (0-based).

    Returns:
        Tuple of (topic_name, category).
    """
    all_topics = get_all_topics()
    if 0 <= index < len(all_topics):
        return all_topics[index]
    raise IndexError(f"Index {index} out of range for topics list")


def generate_topic_variations(topic: str) -> list[str]:
    """
    Generate variations of a topic for different angles.

    Args:
        topic: The base topic string.

    Returns:
        List of topic variations.
    """
    variations = [
        f"Advancements in {topic}",
        f"Challenges and Opportunities in {topic}",
        f"The Future of {topic}",
        f"{topic}: A Comprehensive Review",
        f"Innovative Approaches to {topic}",
    ]
    return variations
