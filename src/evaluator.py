"""
Evaluator module for paper rating and statistics.
Provides functions to save ratings, calculate stats, and persist data.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Get project base directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# File to store papers and ratings
PAPERS_FILE = DATA_DIR / "papers.json"


def load_papers_data() -> Dict:
    """Load papers data from file."""
    if not PAPERS_FILE.exists():
        return {"papers": {}, "ratings": {}}

    try:
        with open(PAPERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading papers data: {e}")
        return {"papers": {}, "ratings": {}}


def save_papers_data(data: Dict) -> bool:
    """Save papers data to file."""
    try:
        with open(PAPERS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving papers data: {e}")
        return False


def save_rating(paper_id: str, rating: int, comment: Optional[str] = "") -> Dict:
    """
    Save a rating for a paper.

    Args:
        paper_id: The ID of the paper to rate
        rating: Rating value (1-5)
        comment: Optional comment for the rating

    Returns:
        Dictionary with average rating and total count
    """
    data = load_papers_data()

    # Validate rating
    if rating < 1 or rating > 5:
        raise ValueError("Rating must be between 1 and 5")

    # Initialize ratings for paper if not exists
    if paper_id not in data["ratings"]:
        data["ratings"][paper_id] = []

    # Add new rating
    data["ratings"][paper_id].append({
        "rating": rating,
        "comment": comment,
        "timestamp": datetime.now().isoformat()
    })

    # Save updated data
    if save_papers_data(data):
        # Calculate and return stats
        ratings_list = data["ratings"][paper_id]
        total_ratings = len(ratings_list)
        rating_sum = sum(r["rating"] for r in ratings_list)

        return {
            "status": "success",
            "paper_id": paper_id,
            "average_rating": round(rating_sum / total_ratings, 1) if total_ratings > 0 else 0,
            "total_ratings": total_ratings
        }

    raise Exception("Failed to save rating")


def get_stats(paper_id: Optional[str] = None) -> Dict:
    """
    Get statistics for papers.

    Args:
        paper_id: Optional specific paper ID. If None, returns all papers stats

    Returns:
        Dictionary with paper statistics
    """
    data = load_papers_data()

    # Get papers list from data (data["papers"] is a list)
    papers_list = data.get("papers", [])

    if paper_id:
        # Return stats for specific paper
        paper = None
        for p in papers_list:
            if p.get("id") == paper_id:
                paper = p
                break

        if paper:
            ratings_list = data["ratings"].get(paper_id, [])
            total_ratings = len(ratings_list)
            rating_sum = sum(r["rating"] for r in ratings_list)

            return {
                "id": paper.get("id", paper_id),
                "topic": paper.get("topic", ""),
                "title": paper.get("title", ""),
                "total_ratings": total_ratings,
                "rating_sum": rating_sum,
                "average_rating": round(rating_sum / total_ratings, 1) if total_ratings > 0 else 0
            }

        # Paper not found, return empty result
        return {"papers": []}

    # Return all papers stats
    papers_stats = []
    for paper in papers_list:
        paper_id = paper.get("id")
        if not paper_id:
            continue

        ratings_list = data["ratings"].get(paper_id, [])
        total_ratings = len(ratings_list)
        rating_sum = sum(r["rating"] for r in ratings_list)

        papers_stats.append({
            "id": paper_id,
            "topic": paper.get("topic", ""),
            "title": paper.get("title", ""),
            "total_ratings": total_ratings,
            "rating_sum": rating_sum,
            "average_rating": round(rating_sum / total_ratings, 1) if total_ratings > 0 else 0
        })

    return {"papers": papers_stats}


def get_paper_by_id(paper_id: str) -> Optional[Dict]:
    """Get paper data by ID."""
    data = load_papers_data()
    papers_list = data.get("papers", [])
    for paper in papers_list:
        if paper.get("id") == paper_id:
            return paper
    return None


def cleanup_old_papers(days: int = 30) -> Dict:
    """
    Remove papers older than specified days.

    Args:
        days: Number of days threshold

    Returns:
        Dictionary with count of removed papers
    """
    data = load_papers_data()
    now = datetime.now()
    removed_count = 0

    # Find papers to remove (based on timestamp in paper data)
    papers_list = data.get("papers", [])
    papers_to_remove = []

    for paper in papers_list:
        if "timestamp" in paper:
            try:
                paper_date = datetime.fromisoformat(paper["timestamp"])
                age_days = (now - paper_date).days
                if age_days > days:
                    paper_id = paper.get("id")
                    if paper_id:
                        papers_to_remove.append(paper_id)
            except (ValueError, TypeError):
                # Invalid timestamp, skip this paper
                continue

    # Remove old papers and their ratings
    for paper_id in papers_to_remove:
        if paper_id in data["papers"]:
            data["papers"] = [p for p in data["papers"] if p.get("id") != paper_id]
        if paper_id in data["ratings"]:
            del data["ratings"][paper_id]
        removed_count += 1

    # Save updated data
    save_papers_data(data)

    return {"removed": removed_count}


def add_paper(paper_data: Dict) -> bool:
    """Add a new paper to storage."""
    data = load_papers_data()
    paper_id = paper_data.get("id")

    if not paper_id:
        raise ValueError("Paper must have an ID")

    # Convert timestamp string to ISO format if needed
    if isinstance(paper_data.get("timestamp"), datetime):
        paper_data["timestamp"] = paper_data["timestamp"].isoformat()

    # Add paper to papers list (data["papers"] is a list)
    data["papers"].append(paper_data)

    # Initialize empty ratings for new paper
    if paper_id not in data["ratings"]:
        data["ratings"][paper_id] = []

    return save_papers_data(data)


def get_all_papers() -> List[Dict]:
    """Get all papers with their rating stats."""
    data = load_papers_data()

    papers_output = []
    papers_input = data.get("papers", [])

    for paper in papers_input:
        paper_id = paper.get("id")
        if not paper_id:
            continue

        ratings_list = data["ratings"].get(paper_id, [])
        total_ratings = len(ratings_list)
        rating_sum = sum(r["rating"] for r in ratings_list)

        avg_rating = round(rating_sum / total_ratings, 1) if total_ratings > 0 else 0

        papers_output.append({
            "id": paper_id,
            "topic": paper.get("topic", ""),
            "title": paper.get("title", ""),
            "authors": paper.get("authors", []),
            "abstract": paper.get("abstract", ""),
            "introduction": paper.get("introduction", ""),
            "methodology": paper.get("methodology", ""),
            "timestamp": paper.get("timestamp", ""),
            "total_ratings": total_ratings,
            "rating_sum": rating_sum,
            "average_rating": avg_rating
        })

    return papers_output
