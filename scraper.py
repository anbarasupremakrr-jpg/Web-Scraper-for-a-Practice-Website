"""Web scraper for quotes.toscrape.com (VirtualWorks Python internship, Task 3).

Install:  python -m pip install -r requirements.txt
Run:      python scraper.py

Collects every quote (text, author, tags) from all pages and saves them to quotes.csv.
"""
import csv
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

START_URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "VirtualWorks internship practice scraper"}
OUTPUT_FILE = "quotes.csv"


def get_page(url):
    """Download one page and return a BeautifulSoup object."""
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    response.encoding = "utf-8"
    return BeautifulSoup(response.text, "html.parser")


def parse_quotes(soup):
    """Return a list of dicts with the keys quote, author and tags for every quote on the page."""
    rows = []
    for block in soup.select("div.quote"):
        text = block.select_one("span.text").get_text(strip=True).strip("\u201c\u201d")
        author = block.select_one("small.author").get_text(strip=True)
        tags = [t.get_text(strip=True) for t in block.select("div.tags a.tag")]
        rows.append({"quote": text, "author": author, "tags": ";".join(tags)})
    return rows


def next_page_url(soup, current_url):
    """Return the full URL of the next page, or None on the last page."""
    link = soup.select_one("li.next a")
    if link:
        return urljoin(current_url, link["href"])
    return None


def save_csv(rows, filename=OUTPUT_FILE):
    """Write all rows to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["quote", "author", "tags"])
        writer.writeheader()
        writer.writerows(rows)


def print_facts(rows):
    """Print a few facts about the scraped data."""
    print(f"Collected {len(rows)} quotes")
    authors = Counter(r["author"] for r in rows)
    author, count = authors.most_common(1)[0]
    print(f"Unique authors: {len(authors)}")
    print(f"Most quoted author: {author} ({count} quotes)")
    tags = Counter(t for r in rows for t in r["tags"].split(";") if t)
    tag, tag_count = tags.most_common(1)[0]
    print(f"Most common tag: {tag} ({tag_count} times)")


def main():
    url, all_rows = START_URL, []
    while url:
        print(f"Scraping {url}")
        soup = get_page(url)
        all_rows.extend(parse_quotes(soup))
        url = next_page_url(soup, url)
        time.sleep(1)  # be polite: one request per second
    save_csv(all_rows)
    print(f"Saved to {OUTPUT_FILE}")
    if all_rows:
        print_facts(all_rows)


if __name__ == "__main__":
    main()
