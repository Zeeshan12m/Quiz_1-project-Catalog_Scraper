from bs4 import BeautifulSoup
from .utils import clean_text, clean_price, resolve_url

def parse_links(html, base_url, selector):
    """Extract links from a page (used for categories, subcategories, and pagination)."""
    soup = BeautifulSoup(html, 'html.parser')
    links = []
    for a_tag in soup.select(selector):
        href = a_tag.get('href')
        if href:
            links.append(resolve_url(base_url, href))
    return list(set(links))

def parse_product_detail(html, url, category, subcategory, page_num):
    """Extract required data from the product detail page."""
    soup = BeautifulSoup(html, 'html.parser')
    
    # Safely extract fields, providing fallbacks if missing
    title_elem = soup.select_one('.caption h4:nth-of-type(2), .title')
    price_elem = soup.select_one('.price')
    desc_elem = soup.select_one('.description')
    review_elem = soup.select_one('.ratings p')
    img_elem = soup.select_one('.image')
    
    title = clean_text(title_elem.text) if title_elem else "Unknown"
    price = clean_price(price_elem.text if price_elem else "")
    description = clean_text(desc_elem.text) if desc_elem else ""
    reviews = clean_text(review_elem.text) if review_elem else "0"
    image_url = resolve_url(url, img_elem['src']) if img_elem and img_elem.has_attr('src') else ""

    return {
        "category": category,
        "subcategory": subcategory,
        "product_title": title,
        "price": price,
        "product_url": url,
        "image_url": image_url,
        "description": description,
        "review_count": reviews,
        "important_detail": "N/A", 
        "source_page_number": page_num
    }