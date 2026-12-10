# Test notları

Testler 2026-12-10 tarihinde çalıştırıldı. Arayüz testleri Playwright ile gerçek
Chromium tarayıcısında; T7 ve T8 yalıtılmış geçici SQLite veritabanlarında
çalıştırıldı. T1–T4 ve T9 ayrıca Node.js event testleriyle, API ve rota
kontrolleri yerel HTTP sunucusuyla doğrulandı. T6'nın dört mobil ekran
görüntüsü `screenshots/` klasörüne kaydedildi; diğer testler için ekran
görüntüsü alınmadı.

## Öğretmenin istediği 9 test

| Test | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Durum | Ekran görüntüsü |
|---|---|---|---|---|---|
| **T1** | İçerikler sayfasında `muk` yazıldı. | Başlığında `muk` geçen destinasyon gösterilir; test verisinde Pamukkale eşleşir. | Chromium ve Node.js testinde yalnız Pamukkale kartı gösterildi. | **Geçti** | Yok (alınmadı) |
| **T2** | `  kAPADOKYA  ` yazıldı. | Baştaki/sondaki boşluklar temizlenir; harf büyüklüğü dikkate alınmadan Kapadokya bulunur. | Chromium testi bir eşleşme buldu ve kart başlığı Kapadokya oldu. | **Geçti** | Yok (alınmadı) |
| **T3** | `Atlantis` yazıldı. | Kayıt eşleşmez; boş sonuç mesajı görünür ve sayaç sıfır sonuç gösterir. | Chromium testi kart göstermedi, boş sonuç mesajını gösterdi ve sayaç 0 bildirdi. | **Geçti** | Yok (alınmadı) |
| **T4** | Önce yalnızca üç boşluk yazıldı, sonra Temizle düğmesine basıldı. | Boşluk sorgusu tüm kartları gösterir; Temizle alanı sıfırlar, tüm kartları geri getirir ve yeni API isteği yapmaz. | Chromium testi beş kart gösterdi; Temizle alanı boşalttı, odağı aramaya verdi. Arama/temizleme sırasında ek GET olmadı. | **Geçti** | Yok (alınmadı) |
| **T5** | `/`, `/icerikler`, `/ekle`, `/hakkinda` sayfalarını açıp navigasyon bağlantılarını kontrol etme. | Dört sayfa çalışır ve menü dört doğru rota bağlantısını içerir. | Dört rota HTTP 200 verdi; Chromium testi her menüde doğru dört bağlantıyı buldu. | **Geçti** | Yok (alınmadı) |
| **T6** | Dört sayfayı 390px genişlikte açıp Tab ile gezinme. | Yatay taşma olmamalı; klavye odağı görünür ve mantıklı sırada olmalı. | Chromium'da dört sayfanın `document` ve `body` genişlikleri 390px'i aşmadı. Tab sırası skip link, logo ve dört menü bağlantısından geçti; Ekle sayfasında başlık alanının 3px görünür focus stili doğrulandı. 1440px masaüstünde de dört sayfada taşma görülmedi. | **Geçti** | [T6 Ana Sayfa](./screenshots/T6-390px-ana-sayfa.png), [T6 İçerikler](./screenshots/T6-390px-icerikler.png), [T6 Ekle](./screenshots/T6-390px-ekle.png), [T6 Hakkında](./screenshots/T6-390px-hakkinda.png) |
| **T7** | Ekle formundan `Tarayıcı T7 Kalıcılık` başlığını gönderme; İçerikler sayfasına geçip yeniden yükleme. | POST HTTP 201 verir; yeni kayıt yenilemeden sonra veritabanından yüklenir ve görünür. | Chromium formu sayfayı yenilemeden HTTP 201 aldı. İçerikler sayfasına geçildi ve tam sayfa yenilemesinden sonra kart tekrar API/SQLite üzerinden göründü; ayrı SQLite sorgusu da kaydı doğruladı. | **Geçti** | Yok (alınmadı) |
| **T8** | `T8 Sunucu Yeniden Başlatma` başlıklı kayıt ekleme; HTTP sunucusunu durdurup aynı SQLite dosyasıyla yeniden başlatma. | Yeni kayıt sunucu yeniden başladıktan sonra da listelenir. | Yerel sunucu durdurulup aynı test veritabanıyla yeniden başlatıldı; GET API kaydı döndürdü ve SQLite sorgusunda tek kayıt bulundu. | **Geçti** | Yok (alınmadı) |
| **T9** | Ekle formunda başlığa üç boşluk yazıp Kaydet'e basma; API'ye de iki boşlukla POST gönderme. | İstemci POST isteği göndermemeli; API doğrudan çağrılırsa HTTP 400 ve anlaşılır hata dönmeli. | Chromium'da form hata mesajını gösterdi ve POST oluşmadı. API doğrudan çağrıldığında HTTP 400 ve `hata` alanı döndü. | **Geçti** | Yok (alınmadı) |

### T6 doğrulama ayrıntısı

Test Playwright 1.65.2 ve Chromium headless ile çalıştırıldı. Her sayfada
`document.documentElement.scrollWidth` ve `document.body.scrollWidth` 390px
veya daha az çıktı. Tab sırası dört sayfada da skip link ve tüm navigasyon
bağlantılarını dolaştı; form başlığında odak stili kontrol edildi. Görseller
test ekranında saklanmak üzere `screenshots/` altına kaydedildi.

## Diğer şartname kontrolleri

- **Destinasyon verileri:** `data/dunya_kesfet.db` içinde beş kayıt bulundu:
  Kapadokya, İstanbul, Pamukkale, Paris ve Roma. İçerikler sayfası GET API'den
  beş kart yükledi.
- **GET API:** `GET /api/icerikler` JSON listesi döndürdü; tarayıcıda
  destinasyon kartları bu yanıttan oluşturuldu.
- **POST API ve boş başlık:** Yeni kayıt HTTP 201 ile eklendi; whitespace
  başlık istemcide durduruldu ve API doğrudan çağrıldığında HTTP 400 döndürdü.
- **Kalıcılık:** T7'de form kaydı tam sayfa yenilemesinden sonra göründü; T8'de
  sunucu yeniden başlatıldıktan sonra da kayıtta kaldı.
- **Ortak şablon ve dokümantasyon:** Dört sayfanın her birinde `base.html`
  navigasyonu doğrulandı. README, AI notları ve bu test notları kontrol edildi.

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
