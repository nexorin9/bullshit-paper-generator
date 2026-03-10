# Bullshit Paper Generator

A web application that uses AI to generate "meaningless but professional-looking" academic papers. Users input a topic, and the system creates a complete PDF paper with standard academic sections (abstract, introduction, methodology, etc.), fake citations, and proper formatting.

## Features

- Input any topic to automatically generate a complete academic paper
- Standard academic sections: abstract, introduction, methodology, results, conclusion, references
- Generate fake citations and reference formats (supports IEEE/APA/Chicago/MLA)
- IEEE-style PDF formatted output
- Download PDF files
- Paper gallery to browse historically generated papers
- User rating system
- Content moderation and safety filtering
- Theme customization (8 preset themes)
- Demo mode (no API Key required)

## Quick Start

Visit [http://localhost:8000](http://localhost:8000) to start generating papers!

![Demo Screenshot](static/demo-screenshot.png)

## Installation

```bash
cd bullshit-paper-generator
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

## Configuration

1. Copy `.env.example` to `.env`

```bash
cp .env.example .env  # Linux/Mac
# or
copy .env.example .env  # Windows
```

2. Edit the `.env` file and add your OpenAI API Key:

```env
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
```

### Optional Configuration

You can also customize other settings in `.env`:

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | `8000` | Server port |
| `DEBUG` | `false` | Enable debug mode |
| `LOG_LEVEL` | `INFO` | Log level (DEBUG/INFO/WARNING/ERROR) |
| `PAPER_EXPIRY_DAYS` | `30` | Paper retention days |

### Verify Configuration

Run the following command to verify your configuration:

```bash
python -c "from src.config import get_config; print('Config loaded successfully')"
```

If the API Key is not set, the program will prompt that required configuration is missing.

## Run

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Visit `http://localhost:8000` to view the application.

## Docker Deployment

### Quick Start

```bash
docker-compose up -d
```

Ensure the current directory contains the `.env` file and `Dockerfile`.

### Run from Existing Image

```bash
# Pull image (if available)
docker pull <your-image-name>

# Run container
docker run -d \
  -p 8000:8000 \
  -e OPENAI_API_KEY=your-key-here \
  -e PORT=8000 \
  bullshit-paper-generator
```

### Build Image

```bash
# Build with docker-compose
docker-compose build

# Manual build
docker build -t bullshit-paper-generator .
```

### Stop Service

```bash
docker-compose down
```

### View Logs

```bash
docker-compose logs -f
```

## Tech Stack

- **Backend**: FastAPI, Python
- **PDF Generation**: ReportLab
- **AI**: OpenAI API
- **Frontend**: HTML/CSS/JavaScript with Bootstrap
- **Containerization**: Docker, docker-compose

## Developer Guide

### Local Development Setup

1. Clone the repository

```bash
git clone https://github.com/yourusername/bullshit-paper-generator.git
cd bullshit-paper-generator
```

2. Create virtual environment and install dependencies

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

3. Configure environment variables

```bash
cp .env.example .env
# Edit .env and add your OpenAI API Key
```

4. Run development server

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### Code Structure

```
bullshit-paper-generator/
├── src/               # Source code directory
│   ├── main.py       # FastAPI application entry
│   ├── api_client.py # OpenAI API client
│   ├── templates.py  # Paper templates and randomization logic
│   ├── pdf_renderer.py # PDF renderer
│   ├── evaluator.py  # Rating system
│   └── config.py     # Configuration management
├── templates/         # HTML templates directory
├── data/             # Data storage directory (papers.json)
├── docker-compose.yml
└── requirements.txt
```

### Run Tests

```bash
# Test API client
python src/test_api_client.py

# Test template generation
python src/test_templates.py
```

---

## Support the Author

If you find this project helpful, consider supporting the author!

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Currency | Address |
|----------|---------|
| BTC | `bc1qc0f5tv577yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
