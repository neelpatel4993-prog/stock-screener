# stock-screener

Standalone E-Paper Financial Desktop Screener using Raspberry Pi Zero 2 W.
This is a low power desktop financial display built with python a Raspberry Pi Zero 2 W, and a Waveshare 2.13" E-Paper display. It fetches live stock market and individual asset data from REST APIs once every minute, formats it and prints it. 

## Video
https://github.com/user-attachments/assets/1f29ade5-aae5-4e96-8f15-ff3792196fff

## Hardware
* Microcontroller: Raspberry Pi Zero 2 W
* Display: Waveshare 2.13" E-Paper HAT (Black/White)
* Language/Libraries: Python 3, PIL (Pillow), `waveshare_epd`, `requests`
* Data Sources: Finnhub REST API
* Process Management: Background daemon via `nohup` / `cron`

## Features & Problem Solved
* Ultra-Low Power: The E-paper draws zero power to retain screen images, updating only on page refreshes.
* Non-Intrusive Display: Provides a high-contrast, paper-like monitor that eliminates glare and distractions.
* Dynamic Page Cycling: Rotates through configured information on 60-second intervals.

## How It Works
1. Fetch: Issues HTTP GET requests to the Finnhub API to retrieve live stock quotes.
2. Render: Uses Pillow to draw symbols, price data, and percent changes onto a canvas bitmap.
3. Display: Rotates the canvas 270° and sends pixel arrays to the SPI display driver.

## Quick Setup
1. Download Code:
   * Option A: Copy `main.py` directly into a folder on your Raspberry Pi (e.g., `~/stock_screener`).
   * Option B: Clone the repository via terminal: `git clone https://github.com/neelpatel4993-prog/stock-screener.git`

2. Configure API Key:
   Add your token inside `main.py`:
   ```python
   API_KEY = "YOUR_FINNHUB_API_KEY"

3. Run in Background:
   Launch the script so it stays active continuously without needing an open terminal:
   ```bash
   nohup env PYTHONPATH=. python3 main.py > stock_screener.log 2>&1 &
