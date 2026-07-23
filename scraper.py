import requests
from bs4 import BeautifulSoup
import argparse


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


    return {
        "title": title,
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


    article = scrape_article(args.url)


    print("\nTITLE:")
    print(article["title"])

    print("\nARTICLE CONTENT:")
    print(article["content"])