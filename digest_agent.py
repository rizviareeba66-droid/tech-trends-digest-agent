import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime
from html import unescape
import re

# Five technology news RSS feeds
RSS_FEEDS = [
    "https://techcrunch.com/feed/",
    "https://www.theverge.com/rss/index.xml",
    "https://feeds.arstechnica.com/arstechnica/index",
    "https://www.wired.com/feed/rss",
    "https://www.technologyreview.com/feed/",
]

def clean_text(text):
    """Remove HTML tags and extra spaces from news descriptions."""
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)
    text = unescape(text)
    return " ".join(text.split())

def read_feed(feed_url):
    """Read one RSS feed and return its news articles."""
    articles = []

    try:
        request = urllib.request.Request(
            feed_url,
            headers={"User-Agent": "TechTrendsDigest/1.0"}
        )

        with urllib.request.urlopen(request, timeout=15) as response:
            feed_data = response.read()

        root = ET.fromstring(feed_data)

        # RSS feeds usually use <item>; Atom feeds use <entry>.
        items = root.findall(".//item")
        if not items:
            items = root.findall(".//{*}entry")

        for item in items:
            title = item.findtext("title")
            link = item.findtext("link")

            # Atom links store the URL in an href attribute.
            if not link:
                link_element = item.find("{*}link")
                if link_element is not None:
                    link = link_element.attrib.get("href", "")

            description = (
                item.findtext("description")
                or item.findtext("{*}summary")
                or item.findtext("{*}content")
                or ""
            )

            date_text = (
                item.findtext("pubDate")
                or item.findtext("{*}published")
                or item.findtext("{*}updated")
                or ""
            )

            if title and link:
                published = None
                if date_text:
                    try:
                        published = parsedate_to_datetime(date_text)
                    except (TypeError, ValueError):
                        try:
                            published = datetime.fromisoformat(
                                date_text.replace("Z", "+00:00")
                            )
                        except ValueError:
                            published = None

                articles.append({
                    "title": clean_text(title),
                    "link": link.strip(),
                    "description": clean_text(description),
                    "published": published,
                })

    except Exception as error:
        print("Could not read feed:", feed_url)
        print("Reason:", error)

    return articles

def make_post_idea(title):
    """Create a simple social media idea from a news headline."""
    return (
        'Create a short carousel explaining "' + title +
        '" and why it matters to people who follow technology.'
    )

def create_digest():
    """Collect news and write a five-item daily digest."""
    all_articles = []

    print("Reading technology news feeds...")

    for feed in RSS_FEEDS:
        articles = read_feed(feed)
        all_articles.extend(articles)
        print("Articles collected from this feed:", len(articles))

    # Remove duplicate articles using their links.
    unique_articles = []
    seen_links = set()

    for article in all_articles:
        if article["link"] not in seen_links:
            seen_links.add(article["link"])
            unique_articles.append(article)

    # Put articles with dates first, newest first.
    unique_articles.sort(
        key=lambda article: article["published"] or datetime.min,
        reverse=True
    )

    selected_articles = unique_articles[:5]

    if not selected_articles:
        print("\nNo articles were collected. Check your internet connection or RSS feeds.")
        return

    today = datetime.now().strftime("%Y-%m-%d")
    file_name = "daily_digest_" + today + ".txt"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write("TECH TRENDS - DAILY DIGEST\n")
        file.write("Date: " + today + "\n")
        file.write("=" * 45 + "\n\n")

        for number, article in enumerate(selected_articles, start=1):
            file.write(str(number) + ". " + article["title"] + "\n")

            if article["description"]:
                short_description = article["description"][:250]
                if len(article["description"]) > 250:
                    short_description += "..."
                file.write("   Summary: " + short_description + "\n")

            file.write("   Post idea: " + make_post_idea(article["title"]) + "\n")
            file.write("   Source: " + article["link"] + "\n\n")

    print("\nYour daily digest is ready!")
    print("Saved as:", file_name)

    # Also show the digest in the terminal.
    with open(file_name, "r", encoding="utf-8") as file:
        print("\n" + file.read())

if __name__ == "__main__":
    create_digest()
