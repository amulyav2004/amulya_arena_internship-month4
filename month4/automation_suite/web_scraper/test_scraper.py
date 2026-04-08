import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from web_scraper.scraper import NewsScraper
from utils.exporter import DataExporter
from utils.logger import logger

def test_python_blog_scraping():
    scraper = NewsScraper()
    url = "https://blog.python.org/"
    
    # Python blog uses <h3> elements with class 'post-title'
    logger.info(f"Starting test scrape of {url}")
    
    headlines = scraper.scrape_headlines(
        url=url,
        headline_selector="h3.post-title a"
    )
    
    if headlines:
        logger.info(f"Successfully scraped {len(headlines)} headlines.")
        
        # Export data
        exporter = DataExporter()
        csv_path = exporter.to_csv(headlines, "python_blog_news", directory="scraped_data")
        json_path = exporter.to_json(headlines, "python_blog_news", directory="scraped_data")
        
        print(f"\n✅ Scrape Successful!")
        print(f"📄 CSV exported to: {csv_path}")
        print(f"📄 JSON exported to: {json_path}")
        
        # Display first 3 results
        print("\nLatest Headlines:")
        for h in headlines[:3]:
            print(f"- {h['title']} ({h['link']})")
    else:
        logger.error("Failed to scrape headlines.")
        print("\n❌ Scrape failed. Check logs for details.")

if __name__ == "__main__":
    test_python_blog_scraping()
