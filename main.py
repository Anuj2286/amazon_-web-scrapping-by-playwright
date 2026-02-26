import os
from playwright.sync_api import sync_playwright

product_name = "laptop"
total_pages = 3

base_folder = f"data/raw/{product_name}"
os.makedirs(base_folder, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    for page_number in range(1, total_pages + 1):
        print(f"\nScraping page {page_number}")

        page.goto(f"https://www.amazon.in/s?k={product_name}&page={page_number}")
        page.wait_for_selector('div.s-result-item[data-asin]')

        products = page.locator('div.s-result-item[data-asin]')
        count = products.count()
        print("numbers of products found !!",count)
        page_folder = f"{base_folder}/page_{page_number}"
        os.makedirs(page_folder, exist_ok=True)

        for i in range(count):
            product = products.nth(i)

            asin = product.get_attribute("data-asin")
            if not asin:
                continue

            product_html = product.evaluate("el => el.outerHTML")

            file_path = f"{page_folder}/{asin}_{i}.html"

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(product_html)

        print(f"Saved {count} products from page {page_number}")

    browser.close()

print("\nScraping Completed")