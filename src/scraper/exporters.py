import csv
import os

def export_data(products, output_dir="data"):
    """Deduplicates data and writes the required CSV files."""
    os.makedirs(output_dir, exist_ok=True)
    
    # Deduplication: Final dataset must not contain duplicate products
    unique_products = {}
    duplicates_removed = 0
    for p in products:
        if p['product_url'] not in unique_products:
            unique_products[p['product_url']] = p
        else:
            duplicates_removed += 1
            
    final_products = list(unique_products.values())
    
    # Export 1: products.csv
    products_file = os.path.join(output_dir, "products.csv")
    if final_products:
        keys = final_products[0].keys()
        with open(products_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(final_products)
    
    # Calculate statistics for category_summary.csv
    summary_data = {}
    for p in final_products:
        sub = p['subcategory']
        if sub not in summary_data:
            summary_data[sub] = {
                'total_products': 0, 'prices': [], 'missing_desc': 0
            }
        
        summary_data[sub]['total_products'] += 1
        summary_data[sub]['prices'].append(p['price'])
        if not p['description']:
            summary_data[sub]['missing_desc'] += 1

    # Export 2: category_summary.csv
    summary_file = os.path.join(output_dir, "category_summary.csv")
    with open(summary_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            "Subcategory", "Total Products", "Average Price", "Min Price", 
            "Max Price", "Missing Descriptions", "Duplicates Removed (Global)"
        ])
        
        for sub, stats in summary_data.items():
            prices = stats['prices']
            avg_price = sum(prices) / len(prices) if prices else 0
            min_price = min(prices) if prices else 0
            max_price = max(prices) if prices else 0
            
            writer.writerow([
                sub, stats['total_products'], round(avg_price, 2), min_price, 
                max_price, stats['missing_desc'], duplicates_removed
            ])
            
    print(f"Export complete. Removed {duplicates_removed} duplicates.")