import requests
from bs4 import BeautifulSoup
import time
from datetime import datetime
from utils.logger import logger
from .anti_detection import AntiDetection

class WebScraper:
    def __init__(self, config=None):
        ua_list = config.get("user_agents") if config else None
        proxy_list = config.get("proxies") if config else None
        self.anti_detection = AntiDetection(user_agents=ua_list, proxies=proxy_list)
        self.session = requests.Session()

    def fetch(self, url, params=None, retries=3, delay=2):
        """Fetch a URL with rotating headers and optional proxies"""
        for i in range(retries):
            try:
                headers = self.anti_detection.get_headers()
                proxies = self.anti_detection.get_random_proxy()
                
                logger.info(f"Fetching: {url} (Attempt {i+1}/{retries})")
                response = self.session.get(
                    url, 
                    headers=headers, 
                    params=params, 
                    proxies=proxies,
                    timeout=15
                )
                
                response.raise_for_status()
                return response
            
            except requests.exceptions.RequestException as e:
                logger.error(f"Error fetching {url}: {e}")
                if i < retries - 1:
                    time.sleep(delay * (i + 1)) # Exponential backoff
                else:
                    return None

    def get_soup(self, response):
        """Convert response to BeautifulSoup object"""
        if response:
            return BeautifulSoup(response.text, 'html.parser')
        return None

    def scrape_simple(self, url, selectors):
        """
        Scrape simple data items based on CSS selectors
        selectors: dict of {name: css_selector}
        """
        response = self.fetch(url)
        soup = self.get_soup(response)
        if not soup:
            return None

        results = {}
        for name, selector in selectors.items():
            element = soup.select_one(selector)
            results[name] = element.get_text(strip=True) if element else None
        
        return results

class NewsScraper(WebScraper):
    def scrape_headlines(self, url, headline_selector, link_selector=None):
        """Scrape news headlines and links from a given URL"""
        response = self.fetch(url)
        soup = self.get_soup(response)
        if not soup:
            return []

        headlines = []
        items = soup.select(headline_selector)
        
        for item in items:
            title = item.get_text(strip=True)
            link = None
            if link_selector:
                link_elem = item.select_one(link_selector)
                if link_elem and link_elem.has_attr('href'):
                    link = link_elem['href']
            elif item.name == 'a' and item.has_attr('href'):
                link = item['href']
            
            if title:
                headlines.append({
                    "title": title,
                    "link": link,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
        
        return headlines
