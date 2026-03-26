import json
import asyncio
import urllib.parse  # New import for encoding
from src.browser import BrowserManager
from bs4 import BeautifulSoup

class NewsScraper:
    def __init__(self):
        self.browser_mgr = BrowserManager()
        with open('config/blacklist.json', 'r') as f:
            self.blacklist = json.load(f).get("banned_domains", [])

    def is_blacklisted(self, url):
        return any(domain in url for domain in self.blacklist)

    async def get_search_links(self, page, topic):
        # Properly encode the topic for the URL
        encoded_topic = urllib.parse.quote(topic)
        search_url = f"https://duckduckgo.com/?q={encoded_topic}+news"
        
        print(f"  [>] Navigating to: {search_url}")
        await page.goto(search_url)
        
        print("  [>] Waiting for search results to load...")
        try:
            # Wait for the results to appear
            await page.wait_for_selector("[data-testid='result-title-a']", timeout=10000)
            links = await page.eval_on_selector_all(
                "[data-testid='result-title-a']", 
                "nodes => nodes.map(n => n.href)"
            )
            print(f"  [>] Found {len(links)} potential links.")
            return links
        except Exception as e:
            print(f"  [!] Timeout or error finding links: {e}")
            return []

    async def extract_text(self, page, url):
        try:
            print(f"    [+] Loading page content...")
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            
            content = await page.content()
            soup = BeautifulSoup(content, 'html.parser')
            
            # 1. Remove standard HTML structural junk
            for junk in soup(["script", "style", "nav", "footer", "header", "aside", "form", "iframe"]):
                junk.decompose()

            # 2. Target common 'News Noise' classes and IDs
            # This handles things like "Te puede interesar", Author bios, and Sidebars
            noise_selectors = [
                "related", "trending", "sidebar", "social-share", 
                "author-bio", "comments", "banner", "ad-container",
                "recommended", "tags-container", "newsletter-signup"
            ]
            
            for selector in noise_selectors:
                # Find all elements where the class or ID contains our noise keywords
                for element in soup.find_all(attrs={"class": lambda x: x and any(s in x.lower() for s in noise_selectors)}):
                    element.decompose()
                for element in soup.find_all(attrs={"id": lambda x: x and any(s in x.lower() for s in noise_selectors)}):
                    element.decompose()

            # 3. Final text extraction
            paragraphs = soup.find_all('p')
            # Keeping the 60 char limit is good to avoid short "click here" text
            text = "\n".join([p.get_text().strip() for p in paragraphs if len(p.get_text()) > 60])
            
            return text
        except Exception as e:
            print(f"    [!] Error during extraction: {e}")
            return None

    async def run(self, topic, limit=3):
        page = await self.browser_mgr.start()
        all_links = await self.get_search_links(page, topic)
        
        valid_articles = []
        for link in all_links:
            if len(valid_articles) >= limit:
                break
            
            if self.is_blacklisted(link):
                print(f"  [x] BANNED: {link}")
                continue
                
            print(f"  [*] TRYING: {link}")
            text = await self.extract_text(page, link)
            
            if text and len(text) > 400: # Lowered slightly for better results
                print(f"    [OK] Content extracted ({len(text)} chars).")
                valid_articles.append({"url": link, "content": text})
            else:
                reason = "too short" if text else "no text found"
                print(f"    [-] SKIPPED: Content {reason}.")

        await self.browser_mgr.stop()
        return valid_articles