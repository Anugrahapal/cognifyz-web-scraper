from scraper import (
    fetch_page,
    get_title,
    get_headings,
    get_links,
    get_images,
    get_tables,
    get_custom
)

url = "https://books.toscrape.com/"

# Fetch website
soup, result = fetch_page(url)

if soup:

    print("\n========== WEBSITE CONNECTED ==========")

    # 1. Website Information
    print("\n1. WEBSITE INFORMATION")
    for item in get_title(soup, result):
        print(item)

    # 2. Headings
    print("\n2. HEADINGS")
    for item in get_headings(soup, result):
        print(item)

    # 3. Links
    print("\n3. LINKS")
    for item in get_links(soup, result)[:10]:
        print(item)

    # 4. Images
    print("\n4. IMAGES")
    for item in get_images(soup, result)[:10]:
        print(item)

    # 5. Tables
    print("\n5. TABLES")
    for item in get_tables(soup, result):
        print(item)

    # 6. Custom CSS Selector
    print("\n6. CUSTOM SELECTOR")
    selector = "h1"

    for item in get_custom(soup, selector):
        print(item)

else:
    print("\nWebsite Error:", result)