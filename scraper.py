import requests
from bs4 import BeautifulSoup
import csv

base_url = "http://quotes.toscrape.com/page/{}/"

all_quotes = []

# Step 1: Loop through pages until no quotes are found
page = 1
while True:
    url = base_url.format(page)
    resp = requests.get(url)

    if resp.status_code != 200:
        print(f"Failed to fetch page {page}. Stopping.")
        break

    soup = BeautifulSoup(resp.text, "html.parser")
    quote_blocks = soup.find_all("div", class_="quote")

    if not quote_blocks:  # no quotes means last page
        print(f"No more quotes found on page {page}. Done!")
        break

    print(f"Scraping page {page}... Found {len(quote_blocks)} quotes.")

    for q in quote_blocks:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        tags = [t.get_text(strip=True) for t in q.find_all("a", class_="tag")]

        all_quotes.append([text, author, ",".join(tags)])

    page += 1  # go to next page

# Step 2: Save everything to CSV
with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Quote", "Author", "Tags"])  # header
    writer.writerows(all_quotes)

print(f"Scraping finished. Saved {len(all_quotes)} quotes to quotes.csv ✅")
