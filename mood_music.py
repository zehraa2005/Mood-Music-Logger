import webbrowser
import pymongo
import random
from datetime import datetime

# 1. MongoDB Bağlantısı
uri = "mongodb+srv://fatmazehrags2005_db_user:zehra2005@cluster0.kuaoqtn.mongodb.net/?retryWrites=true&w=majority"
client = pymongo.MongoClient(uri)
db = client["MuzikProjesi"]
collection = db["ZehraninGecmisi"]

# 2. Senin Özel Listelerin ve Genel "Keşif" Linkleri
# Keşif linkleri, YouTube'un o moddaki devasa "Mix" listeleridir (RD ile başlar)
muzik_havuzu = {
    "sad": [
        "https://www.youtube.com/watch?v=yKNxeF4KMsY", "https://www.youtube.com/watch?v=oadhHk2xs6c",
        "https://www.youtube.com/watch?v=yC83sb4PMLQ", "https://www.youtube.com/watch?v=BksBNbTIoPE",
        "https://www.youtube.com/watch?v=xYsUSIuRhr0", "https://www.youtube.com/watch?v=WiinVuzh4DA",
        "https://www.youtube.com/watch?v=V1Pl8CzNzCw", "https://www.youtube.com/watch?v=uDOoYvxeIzA",
        # Keşif için genel hüzünlü mix linkleri:
        "https://www.youtube.com/watch?v=4fndeDfaWCg&list=RD4fndeDfaWCg", 
        "https://www.youtube.com/watch?v=09R8_2nJtjg&list=RD09R8_2nJtjg"
    ],
    "happy": [
        "https://www.youtube.com/watch?v=m9ezpAUvMC8", "https://www.youtube.com/watch?v=WXBHCQYxwr0",
        "https://www.youtube.com/watch?v=e-ORhEE9VVg", "https://www.youtube.com/watch?v=VuNIsY6JdUw",
        "https://www.youtube.com/watch?v=WA4iX5D9Z64",
        # Keşif için genel mutlu mix linkleri:
        "https://www.youtube.com/watch?v=ZbZSe6N_BXs&list=RDZbZSe6N_BXs",
        "https://www.youtube.com/watch?v=E07s5f76Xis&list=RDE07s5f76Xis"
    ]
}

def sarki_cal():
    print("\n--- 🎧 Zehra'nın Akıllı Karışık Listesi ---")
    secim = input("Modunu seç (happy / sad): ").lower().strip()

    if secim in muzik_havuzu:
        # Senin linklerin ve keşif linklerinin arasından RASTGELE birini seçer
        secilen_link = random.choice(muzik_havuzu[secim])
        
        print(f"✨ Senin için {secim} modunda rastgele bir video direkt açılıyor...")
        
        # Arama sayfası değil, videonun kendisi açılır
        webbrowser.open(secilen_link)

        # 3. MongoDB Kaydı
        kayit = {
            "kullanici": "Zehra",
            "mod": secim,
            "link": secilen_link,
            "tarih": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        }
        collection.insert_one(kayit)
        print("✅ Kayıt MongoDB'ye eklendi. Keyifli dinlemeler!")
    else:
        print("❌ Lütfen 'happy' veya 'sad' yaz.")

if __name__ == "__main__":
    sarki_cal()