# Web Scraper - Level 2 Project
# Author: Olayemi Peter
# Codveda Technologies Internship (Level 2 - Intermediate)

import requests
from bs4 import BeautifulSoup
import csv

def scrape_news():
    url = "https://www.bbc.com/news"
    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to retrieve webpage. Status code:", response.status_code)
        return

    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.find_all("h2")

    scraped_data = []
    for idx, headline in enumerate(headlines, start=1):
        text = headline.get_text(strip=True)
        if text:
            scraped_data.append({"S/N": idx, "Headline": text})

    with open("bbc_headlines.csv", "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["S/N", "Headline"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(scraped_data)

    print(f"Successfully scraped {len(scraped_data)} headlines and saved to 'bbc_headlines.csv'.")

if __name__ == "__main__":
    scrape_news()
