import re
from urllib.parse import urljoin
import requests
import time

def resolve_url(base_url, relative_url):
    """Correctly resolve relative links."""
    return urljoin(base_url, relative_url)

def clean_price(price_str):
    """Normalize prices into numeric format."""
    if not price_str:
        return 0.0
    match = re.search(r'[\d\.]+', price_str)
    return float(match.group()) if match else 0.0

def clean_text(text):
    """Handle empty text fields and whitespace issues."""
    return " ".join(text.split()) if text else ""

def make_safe_request(url, retries=3):
    """Error handling so the scraper does not crash if a page fails to load."""
    for _ in range(retries):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response
        except requests.RequestException:
            time.sleep(1)
    return None