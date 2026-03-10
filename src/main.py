"""
Bullshit Paper Generator - FastAPI Backend
Generates meaningless but sophisticated academic papers.
"""

import os
import json
import uuid
import time
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

# Import evaluator module for paper rating and statistics
try:
    from . import evaluator
except ImportError:
    import evaluator

# Use evaluator functions directly
save_rating = evaluator.save_rating
get_stats = evaluator.get_stats
get_paper_by_id = evaluator.get_paper_by_id
cleanup_old_papers = evaluator.cleanup_old_papers
add_paper = evaluator.add_paper
get_all_papers = evaluator.get_all_papers

# Import share module for export and sharing functionality
try:
    from . import share
except ImportError:
    import share

# Use share functions directly
generate_share_url = share.generate_share_url
get_paper_from_share = share.get_paper_from_share
export_to_html = share.export_to_html
cleanup_expired_shares = share.cleanup_expired_shares


def get_theme_dict(theme_name: str) -> Optional[Dict[str, Any]]:
    """
    Get theme dictionary from theme name.

    Args:
        theme_name: Name of the theme (e.g., 'default', 'dark')

    Returns:
        Theme dictionary or None if not found
    """
    try:
        return paper_themes.get_theme(theme_name)
    except Exception:
        return None


# Import logger module for structured logging
try:
    from . import logger as app_logger
except ImportError:
    import logger as app_logger

# Import moderator module for content safety filtering
try:
    from . import moderator
except ImportError:
    import moderator

# Import cache module for performance optimization
try:
    from . import cache as paper_cache
except ImportError:
    import cache as paper_cache

# Import pdf renderer module for PDF generation
try:
    from . import pdf_renderer
except ImportError:
    import pdf_renderer

# Import themes module for theme customization
try:
    from . import themes as paper_themes
except ImportError:
    import themes as paper_themes

# Import analyzer module for paper analysis and statistics
try:
    from . import analyzer as paper_analyzer
except ImportError:
    import analyzer as paper_analyzer

# Import paper generator module with demo mode support
try:
    from . import paper_generator as paper_gen_module
except ImportError:
    import paper_generator as paper_gen_module


# Get project base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory for persistence
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# App initialization
app = FastAPI(
    title="Bullshit Paper Generator",
    description="Generate meaningless but sophisticated academic papers",
    version="1.0.0"
)

# Templates first (must be defined before routes)
templates = Jinja2Templates(directory=BASE_DIR / "templates")

# Static files - mount after route definitions
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


# Request timing middleware for logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """
    Log all requests with response time.
    """
    # Record start time
    start_time = time.time()

    # Process the request
    response = await call_next(request)

    # Calculate elapsed time
    elapsed_time = (time.time() - start_time) * 1000  # Convert to milliseconds

    # Log the request
    app_logger.log_request(
        method=request.method,
        path=request.url.path,
        response_time_ms=elapsed_time
    )

    return response


# CORS middleware for frontend compatibility
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Data models
class GenerateRequest(BaseModel):
    topic: str
    citation_style: Optional[str] = "ieee"
    theme: Optional[str] = "default"


class RatingRequest(BaseModel):
    paper_id: str
    rating: int
    comment: Optional[str] = ""


class PaperData(BaseModel):
    id: str
    topic: str
    title: str
    authors: List[str]
    abstract: str
    introduction: str
    methodology: str
    sections: Dict[str, str]
    citations: List[str]
    timestamp: datetime
    theme: Optional[str] = "default"


# In-memory storage for papers (in production, use database)
PAPERS_STORAGE: Dict[str, PaperData] = {}

# Rating storage - separate dict to avoid Pydantic model mutation issues
RATINGS_STORAGE: Dict[str, List[Dict]] = {}


# Paper generation functions (placeholder - will be implemented in next tasks)
def generate_paper_content(topic: str) -> dict:
    """Generate paper content based on topic."""
    # TODO: Implement with OpenAI API integration
    return {
        "title": f"A Study on {topic}",
        "authors": ["Auto Scholar", "Research Assistant"],
        "abstract": f"This paper explores the concept of {topic} in depth. "
                   f"Our analysis reveals significant patterns that challenge conventional wisdom.",
        "introduction": f"Introduction to {topic}. The field has seen rapid growth recently. "
                       f"We present a comprehensive framework for understanding this phenomenon.",
        "methodology": f"Our methodology involves analyzing {topic} through multiple lenses. "
                      f"We collected data from various sources and applied advanced analytical techniques.",
    }


def generate_paper(topic: str, citation_style: str = "ieee", theme_name: str = "default") -> PaperData:
    """Generate a complete paper with optional theme configuration."""
    # Use the new paper generator module which handles both API and demo modes
    generator = paper_gen_module.PaperGenerator()
    content = generator.generate_full_paper(topic)

    # Add mode info to content for logging
    mode = "api" if generator.api_available else "demo"

    paper_id = str(uuid.uuid4())[:8]

    # Get theme information
    theme_dict = get_theme_dict(theme_name)

    # Import templates for generating citations in the specified style
    try:
        from . import templates as paper_templates

        # Generate multiple fake citations based on style
        num_citations = 5
        citations = []
        for i in range(1, num_citations + 1):
            author = f"Author {i}"
            title = f"Paper Title {i}"
            journal = f"Journal Name {i}"
            year = 2020 + i

            # Get citation pattern based on style
            _, ref_entry = paper_templates.generate_citation_with_style(
                index=i,
                style=citation_style.lower(),
                author=author,
                title=title,
                journal=journal,
                year=year
            )
            citations.append(ref_entry)
    except ImportError:
        # Fallback to default IEEE format if templates import fails
        citations = [f"[1] Author A. (2024). 'Fake paper on {topic}'. Journal of Nothing."]

    return PaperData(
        id=paper_id,
        topic=topic,
        title=f"A Study on {topic}",
        authors=["Auto Scholar", "Research Assistant"],
        abstract=content.get("abstract", ""),
        introduction=content.get("introduction", ""),
        methodology=content.get("methodology", ""),
        sections={
            "abstract": content.get("abstract", ""),
            "introduction": content.get("introduction", ""),
            "methodology": content.get("methodology", ""),
            "results": content.get("results", ""),
            "discussion": content.get("discussion", ""),
            "conclusion": content.get("conclusion", "")
        },
        citations=citations,
        timestamp=datetime.now(),
        theme=theme_name
    )


def load_data():
    """Load papers and ratings from file storage."""
    global PAPERS_STORAGE, RATINGS_STORAGE
    papers_file = DATA_DIR / "papers.json"
    if papers_file.exists():
        try:
            with open(papers_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Load papers
                if "papers" in data:
                    for paper_dict in data["papers"]:
                        paper_id = paper_dict.get("id")
                        if paper_id:
                            PAPERS_STORAGE[paper_id] = PaperData(**paper_dict)
                # Load ratings
                if "ratings" in data:
                    RATINGS_STORAGE.update(data["ratings"])
        except Exception as e:
            print(f"Error loading data: {e}")


def save_data():
    """Save papers and ratings to file storage."""
    papers_file = DATA_DIR / "papers.json"
    try:
        # Prepare data for saving
        papers_data = []
        for paper in PAPERS_STORAGE.values():
            papers_data.append({
                "id": paper.id,
                "topic": paper.topic,
                "title": paper.title,
                "authors": paper.authors,
                "abstract": paper.abstract,
                "introduction": paper.introduction,
                "methodology": paper.methodology,
                "sections": paper.sections,
                "citations": paper.citations,
                "timestamp": paper.timestamp.isoformat()
            })

        # Save papers and ratings together
        data = {
            "papers": papers_data,
            "ratings": RATINGS_STORAGE
        }

        with open(papers_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving data: {e}")


@app.on_event("startup")
async def startup_event():
    """Load data on startup and initialize logger."""
    load_data()
    # Initialize logger
    app_logger.get_logger("main").info("Application started")


@app.on_event("shutdown")
async def shutdown_event():
    """Save data on shutdown and log metrics."""
    save_data()
    # Log final metrics before shutdown
    app_logger.get_logger("main").info(
        "Application shutting down",
        extra={"metrics": app_logger.get_metrics()}
    )


@app.get("/health")
async def health_check():
    """
    Health check endpoint with metrics.

    Returns status, timestamp, generation statistics, and moderation config.
    """
    metrics = app_logger.get_metrics()
    moderation_stats = moderator.get_moderation_summary()
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "metrics": metrics,
        "moderation": moderation_stats
    }


@app.post("/api/generate")
async def generate_paper_endpoint(request: GenerateRequest):
    """
    Generate a new paper based on the provided topic.

    Args:
        request: GenerateRequest with topic and optional parameters

    Returns:
        JSON response with paper ID for download
    """
    start_time = time.time()

    try:
        # Validate topic
        if not request.topic or len(request.topic.strip()) < 2:
            app_logger.get_logger("generate").warning(
                "Invalid topic requested",
                extra={"topic_length": len(request.topic)}
            )
            raise HTTPException(status_code=400, detail="Topic must be at least 2 characters")

        # Moderate the topic for offensive content
        is_topic_safe, moderation_result = moderator.moderate_topic(request.topic)

        if not is_topic_safe:
            app_logger.get_logger("generate").warning(
                "Topic rejected for offensive content",
                extra={"topic": request.topic, "reason": moderation_result.get("moderation_reason")}
            )
            raise HTTPException(
                status_code=400,
                detail=f"Topic contains prohibited content: {moderation_result.get('moderation_reason')}"
            )

        # Generate the paper with theme support
        paper = generate_paper(request.topic, request.citation_style, request.theme)

        # Moderate the generated paper content (post-generation check)
        is_paper_safe, paper_issues = moderator.moderate_paper_content({
            "title": paper.title,
            "abstract": paper.abstract,
            "introduction": paper.introduction,
            "methodology": paper.methodology,
            "sections": paper.sections,
        })

        if is_paper_safe and not paper_issues:
            app_logger.get_logger("generate").info(
                "Paper passed moderation",
                extra={"paper_id": paper.id}
            )

        # Store paper in memory
        PAPERS_STORAGE[paper.id] = paper

        # Initialize ratings storage for new paper
        if paper.id not in RATINGS_STORAGE:
            RATINGS_STORAGE[paper.id] = []

        # Save data to file
        save_data()

        # Log successful generation
        app_logger.log_generation_success()

        elapsed = (time.time() - start_time) * 1000
        app_logger.get_logger("generate").info(
            "Paper generated successfully",
            extra={"paper_id": paper.id, "topic": paper.topic, "elapsed_ms": elapsed}
        )

        return {
            "paper_id": paper.id,
            "topic": paper.topic,
            "title": paper.title,
            "download_url": f"/api/download/{paper.id}",
            "message": "Paper generated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        # Log the error
        app_logger.log_generation_failure(error_type="unknown")
        app_logger.get_logger("generate").error(
            f"Error generating paper: {str(e)}",
            extra={"topic": request.topic}
        )
        raise HTTPException(status_code=500, detail=f"Error generating paper: {str(e)}")


class ModerateRequest(BaseModel):
    """Request model for topic moderation check."""
    topic: str


@app.post("/api/moderate")
async def moderate_topic_endpoint(request: ModerateRequest):
    """
    Check if a topic passes content moderation.

    Args:
        request: ModerateRequest with the topic to check

    Returns:
        JSON response indicating if topic is safe
    """
    try:
        # Validate topic
        if not request.topic or len(request.topic.strip()) < 2:
            app_logger.get_logger("moderate").warning(
                "Invalid topic for moderation",
                extra={"topic_length": len(request.topic)}
            )
            raise HTTPException(status_code=400, detail="Topic must be at least 2 characters")

        # Check the topic
        is_safe, moderation_result = moderator.moderate_topic(request.topic)

        if not is_safe:
            app_logger.get_logger("moderate").warning(
                "Topic failed moderation",
                extra={"topic": request.topic[:50], "reason": moderation_result.get("moderation_reason")}
            )
            return {
                "is_safe": False,
                "moderation_reason": moderation_result.get("moderation_reason"),
                "suggested_topic": None
            }

        # Topic is safe
        app_logger.get_logger("moderate").info(
            "Topic passed moderation",
            extra={"topic": request.topic[:50]}
        )

        return {
            "is_safe": True,
            "moderation_reason": None,
            "suggested_topic": None
        }
    except HTTPException:
        raise
    except Exception as e:
        app_logger.get_logger("moderate").error(
            f"Error during moderation: {str(e)}"
        )
        raise HTTPException(status_code=500, detail=f"Error moderating topic: {str(e)}")


@app.get("/api/themes")
async def get_themes():
    """
    Get all available themes for paper customization.

    Returns:
        List of theme configurations with names and color schemes
    """
    try:
        all_themes = paper_themes.get_all_themes()
        return {
            "success": True,
            "themes": all_themes,
            "count": len(all_themes)
        }
    except Exception as e:
        app_logger.get_logger("theme").error(f"Error getting themes: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error getting themes: {str(e)}")


@app.get("/api/download/{paper_id}")
async def download_paper(paper_id: str, theme_name: Optional[str] = Query(default="default")):
    """
    Download a generated paper as PDF.

    Args:
        paper_id: The ID of the paper to download
        theme_name: Optional theme name for styling

    Returns:
        FileResponse for the PDF
    """
    if paper_id not in PAPERS_STORAGE:
        raise HTTPException(status_code=404, detail="Paper not found")

    paper = PAPERS_STORAGE[paper_id]

    # Get theme configuration
    theme_dict = get_theme_dict(theme_name) or paper_themes.get_theme("default")

    # TODO: Implement actual PDF generation with ReportLab
    # For now, return a placeholder JSON response
    # In full implementation, this would generate the PDF with theme applied
    return {
        "paper_id": paper.id,
        "filename": f"paper_{paper.id}.pdf",
        "theme": theme_name,
        "status": "ready_for_pdf_generation"
    }


@app.get("/api/gallery")
async def get_gallery(
    limit: int = Query(default=10, le=50),
    offset: int = Query(default=0)
):
    """
    Get a gallery of previously generated papers.

    Args:
        limit: Maximum number of papers to return
        offset: Number of papers to skip

    Returns:
        List of paper metadata with timestamps
    """
    papers_list = [
        {
            "id": paper.id,
            "topic": paper.topic,
            "title": paper.title,
            "timestamp": paper.timestamp.isoformat()
        }
        for paper in list(PAPERS_STORAGE.values())[::-1][offset:offset + limit]
    ]

    return {
        "papers": papers_list,
        "total": len(PAPERS_STORAGE),
        "offset": offset,
        "limit": limit
    }


@app.post("/api/rate")
async def rate_paper(request: RatingRequest):
    """
    Submit a rating for a paper (using evaluator module).
    """
    try:
        result = save_rating(
            paper_id=request.paper_id,
            rating=request.rating,
            comment=request.comment
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving rating: {str(e)}")


@app.get("/api/stats")
async def get_paper_stats(
    paper_id: str = Query(None, description="Optional specific paper ID"),
    cleanup_days: int = Query(30, description="Days threshold for cleanup")
):
    """
    Get statistics for papers.
    If paper_id is provided, returns stats for that specific paper.
    Otherwise, returns stats for all papers.
    """
    try:
        result = get_stats(paper_id=paper_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting stats: {str(e)}")


@app.delete("/api/papers/cleanup")
async def cleanup_papers(cleanup_days: int = Query(30, description="Days threshold for cleanup")):
    """
    Remove papers older than specified days.
    """
    try:
        result = cleanup_old_papers(days=cleanup_days)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error cleaning up papers: {str(e)}")


@app.get("/api/cache/stats")
async def get_cache_statistics():
    """
    Get current cache statistics.

    Returns:
        Cache metrics including size, entries, and hit rate.
    """
    return {
        "success": True,
        "stats": paper_cache.get_cache_stats()
    }


@app.post("/api/cache/clear")
async def clear_cache_endpoint():
    """
    Clear the entire cache.

    Returns:
        Confirmation message.
    """
    paper_cache.clear_cache()
    return {
        "success": True,
        "message": "Cache cleared successfully"
    }


@app.post("/api/cache/warmup")
async def warmup_cache_endpoint():
    """
    Pre-populate the cache with common phrases and templates.

    Returns:
        Number of entries cached.
    """
    count = paper_cache.warmup_cache()
    return {
        "success": True,
        "entries_cached": count
    }


@app.get("/api/papers")
async def list_papers():
    """
    List all stored papers (for gallery functionality).
    """
    papers = []
    for paper in PAPERS_STORAGE.values():
        # Calculate rating stats from RATINGS_STORAGE
        ratings_list = RATINGS_STORAGE.get(paper.id, [])
        rating_sum = sum(r["rating"] for r in ratings_list)
        rating_count = len(ratings_list)

        paper_dict = {
            "id": paper.id,
            "topic": paper.topic,
            "title": paper.title,
            "authors": paper.authors,
            "abstract": paper.abstract,
            "introduction": paper.introduction,
            "methodology": paper.methodology,
            "timestamp": paper.timestamp.isoformat(),
            "rating_sum": rating_sum,
            "rating_count": rating_count
        }
        papers.append(paper_dict)

    return {"papers": papers}


@app.get("/", response_class=HTMLResponse)
async def index():
    """Render the main index page."""
    return templates.TemplateResponse("index.html", {"request": {}})


@app.get("/result", response_class=HTMLResponse)
async def result_page():
    """Render the result page (will be redirected to with paper_id)."""
    return templates.TemplateResponse("result.html", {"request": {}})


@app.get("/gallery", response_class=HTMLResponse)
async def gallery_page():
    """Render the gallery page."""
    return templates.TemplateResponse("gallery.html", {"request": {}})


@app.get("/share/{paper_id}")
async def share_paper(paper_id: str):
    """
    Share a paper via link (legacy endpoint).
    Returns paper data as JSON for sharing.
    """
    if paper_id not in PAPERS_STORAGE:
        raise HTTPException(status_code=404, detail="Paper not found")

    paper = PAPERS_STORAGE[paper_id]

    return {
        "paper_id": paper.id,
        "topic": paper.topic,
        "title": paper.title,
        "abstract": paper.abstract,
        "introduction": paper.introduction,
        "methodology": paper.methodology,
        "timestamp": paper.timestamp.isoformat()
    }


@app.get("/api/share/{share_id}")
async def get_shared_paper(share_id: str):
    """
    Retrieve paper data from a share ID.
    The share ID contains base64-encoded paper JSON.

    Args:
        share_id: The share ID to look up

    Returns:
        Paper data as JSON or 404 if not found/expired
    """
    try:
        paper_data = get_paper_from_share(share_id)
        if paper_data is None:
            raise HTTPException(status_code=404, detail="Share link not found or expired")
        return {
            "success": True,
            "paper": paper_data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving shared paper: {str(e)}")


@app.post("/api/export/html/{paper_id}")
async def export_paper_html(paper_id: str):
    """
    Export a paper to HTML format for offline reading.

    Args:
        paper_id: The ID of the paper to export

    Returns:
        HTML content download
    """
    if paper_id not in PAPERS_STORAGE:
        raise HTTPException(status_code=404, detail="Paper not found")

    paper = PAPERS_STORAGE[paper_id]

    # Get paper data from storage or evaluator
    try:
        paper_dict = {
            "id": paper.id,
            "topic": paper.topic,
            "title": paper.title,
            "authors": paper.authors,
            "abstract": paper.abstract,
            "introduction": paper.introduction,
            "methodology": paper.methodology,
            "sections": paper.sections,
            "citations": paper.citations,
            "timestamp": paper.timestamp.isoformat()
        }
    except Exception:
        raise HTTPException(status_code=500, detail="Error preparing paper data")

    try:
        html_content = export_to_html(paper_dict)

        # Save to file
        filepath = share.export_paper_to_file(paper_dict)
        filename = os.path.basename(filepath)

        return {
            "success": True,
            "filename": filename,
            "download_url": f"/api/download/html/{paper_id}",
            "html_content_length": len(html_content)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error exporting to HTML: {str(e)}")


@app.get("/api/download/html/{paper_id}")
async def download_html_paper(paper_id: str):
    """
    Download a paper as an HTML file.

    Args:
        paper_id: The ID of the paper to download

    Returns:
        FileResponse for the HTML file
    """
    if paper_id not in PAPERS_STORAGE:
        raise HTTPException(status_code=404, detail="Paper not found")

    paper = PAPERS_STORAGE[paper_id]

    try:
        paper_dict = {
            "id": paper.id,
            "topic": paper.topic,
            "title": paper.title,
            "authors": paper.authors,
            "abstract": paper.abstract,
            "introduction": paper.introduction,
            "methodology": paper.methodology,
            "sections": paper.sections,
            "citations": paper.citations,
            "timestamp": paper.timestamp.isoformat()
        }

        html_content = export_to_html(paper_dict)
        filename = f"paper_{paper_id}_{datetime.now().strftime('%Y%m%d')}.html"

        return HTMLResponse(
            content=html_content,
            media_type="text/html",
            headers={
                "Content-Disposition": f'attachment; filename="{filename}"'
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating HTML: {str(e)}")


@app.post("/api/share/generate/{paper_id}")
async def generate_share_link(paper_id: str):
    """
    Generate a share link for a paper.
    The share ID contains base64-encoded paper JSON that expires in 30 days.

    Args:
        paper_id: The ID of the paper to share

    Returns:
        Share URL and share ID
    """
    if paper_id not in PAPERS_STORAGE:
        raise HTTPException(status_code=404, detail="Paper not found")

    paper = PAPERS_STORAGE[paper_id]

    try:
        # Get full paper data from storage or evaluator
        paper_dict = {
            "id": paper.id,
            "topic": paper.topic,
            "title": paper.title,
            "authors": paper.authors,
            "abstract": paper.abstract,
            "introduction": paper.introduction,
            "methodology": paper.methodology,
            "sections": paper.sections,
            "citations": paper.citations,
            "timestamp": paper.timestamp.isoformat()
        }

        # Generate share URL
        share_id = generate_share_url(paper_dict)
        share_url = f"/api/share/{share_id}"

        return {
            "success": True,
            "paper_id": paper_id,
            "share_id": share_id,
            "share_url": share_url,
            "expires_in_days": 30
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating share link: {str(e)}")


@app.delete("/api/shares/cleanup")
async def cleanup_shares():
    """
    Remove all expired share links.
    """
    try:
        result = cleanup_expired_shares()
        return {
            "success": True,
            "removed": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error cleaning up shares: {str(e)}")


@app.get("/api/demo/status")
async def demo_status():
    """
    Check if the application is running in demo mode (no API key available).

    Returns:
        Status information about API availability
    """
    api_available = paper_gen_module.is_api_available()
    return {
        "success": True,
        "demo_mode": not api_available,
        "api_available": api_available,
        "mode_description": "Demo Mode (Template-based generation)" if not api_available else "API Mode (OpenAI-powered)"
    }


@app.get("/api/analyze/stats")
async def get_analysis_stats():
    """
    Get analysis statistics for all papers.

    Returns:
        Aggregated statistics across all generated papers
    """
    try:
        # Get all papers from storage
        papers_list = list(PAPERS_STORAGE.values())

        # Analyze each paper
        analyzed_papers = []
        for paper in papers_list:
            paper_dict = {
                "title": paper.title,
                "abstract": paper.abstract,
                "introduction": paper.introduction,
                "methodology": paper.methodology,
                "sections": paper.sections
            }
            analysis = paper_analyzer.analyze_paper(paper_dict)

            # Get rating info from evaluator
            ratings_list = RATINGS_STORAGE.get(paper.id, [])
            rating_sum = sum(r["rating"] for r in ratings_list)
            rating_count = len(ratings_list)

            analyzed_papers.append({
                "id": paper.id,
                "topic": paper.topic,
                "words": analysis["total_words"],
                "sentences": analysis["total_sentences"],
                "reading_time_minutes": analysis["reading_time_minutes"],
                "flesch_reading_ease": analysis["readability"]["flesch_reading_ease"],
                "rating_sum": rating_sum,
                "rating_count": rating_count
            })

        # Generate statistics page data
        stats = paper_analyzer.generate_statistics_page(analyzed_papers)

        return {"success": True, "stats": stats, "papers": analyzed_papers}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating analysis stats: {str(e)}")


@app.get("/api/analyze/{paper_id}")
async def analyze_paper_endpoint(paper_id: str):
    """
    Analyze a generated paper and return metrics.

    Args:
        paper_id: The ID of the paper to analyze

    Returns:
        Analysis results including word count, reading time, readability scores
    """
    if paper_id not in PAPERS_STORAGE:
        raise HTTPException(status_code=404, detail="Paper not found")

    paper = PAPERS_STORAGE[paper_id]

    # Build paper data dict for analysis
    paper_dict = {
        "title": paper.title,
        "abstract": paper.abstract,
        "introduction": paper.introduction,
        "methodology": paper.methodology,
        "sections": paper.sections
    }

    try:
        result = paper_analyzer.analyze_paper(paper_dict)
        return {"success": True, "analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing paper: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    debug = os.environ.get("DEBUG", "false").lower() == "true"
    uvicorn.run(app, host="0.0.0.0", port=port, debug=debug)
