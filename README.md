# News-Scraper

A Python-based CLI tool that uses **Playwright** and **BeautifulSoup** to extract clean news text while avoiding paywalls and digital noise.

## Purpose
This bot allows you to research specific topics without visiting multiple websites. It searches for a topic, filters out "banned" domains (paywalls/low quality), and saves the core text of the top 3 articles into a local `.txt` file.

## Key Features
- **Dynamic Search:** URL-encodes user input for precise browser searching.
- **Paywall Bypass:** Uses a custom `blacklist.json` to skip subscription-only sites.
- **Noise Reduction:** Automatically removes scripts, ads, and sidebars to provide clean text.
- **Asynchronous Engine:** Powered by Playwright for high performance.

## Tech Stack
- **Language:** Python 3.x
- **Automation:** Playwright (Chromium)
- **Parsing:** BeautifulSoup4
- **Version Control:** Git

## Project Structure
- `main.py`: The terminal interface.
- `src/browser.py`: Manages the browser instance and stealth settings.
- `src/scraper.py`: Handles search logic and text extraction.
- `src/storage.py`: Manages file generation in the `/data` folder.

## Installation
1. Clone the repo: `git clone https://github.com/edgarin6367/news-scraper.git`
2. Create venv: `python -m venv venv`
3. Install: `pip install -r requirements.txt`
4. Setup Browsers: `playwright install chromium`

## Usage
Once the installation is complete, follow these steps to use the bot:

1. **Activate the Virtual Environment:**
   ```bash
   # Windows
   .\venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate

## License
This project is licensed under the MIT License.