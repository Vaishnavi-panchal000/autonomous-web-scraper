
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv
import json
import os
import time

BASE_URL = "https://books.toscrape.com/"
START_URL = BASE_URL
TARGET_RECORDS = 100

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; LearningWebScraper/1.0)"
}

books = []
current_url = START_URL
page_number = 1

os.makedirs("output", exist_ok=True)

while current_url and len(books) < TARGET_RECORDS:

    print(f"Scraping page {page_number}...")

    try:
        response = requests.get(
            current_url,
            headers=HEADERS,
            timeout=15
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        products = soup.select("article.product_pod")

        if not products:
            print("No products found. Stopping.")
            break

        for product in products:

            title_tag = product.select_one("h3 a")
            price_tag = product.select_one(".price_color")
            availability_tag = product.select_one(".availability")
            rating_tag = product.select_one("p.star-rating")

            title = title_tag.get("title", "").strip()
            price = price_tag.get_text(strip=True).replace("Â", "")
            availability = availability_tag.get_text(strip=True)
            rating = rating_tag.get("class", [])[-1]

            product_url = urljoin(
                current_url,
                title_tag.get("href")
            )

            book = {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "product_url": product_url,
                "page_number": page_number
            }

            books.append(book)

            if len(books) >= TARGET_RECORDS:
                break

        next_button = soup.select_one("li.next a")

        if next_button and len(books) < TARGET_RECORDS:
            current_url = urljoin(
                current_url,
                next_button.get("href")
            )
        else:
            current_url = None

        page_number += 1
        time.sleep(1)

    except requests.RequestException as error:
        print(f"Request failed: {error}")
        break

# Export CSV
csv_file = "output/books_data.csv"

if books:
    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=books[0].keys()
        )
        writer.writeheader()
        writer.writerows(books)

# Export JSON
json_file = "output/books_data.json"

with open(json_file, "w", encoding="utf-8") as file:
    json.dump(books, file, indent=4, ensure_ascii=False)

print("\nScraping completed!")
print(f"Total records collected: {len(books)}")
print(f"CSV saved at: {csv_file}")
print(f"JSON saved at: {json_file}")
