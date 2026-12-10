# Dünya'yı Keşfet

BPR201 – İnternet Tabanlı Programlama dersi için geliştirilen turistik
destinasyon keşif platformu. Uygulama, Türkiye'deki ve dünyadaki destinasyonları
SQLite veritabanında saklar; ziyaretçiler içerikleri arayabilir ve yeni
destinasyon ekleyebilir.

## Projenin amacı ve hedef kitlesi

Amaç, turistik yerleri tek bir web sitesinde tanıtmak ve ziyaretçilerin
destinasyonları başlığa göre bulup yeni yerler paylaşabilmesini sağlamaktır.
Hedef kitle; seyahat etmeyi, yeni şehirleri ve farklı kültürleri keşfetmeyi
seven kişilerdir.

## Kullanılan teknolojiler

- HTML ve Jinja2 şablonları
- CSS
- JavaScript (tarayıcı tarafında arama ve form gönderimi)
- Python ve Flask
- SQLite

Yapay zekâ bu geliştirme sürecinde yardımcı araç olarak kullanılmıştır. Uygulama
çalışırken bağlandığı bir yapay zekâ API'si veya otomatik içerik üretme özelliği
yoktur.

## Dosya yapısı

```text
.
├── AI_NOTLARI.md
├── README.md
├── TEST_NOTLARI.md
├── app.py
├── data/
│   ├── .gitkeep
│   └── dunya_kesfet.db
├── schema.sql
├── seed.py
├── screenshots/
│   ├── .gitkeep
│   ├── T6-390px-ana-sayfa.png
│   ├── T6-390px-ekle.png
│   ├── T6-390px-hakkinda.png
│   └── T6-390px-icerikler.png
├── static/
│   ├── images/
│   │   └── travel-illustration.svg
│   ├── script.js
│   └── style.css
└── templates/
    ├── base.html
    ├── ekle.html
    ├── hakkinda.html
    ├── icerikler.html
    └── index.html
```

`app.py` Flask sayfa rotalarını ve REST API'yi çalıştırır. `schema.sql`
`icerik` tablosunu tanımlar; `seed.py` başlangıç destinasyonlarını tekrar
çalıştırıldığında kopya oluşturmayacak şekilde ekler. SQLite dosyası
`data/dunya_kesfet.db` konumundadır. `templates/` Jinja2 sayfalarını,
`static/` CSS, JavaScript ve görsel dosyalarını içerir.

## Kurulum

Python 3 kurulu olmalıdır. Proje kök dizininde sanal ortam oluşturup Flask'ı
kurun:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
python -m pip install Flask
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install Flask
```

## Veritabanını oluşturma

```bash
python seed.py
```

Komut `data/dunya_kesfet.db` dosyası yoksa oluşturur, `schema.sql` dosyasını
uygular ve Kapadokya, İstanbul, Pamukkale, Paris ve Roma kayıtlarını ekler.
`baslik` sütunu benzersizdir ve seed işlemi `INSERT OR IGNORE` kullandığından
komut tekrar çalıştırıldığında aynı başlıklar çoğalmaz. Uygulama da başlarken
veritabanı dosyası yoksa tablo şemasını oluşturur.

## Çalıştırma

Proje kök dizininde:

```bash
python app.py
```

Geliştirme sunucusu varsayılan olarak `http://127.0.0.1:5000` adresinde açılır.
Durdurmak için terminalde `Ctrl+C` kullanın.

## Sayfalar ve API adresleri

| Adres | Yöntem | Açıklama |
|---|---|---|
| `/` | GET | Ana Sayfa; veritabanındaki destinasyon sayısını gösterir. |
| `/icerikler` | GET | İçerikler sayfası; listeyi tarayıcıda API'den yükler. |
| `/ekle` | GET | Yeni destinasyon formu. |
| `/hakkinda` | GET | Proje hakkında bilgiler. |
| `/api/icerikler` | GET | Bütün destinasyonları JSON olarak döndürür. |
| `/api/icerikler` | POST | `baslik`, `aciklama`, `bilgi` alanlarıyla kayıt ekler; başarıda HTTP 201 döndürür. |

Örnek POST isteği:

```bash
curl -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d '{"baslik":"Örnek Yer","aciklama":"Kısa tanıtım.","bilgi":"Türkiye"}'
```

Boş başlık için API HTTP 400, daha önce kullanılmış başlık için HTTP 409
döndürür. Ayrıntılı test adımları ve gerçekleşen sonuçlar
[TEST_NOTLARI.md](./TEST_NOTLARI.md) dosyasındadır. Kullanılan promptlar ve
kod açıklamaları [AI_NOTLARI.md](./AI_NOTLARI.md) dosyasındadır.

## GitHub repository

[https://github.com/abdestar/D-nyay-_Ke-fet](https://github.com/abdestar/D-nyay-_Ke-fet)
