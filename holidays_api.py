from ics import Calendar
import requests
from datetime import date

# İngilizce → Türkçe tatil eşleştirme sözlüğü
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

url = "https://www.officeholidays.com/ics/turkey"
r = requests.get(url)
c = Calendar(r.text)

holidays = []
for e in c.events:
    d = e.begin.date()

    # Tatil adını temizle
    raw_name = e.name.replace("Turkiye: ", "").replace("Holiday", "").strip()

    # İngilizceyse Türkçeye çevir, değilse aynen bırak
    name = HOLIDAY_TRANSLATIONS.get(raw_name, raw_name)

    holidays.append({
        "date": d,
        "localName": name
    })

# Sadece 2026 yılı
holidays_2026 = [h for h in holidays if h["date"].year == 2026]

for h in holidays_2026:
    print(h["date"], "|", h["localName"])
