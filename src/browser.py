from playwright.async_api import async_playwright

class BrowserManager:
    def __init__(self):
        self.pw = None
        self.browser = None
        self.context = None

    async def start(self):
        # Starts the Playwright engine
        self.pw = await async_playwright().start()
        
        # Launch Chromium (Headless = True means the window won't pop up)
        self.browser = await self.pw.chromium.launch(headless=False)
        
        # Create a browser context with a real-world User-Agent to avoid blocks
        self.context = await self.browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        
        # Optimization: Don't load images or CSS (we only need the text)
        page = await self.context.new_page()
        await page.route("**/*.{png,jpg,jpeg,svg,css}", lambda route: route.abort())
        
        return page

    async def stop(self):
        # Cleanly close everything
        if self.browser:
            await self.browser.close()
        if self.pw:
            await self.pw.stop()