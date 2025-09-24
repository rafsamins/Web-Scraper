import requests
from bs4 import BeautifulSoup
import time

def scrape_quotes(url="http://quotes.toscrape.com/"):
    """
    Scrape quotes from quotes.toscrape.com
    
    Args:
        url (str): The URL to scrape quotes from
    
    Returns:
        list: List of dictionaries containing quote text and author
    """
    
    # Step 1: Send HTTP request to fetch the webpage
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        print(f"Successfully fetched page: {url}")
        print(f"Status code: {response.status_code}")
    except requests.RequestException as e:
        print(f"Error fetching the page: {e}")
        return []
    
    # Step 2: Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Step 3: Find all quote containers
    # Each quote is contained in a div with class "quote"
    quote_containers = soup.find_all('div', class_='quote')
    print(f"Found {len(quote_containers)} quotes on the page")
    
    quotes_data = []
    
    # Step 4: Extract data from each quote container
    for container in quote_containers:
        # Extract the quote text (inside span with class "text")
        quote_text = container.find('span', class_='text')
        if quote_text:
            quote_text = quote_text.get_text()
        
        # Extract the author name (inside small tag with class "author")
        author = container.find('small', class_='author')
        if author:
            author = author.get_text()
        
        # Extract tags (inside div with class "tags")
        tags_container = container.find('div', class_='tags')
        tags = []
        if tags_container:
            tag_links = tags_container.find_all('a', class_='tag')
            tags = [tag.get_text() for tag in tag_links]
        
        # Store the extracted data
        if quote_text and author:
            quote_data = {
                'text': quote_text,
                'author': author,
                'tags': tags
            }
            quotes_data.append(quote_data)
    
    return quotes_data

def display_quotes(quotes):
    """Display quotes in a formatted way"""
    for i, quote in enumerate(quotes, 1):
        print(f"\n--- Quote {i} ---")
        print(f"Text: {quote['text']}")
        print(f"Author: {quote['author']}")
        if quote['tags']:
            print(f"Tags: {', '.join(quote['tags'])}")
        print("-" * 50)

def scrape_multiple_pages(base_url="http://quotes.toscrape.com/page/", max_pages=3):
    """
    Scrape quotes from multiple pages
    
    Args:
        base_url (str): Base URL pattern for pages
        max_pages (int): Maximum number of pages to scrape
    
    Returns:
        list: Combined list of all quotes from multiple pages
    """
    all_quotes = []
    
    for page_num in range(1, max_pages + 1):
        url = f"{base_url}{page_num}/"
        print(f"\nScraping page {page_num}...")
        
        quotes = scrape_quotes(url)
        if not quotes:  # Stop if no quotes found (probably reached the end)
            print(f"No quotes found on page {page_num}. Stopping.")
            break
            
        all_quotes.extend(quotes)
        
        # Be respectful to the server - add a small delay between requests
        time.sleep(1)
    
    return all_quotes

# Main execution
if __name__ == "__main__":
    print("=== Quotes Scraper ===\n")
    
    # Option 1: Scrape just the first page
    print("Scraping first page...")
    quotes = scrape_quotes()
    
    if quotes:
        print(f"\nSuccessfully scraped {len(quotes)} quotes!")
        display_quotes(quotes[:3])  # Display first 3 quotes
        
        # Option 2: Scrape multiple pages
        print("\n" + "="*60)
        print("Now scraping multiple pages...")
        all_quotes = scrape_multiple_pages(max_pages=2)
        print(f"\nTotal quotes scraped from multiple pages: {len(all_quotes)}")
    else:
        print("No quotes were scraped. Please check the website or your connection.")
