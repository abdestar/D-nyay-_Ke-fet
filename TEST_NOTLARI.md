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

## Sayfa etkileşimleri

1. Ana Sayfa'daki toplam sayının veritabanı kayıt sayısıyla eşleştiğini kontrol
   edin.
2. İçerikler sayfasındaki kartların API'den yüklendiğini, başlık aramasının
   sonuçları filtrelediğini ve Temizle düğmesinin aramayı sıfırladığını kontrol
   edin.
3. Ekle sayfasından yeni bir destinasyon kaydedin; başarı mesajını ve yeni
   kaydın İçerikler sayfasında görünmesini doğrulayın.
4. Boş başlık veya tekrar eden başlık göndererek formun API hata mesajını
   gösterdiğini kontrol edin.

## REST API istek örnekleri

Sunucu çalışırken tüm içerikleri JSON olarak listeleyin:

```bash
curl http://127.0.0.1:5000/api/icerikler
```

Yeni bir destinasyon ekleyin (başarılı yanıt HTTP 201 döndürür):

```bash
curl -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d '{"baslik":"Örnek Destinasyon","aciklama":"Kısa tanıtım.","bilgi":"Türkiye · Örnek şehir"}'
```

Boş başlığın HTTP 400 döndürdüğünü kontrol edin:

```bash
curl -i -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d '{"baslik":" ","aciklama":"Kısa tanıtım.","bilgi":"Türkiye"}'
```
