import psycopg2
import requests
from ics import Calendar
from datetime import datetime

# -----------------------------
# PostgreSQL bağlantı bilgileri
# -----------------------------
DB_HOST = "localhost"
DB_NAME = "resmi_tatiller"
DB_USER = "postgres"
DB_PASS = "123456"

# -----------------------------
# İngilizce → Türkçe tatil eşleştirme
# -----------------------------
HOLIDAY_TRANSLATIONS = {
    "New Year's Day": "Yılbaşı",
    "National Sovereignty and Children's Day": "Ulusal Egemenlik ve Çocuk Bayramı",
    "Labour and Solidarity Day": "Emek ve Dayanışma Günü",

    # 19 Mayıs
    "Youth and Sports Day": "Atatürk'ü Anma, Gençlik ve Spor Bayramı",

    # 15 Temmuz
    "Democracy and National Solidarity Day": "Demokrasi ve Millî Birlik Günü",

    "Victory Day": "Zafer Bayramı",
    "Republic Day": "Cumhuriyet Bayramı"
}


# -----------------------------
# ICS’den tatilleri çekme fonksiyonu
# -----------------------------
def get_holidays(year=2026):
    """
    OfficeHolidays ICS takviminden Türkiye tatillerini çeker.
    İngilizce gelen tatiller Türkçeye çevrilir.
    """
    url = "https://www.officeholidays.com/ics/turkey"

    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        c = Calendar(r.text)
    except Exception as e:
        print("❌ ICS veri çekme hatası:", e)
        return []

    holidays = []
    for e in c.events:
        d = e.begin.date()

        if d.year == year:
            raw_name = e.name.replace("Turkiye: ", "").replace("Holiday", "").strip()
            name = HOLIDAY_TRANSLATIONS.get(raw_name, raw_name)

            holidays.append({
                "date": d,
                "localName": name
            })

    holidays = sorted(holidays, key=lambda x: x["date"])
    return holidays

# -----------------------------
# PostgreSQL bağlantısı
# -----------------------------
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    cursor = conn.cursor()
    print("✅ PostgreSQL bağlantısı başarılı.")
except Exception as e:
    print("❌ Bağlantı hatası:", e)
    exit()

# -----------------------------
# Tablo oluşturma
# -----------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS holidays (
    holiday_date DATE PRIMARY KEY,
    holiday_name TEXT
)
""")
conn.commit()
print("✅ Tablo hazır.")

# -----------------------------
# Tatilleri çek
# -----------------------------
holiday_list = get_holidays(year=2026)
print(f"📦 Toplam {len(holiday_list)} tatil bulundu.")

# -----------------------------
# Eski kayıtları temizle
# -----------------------------
cursor.execute("DELETE FROM holidays")
conn.commit()
print("🧹 Eski kayıtlar temizlendi.")

# -----------------------------
# Tatilleri ekle
# -----------------------------
for h in holiday_list:
    try:
        cursor.execute(
            "INSERT INTO holidays (holiday_date, holiday_name) VALUES (%s, %s)",
            (h["date"], h["localName"])
        )
    except Exception as e:
        print(f"⚠️ Kayıt eklenirken hata: {h['localName']} - {e}")

conn.commit()
print("✅ Tatiller PostgreSQL'e kaydedildi.\n")

# -----------------------------
# Veritabanındaki tatilleri göster
# -----------------------------
cursor.execute("""
SELECT holiday_date, holiday_name
FROM holidays
ORDER BY holiday_date
""")

rows = cursor.fetchall()

print("📋 VERİTABANINDAKİ GÜNCEL LİSTE (2026):")
print("-" * 40)
for r in rows:
    print(f"{r[0]} | {r[1]}")

# -----------------------------
# Bağlantıyı kapat
# -----------------------------
cursor.close()
conn.close()
