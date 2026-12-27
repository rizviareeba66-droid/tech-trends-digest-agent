# Tech Trends Digest Agent

A beginner-friendly Python project for NEXLEVR Internship Task 2.

## What it does

1. Reads five technology RSS feeds.
2. Collects available news articles.
3. Removes duplicate links.
4. Sorts articles by publication date when a date is available.
5. Selects five articles.
6. creates a short digest with a post idea and original source link for each article.
7. Saves the digest in a dated `.txt` file.

## RSS sources

- TechCrunch: https://techcrunch.com/feed/
- The Verge: https://www.theverge.com/rss/index.xml
- Ars Technica: https://feeds.arstechnica.com/arstechnica/index
- WIRED: https://www.wired.com/feed/rss
- MIT Technology Review: https://www.technologyreview.com/feed/

## Requirements

- Python 3.9 or newer
- Internet connection

This version uses Python's standard library, so no extra packages are required.

## How to run

Open a terminal in this folder and run:

```bash
python digest_agent.py
```

The program will create a file such as:

`daily_digest_2026-12-27.txt`

Run it once a day to create that day's digest.

## Important note

This is a first working, rules-based version. It gathers real RSS headlines and creates a simple post prompt from each headline. It does not use a generative AI model to write original summaries. The summary shown is the RSS feed's description. This keeps the project easy to run without an API key. An AI-generated summary and more tailored post ideas can be added after the basic version is understood.
