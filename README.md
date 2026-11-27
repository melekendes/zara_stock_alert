# zara_stock_alert
Automated Zara restock alert bot created for hunting sold-out sizes during Black Friday.
# Zara Stock Sniper 🎯

An automated Python tool built with Playwright to monitor Zara product pages for restocks of a specific size in real time.

## Features
* **Bot-Protection Bypass:** Uses Playwright in non-headless mode to naturally bypass Zara's anti-bot security.
* **Smart Menu Detection:** Automatically detects whether the product is completely sold out or if specific sizes are available.
* **Instant Alerts:** Plays an audio alarm (Windows/macOS) and automatically opens the product page in your default browser the moment your target size is back in stock.
* **Lightweight & Game-Friendly:** Designed to run quietly in the background while gaming or working.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com
   cd zara-stock-sniper
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

## Usage

1. Open `zara_stock_alert.py` and set your target product URL and size:
   ```python
   PRODUCT_URL = "https://zara.com..."
   TARGET_SIZE = "M"
   ```

2. Run the script:
   ```bash
   python zara_stock_alert.py
   ```
