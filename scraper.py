import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_g2(company, start_date, end_date):
    reviews = []
    page = 1

    start_date = datetime.strptime(start_date, "%Y-%m-%d")
    end_date = datetime.strptime(end_date, "%Y-%m-%d")

    while page <= 3:  # limit pages
        url = f"https://www.g2.com/products/{company}/reviews?page={page}"
        response = requests.get(url, headers=HEADERS)

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        review_blocks = soup.select("div.paper")

        if not review_blocks:
            break

        for block in review_blocks:
            title = block.select_one("h3")
            body = block.select_one("p")
            date_tag = block.select_one("time")

            if not title or not body or not date_tag:
                continue

            review_date = datetime.strptime(date_tag.text.strip(), "%b %d, %Y")

            if start_date <= review_date <= end_date:
                reviews.append({
                    "title": title.text.strip(),
                    "review": body.text.strip(),
                    "date": review_date.strftime("%Y-%m-%d"),
                    "source": "G2"
                })

        page += 1

    return reviews


if __name__ == "__main__":
    company = input("Enter company slug (example: jira): ")
    start_date = input("Start date (YYYY-MM-DD): ")
    end_date = input("End date (YYYY-MM-DD): ")

    data = scrape_g2(company, start_date, end_date)

    with open("sample_output.json", "w") as f:
        json.dump(data, f, indent=2)

    print(f"✅ {len(data)} reviews saved to sample_output.json")
