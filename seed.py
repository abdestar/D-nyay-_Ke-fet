from pathlib import Path
import sqlite3


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "dunya_kesfet.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

DESTINASYONLAR = [
    (
        "Kapadokya",
        "Peribacaları, yer altı şehirleri ve gün doğumundaki sıcak hava balonlarıyla tanınır.",
        "Türkiye · Nevşehir · Doğa ve tarih",
    ),
    (
        "İstanbul",
        "Tarihi yarımadası, Boğaz manzarası ve farklı dönemlerden kalan yapılarıyla öne çıkar.",
        "Türkiye · Kültür ve tarih",
    ),
    (
        "Pamukkale",
        "Beyaz traverten terasları ve yakınındaki antik Hierapolis kentiyle bilinir.",
        "Türkiye · Denizli · Doğa ve tarih",
    ),
    (
        "Paris",
        "Eyfel Kulesi, Louvre Müzesi ve Seine Nehri kıyılarıyla tanınan Fransa başkentidir.",
        "Fransa · Şehir ve kültür",
    ),
    (
        "Roma",
        "Kolezyum ve Roma Forumu gibi antik yapılarıyla açık hava tarih mirası sunar.",
        "İtalya · Tarih ve mimari",
    ),
]


def seed_database():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        connection.executemany(
            """
            INSERT OR IGNORE INTO icerik (baslik, aciklama, bilgi)
            VALUES (?, ?, ?)
            """,
            DESTINASYONLAR,
        )


if __name__ == "__main__":
    seed_database()
    print(f"Veritabanı hazır: {DATABASE_PATH}")
