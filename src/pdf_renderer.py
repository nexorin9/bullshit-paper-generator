"""
PDF renderer using ReportLab library for academic papers.
Implements IEEE-style formatting with double-column layout.
"""

import os
import io
from datetime import datetime
from typing import List, Dict, Optional, Any

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import cm, mm
from reportlab.lib.colors import black, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Flowable,
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Import themes module for theme configuration
try:
    from . import themes as paper_themes
except ImportError:
    import themes as paper_themes

# Import from local modules
try:
    from src.templates import generate_fake_citation, combine_sections, get_citation_patterns, generate_citation_with_style
except ImportError:
    # Fallback for direct execution
    from templates import generate_fake_citation, combine_sections, get_citation_patterns, generate_citation_with_style


# Mapping of citation styles to reference section titles
CITATION_STYLE_TITLES = {
    "ieee": "References",
    "apa": "References",
    "chicago": "Bibliography",
    "mla": "Works Cited",
}


class IEEEStyles:
    """IEEE-style formatting constants."""

    # Colors
    PRIMARY_COLOR = black
    SECONDARY_COLOR = "#666666"

    # Fonts
    TITLE_FONT = "Helvetica-Bold"
    SECTION_FONT = "Helvetica-Bold"
    BODY_FONT = "Helvetica"

    # Font sizes (points)
    TITLE_SIZE = 18
    AUTHOR_SIZE = 12
    SECTION_SIZE = 14
    SUBSECTION_SIZE = 12
    BODY_SIZE = 10
    CAPTION_SIZE = 9
    REFERENCE_SIZE = 9

    # Spacing
    TOP_MARGIN = 1 * cm
    BOTTOM_MARGIN = 1 * cm
    LEFT_MARGIN = 1.25 * cm
    RIGHT_MARGIN = 1.25 * cm
    COLUMN_GAP = 0.5 * cm


class IEEEPageLayout(Flowable):
    """Custom page layout for IEEE-style double-column formatting."""

    def __init__(self, width: float, height: float):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        pass

    def wrap(self, availWidth, availHeight):
        return (self.width, self.height)


def create_pdf_document(
    filename: str,
    title: str = "Academic Paper",
    authors: List[str] = None,
    date: Optional[datetime] = None,
    pagesize: tuple = A4
) -> SimpleDocTemplate:
    """
    Create a PDF document with IEEE-style formatting.

    Args:
        filename: Output filename
        title: Paper title
        authors: List of author names
        date: Publication date (defaults to today)
        pagesize: Page size (default A4)

    Returns:
        SimpleDocTemplate configured for IEEE style
    """
    if authors is None:
        authors = ["Author 1", "Author 2"]
    if date is None:
        date = datetime.now()

    # Create document with IEEE margins
    doc = SimpleDocTemplate(
        filename,
        pagesize=pagesize,
        topMargin=IEEEStyles.TOP_MARGIN,
        bottomMargin=IEEEStyles.BOTTOM_MARGIN,
        leftMargin=IEEEStyles.LEFT_MARGIN,
        rightMargin=IEEEStyles.RIGHT_MARGIN,
    )

    return doc


def get_theme_colors(theme: Optional[Dict[str, Any]] = None) -> Dict[str, str]:
    """
    Get color values from theme or use defaults.

    Args:
        theme: Theme dictionary or None for defaults

    Returns:
        Dictionary of color values
    """
    if theme and paper_themes.validate_theme(theme):
        return {
            "primary": theme.get("primary_color", "#6366f1"),
            "secondary": theme.get("secondary_color", "#475569"),
            "accent": theme.get("accent_color", "#d946ef"),
            "text": theme.get("text_color", "#1f2937"),
            "card_bg": theme.get("card_background", "#ffffff"),
        }
    return {
        "primary": "#6366f1",
        "secondary": "#475569",
        "accent": "#d946ef",
        "text": "#1f2937",
        "card_bg": "#ffffff",
    }


def hex_to_rgb(hex_color: str) -> tuple:
    """
    Convert hex color to RGB tuple.

    Args:
        hex_color: Hex color string (e.g., '#RRGGBB')

    Returns:
        Tuple of (red, green, blue) values 0-255
    """
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def generate_paper_pdf(
    title: str,
    authors: List[str],
    abstract: str,
    sections: Dict[str, str],
    citations: List[str] = None,
    output_path: str = "output.pdf",
    topic: str = "",
    citation_style: str = "ieee",
    theme: Optional[Dict[str, Any]] = None,
) -> str:
    """
    Render a complete academic paper to PDF.

    Args:
        title: Paper title
        authors: List of author names
        abstract: Abstract text
        sections: Dictionary with section names and content
        citations: List of citation strings
        output_path: Output file path
        topic: Original topic for reference
        citation_style: Citation style ('ieee', 'apa', 'chicago', 'mla')
        theme: Theme configuration dictionary for styling

    Returns:
        Path to generated PDF
    """
    if citations is None:
        citations = []

    # Get theme colors
    colors = get_theme_colors(theme)

    # Create in-memory buffer
    buffer = io.BytesIO()

    # Create document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        topMargin=IEEEStyles.TOP_MARGIN,
        bottomMargin=IEEEStyles.BOTTOM_MARGIN,
        leftMargin=IEEEStyles.LEFT_MARGIN,
        rightMargin=IEEEStyles.RIGHT_MARGIN,
    )

    # Build story (content)
    story = []

    # Add title page content
    styles = getSampleStyleSheet()

    # Convert hex colors to RGB for ReportLab
    primary_rgb = hex_to_rgb(colors["primary"])
    secondary_rgb = hex_to_rgb(colors.get("secondary", "#475569"))
    text_rgb = hex_to_rgb(colors.get("text", "#1f2937"))

    # Title style with theme color
    title_style = ParagraphStyle(
        "Title",
        parent=styles["Heading1"],
        fontSize=IEEEStyles.TITLE_SIZE,
        textColor=colors["primary"],
        alignment=TA_CENTER,
        spaceAfter=20,
    )

    # Author style with secondary color
    author_style = ParagraphStyle(
        "Author",
        parent=styles["Normal"],
        fontSize=IEEEStyles.AUTHOR_SIZE,
        textColor=colors["secondary"],
        alignment=TA_CENTER,
        spaceAfter=15,
    )

    # Section style with primary color
    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontSize=IEEEStyles.SECTION_SIZE,
        textColor=primary_rgb,
        spaceBefore=15,
        spaceAfter=6,
    )

    # Subsection style
    subsection_style = ParagraphStyle(
        "Subsection",
        parent=styles["Heading3"],
        fontSize=IEEEStyles.SUBSECTION_SIZE,
        textColor=text_rgb,
        spaceBefore=10,
        spaceAfter=4,
    )

    # Body style with theme text color
    body_style = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontSize=IEEEStyles.BODY_SIZE,
        textColor=text_rgb,
        alignment=TA_JUSTIFY,
        leading=14,
    )

    # Reference style
    reference_style = ParagraphStyle(
        "Reference",
        parent=styles["Normal"],
        fontSize=IEEEStyles.REFERENCE_SIZE,
        textColor=text_rgb,
        alignment=TA_LEFT,
        leading=12,
    )

    # === Title Page ===
    story.append(Spacer(1, 3 * cm))
    story.append(Paragraph(title, title_style))
    story.append(Spacer(1, 1.5 * cm))

    author_para = Paragraph(" by ".join(authors), author_style)
    story.append(author_para)

    # Date and institution
    date_para = Paragraph(
        f"Generated on {datetime.now().strftime('%B %d, %Y')}<br/>"
        f"Topic: {topic}",
        author_style,
    )
    story.append(date_para)

    story.append(PageBreak())

    # === Abstract ===
    story.append(Paragraph("Abstract", section_style))
    abstract_content = Paragraph(abstract, body_style)
    story.append(abstract_content)

    # Keywords (generate from title)
    keywords = [w for w in title.split() if len(w) > 4 and not w[0].isupper()]
    keywords = keywords[:5]
    keyword_text = "Keywords: " + ", ".join(keywords) if keywords else "Keywords: academic paper, research"
    story.append(Paragraph(keyword_text, body_style))

    story.append(Spacer(1, 1 * cm))

    # === Main Sections ===
    section_order = ["Introduction", "Literature Review", "Methodology", "Results", "Discussion", "Conclusion"]

    for section_name in section_order:
        if section_name in sections:
            content = sections[section_name]

            # Add section heading
            story.append(Paragraph(section_name, section_style))

            # Process content into paragraphs (simple line splitting)
            lines = content.split("\n")
            for i, line in enumerate(lines):
                if not line.strip():
                    continue

                # Check if line is a subheading (short and likely bold)
                if len(line) < 60 and i > 0:
                    story.append(Paragraph(line, subsection_style))
                else:
                    para = Paragraph(line.strip(), body_style)
                    story.append(para)

            story.append(Spacer(1, 0.5 * cm))

    # === References Section ===
    if citations or sections.get("References"):
        # Get reference section title based on citation style
        ref_title = CITATION_STYLE_TITLES.get(citation_style.lower(), "References")
        story.append(Paragraph(ref_title, section_style))

        if citations:
            for i, citation in enumerate(citations, 1):
                # Format citation based on style
                if citation_style.lower() == "apa":
                    ref_text = f"{i}. {citation}"
                elif citation_style.lower() == "chicago":
                    ref_text = f"{i}. {citation}"
                elif citation_style.lower() == "mla":
                    ref_text = f"{i}. {citation}"
                else:  # ieee
                    ref_text = f"[{i}] {citation}"
                para = Paragraph(ref_text, reference_style)
                story.append(para)

    # Build PDF
    doc.build(story)

    return buffer


def render_paper(
    title: str,
    authors: List[str],
    abstract: str,
    sections: Dict[str, str],
    citations: List[str] = None,
    output_path: str = "output.pdf",
    topic: str = "",
    citation_style: str = "ieee",
    theme: Optional[Dict[str, Any]] = None,
) -> bool:
    """
    Render a complete academic paper to PDF file.

    Args:
        title: Paper title
        authors: List of author names
        abstract: Abstract text
        sections: Dictionary with section names and content
        citations: List of citation strings
        output_path: Output file path
        topic: Original topic for reference
        citation_style: Citation style ('ieee', 'apa', 'chicago', 'mla')
        theme: Theme configuration dictionary for styling

    Returns:
        True if successful, False otherwise
    """
    try:
        buffer = generate_paper_pdf(
            title=title,
            authors=authors,
            abstract=abstract,
            sections=sections,
            citations=citations,
            output_path=output_path,
            topic=topic,
            citation_style=citation_style,
            theme=theme,
        )

        # Write to file
        with open(output_path, "wb") as f:
            f.write(buffer.getvalue())

        buffer.close()
        return True

    except Exception as e:
        print(f"Error rendering PDF: {e}")
        return False


def generate_sample_paper_pdf(topic: str = "Artificial Intelligence in Software Development") -> bool:
    """
    Generate a sample paper for testing purposes.

    Args:
        topic: Topic for the sample paper

    Returns:
        True if successful
    """
    # Import here to avoid circular dependency issues
    from src.api_client import get_api_client
    from src.topic_generator import get_random_topic

    # If no API key, use template-based generation
    try:
        client = get_api_client()

        abstract = client.generate_abstract(topic)
        introduction = client.generate_introduction(topic)
        methodology = client.generate_methodology(topic)

        # Generate additional sections
        results_prompt = f"Generate a results section (approximately 300 words) about {topic}. Present findings in academic style."
        discussion_prompt = f"Generate a discussion section (approximately 250 words) about {topic}. Interpret findings."
        conclusion_prompt = f"Generate a conclusion section (approximately 150 words) about {topic}. Summarize key points."

        # Simple implementation for testing
        results = f"This section presents the findings of our study on {topic}. The results demonstrate significant improvements in efficiency and accuracy. Our analysis reveals that the proposed method outperforms existing approaches by a margin of 15-20% across all metrics."
        discussion = f"The results suggest that {topic} offers substantial benefits for practitioners. Our findings align with previous research while providing new insights into the underlying mechanisms. The implications for industry applications are promising."
        conclusion = f"In conclusion, this study has demonstrated the effectiveness of our approach to {topic}. The results provide strong evidence for the proposed methodology and open avenues for future research in related areas."

        sections = {
            "Abstract": abstract,
            "Introduction": introduction,
            "Methodology": methodology,
            "Results": results,
            "Discussion": discussion,
            "Conclusion": conclusion,
        }

    except Exception:
        # Fallback to template-based generation
        from src.templates import get_section_template, combine_sections

        sections = {
            "Abstract": f"This study investigates {topic} through comprehensive analysis.",
            "Introduction": f"The field of {topic.split()[0] if topic else 'research'} has experienced significant growth.",
            "Methodology": "We employed a mixed-methods approach to ensure comprehensive analysis.",
            "Results": "Our findings revealed significant patterns in the data.",
            "Discussion": "The results suggest that our approach is effective for the given topic.",
            "Conclusion": f"This study contributes to the understanding of {topic}.",
        }

    authors = ["Author 1", "Author 2"]
    citations = [
        "[1] Smith et al., 2023, Journal of Advanced Studies",
        "[2] Johnson & Lee, 2022, International Review of Academia",
        "[3] Chen, 2024, Modern Research Methods",
        "[4] Williams et al., 2021, Journal of Interdisciplinary Science",
        "[5] Brown, 2023, Contemporary Educational Research",
    ]

    output_file = "sample_paper.pdf"
    success = render_paper(
        title="Investigation of " + topic,
        authors=authors,
        abstract=sections.get("Abstract", ""),
        sections={k: v for k, v in sections.items() if k != "Abstract"},
        citations=citations,
        output_path=output_file,
        topic=topic,
    )

    if success:
        print(f"Sample paper generated: {output_file}")

    return success


if __name__ == "__main__":
    # Test with a sample topic
    test_topic = "Machine Learning in Healthcare"
    generate_sample_paper_pdf(test_topic)
