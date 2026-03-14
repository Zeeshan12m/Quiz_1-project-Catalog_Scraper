from .utils import make_safe_request
from .parsers import parse_links, parse_product_detail

def run_crawler(start_url):
    """Main crawling logic to discover structure and products."""
    all_products = []
    
    # 1. Start from main catalog and discover categories
    print(f"Starting crawl at {start_url}")
    main_resp = make_safe_request(start_url)
    if not main_resp: return []
    
    # Example selector for sidebar categories
    categories = parse_links(main_resp.text, start_url, '#side-menu > li > a')
    
    for cat_url in categories:
        cat_name = cat_url.split('/')[-1]
        cat_resp = make_safe_request(cat_url)
        if not cat_resp: continue
        
        # 2. Discover subcategories
        subcats = parse_links(cat_resp.text, cat_url, '#side-menu > li.active > ul > li > a')
        
        for subcat_url in subcats:
            subcat_name = subcat_url.split('/')[-1]
            current_page_url = subcat_url
            page_num = 1
            
            # 3. Follow paginated listing pages
            while current_page_url:
                print(f"Scraping: {cat_name} -> {subcat_name} (Page {page_num})")
                page_resp = make_safe_request(current_page_url)
                if not page_resp: break
                
                # 4. Collect product links
                product_links = parse_links(page_resp.text, current_page_url, '.title')
                
                # 5. Visit each product detail page
                for prod_url in product_links:
                    prod_resp = make_safe_request(prod_url)
                    if prod_resp:
                        # 6. Extract data
                        product_data = parse_product_detail(
                            prod_resp.text, prod_url, cat_name, subcat_name, page_num
                        )
                        all_products.append(product_data)
                
                # Check for next page pagination
                next_page_links = parse_links(page_resp.text, current_page_url, 'a[rel="next"]')
                current_page_url = next_page_links[0] if next_page_links else None
                page_num += 1

    return all_products