## Project Purpose:
The purpose of this project is to build a robust, modular web scraper to extract product data from the WebScraper.io test site. This project demonstrates the integration of modern Python tooling (uv), automated web crawling using Beautiful Soup, and professional Git branching workflows.
## Setup Steps:
This project uses the uv package manager for high-performance dependency management.
## Initialize: 
The project was initialized using uv init to create the standard structure.
## Install Dependencies:
Required libraries were added using:
uv add requests beautifulsoup4
## Running the Project
To execute the full scraping and data export pipeline, run:
```bash
uv run python src/main.py
```
## Branch Workflow
[cite_start]In compliance with the project rules, a strict branching strategy was followed to avoid working directly on `main`[cite: 30, 31, 45]:
* [cite_start]**main**: The stable production branch[cite: 32].
* [cite_start]**dev**: The integration branch for all features and fixes[cite: 33, 37].
* [cite_start]**feature/catalog-navigation**: Developed the crawler logic for categories and subcategories[cite: 38].
* [cite_start]**feature/product-details**: Developed the parser logic for extracting product attributes[cite: 39].
* [cite_start]**fix/url-resolution**: Corrected relative URL joining for pagination and images[cite: 41, 92].
* [cite_start]**fix/deduplication**: Implemented logic to ensure the final dataset contains no duplicate records[cite: 42, 97].

## Assumptions
* [cite_start]**Static Content**: It is assumed the target website remains a static HTML site, as the use of Selenium or Playwright is strictly prohibited[cite: 26, 27, 28].
* [cite_start]**Structure**: The scraper assumes a hierarchical structure (Category > Subcategory > Pagination > Product Detail)[cite: 173].
* [cite_start]**Connectivity**: A stable internet connection is assumed for the `requests` library to fetch pages[cite: 24, 105].

## Limitations
* [cite_start]**JavaScript**: The scraper cannot execute JavaScript; if the site moves to a dynamic rendering model, the current `requests` approach will fail[cite: 27, 28, 169].
* **Rate Limiting**: The scraper does not currently implement advanced proxy rotation, which may limit high-frequency scraping on protected sites.
* [cite_start]**Storage**: Data is exported to CSV files as required, rather than a relational database[cite: 64, 78].
