import requests
from bs4 import BeautifulSoup
import time

# Takip edilecek ürün ve HEDEF FİYATIN
URL = "https://www.amazon.com.tr/dp/B08L5VG59J"
HEDEF_FIYAT = 15000.0  # Bu fiyatın altına düşerse haber verecek

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
}

def check_price():
    print(f"Kontrol ediliyor... ({time.strftime('%H:%M:%S')})")
    try:
        page = requests.get(URL, headers=headers)
        soup = BeautifulSoup(page.content, "html.parser")
        
        # Fiyatı çekip temizliyoruz (Virgülleri noktaya çevir vs.)
        price_whole = soup.find("span", class_="a-price-whole").get_text().strip().replace(".", "")
        price_fraction = soup.find("span", class_="a-price-fraction").get_text().strip()
        
        current_price = float(f"{price_whole}.{price_fraction}")
        
        print(f"Güncel Fiyat: {current_price} TL")

        if current_price < HEDEF_FIYAT:
            send_mail(current_price)
        else:
            print("Fiyat henüz düşmedi.")

    except Exception as e:
        print("Veri çekilemedi. Tekrar deneniyor...")

def send_mail(fiyat):
    # Burası ileride gerçek mail gönderme kodu olacak
    print("\n" + "*"*30)
    print(f"ALARM! FİYAT DÜŞTÜ! Şu anki fiyat: {fiyat} TL")
    print("Kullanıcıya e-posta gönderildi (Simülasyon)")
    print("*"*30 + "\n")

# Sonsuz döngü: Her 60 saniyede bir kontrol et
while True:
    check_price()
    time.sleep(60) # 60 saniye bekleclea