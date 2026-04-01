from http.server import BaseHTTPRequestHandler
import json
import urllib.request
import urllib.parse
import os
import sys

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8762173617:AAGEANSdYdq0vWYUkOB1WcSV-HX-bhcRhRE")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "996258526")

def get_geo(ip):
    try:
        url = f"http://ip-api.com/json/{ip}?fields=city,lat,lon,country"
        with urllib.request.urlopen(url, timeout=3) as r:
            return json.loads(r.read())
    except Exception:
        return {}

def send_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"}).encode()
    urllib.request.urlopen(url, data=data, timeout=5)

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length)) if length else {}

        ip = (
            self.headers.get("x-forwarded-for", "").split(",")[0].strip()
            or self.headers.get("x-real-ip", "")
            or self.client_address[0]
        )
        ua = self.headers.get("user-agent", "Unknown")
        resolution = body.get("resolution", "Unknown")

        geo = get_geo(ip)
        city = geo.get("city", "Unknown")
        country = geo.get("country", "")
        lat = geo.get("lat", "?")
        lon = geo.get("lon", "?")

        # Detect device type from User-Agent
        ua_lower = ua.lower()
        if "mobile" in ua_lower or "android" in ua_lower or "iphone" in ua_lower:
            device = "Mobile"
        elif "tablet" in ua_lower or "ipad" in ua_lower:
            device = "Tablet"
        else:
            device = "Desktop"

        msg = (
            f"<b>New Visitor</b>\n"
            f"IP: <code>{ip}</code>\n"
            f"City: {city}, {country}\n"
            f"Coords: {lat}, {lon}\n"
            f"Device: {device}\n"
            f"Resolution: {resolution}\n"
            f"UA: <code>{ua[:120]}</code>"
        )

        try:
            send_telegram(msg)
            print("Telegram sent OK", flush=True)
        except Exception as e:
            print(f"Telegram error: {e}", file=sys.stderr, flush=True)

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
