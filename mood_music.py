import webbrowser
import pymongo
import random
import re
import json
import urllib.request
import urllib.parse
from datetime import datetime

uri = "mongodb+srv://fatmazehrags2005_db_user:zehra2005@cluster0.kuaoqtn.mongodb.net/?retryWrites=true&w=majority"
client = pymongo.MongoClient(uri)
db = client["MuzikProjesi"]
collection = db["ZehraninGecmisi"]

# 2. Her mod için YouTube arama anahtar kelimeleri
arama_kelimeleri = {
    "sad": [
        # Türkçe
        "hüzünlü şarkılar", "duygusal türkçe şarkılar", "ağlatan şarkılar",
        "slow türkçe", "ayrılık şarkıları", "hüzünlü pop türkçe",
        "duygusal rap türkçe", "melankoli şarkılar", "Semicenk",
        "Murat Dalkılıç duygusal", "Simge slow", "Sezen Aksu hüzünlü",
        # İngilizce
        "sad songs playlist", "heartbreak songs", "sad pop songs",
        "emotional songs that make you cry", "sad indie songs",
        "broken heart songs", "melancholy music",
        "Billie Eilish sad", "Adele sad songs", "Sam Smith ballads",
        "Lewis Capaldi", "Lana Del Rey sad", "SZA heartbreak"
    ],
    "happy": [
        # Türkçe
        "eğlenceli türkçe şarkılar", "enerjik türkçe pop",
        "türkçe pop hit", "dans müzikleri türkçe", "yaz hit şarkılar",
        "parti müzikleri türkçe", "neşeli şarkılar",
        "Tarkan hit", "Hadise enerjik", "Gulsen pop", "Aleyna Tilki",
        # İngilizce
        "happy songs playlist", "feel good songs", "upbeat pop songs",
        "summer hits playlist", "good vibes music", "party songs",
        "energetic pop songs", "Dua Lipa hits", "Bruno Mars happy",
        "Taylor Swift upbeat", "The Weeknd dance", "Harry Styles pop"
    ]
}

def youtube_ara(mod):
    """YouTube'da moda göre arama yapıp rastgele bir video linki döndürür."""
    anahtar = random.choice(arama_kelimeleri[mod])
    print(f"🔍 YouTube'da aranıyor: \"{anahtar}\"")

    sorgu = urllib.parse.quote(anahtar)
    url = f"https://www.youtube.com/results?search_query={sorgu}"

    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "tr-TR,tr;q=0.9"
    })
    yanit = urllib.request.urlopen(req)
    html = yanit.read().decode("utf-8")

    # YouTube sayfasındaki video ID ve başlıklarını çek
    videolar = re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})".*?"text":"(.*?)"', html)

    # Tekrar eden ID'leri filtrele, benzersiz videoları al
    gorulen = set()
    benzersiz = []
    for vid, baslik in videolar:
        if vid not in gorulen and len(baslik) > 3:
            gorulen.add(vid)
            benzersiz.append((vid, baslik))

    if not benzersiz:
        print("❌ Sonuç bulunamadı, tekrar deneyin.")
        return None, None

    # İlk 15 sonuçtan rastgele birini seç
    video_id, baslik = random.choice(benzersiz[:15])
    link = f"https://www.youtube.com/watch?v={video_id}"
    return link, baslik

def sarki_cal():
    print("\n--- 🎧 Zehra'nın Akıllı Karışık Listesi ---")
    secim = input("Modunu seç (happy / sad): ").lower().strip()

    if secim in arama_kelimeleri:
        link, baslik = youtube_ara(secim)

        if link is None:
            return

        print(f"🎵 Seçilen şarkı: {baslik}")
        print(f"✨ {secim} modunda açılıyor...")

        webbrowser.open(link)

        kayit = {
            "kullanici": "Zehra",
            "mod": secim,
            "sarki": baslik,
            "link": link,
            "tarih": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        }
        collection.insert_one(kayit)
        print("✅ Kayıt MongoDB'ye eklendi. Keyifli dinlemeler!")
    else:
        print("❌ Lütfen 'happy' veya 'sad' yaz.")

if __name__ == "__main__":
    sarki_cal()
