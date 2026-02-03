import requests, bs4, os
from dotenv import load_dotenv

load_dotenv()

headers = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64)"
        "AppleWebKit/537.36 (KHTML, like Gecko)"
        "Chrome/44.0.2403.157 Safari/537.36"
    ),
    "Accept-Language": "en-GB",
}


amazon_url = "https://www.amazon.co.uk/Logitech-Wireless-Lightweight-Programmable-compatible/dp/B07G5XJLWK/ref=sr_1_10?crid=2K87ARL5B9MK2&keywords=logitech+mouse&qid=1679673111&sprefix=logitech+mouse%2Caps%2C90&sr=8-10"


amazon_response = requests.get(url=amazon_url, headers=headers)
amazon_html = amazon_response.text
soup = bs4.BeautifulSoup(amazon_html, "html.parser")
price_element = soup.find(name="span", class_="a-offscreen")
product_price = price_element.text
print(product_price)


sender = os.environ.get("SENDER")
receiver = os.environ.get("RECEIVER")

from smtplib import SMTP

email_password = os.environ.get("APP_PASSWORD")
connection = SMTP("smtp.gmail.com")
connection.ehlo()
connection.starttls()
connection.login(user=sender, password=email_password)
connection.sendmail(
    from_addr=sender,
    to_addrs=receiver,
    msg=f"Subject:Future You\n\nThe thing you want most in life now has a price of ${product_price[1:]}, if you still feel the desire to buy this object then here is hte link {amazon_url}",
)
connection.close()
