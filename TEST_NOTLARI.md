# Test notları

Testler 2026-12-10 tarihinde çalıştırıldı. T1–T4 ve istemci tarafı T9, Node.js
ile sahte DOM/event nesneleri kullanılarak; T5, T7, T8 ve API tarafı T9 ise
geçici SQLite veritabanına bağlı gerçek yerel HTTP sunucusunda çalıştırıldı.
Ekran görüntüsü alınmadı; bu nedenle her testte ekran görüntüsü dosyası
`Yok (alınmadı)` olarak belirtilmiştir.

## Öğretmenin istediği 9 test

| Test | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Durum | Ekran görüntüsü |
|---|---|---|---|---|---|
| **T1** | Arama alanına `muk` yazıldı. | Başlığında `muk` geçen destinasyon gösterilir; test verisinde Pamukkale eşleşir. | Node.js event testi bir kart gösterdi ve başlığı Pamukkale olarak doğruladı. | **Geçti** | Yok (alınmadı) |
| **T2** | `  kAPADOKYA  ` yazıldı. | Baştaki/sondaki boşluklar temizlenir; harf büyüklüğü dikkate alınmadan Kapadokya bulunur. | Bir eşleşme bulundu ve kart başlığı Kapadokya olarak doğrulandı. | **Geçti** | Yok (alınmadı) |
| **T3** | `Atlantis` yazıldı. | Kayıt eşleşmez; boş sonuç mesajı görünür ve sayaç sıfır sonuç gösterir. | Liste boş kaldı ve boş sonuç mesajının görünür olduğu doğrulandı. | **Geçti** | Yok (alınmadı) |
| **T4** | Önce yalnızca üç boşluk yazıldı, sonra Temizle düğmesine basıldı. | Boşluk sorgusu tüm kartları gösterir; Temizle alanı sıfırlar, tüm kartları geri getirir ve yeni API isteği yapmaz. | Beş kart gösterildi; Temizle alanı boşalttı, arama alanına odağı verdi. API yalnızca ilk yüklemede bir kez çağrıldı. | **Geçti** | Yok (alınmadı) |
| **T5** | `/`, `/icerikler`, `/ekle`, `/hakkinda` adreslerine GET isteği ve her sayfanın navigasyon bağlantılarının kontrolü. | Dört sayfa HTTP 200 verir ve menü dört doğru rota bağlantısını içerir. | Gerçek yerel HTTP sunucusunda dört sayfa HTTP 200 verdi; her menüde dört rota bağlantısı doğrulandı. | **Geçti** | Yok (alınmadı) |
| **T6** | 390px genişlikte sayfayı açıp Tab ile bağlantı ve form alanları arasında gezinme. | Yatay taşma olmamalı; klavye odağı görünür ve mantıklı sırada olmalı. | Gerçek tarayıcı bulunmadığından 390px viewport ve Tab testi çalıştırılamadı. CSS'te 560px/760px kırılımları ve `:focus-visible` kuralı statik olarak mevcut; bu, istenen görsel/klavye testinin yerine geçmez. | **Kaldı — test edilemedi** | Yok (alınmadı) |
| **T7** | `T7 Kalıcılık Kontrolü` başlığıyla POST; ardından `/icerikler` sayfasına yeniden GET ve `/api/icerikler` çağrısı. | POST HTTP 201 verir; sayfa yenilendikten sonraki içerik yüklemesinde yeni kayıt veritabanından bulunur. | POST HTTP 201 verdi, sayfa GET HTTP 200 döndürdü ve sonraki API GET yeni başlığı içerdi. Bu HTTP/API testi tarayıcıda kartın çizilmesini ayrıca doğrulamaz. | **Geçti — HTTP/API düzeyi** | Yok (alınmadı) |
| **T8** | `T8 Sunucu Yeniden Başlatma` başlıklı kayıt eklendi; yerel HTTP sunucusu kapatılıp aynı SQLite dosyasıyla yeniden başlatıldı. | Yeni kayıt sunucu yeniden başladıktan sonra da listelenir. | Sunucu gerçekten durdurulup yeniden açıldı; GET API kaydı döndürdü ve SQLite sorgusunda tek kayıt bulundu. | **Geçti** | Yok (alınmadı) |
| **T9** | Form event testinde `baslik` değeri üç boşluk; API testinde `baslik` değeri iki boşluk gönderildi. | İstemci POST isteği göndermemeli; API doğrudan çağrılırsa HTTP 400 ve anlaşılır hata dönmeli. | Node.js testinde POST çağrısı yapılmadı ve uyarı gösterildi. Gerçek HTTP API isteği HTTP 400 ve `hata` alanı döndürdü. | **Geçti** | Yok (alınmadı) |

### T6 için tamamlanmamış doğrulama

Bu çalışma ortamında Chromium, Chrome veya Firefox bulunmadı. 390px genişlikte
gerçek render ve klavyeyle Tab sırası doğrulanmadı. T6'nın geçebilmesi için
tarayıcıda dört sayfanın her birini 390px viewport'ta açıp yatay kaydırma
olmadığını ve odak görünümünü manuel kontrol etmek gerekir. Bu kontrol
yapılmadan test geçti olarak işaretlenmemelidir.

## API istek örnekleri

İçerikleri listele:

```bash
curl http://127.0.0.1:5000/api/icerikler
```

Destinasyon ekle:

```bash
curl -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d '{"baslik":"Örnek Destinasyon","aciklama":"Kısa tanıtım.","bilgi":"Türkiye"}'
```

Boş başlık denemesi:

```bash
curl -i -X POST http://127.0.0.1:5000/api/icerikler \
  -H "Content-Type: application/json" \
  -d '{"baslik":" ","aciklama":"Kısa tanıtım.","bilgi":"Türkiye"}'
```
