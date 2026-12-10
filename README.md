# Dünya'yı Keşfet

BPR201 – İnternet Tabanlı Programlama dersi için hazırlanan Flask ve SQLite
tabanlı turistik destinasyon projesinin temel iskeleti.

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

- `app.py`: Flask uygulaması ve temel sayfa rotaları.
- `schema.sql`: SQLite `icerik` tablosunun şeması.
- `seed.py`: Veritabanı oluşturma ve başlangıç verilerini ekleme betiği.
- `data/`: SQLite veritabanı dosyasının konumu.
- `templates/`: Ortak şablon ve dört sayfanın başlangıç HTML dosyaları.
- `static/`: Temel CSS ve JavaScript dosyaları.
- `screenshots/`: Proje ekran görüntülerinin konulacağı klasör.
- `AI_NOTLARI.md`, `TEST_NOTLARI.md`: Yapay zekâ ve test aşamaları için notlar.

Sayfa ve API işlevleri sonraki geliştirme aşamalarında eklenecektir.
