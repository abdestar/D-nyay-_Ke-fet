# Dünya'yı Keşfet

BPR201 – İnternet Tabanlı Programlama dersi için hazırlanan, turistik
destinasyonları Flask ve SQLite ile sunan web projesi.

## Gereksinimler

- Python 3
- Flask

Flask'ı kurmak için:

```bash
python -m pip install Flask
```

## Veritabanını oluşturma

Proje kök dizininde aşağıdaki komutu çalıştırın:

```bash
python seed.py
```

Komut, `data/dunya_kesfet.db` veritabanı dosyasını oluşturur, `schema.sql`
şemasını uygular ve başlangıç destinasyonlarını ekler. `baslik` alanı benzersiz
olduğu için komutu tekrar çalıştırmak aynı
kayıtların kopyalarını oluşturmaz.

Uygulamayı başlatmak için:

```bash
python app.py
```

Uygulama açılırken veritabanı dosyası yoksa şema oluşturulur. Örnek kayıtları
yüklemek için `seed.py` komutunu ayrıca çalıştırın.

## Proje yapısı

- `app.py`: Flask sayfa rotaları, veritabanı bağlantısı ve REST API.
- `schema.sql`: SQLite `icerik` tablosunun şeması.
- `seed.py`: Veritabanı oluşturma ve başlangıç verilerini ekleme betiği.
- `data/`: SQLite veritabanı dosyasının konumu.
- `templates/`: Ortak şablon ve dört HTML sayfası.
- `static/`: Sayfa stilleri ve API ile çalışan arayüz JavaScript'i.
- `screenshots/`: Proje ekran görüntülerinin konulacağı klasör.
- `AI_NOTLARI.md`, `TEST_NOTLARI.md`: Yapay zekâ ve test aşamaları için notlar.

Ana Sayfa veritabanındaki destinasyon sayısını gösterir. İçerikler sayfası
destinasyonları `/api/icerikler` üzerinden yükler ve başlığa göre arama sunar.
Ekle sayfası yeni kayıtları aynı API üzerinden SQLite'a kaydeder.

## Sayfalar ve API

- `/`: Ana Sayfa
- `/icerikler`: Destinasyon listesi ve başlık araması
- `/ekle`: Yeni destinasyon ekleme formu
- `/hakkinda`: Proje bilgileri
- `GET /api/icerikler`: Destinasyonları JSON olarak listeler.
- `POST /api/icerikler`: `baslik`, `aciklama` ve `bilgi` alanlarıyla kayıt ekler.
