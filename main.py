import asyncio
import os
from src.scraper import NewsScraper
from src.storage import save_to_txt

async def run_app():
    # 1. Setup UI
    print("="*40)
    print("       NEWS SCRAPER BOT v1.0")
    print("="*40)
    
    if len(sys.argv) > 1:
        topic = " ".join(sys.argv[1:]) # Toma lo que escribas después del comando
    else:
        topic = input("\nEnter the topic you want to research: ").strip()
    
    if not topic:
        print("Error: Topic cannot be empty.")
        return

    # 2. Initialize Scraper
    scraper = NewsScraper()
    
    print(f"\n[*] Searching for the top 3 articles about: '{topic}'...")
    print("[*] Filtering out blacklisted domains...")
    
    try:
        # 3. Execution
        articles = await scraper.run(topic, limit=3)
        
        if not articles:
            print("\n[!] No valid articles found. Try a different topic or check your blacklist.")
            return

        # 4. Storage
        file_path = save_to_txt(topic, articles)
        
        print("\n" + "="*40)
        print(f"SUCCESS: {len(articles)} articles extracted.")
        print(f"FILE SAVED: {os.path.abspath(file_path)}")
        print("="*40)

    except Exception as e:
        print(f"\n[!] An unexpected error occurred: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(run_app())
    except KeyboardInterrupt:
        print("\nProcess interrupted by user. Exiting...")