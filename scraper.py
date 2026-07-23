import requests
from bs4 import BeautifulSoup
import argparse
import time


def scrape_article(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return "Failed to retrieve webpage"

    soup = BeautifulSoup(response.text, "lxml")

    # Extract title
    title = soup.find("h1")

    if title:
        title = title.get_text(strip=True)
    else:
        title = "Title not found"

    # Extract article paragraphs
    paragraphs = soup.find_all("p")

    content = "\n".join(
        p.get_text(strip=True)
        for p in paragraphs
    )

    # Extract author
    author = soup.find(
        "meta",
        {"name": "author"}
    )

    # Extract date
    date = soup.find(
        "meta",
        {"property": "article:published_time"}
    )

    if author:
        author = author["content"]

    if date:
        date = date["content"]

    return {
        "title": title,
        "author": author,
        "date": date,
        "content": content
    }


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="News Article Scraper"
    )

    parser.add_argument(
        "url",
        help="Article URL"
    )

    args = parser.parse_args()

    try:
        article = scrape_article(args.url)

        print("\nTITLE:")
        print(article["title"])

        print("\nARTICLE CONTENT:")
        print(article["content"])

    except requests.exceptions.RequestException:
        print("Could not access website")


urls = [
    "https://example.com/news1",
    "https://example.com/news2"
]

while True:

    for url in urls:
        article = scrape_article(url)

        print(article)

    time.sleep(6000)  # every 60 minutes or an hour, you can change the time as per your requirement