
import requests
import time
from datetime import datetime

# ================== تنظیمات ==================
BOT_TOKEN = "8273995720:AAHT25ztcV2QXCBUMw_ijwy8xzUi2TyTV7I"
CHAT_ID = "1078779100"
API_KEY = "1d54a2f7-6e87-4d9c-9c24-XXXXXXXXXXXX"  # کلید API شما
UPDATE_INTERVAL = 6 * 60 * 60  # 6 ساعت به ثانیه
# ==============================================

def send_to_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"خطا در ارسال تلگرام: {e}")

def get_suspicious_coins():
    url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"
    params = {
        "start": "1",
        "limit": "200",
        "convert": "USD"
    }
    headers = {"X-CMC_PRO_API_KEY": API_KEY}

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()["data"]
    except Exception as e:
        return f"خطا در دریافت اطلاعات: {e}"

    suspicious_list = []
    for coin in data:
        try:
            volume_change = coin["quote"]["USD"]["volume_change_24h"]
            price_change = coin["quote"]["USD"]["percent_change_24h"]
            if abs(volume_change) >= 400 and abs(price_change) > 5:
                direction = "📈 ورود پول" if volume_change > 0 else "📉 خروج پول"
                suspicious_list.append(
                    f"{coin['name']} ({coin['symbol']})\n"
                    f"حجم: {volume_change:.1f}%\n"
                    f"قیمت: {price_change:.1f}%\n"
                    f"وضعیت: {direction}"
                )
        except KeyError:
            continue

    if suspicious_list:
        return "\n\n".join(suspicious_list)
    else:
        return "🚫 هیچ ورود/خروج پول مشکوکی پیدا نشد."

def main():
    while True:
        print("شروع بررسی...")
        report = get_suspicious_coins()
        send_to_telegram(f"📅 گزارش {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n{report}")
        print("گزارش ارسال شد. منتظر اجرای بعدی...")
        time.sleep(UPDATE_INTERVAL)

if __name__ == "__main__":
    main()
