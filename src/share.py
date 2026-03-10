"""
Share and export module for the bullshit paper generator.
Provides functionality to share papers via URLs and export to HTML.
"""

import json
import base64
import uuid
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Dict, Any
import os

# Get project base directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# File to store share links
SHARES_FILE = DATA_DIR / "shares.json"


def load_shares_data() -> Dict:
    """Load share data from file."""
    if not SHARES_FILE.exists():
        return {"shares": {}}
    try:
        with open(SHARES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading shares data: {e}")
        return {"shares": {}}


def save_shares_data(data: Dict) -> bool:
    """Save share data to file."""
    try:
        with open(SHARES_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving shares data: {e}")
        return False


def generate_share_url(paper_data: Dict) -> str:
    """
    Generate a share URL for a paper.
    The paper content is stored in base64 format.

    Args:
        paper_data: Dictionary containing paper information

    Returns:
        A share ID that can be used to retrieve the paper
    """
    # Convert timestamp to ISO string if needed
    if isinstance(paper_data.get("timestamp"), datetime):
        paper_data["timestamp"] = paper_data["timestamp"].isoformat()

    # Create share entry
    share_id = str(uuid.uuid4())[:8]

    # Store share data
    shares_data = load_shares_data()
    shares_data["shares"][share_id] = {
        "paper_json": base64.b64encode(json.dumps(paper_data, ensure_ascii=False).encode()).decode(),
        "created_at": datetime.now().isoformat(),
        "expires_at": (datetime.now() + timedelta(days=30)).isoformat()
    }

    save_shares_data(shares_data)

    return share_id


def get_paper_from_share(share_id: str) -> Optional[Dict]:
    """
    Retrieve paper data from a share ID.

    Args:
        share_id: The share ID to look up

    Returns:
        Dictionary containing paper data, or None if not found/expired
    """
    shares_data = load_shares_data()

    if share_id not in shares_data.get("shares", {}):
        return None

    share_entry = shares_data["shares"][share_id]

    # Check expiration (30 days default)
    try:
        expires_at = datetime.fromisoformat(share_entry.get("expires_at", ""))
        if datetime.now() > expires_at:
            # Expired, remove and return None
            del shares_data["shares"][share_id]
            save_shares_data(shares_data)
            return None
    except Exception:
        pass

    try:
        paper_json = base64.b64decode(share_entry["paper_json"]).decode()
        return json.loads(paper_json)
    except Exception as e:
        print(f"Error decoding share: {e}")
        return None


def export_to_html(paper_data: Dict) -> str:
    """
    Export paper data to HTML format for offline reading.

    Args:
        paper_data: Dictionary containing paper information

    Returns:
        HTML string with proper formatting
    """
    # Extract fields with defaults
    title = paper_data.get("title", "Untitled Paper")
    topic = paper_data.get("topic", "Unknown Topic")
    authors = paper_data.get("authors", ["Unknown Author"])
    abstract = paper_data.get("abstract", "")
    introduction = paper_data.get("introduction", "")
    methodology = paper_data.get("methodology", "")
    sections = paper_data.get("sections", {})
    citations = paper_data.get("citations", [])

    # Format authors
    authors_str = ", ".join(authors) if isinstance(authors, list) else str(authors)

    # Build HTML content
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: Georgia, serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            line-height: 1.6;
            color: #333;
            background-color: #fff;
        }}
        h1 {{
            text-align: center;
            font-size: 2em;
            margin-bottom: 10px;
            border-bottom: 2px solid #333;
            padding-bottom: 15px;
        }}
        .authors {{
            text-align: center;
            color: #666;
            font-style: italic;
            margin-bottom: 20px;
        }}
        .topic {{
            text-align: center;
            background-color: #f0f0f0;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            font-size: 1.2em;
        }}
        h2 {{
            font-size: 1.4em;
            margin-top: 30px;
            margin-bottom: 15px;
            border-bottom: 1px solid #ccc;
            padding-bottom: 5px;
        }}
        h3 {{
            font-size: 1.2em;
            margin-top: 25px;
            margin-bottom: 10px;
        }}
        p {{
            margin-bottom: 15px;
            text-align: justify;
        }}
        .references {{
            background-color: #f9f9f9;
            padding: 20px;
            border-radius: 5px;
            margin-top: 40px;
        }}
        .references h2 {{
            font-size: 1.3em;
            border-bottom: 1px solid #ccc;
        }}
        .citation-number {{
            display: inline-block;
            width: 30px;
        }}
        .footer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            font-size: 0.9em;
            color: #888;
            text-align: center;
        }}
    </style>
</head>
<body>
    <h1>{title}</h1>
    <div class="authors">{authors_str}</div>
    <div class="topic">Topic: {topic}</div>

    <h2>Abstract</h2>
    <p>{abstract}</p>

    <h2>Introduction</h2>
    <p>{introduction}</p>

    <h2>Methodology</h2>
    <p>{methodology}</p>

    <h2>Results</h2>
    <p>{sections.get('results', 'N/A')}</p>

    <h2>Discussion</h2>
    <p>{sections.get('discussion', 'N/A')}</p>

    <h2>Conclusion</h2>
    <p>{sections.get('conclusion', 'N/A')}</p>

    <div class="references">
        <h2>References</h2>
"""
    for i, citation in enumerate(citations, 1):
        html_content += f"        <div><span class='citation-number'>[{i}]</span> {citation}</div>\n"
    html_content += """    </div>

    <div class="footer">
        <p>Generated by Bullshit Paper Generator</p>
        <p>Topic: """ + topic + """</p>
    </div>
</body>
</html>
"""

    return html_content


def export_paper_to_file(paper_data: Dict, output_dir: Optional[Path] = None) -> str:
    """
    Export paper to an HTML file.

    Args:
        paper_data: Dictionary containing paper information
        output_dir: Directory to save the file (defaults to DATA_DIR)

    Returns:
        Path to the created file
    """
    if output_dir is None:
        output_dir = DATA_DIR

    # Create output directory if needed
    output_dir.mkdir(exist_ok=True)

    # Generate filename with paper ID or timestamp
    paper_id = paper_data.get("id", str(uuid.uuid4())[:8])
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"paper_{paper_id}_{timestamp}.html"

    filepath = output_dir / filename

    html_content = export_to_html(paper_data)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)

    return str(filepath)


# Cleanup function for expired shares
def cleanup_expired_shares() -> int:
    """
    Remove all expired share links.

    Returns:
        Number of expired shares removed
    """
    shares_data = load_shares_data()
    removed_count = 0
    now = datetime.now()

    shares_to_remove = []
    for share_id, entry in list(shares_data.get("shares", {}).items()):
        try:
            expires_at = datetime.fromisoformat(entry.get("expires_at", ""))
            if now > expires_at:
                shares_to_remove.append(share_id)
        except Exception:
            # Invalid timestamp, mark for removal
            shares_to_remove.append(share_id)

    for share_id in shares_to_remove:
        del shares_data["shares"][share_id]
        removed_count += 1

    save_shares_data(shares_data)
    return removed_count
