import sys
import os

# This adds the 'src' directory to the path automatically so you don't have to set it in the terminal
sys.path.append(os.path.join(os.path.dirname(__file__), '.'))

from scraper.crawler import run_crawler
from scraper.exporters import export_data

def main():
    target_url = "https://webscraper.io/test-sites/e-commerce/static"
    print("--- Scraper Starting ---") # If you don't see this, the function isn't running
    
    products = run_crawler(target_url)
    
    if not products:
        print("Warning: No products were found. Check your selectors in crawler.py.")
    else:
        print(f"Success! Found {len(products)} products.")
        export_data(products)
    
    print("--- Scraper Finished ---")

# CRITICAL: This is the trigger that actually runs the code
if __name__ == "__main__":
    main()