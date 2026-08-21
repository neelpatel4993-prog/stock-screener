# Stock Screener
import requests
import time
from datetime import datetime
from waveshare_epd import epd2in13_V4
from PIL import Image, ImageDraw, ImageFont

API_KEY = "YOUR_API_KEY"
Pages = [["AAPL", "UPS", "BABA"], ["MU", "INTC", "GOOG"], ["SPCX", "GLD", "SLV"]]
url = "https://finnhub.io/api/v1/quote"

display = epd2in13_V4.EPD()
display.init()
display.Clear(0xFF)
display.sleep()

try:
    font_header = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
    font_text = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
except IOError:
    font_header = ImageFont.load_default()
    font_text = ImageFont.load_default()

while True:
    page_number = 1
    for current_batch in Pages:
        display.init()
        canvas = Image.new("1", (display.height, display.width), 255)
        draw = ImageDraw.Draw(canvas)
        draw.text(
            (10, 5), f"--- STOCKS PAGE {page_number} ---", font=font_header, fill=0
        )
        y_position = 31
        
        today_str = datetime.now().strftime("%Y-%m-%d")
        log_filename = f"stock_log_{today_str}.txt"
        
        with open(log_filename, "a", encoding="utf-8") as log_file:
            for symbol in current_batch:
                try:
                    params = {"symbol": symbol, "token": API_KEY}
                    response = requests.get(url, params=params)
                    data = response.json()

                    price = data["c"]
                    change = data["dp"]

                    if change > 0:
                        screen_line = f"{symbol}: ${price:.2f} (▲ {change:.2f}%)"
                    elif change < 0:
                        screen_line = f"{symbol}: ${price:.2f} (▼ {abs(change):.2f}%)"
                    else:
                        screen_line = f"{symbol}: ${price:.2f} (0.00%)"
                    draw.text((8, y_position), screen_line, font=font_text, fill=0)
                    y_position += 29

                    timestamp = datetime.now().strftime("%H:%M:%S")
                    log_entry = f"[{timestamp}] {symbol}: ${price:.2f} ({change:+.2f}%)\n"
                    log_file.write(log_entry)
                except Exception as e:
                    draw.text((8, y_position), f"{symbol}: Error fetching data", font=font_text, fill=0)
                    y_position += 29
                    
        rotated_canvas = canvas.rotate(270, expand=True)
        display.display(display.getbuffer(rotated_canvas))
        display.sleep()

        page_number += 1
        time.sleep(60)
