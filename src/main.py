import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '.'))

from scraper.crawler import run_crawler
from scraper.exporters import export_data

def main():
    target_url = "https://webscraper.io/test-sites/e-commerce/static"
    print("--- Scraper Starting ---") 
    
    products = run_crawler(target_url)
    
    if not products:
        print("Warning: No products were found. Check your selectors in crawler.py.")
    else:
        print(f"Success! Found {len(products)} products.")
        export_data(products)
    
    print("--- Scraper Finished ---")

if __name__ == "__main__":
    main()