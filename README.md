# AI News Aggregator

An automated news aggregation system that scrapes, processes, and curates AI-related content from multiple sources, then delivers personalized email digests using AI-powered summarization.

## Overview

This system automates the process of staying up-to-date with AI news by:

- **Scraping** recent articles from OpenAI, Anthropic blogs, and YouTube channels
- **Extracting** full content (transcripts, markdown parsing) for comprehensive analysis
- **Summarizing** articles using GPT-4o-mini to create concise digests
- **Ranking** articles based on relevance to user interests and preferences
- **Delivering** curated email digests with the top stories

The pipeline runs daily and handles everything from data collection to final delivery, saving hours of manual browsing.

## Features

- **Automated Scraping**: RSS feeds and web scraping for multiple data sources
- **AI-Powered Curation**: Personalized article ranking based on user profile
- **Email Digests**: Beautiful HTML email summaries delivered daily
- **Personalization**: Configurable user profiles for tailored content
- **Database Storage**: PostgreSQL for persistent article storage
- **Transcript Extraction**: Automatic YouTube video transcript fetching

## Tech Stack

**Backend:**

- Python 3.12+
- PostgreSQL (via SQLAlchemy ORM)
- OpenAI API (GPT-4o-mini for summarization and curation)

**Scraping & Processing:**

- Feedparser for RSS feed parsing
- YouTube Transcript API for video content
- Docling (DocumentConverter) for web scraping and markdown conversion

**Infrastructure:**

- Docker Compose for local PostgreSQL
- SMTP for email delivery

**Architecture:**

- Agent-based system with specialized agents for curation, summarization, and email generation
- Modular service layer separating scraping, processing, and delivery
- Repository pattern for database operations

## Project Structure

```
ai-news-aggregator/
├── app/
│   ├── agent/          # AI agents (curator, digest, email)
│   ├── config.py       # Configuration (YouTube channels)
│   ├── database/       # Database models, repository, connection
│   ├── profiles/       # User profile configuration
│   ├── scrapers/       # Data source scrapers (OpenAI, Anthropic, YouTube)
│   ├── services/       # Processing services
│   └── daily_runner.py # Main pipeline orchestrator
├── docker/             # Docker Compose configuration
├── main.py             # Entry point
└── pyproject.toml      # Dependencies
```

## Setup

### Prerequisites

- Python 3.12+
- Docker and Docker Compose
- OpenAI API key
- Gmail account with App Password (for email delivery)

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd ai-news-aggregator
   ```

2. **Install dependencies**

   ```bash
   uv sync
   # or
   pip install -e .
   ```

3. **Set up PostgreSQL**

   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```

4. **Configure environment variables**

   Copy `app/example.env` to `.env` and fill in your values:

   ```bash
   cp app/example.env .env
   ```

   Required variables:

   - `OPENAI_API_KEY` - Your OpenAI API key
   - `MY_EMAIL` - Your email address (for receiving digests)
   - `APP_PASSWORD` - Gmail App Password (for sending emails)
   - `POSTGRES_*` - Database connection variables (defaults provided)

5. **Configure user profile**

   Edit `app/profiles/user_profile.py` to customize:

   - Your name and background
   - Interests and preferences
   - Expertise level

6. **Configure YouTube channels** (optional)

   Edit `app/config.py` to add YouTube channel IDs you want to follow.

7. **Initialize database**

   ```bash
   python app/database/create_tables.py
   ```

8. **Run the pipeline**

   ```bash
   python main.py [hours] [top_n]
   ```

   Parameters:

   - `hours` (default: 24) - How many hours back to fetch articles
   - `top_n` (default: 10) - Number of top articles to include in digest

## Usage

### Running the Full Pipeline

```bash
# Default: last 24 hours, top 10 articles
python main.py

# Custom: last 48 hours, top 15 articles
python main.py 48 15
```

### Individual Components

You can also run individual components:

```python
# Scrape articles
from app.runner import run_scrapers
results = run_scrapers(hours=24)

# Process transcripts
from app.services.process_youtube import process_youtube_transcripts
result = process_youtube_transcripts()

# Generate email digest
from app.services.process_email import generate_email_digest
digest = generate_email_digest(hours=24, top_n=10)
```

## Configuration

### User Profile

Customize your profile in `app/profiles/user_profile.py`:

- **Interests**: List of topics you're interested in
- **Preferences**: Content type preferences (practical, technical depth, etc.)
- **Expertise Level**: Beginner, Intermediate, Advanced, or Expert

### Data Sources

Currently supported:

- **OpenAI Blog**: RSS feed (`https://openai.com/news/rss.xml`)
- **Anthropic Blog**: Multiple RSS feeds (via third-party)
- **YouTube Channels**: Configurable channel IDs

To add new data sources, see the project structure and follow the existing scraper patterns.

## Architecture

The system follows a modular architecture:

1. **Scrapers** (`app/scrapers/`) - Fetch data from various sources
2. **Repository** (`app/database/repository.py`) - Database operations
3. **Services** (`app/services/`) - Process and transform data
4. **Agents** (`app/agent/`) - AI-powered curation and summarization
5. **Daily Runner** (`app/daily_runner.py`) - Orchestrates the full pipeline
