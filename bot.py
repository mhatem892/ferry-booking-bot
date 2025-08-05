import os
import time
import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from telegram import Bot
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")  # حط رقمك هنا أو خليها في ملف .env

bot = Bot(token=TELEGRAM_BOT_TOKEN)

def is_booking_open(driver):
    try:
        # حدد هنا العنصر أو النص اللي يدل على فتح الحجز
        # مثال: إذا ظهر زر الحجز أو رسالة معينة في الصفحة
        booking_button = driver.find_element_by_xpath("//button[contains(text(),'احجز الآن')]")
        return booking_button.is_enabled()
    except NoSuchElementException:
        return False

def send_telegram_message(message):
    bot.send_message(chat_id=CHAT_ID, text=message)

def main():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    while True:
        now = datetime.datetime.now()
        # شغل فقط يوم السبت من 4 فجراً إلى 6 فجراً
        if now.weekday() == 5 and (4 <= now.hour < 6):
            driver.get("https://ferry.tga.gov.sa/#/book-appointment")
            time.sleep(10)  # وقت للصفحة تفتح كامل مع جافاسكريبت

            if is_booking_open(driver):
                send_telegram_message("🛳️ تم فتح الحجز لسيارات فرسان! سارع بالحجز: https://ferry.tga.gov.sa/#/book-appointment")
                print("تم الإرسال.")
                # بعد الإرسال نقدر نوقف السكربت أو ننتظر انتهاء الفترة
                time.sleep(3600)  # انتظر ساعة قبل الفحص مرة ثانية
            else:
                print("الحجز ما زال مغلق.")
                time.sleep(300)  # انتظر 5 دقائق ثم جرب مرة ثانية
        else:
            print("الخارج عن الوقت المحدد، السكربت نائم.")
            time.sleep(600)  # خارج الفترة، انتظر 10 دقائق

if __name__ == "__main__":
    main()
