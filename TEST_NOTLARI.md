# Test notları

## Temel veritabanı kontrolü

1. Proje kökünde `python seed.py` komutunu çalıştırın.
2. `data/dunya_kesfet.db` dosyasının oluşturulduğunu doğrulayın.
3. `icerik` tablosunda Kapadokya, İstanbul, Pamukkale, Paris ve Roma
   kayıtlarının bulunduğunu doğrulayın.
4. `python seed.py` komutunu tekrar çalıştırın; aynı başlıklar için kopya
   kayıtların oluşmadığını doğrulayın.

## Flask iskelet kontrolü

`python app.py` komutunu çalıştırıp Ana Sayfa, İçerikler, Ekle ve Hakkında
adreslerinin (`/`, `/icerikler`, `/ekle`, `/hakkinda`) açıldığını kontrol edin.
