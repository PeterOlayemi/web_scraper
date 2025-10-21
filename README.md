# Web Scraper

A simple BBC News headline scraper developed as part of the Codveda Technologies Python Internship Program.

## Project overview
This script fetches the BBC News homepage and extracts headline text (h2 elements), saving the results to `bbc_headlines.csv`. It demonstrates HTTP requests, HTML parsing with BeautifulSoup, and CSV output.

## Features
- Fetches HTML from a target URL (default: https://www.bbc.com/news)
- Parses headline elements and extracts text
- Saves results to `bbc_headlines.csv` (UTF-8 encoded)
- Basic HTTP response status handling

## Repository files
- `web_scraper.py` — main scraper script  
- `requirements.txt` — required Python packages  
- `README.md` — this file  
- `LICENSE` — project license  
- `.gitignore`

## Requirements
- Python 3.7+
- Packages:
  - requests
  - beautifulsoup4

Install dependencies:

````bash
pip install -r requirements.txt
