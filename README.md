# Quotes Web Scraper

A Python web scraper that collects all quotes from [Quotes to Scrape](https://quotes.toscrape.com/)
(a practice site made for scraping) and saves them to a CSV file.
Built as **Task 3** of the VirtualWorks Python Development internship.

## Features
- Follows the "Next" link through all 10 pages automatically
- Extracts quote text, author and tags
- Saves everything to `quotes.csv` (UTF-8)
- Prints summary facts (total quotes, unique authors, top author, top tag)
- Polite scraping: 1 second delay between requests and a custom User-Agent

## Tech
Python 3.10+, `requests`, `beautifulsoup4`

## Setup & Run
```bash
python -m pip install -r requirements.txt
python scraper.py
```

Expected result: **100 quotes** collected and saved to `quotes.csv`.

## Output format
| quote | author | tags |
|---|---|---|
| The world as we have created it... | Albert Einstein | change;deep-thoughts;thinking;world |

Multiple tags are joined with `;`.

## Notes
Only scrape sites that allow it. This project targets a site built for practice.
