"""
Integration tests for Bullshit Paper Generator.

These tests verify the complete paper generation flow including:
- API endpoint responses
- Paper content generation
- PDF rendering
- Rating system
- Sharing functionality
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import json
import tempfile
from fastapi.testclient import TestClient
from src.main import app
from src.pdf_renderer import generate_paper_pdf, render_paper


def test_health_endpoint():
    """Test the health check endpoint."""
    client = TestClient(app)
    response = client.get("/health")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert "metrics" in data


def test_generate_paper_endpoint():
    """Test the paper generation endpoint."""
    client = TestClient(app)

    # Test with a valid topic
    response = client.post(
        "/api/generate",
        json={
            "topic": "Machine Learning in Healthcare",
            "citation_style": "ieee",
            "theme": "default"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert "paper_id" in data
    assert len(data["paper_id"]) == 8  # UUID truncated to 8 chars
    assert data["topic"] == "Machine Learning in Healthcare"
    assert "download_url" in data


def test_generate_paper_with_various_topics():
    """Test paper generation with multiple topics."""
    client = TestClient(app)

    test_topics = [
        "Artificial Intelligence in Education",
        "Blockchain Technology in Finance",
        "Climate Change and Biodiversity",
        "Quantum Computing Algorithms",
        "Social Media and Mental Health",
        "Deep Learning for Image Recognition",
        "Renewable Energy Storage Systems",
        "Virtual Reality in Therapy",
        "Genetic Engineering Ethics",
        "5G Network Security Challenges",
        "Cybersecurity in IoT Devices",
        "Natural Language Processing Advances"
    ]

    for topic in test_topics:
        response = client.post(
            "/api/generate",
            json={"topic": topic, "citation_style": "apa", "theme": "default"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "paper_id" in data


def test_download_paper_endpoint():
    """Test the paper download endpoint."""
    client = TestClient(app)

    # First generate a paper
    gen_response = client.post(
        "/api/generate",
        json={"topic": "Test Download", "citation_style": "ieee"}
    )
    paper_id = gen_response.json()["paper_id"]

    # Then try to download it
    response = client.get(f"/api/download/{paper_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["paper_id"] == paper_id
    assert "filename" in data


def test_paper_rating_system():
    """Test the paper rating system."""
    client = TestClient(app)

    # Generate a paper first
    gen_response = client.post(
        "/api/generate",
        json={"topic": "Test Rating", "citation_style": "ieee"}
    )
    paper_id = gen_response.json()["paper_id"]

    # Submit ratings
    for rating_value in [3, 4, 5]:
        response = client.post(
            "/api/rate",
            json={
                "paper_id": paper_id,
                "rating": rating_value,
                "comment": f"Test rating {rating_value}"
            }
        )

        assert response.status_code == 200
        data = response.json()
        # The save_rating function returns status instead of success
        assert "status" in data or "paper_id" in data


def test_paper_stats_endpoint():
    """Test the statistics endpoint."""
    client = TestClient(app)

    # First generate a few papers to have stats
    for i in range(3):
        client.post(
            "/api/generate",
            json={"topic": f"Stats Test Paper {i}", "citation_style": "ieee"}
        )

    # Get stats - note: /api/stats returns papers array directly, not wrapped in success
    response = client.get("/api/stats")

    assert response.status_code == 200
    data = response.json()
    # The get_stats function returns {"papers": [...]}
    assert "papers" in data


def test_themes_endpoint():
    """Test the themes endpoint."""
    client = TestClient(app)

    response = client.get("/api/themes")

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "themes" in data
    assert len(data["themes"]) > 0


def test_cache_operations():
    """Test cache management endpoints."""
    client = TestClient(app)

    # Get cache stats
    response = client.get("/api/cache/stats")
    assert response.status_code == 200

    data = response.json()
    assert data["success"] is True
    assert "stats" in data

    # Warmup cache
    warmup_response = client.post("/api/cache/warmup")
    assert warmup_response.status_code == 200

    warmup_data = warmup_response.json()
    assert warmup_data["success"] is True
    assert "entries_cached" in warmup_data


def test_demo_mode_endpoint():
    """Test the demo mode status endpoint."""
    client = TestClient(app)

    response = client.get("/api/demo/status")

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "demo_mode" in data
    assert "api_available" in data
    assert "mode_description" in data


def test_analyze_paper_endpoint():
    """Test the paper analysis endpoint."""
    client = TestClient(app)

    # Generate a paper first
    gen_response = client.post(
        "/api/generate",
        json={"topic": "Analysis Test", "citation_style": "ieee"}
    )
    paper_id = gen_response.json()["paper_id"]

    # Analyze the paper
    response = client.get(f"/api/analyze/{paper_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "analysis" in data

    analysis = data["analysis"]
    assert "total_words" in analysis
    assert "total_sentences" in analysis
    assert "reading_time_minutes" in analysis


def test_pdf_generation():
    """Test PDF generation directly."""
    import tempfile

    # Sample paper content
    paper_content = {
        "title": "Sample Research Paper",
        "authors": ["John Doe", "Jane Smith"],
        "abstract": "This is a sample abstract for testing purposes.",
        "introduction": "Introduction section content goes here.",
        "methodology": "Methodology section with detailed methods.",
        "results": "Results and findings from the research.",
        "discussion": "Discussion of results and implications.",
        "conclusion": "Conclusion summarizing the paper."
    }

    # Use a temporary file for PDF output
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
        output_path = tmp.name

    try:
        # Generate PDF - render_paper returns bool (success status)
        success = render_paper(
            title=paper_content["title"],
            authors=paper_content["authors"],
            abstract=paper_content["abstract"],
            sections={
                "introduction": paper_content["introduction"],
                "methodology": paper_content["methodology"],
                "results": paper_content["results"],
                "discussion": paper_content["discussion"],
                "conclusion": paper_content["conclusion"]
            },
            citations=["[1] Author A. (2024). 'Sample Paper'. Journal of Testing."],
            citation_style="ieee",
            output_path=output_path
        )

        assert success is True
        # Verify file was created and has PDF header
        with open(output_path, "rb") as f:
            content = f.read(10)
            assert b"%PDF" in content[:4]
    finally:
        import os
        if os.path.exists(output_path):
            os.unlink(output_path)


def test_sharing_functionality():
    """Test the paper sharing functionality."""
    client = TestClient(app)

    # Generate a paper
    gen_response = client.post(
        "/api/generate",
        json={"topic": "Share Test", "citation_style": "ieee"}
    )
    paper_id = gen_response.json()["paper_id"]

    # Generate a share link
    response = client.post(f"/api/share/generate/{paper_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "share_id" in data
    assert "share_url" in data


def test_export_html_functionality():
    """Test the HTML export functionality."""
    client = TestClient(app)

    # Generate a paper
    gen_response = client.post(
        "/api/generate",
        json={"topic": "HTML Export Test", "citation_style": "ieee"}
    )
    paper_id = gen_response.json()["paper_id"]

    # Export to HTML
    response = client.post(f"/api/export/html/{paper_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "filename" in data


def test_moderation_endpoint():
    """Test the content moderation endpoint."""
    client = TestClient(app)

    # Test with safe topic
    response_safe = client.post(
        "/api/moderate",
        json={"topic": "Artificial Intelligence Research"}
    )

    assert response_safe.status_code == 200
    data_safe = response_safe.json()
    assert data_safe["is_safe"] is True

    # Test with unsafe topic (profanity)
    response_unsafe = client.post(
        "/api/moderate",
        json={"topic": "Fuck you AI research"}
    )

    assert response_unsafe.status_code == 200
    data_unsafe = response_unsafe.json()
    assert data_unsafe["is_safe"] is False


def test_full_generation_flow():
    """Test the complete paper generation flow."""
    client = TestClient(app)

    # Step 1: Generate a paper
    gen_response = client.post(
        "/api/generate",
        json={
            "topic": "Complete Flow Test",
            "citation_style": "chicago",
            "theme": "dark"
        }
    )

    assert gen_response.status_code == 200
    paper_data = gen_response.json()
    paper_id = paper_data["paper_id"]

    # Step 2: Rate the paper
    rate_response = client.post(
        "/api/rate",
        json={"paper_id": paper_id, "rating": 5, "comment": "Great paper!"}
    )

    assert rate_response.status_code == 200

    # Step 3: Get analysis
    analyze_response = client.get(f"/api/analyze/{paper_id}")

    assert analyze_response.status_code == 200

    # Step 4: Generate share link
    share_response = client.post(f"/api/share/generate/{paper_id}")

    assert share_response.status_code == 200
    share_data = share_response.json()

    # Step 5: Export to HTML
    export_response = client.post(f"/api/export/html/{paper_id}")

    assert export_response.status_code == 200

    print("Full generation flow test passed!")


def run_all_tests():
    """Run all integration tests."""
    tests = [
        ("Health Endpoint", test_health_endpoint),
        ("Generate Paper", test_generate_paper_endpoint),
        ("Various Topics", test_generate_paper_with_various_topics),
        ("Download Paper", test_download_paper_endpoint),
        ("Rating System", test_paper_rating_system),
        ("Stats Endpoint", test_paper_stats_endpoint),
        ("Themes Endpoint", test_themes_endpoint),
        ("Cache Operations", test_cache_operations),
        ("Demo Mode", test_demo_mode_endpoint),
        ("Analyze Paper", test_analyze_paper_endpoint),
        ("PDF Generation", test_pdf_generation),
        ("Sharing", test_sharing_functionality),
        ("HTML Export", test_export_html_functionality),
        ("Moderation", test_moderation_endpoint),
        ("Full Flow", test_full_generation_flow),
    ]

    passed = 0
    failed = 0

    for name, test_func in tests:
        try:
            test_func()
            print(f"PASS: {name}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {name} - {str(e)}")
            failed += 1
        except Exception as e:
            print(f"ERROR: {name} - {str(e)}")
            failed += 1

    print(f"\n{'='*50}")
    print(f"Results: {passed} passed, {failed} failed")
    print(f"{'='*50}")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
