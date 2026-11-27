import time
import platform
import os
import webbrowser
from playwright.sync_api import sync_playwright

PRODUCT_URL = "https://www.zara.com/tr/tr/kareli-sisme-ceket-p08281458.html"
TARGET_SIZE = "M"

def trigger_alarm():
    current_os = platform.system()
    if current_os == "Windows":
        import winsound
        for _ in range(6):
            winsound.Beep(1500, 400)
            time.sleep(0.15)
    elif current_os == "Darwin":
        os.system('say "Zara product is back in stock"')

def start_tracking():
    print("Stock tracking started. Checking every 60 seconds. You can minimize VS Code and the opened browser window.")
    
    with sync_playwright() as p:
        # Launch browser in non-headless mode to bypass Zara bot protection (feel free to minimize it)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()

        while True:
            try:
                current_time = time.strftime("%H:%M:%S")
                page.goto(PRODUCT_URL, wait_until="domcontentloaded", timeout=40000)
                page.wait_for_timeout(4000) # Wait for page elements to settle

                # Accept cookies if the consent banner appears
                try:
                    cookie_button = page.locator("#onetrust-accept-btn-handler")
                    if cookie_button.is_visible(timeout=2000):
                        cookie_button.click()
                except:
                    pass

                # Step 1: Check if the "Add" button exists (if not, all sizes are sold out)
                add_button = page.locator("button[data-qa-action='add-to-cart']")
                
                if add_button.count() > 0 and add_button.first.is_visible():
                    # Product has stock in at least one size; open the size menu
                    add_button.first.click()
                    page.wait_for_timeout(1500)

                    # Step 2: Check stock status specifically for the target size
                    in_stock_button = page.locator(f"button[data-qa-action='size-in-stock']:has-text('{TARGET_SIZE}')")
                    out_of_stock_button = page.locator(f"button[data-qa-action='size-out-of-stock']:has-text('{TARGET_SIZE}')")

                    if in_stock_button.count() > 0:
                        print(f"[{current_time}] STOCK ALERT! Size {TARGET_SIZE} is IN STOCK! Opening product page...")
                        trigger_alarm()
                        webbrowser.open(PRODUCT_URL)
                        browser.close()
                        return
                    elif out_of_stock_button.count() > 0:
                        print(f"[{current_time}] Other sizes are available, but Size {TARGET_SIZE} is still OUT OF STOCK. Checking again in 60 seconds...")
                    else:
                        print(f"[{current_time}] Size menu opened, but Size {TARGET_SIZE} was not listed. Retrying in 60 seconds...")
                else:
                    # Add button does not exist, meaning the entire product is out of stock
                    print(f"[{current_time}] Product is completely SOLD OUT (Size menu unavailable). Checking again in 60 seconds...")

            except Exception as e:
                print(f"[{current_time}] Warning: {e}")

            time.sleep(60)

if __name__ == "__main__":
    start_tracking()
