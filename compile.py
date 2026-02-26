import os
import pandas as pd
from bs4 import BeautifulSoup

product_name = "laptop"
base_folder = f"data/raw/{product_name}"
output_file = f"data/{product_name}.csv"

data = []
hh=0

for root, dirs, files in os.walk(base_folder):
    for file in files:
        if file.endswith(".html"):
            hh += 1

            file_path = os.path.join(root, file)

            with open(file_path, "r", encoding="utf-8") as f:
                soup = BeautifulSoup(f.read(), "lxml")

            # --- Title ---
            title_tag = soup.select_one("h2 span")
            # print(title_tag)
            title = title_tag.get_text(strip=True) if title_tag else None


            price_tag = soup.select_one("span.a-price > span.a-offscreen")
            price = price_tag.get_text(strip=True) if price_tag else None


            link_tag = soup.select_one("span a")
            asin = file.replace(".html", "")
            if link_tag and link_tag.get("href"):
                link = f"https://www.amazon.in/dp/{asin}"
            else:
                link = None

            data.append({
                "Title": title,
                "Price": price,
                "Link": link
            })


df = pd.DataFrame(data)

print(hh)
print(f"\nCSV saved successfully → {output_file}")