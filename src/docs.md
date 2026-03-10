# Bullshit Paper Generator API Documentation

This document describes all available API endpoints for the Bullshit Paper Generator.

## Base URL

```
http://localhost:8000
```

## Table of Contents

- [Health & Status](#health--status)
- [Paper Generation](#paper-generation)
- [Paper Management](#paper-management)
- [Rating System](#rating-system)
- [Sharing & Export](#sharing--export)
- [Theme & Configuration](#theme--configuration)
- [Analysis](#analysis)
- [Cache](#cache)
- [Moderation](#moderation)
- [Demo Mode](#demo-mode)

---

## Health & Status

### GET `/health`

Health check endpoint with system metrics.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-03-10T12:00:00.000000",
  "metrics": {
    "total_requests": 42,
    "successful_generations": 15,
    "failed_generations": 2,
    "api_failures": 1,
    "rate_limit_errors": 0
  },
  "moderation": {
    "offensive_keywords_count": 128,
    "high_risk_topics_count": 15
  }
}
```

---

## Paper Generation

### POST `/api/generate`

Generate a new academic paper.

**Request Body:**
```json
{
  "topic": "Artificial Intelligence in Healthcare",
  "citation_style": "ieee",
  "theme": "default"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| topic | string | Yes | The research topic (min 2 characters) |
| citation_style | string | No | One of: `ieee`, `apa`, `chicago`, `mla` (default: `ieee`) |
| theme | string | No | Theme name from `/api/themes` (default: `default`) |

**Success Response (200):**
```json
{
  "paper_id": "752da4ca",
  "topic": "Artificial Intelligence in Healthcare",
  "title": "A Study on Artificial Intelligence in Healthcare",
  "download_url": "/api/download/752da4ca",
  "message": "Paper generated successfully"
}
```

**Error Responses:**

- **400 Bad Request**: Invalid topic (too short or contains prohibited content)
- **500 Internal Server Error**: Generation error

---

## Paper Management

### GET `/api/download/{paper_id}`

Download a generated paper as PDF.

**Path Parameters:**
- `paper_id` - The ID of the paper to download

**Query Parameters:**
- `theme_name` (optional) - Theme for styling

**Response:**
```json
{
  "paper_id": "752da4ca",
  "filename": "paper_752da4ca.pdf",
  "theme": "default",
  "status": "ready_for_pdf_generation"
}
```

### GET `/api/papers`

List all generated papers.

**Response:**
```json
{
  "papers": [
    {
      "id": "752da4ca",
      "topic": "AI in Healthcare",
      "title": "A Study on AI in Healthcare",
      "authors": ["Auto Scholar", "Research Assistant"],
      "abstract": "...",
      "timestamp": "2026-03-10T12:00:00"
    }
  ]
}
```

### GET `/api/gallery`

Get a paginated gallery of papers.

**Query Parameters:**
- `limit` (default: 10, max: 50) - Number of papers to return
- `offset` (default: 0) - Number of papers to skip

**Response:**
```json
{
  "papers": [...],
  "total": 42,
  "offset": 0,
  "limit": 10
}
```

---

## Rating System

### POST `/api/rate`

Submit a rating for a paper.

**Request Body:**
```json
{
  "paper_id": "752da4ca",
  "rating": 5,
  "comment": "Excellent paper!"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| paper_id | string | Yes | Paper ID to rate |
| rating | int | Yes | Rating value (1-5) |
| comment | string | No | Optional comment |

**Response:**
```json
{
  "success": true,
  "paper_id": "752da4ca",
  "new_average": 4.2,
  "total_ratings": 6
}
```

### GET `/api/stats`

Get statistics for papers.

**Query Parameters:**
- `paper_id` (optional) - Get stats for a specific paper

**Response:**
```json
{
  "success": true,
  "papers": [
    {
      "id": "752da4ca",
      "topic": "AI in Healthcare",
      "rating_sum": 21,
      "rating_count": 6,
      "average_rating": 3.5
    }
  ]
}
```

### DELETE `/api/papers/cleanup`

Remove papers older than specified days.

**Query Parameters:**
- `cleanup_days` (default: 30) - Age threshold in days

**Response:**
```json
{
  "success": true,
  "removed": 5
}
```

---

## Sharing & Export

### POST `/api/share/generate/{paper_id}`

Generate a share link for a paper.

**Path Parameters:**
- `paper_id` - Paper ID to share

**Response:**
```json
{
  "success": true,
  "paper_id": "752da4ca",
  "share_id": "a1b2c3d4",
  "share_url": "/api/share/a1b2c3d4",
  "expires_in_days": 30
}
```

### GET `/api/share/{share_id}`

Retrieve a shared paper.

**Path Parameters:**
- `share_id` - The share ID to look up

**Response:**
```json
{
  "success": true,
  "paper": {
    "id": "...",
    "topic": "...",
    "title": "...",
    ...
  }
}
```

### POST `/api/export/html/{paper_id}`

Export a paper to HTML format.

**Path Parameters:**
- `paper_id` - Paper ID to export

**Response:**
```json
{
  "success": true,
  "filename": "paper_752da4ca_20260310.html",
  "download_url": "/api/download/html/752da4ca",
  "html_content_length": 12345
}
```

### GET `/api/download/html/{paper_id}`

Download a paper as HTML file.

**Path Parameters:**
- `paper_id` - Paper ID to download

**Response:** HTML file with full paper content

### DELETE `/api/shares/cleanup`

Remove all expired share links.

**Response:**
```json
{
  "success": true,
  "removed": 3
}
```

---

## Theme & Configuration

### GET `/api/themes`

Get all available themes for paper customization.

**Response:**
```json
{
  "success": true,
  "themes": [
    {
      "name": "default",
      "colors": {
        "primary": "#6366f1",
        "secondary": "#475569",
        "accent": "#d946ef"
      }
    },
    {
      "name": "dark",
      "colors": {...}
    },
    ...
  ],
  "count": 8
}
```

**Available Themes:**
- `default` - Standard academic colors
- `dark` - Dark mode theme
- `light` - Light, clean theme
- `academic` - Traditional academic style
- `modern` - Modern flat design
- `vibrant` - Bright, colorful theme
- `elegant` - Sophisticated neutral tones
- `cyberpunk` - Futuristic neon colors

---

## Analysis

### GET `/api/analyze/{paper_id}`

Analyze a generated paper for metrics.

**Path Parameters:**
- `paper_id` - Paper ID to analyze

**Response:**
```json
{
  "success": true,
  "analysis": {
    "total_words": 1250,
    "total_sentences": 87,
    "reading_time_minutes": 6.25,
    "flesch_kincaid_grade": 12.5,
    "readability": {
      "flesch_reading_ease": 45.5,
      "level": "Grade 9-10"
    },
    "section_analysis": {
      "abstract": {"words": 150, "sentences": 8},
      "introduction": {"words": 300, "sentences": 20},
      ...
    }
  }
}
```

### GET `/api/analyze/stats`

Get aggregated statistics across all papers.

**Response:**
```json
{
  "success": true,
  "stats": {
    "total_papers": 42,
    "total_words": 52350,
    "average_words_per_paper": 1246.43,
    "average_reading_time_minutes": 6.2,
    "average_flesch_score": 48.5
  },
  "papers": [
    {
      "id": "...",
      "words": 1250,
      "sentences": 87,
      ...
    }
  ]
}
```

---

## Cache

### GET `/api/cache/stats`

Get current cache statistics.

**Response:**
```json
{
  "success": true,
  "stats": {
    "size": 45,
    "max_size": 200,
    "default_ttl": 1800,
    "hit_count": 123,
    "miss_count": 45
  }
}
```

### POST `/api/cache/clear`

Clear the entire cache.

**Response:**
```json
{
  "success": true,
  "message": "Cache cleared successfully"
}
```

### POST `/api/cache/warmup`

Pre-populate the cache with common phrases and templates.

**Response:**
```json
{
  "success": true,
  "entries_cached": 6
}
```

---

## Moderation

### POST `/api/moderate`

Check if a topic passes content moderation.

**Request Body:**
```json
{
  "topic": "Artificial Intelligence Research"
}
```

**Success Response (Safe Topic):**
```json
{
  "is_safe": true,
  "moderation_reason": null,
  "suggested_topic": null
}
```

**Failure Response (Unsafe Topic):**
```json
{
  "is_safe": false,
  "moderation_reason": "Topic contains prohibited content: profanity",
  "suggested_topic": null
}
```

---

## Demo Mode

### GET `/api/demo/status`

Check if the application is running in demo mode.

**Response:**
```json
{
  "success": true,
  "demo_mode": false,
  "api_available": true,
  "mode_description": "API Mode (OpenAI-powered)"
}
```

When API key is not configured:
```json
{
  "success": true,
  "demo_mode": true,
  "api_available": false,
  "mode_description": "Demo Mode (Template-based generation)"
}
```

---

## Error Responses

### 400 Bad Request

Generic error response for invalid input:

```json
{
  "detail": "Topic must be at least 2 characters"
}
```

### 404 Not Found

Paper or resource not found:

```json
{
  "detail": "Paper not found"
}
```

### 500 Internal Server Error

Server-side error:

```json
{
  "detail": "Error generating paper: <error message>"
}
```

---

## Rate Limiting

The OpenAI API may impose rate limits. The system handles this gracefully by:
- Returning appropriate error messages
- Logging rate limit events for monitoring
- Allowing fallback to demo mode when API is unavailable

---

## Authentication

No authentication required for most endpoints. All requests are logged for security monitoring.

---

## Web UI Endpoints

The following HTML pages are also available:

| Endpoint | Description |
|----------|-------------|
| `/` | Main index page (paper generation form) |
| `/result` | Paper result display page |
| `/gallery` | Gallery of previously generated papers |

---

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `OPENAI_API_KEY` | Yes | - | OpenAI API key for AI-powered generation |
| `PORT` | No | 8000 | Server port |
| `DEBUG` | No | false | Enable debug mode |
| `LOG_LEVEL` | No | INFO | Logging level |
| `PAPER_EXPIRY_DAYS` | No | 30 | Days before papers expire |

---

## Demo Mode

When no OpenAI API key is configured, the system automatically switches to demo mode:
- Papers are generated using local templates
- Warning banners appear in the UI
- All paper functionality remains available (PDF generation, sharing, etc.)

To enable full AI-powered generation:
1. Set `OPENAI_API_KEY` environment variable
2. Restart the server

---

*Last updated: 2026-03-10*
