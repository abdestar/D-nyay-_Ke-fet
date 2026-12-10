# Yapay zekâ kullanım notları

Bu proje geliştirilirken kodlama ve dokümantasyon desteği için Copilot SDK in
VS Code kullanıldı. Aşağıda proje geliştirme aşamalarında kullanıcı tarafından
verilen altı gerçek promptun tam metni, her aşamadaki yanıtın özeti ve
uygulama kararı bulunur. Promptların yazımı kısaltılmamış veya yeniden
özetlenmemiştir.

Bu notlar bir yapay zekâ API entegrasyonu olduğu anlamına gelmez. Projenin
çalışma zamanı herhangi bir yapay zekâ servisine istek göndermez.

## P1 — Proje planı ve gereksinim analizi

- **Tarih:** 2026-12-10
- **Kullanılan yapay zekâ aracı:** Copilot SDK in VS Code
- **Amaç:** Proje şartlarını inceleyip kod yazmadan dosya yapısı, sayfalar,
  veritabanı/API mimarisi ve aşamaları planlamak.
- **Alınan yanıtın özeti:** Depoda yalnız README bulunduğu tespit edildi; dört
  sayfa, SQLite ve API için bir plan, örnek destinasyonlar ve geliştirme
  aşamaları önerildi.
- **Karar:** Değiştirildi ve geliştirildi.
- **Gerekçe:** İlk plan başlangıç noktası oldu; sonraki prompt öğretmenin
  istediği kesin dosya adlarını ve yapısını ayrıca belirledi.

<details>
<summary>Promptun tam metni</summary>

```text
Sen deneyimli bir Full-Stack Web Developer ve yazılım eğitmenisin.

BPR201 – İnternet Tabanlı Programlama dersi için "Dünya'yı Keşfet" adlı yapay zekâ destekli, dinamik bir kişisel web sitesi projesi geliştireceğiz.

Projenin amacı:
Türkiye'deki ve dünyadaki turistik yerleri tanıtan, ziyaretçilerin destinasyonları inceleyebildiği, başlığa göre arama yapabildiği ve yeni destinasyon ekleyebildiği bir web sitesi oluşturmak.

Hedef kitle:
Seyahat etmeyi seven, yeni şehirler ve turistik yerler keşfetmek isteyen kişiler.

Teknolojiler:

- HTML
- CSS
- JavaScript
- Python
- Flask
- SQLite
Görevin:

1. Önce mevcut GitHub Codespaces projesini incele.
2. Öğretmenin proje şartlarına uygun bir geliştirme planı hazırla.
3. Gerekli klasör ve dosya yapısını belirle.
4. Dört sayfanın görevlerini açıkla: Ana Sayfa, İçerikler, Ekle, Hakkında.
5. SQLite veritabanı ve Flask API mimarisini planla.
6. En az 5 örnek turistik destinasyon belirle.
7. Projenin geliştirme aşamalarını sırala.
Önemli kurallar:

- Henüz kod yazma.
- Mevcut dosyaları silme veya değiştirme.
- Gereksinimleri eksiksiz analiz et.
- Sonraki aşamalarda bu plana bağlı kal.
- Açıklamaları Türkçe yap.
```

</details>

## P2 — Temel dosyalar ve SQLite veritabanı

- **Tarih:** 2026-12-10
- **Kullanılan yapay zekâ aracı:** Copilot SDK in VS Code
- **Amaç:** Öğretmenin verdiği yapıyla temel Flask dosyalarını, veritabanı
  şemasını ve yinelenmeyen başlangıç kayıtlarını oluşturmak.
- **Alınan yanıtın özeti:** İstenen dosyalar, dört başlangıç şablonu,
  `schema.sql`, idempotent `seed.py`, SQLite dosyası, notlar ve README
  oluşturuldu; beş destinasyon iki seed çalıştırmasında da kopyalanmadı.
- **Karar:** Kabul edildi ve uygulama sürdürüldü.
- **Gerekçe:** Sonraki API ve arayüz aşamaları bu SQLite şemasını ve dosya
  yapısını temel aldı.

<details>
<summary>Promptun tam metni</summary>

```text
Şimdi Dünya'yı Keşfet projesinin temel dosya yapısını ve SQLite veritabanını oluştur.

Öğretmenin istediği dosya yapısına uygun çalış:

app.py
schema.sql
seed.py
data/
templates/
base.html
index.html
icerikler.html
ekle.html
hakkinda.html
static/
style.css
script.js
screenshots/
README.md
AI_NOTLARI.md
TEST_NOTLARI.md

Görevler:

1. Flask projesi için gerekli temel dosyaları oluştur.
2. SQLite veritabanını hazırla.
3. icerik tablosunu oluştur:

- id
- baslik
- aciklama
- bilgi
- olusturma
4. seed.py dosyasıyla en az 5 gerçek ve farklı turistik destinasyon ekle.
5. Örnek destinasyonlar:

- Kapadokya
- İstanbul
- Pamukkale
- Paris
- Roma
6. Her destinasyon için başlık, açıklama ve ülke veya kategori bilgisi ekle.
7. Veritabanı yoksa oluşturulmasını sağla.
8. seed.py tekrar çalıştırıldığında gereksiz kopya kayıtlar oluşmasını engelle.
9. README.md dosyasına kurulum ve veritabanı oluşturma adımlarını yaz.
Önemli:

- Kodları düzenli ve anlaşılır yaz.
- Verileri HTML içine sabit olarak yerleştirme.
- SQLite kullan.
- Mevcut dosyaları gereksiz yere silme.
- Oluşturduğun dosyaları ve görevlerini Türkçe açıkla.
- Henüz sonraki aşamaların işlevlerini geliştirme.
```

</details>

## P3 — Flask backend ve REST API

- **Tarih:** 2026-12-10
- **Kullanılan yapay zekâ aracı:** Copilot SDK in VS Code
- **Amaç:** SQLite'a güvenli erişen Flask sayfa rotaları ile listeleme ve kayıt
  API'sini kurmak.
- **Alınan yanıtın özeti:** `GET` ve `POST /api/icerikler`, girdi
  doğrulamaları, HTTP durumları, JSON hata yanıtları ve bağlantı kapatma
  eklendi; API ve sayfa testleri çalıştırıldı.
- **Karar:** Kabul edildi ve kullanıldı.
- **Gerekçe:** Sonraki sayfa ve JavaScript işleri bu API adreslerini ve JSON
  alanlarını kullandı; `schema.sql` ve `seed.py` değiştirilmedi.

<details>
<summary>Promptun tam metni</summary>

```text
Şimdi Dünya'yı Keşfet projesinin Flask backend ve REST API işlemlerini tamamla.

Görevler:

1. app.py dosyasını geliştir.
2. Flask uygulamasını oluştur.
3. SQLite veritabanına güvenli ve doğru şekilde bağlan.
4. GET /api/icerikler endpointini oluştur.

- Veritabanındaki bütün destinasyonları JSON olarak döndürsün.
5. POST /api/icerikler endpointini oluştur.

- Yeni destinasyon eklesin.
- baslik, aciklama ve bilgi alanlarını alsın.
- Başlık boşsa HTTP 400 hatası döndürsün.
- Başarılı kayıtta HTTP 201 döndürsün.
6. Veritabanı bağlantılarını doğru şekilde kapat.
7. Hata mesajlarını anlaşılır şekilde döndür.
8. Ana sayfa ve diğer HTML sayfaları için Flask route yapılarını hazırla.
9. Veritabanı kayıtlarının sunucu yeniden başlatıldığında korunmasını sağla.
10. API işlemlerini test et.
Önemli:

- Veriler SQLite üzerinden gelsin.
- HTML içine örnek kartları sabit yazma.
- Kodları küçük ve anlaşılır fonksiyonlara ayır.
- Mevcut schema.sql ve seed.py dosyalarını bozma.
- Tamamlanan işlemleri Türkçe açıkla.
- Test için örnek istekler göster.
```

</details>

## P4 — Dört HTML sayfası ve API arayüzü

- **Tarih:** 2026-12-10
- **Kullanılan yapay zekâ aracı:** Copilot SDK in VS Code
- **Amaç:** Ana Sayfa, İçerikler, Ekle ve Hakkında sayfalarını Jinja2 ile
  hazırlamak; arama ve ekleme arayüzlerini API'ye bağlamak.
- **Alınan yanıtın özeti:** Ortak şablon, dört sayfa, içerik alanları, form,
  arama elemanları ve ilk JavaScript API bağlantısı oluşturuldu. Ana sayfa
  sayacı SQLite'tan alındı.
- **Karar:** Kabul edildi ve sonraki JavaScript promptuyla ayrıntılandırıldı.
- **Gerekçe:** Sayfa iskeletleri korundu; arama ve form davranışları sonraki
  aşamada daha kesin şartlara göre test edilip geliştirildi.

<details>
<summary>Promptun tam metni</summary>

```text
Şimdi Dünya'yı Keşfet web sitesinin dört HTML sayfasını oluştur.

Sayfalar:

1. Ana Sayfa (index.html)

- Site adı: Dünya'yı Keşfet.
- Kısa tanıtım metni.
- Hedef kitle.
- Veritabanındaki toplam destinasyon sayısı.
- İçerikler sayfasına yönlendiren bağlantı.

1. İçerikler (icerikler.html)

- Destinasyonlar kart şeklinde gösterilsin.
- Her kartta başlık, açıklama ve ülke/kategori bilgisi olsun.
- Kartlar Flask API üzerinden yüklensin.
- Arama alanı ve sonuç sayacı bulunsun.
- Boş sonuç mesajı ve Temizle butonu bulunsun.

1. Ekle (ekle.html)

- Başlık alanı.
- Açıklama alanı.
- Ülke veya kategori bilgisi alanı.
- Kaydet butonu.
- Başarılı veya hatalı işlem mesajı.

1. Hakkında (hakkinda.html)

- Projenin amacı.
- Konunun seçilme nedeni.
- Ziyaretçilere nasıl yardımcı olduğu.
Tasarım ve yapı:

- Bütün sayfalarda aynı navigasyon menüsü kullanılsın.
- Menü bağlantıları doğru sayfalara yönlensin.
- base.html ortak şablon olarak kullanılsın.
- Flask template yapısı (Jinja2) kullanılsın.
- HTML semantik etiketlerle yazılsın.
- Formlarda label kullanılsın.
Önemli:

- Destinasyon verileri SQLite ve API üzerinden alınsın.
- Sayfaları birbirinden bağımsız ve düzenli oluştur.
- Henüz CSS tasarımını ayrıntılı geliştirme.
- Türkçe açıklama yap.
```

</details>

## P5 — JavaScript arama ve form işlemleri

- **Tarih:** 2026-12-10
- **Kullanılan yapay zekâ aracı:** Copilot SDK in VS Code
- **Amaç:** Arama davranışlarını ve sayfa yenilemeden form gönderimini
  tamamlamak; boş başlık ve XSS riskini ele almak.
- **Alınan yanıtın özeti:** `static/script.js` API'den listeyi bir kez yükledi,
  başlık filtresi, sayaç, boş sonuç ve temizleme davranışlarını yönetti; form
  `POST` isteği ve hata/başarı mesajları eklendi. DOM çıktısı `textContent`
  kullandı.
- **Karar:** Kabul edildi; testlerle doğrulanıp kullanıldı.
- **Gerekçe:** Node.js kontrollü DOM testleri tek GET, arama, temizleme,
  boş başlık, başarı ve hata durumlarını doğruladı.

<details>
<summary>Promptun tam metni</summary>

```text
Şimdi Dünya'yı Keşfet projesinin JavaScript işlevlerini tamamla.

Özellikle İçerikler sayfasındaki arama sistemi ve Ekle sayfasındaki form işlemlerini geliştir.

ARAMA SİSTEMİ:

1. Sayfa açıldığında destinasyonları GET /api/icerikler üzerinden yalnızca bir kez yükle.
2. Arama yalnızca kart başlıklarında çalışsın.
3. Kullanıcı yazdıkça sonuçları anında filtrele.
4. Büyük/küçük harf duyarsız arama yap.
5. Arama metninin başındaki ve sonundaki boşlukları trim() ile temizle.
6. Sonuç sayacını doğru güncelle.
7. Sonuç yoksa anlaşılır boş sonuç mesajı göster.
8. Temizle butonu arama kutusunu boşaltsın ve bütün kartları geri getirsin.
9. Yalnızca boşluk girildiğinde bütün kartlar gösterilsin.
EKLE FORMU:

1. Form gönderildiğinde POST /api/icerikler isteği gönder.
2. Başlık boşsa kayıt oluşturma.
3. Flask tarafından döndürülen hata mesajını göster.
4. Başarılı kayıt sonrası kullanıcıya bilgi ver.
5. Yeni kayıt veritabanında saklansın.
6. Sayfa yenilendiğinde yeni kayıt görünmeye devam etsin.
7. Gereksiz sayfa yenilemelerinden kaçın.
Önemli:

- JavaScript kodları static/script.js dosyasında bulunsun.
- Kodları event listener kullanarak yaz.
- addEventListener kullanımını yorum satırlarıyla açıkla.
- Arama koşulunu yorum satırlarıyla açıkla.
- XSS riskine karşı kullanıcı verilerini güvenli şekilde ekrana yazdır.
- Mevcut Flask API yapısını bozma.
- Tüm işlevleri test et ve Türkçe açıkla.
```

</details>

## P6 — Profesyonel CSS ve responsive tasarım

- **Tarih:** 2026-12-10
- **Kullanılan yapay zekâ aracı:** Copilot SDK in VS Code
- **Amaç:** Dört sayfaya ortak görsel dil, mobil düzen, erişilebilir odak
  stilleri, kart ve form tasarımı eklemek.
- **Alınan yanıtın özeti:** Renk değişkenleri, sticky navigasyon, hero,
  kart/form stilleri, responsive kurallar, `:focus-visible`, reduced-motion
  desteği ve yerel SVG hero görseli eklendi.
- **Karar:** Uygulandı; gerçek tarayıcı görsel kontrolü tamamlanmadı.
- **Gerekçe:** CSS ve SVG sözdizimi ile şablonlar doğrulandı; ortamda
  Chromium/Chrome/Firefox bulunmadığından gerçek 390px/Tab kontrolü
  ilk aşamada yapılamadı. Sonraki kapsamlı kontrolde geçici Chromium
  kurulumu yapıldı; 390px/Tab testi tamamlandı, mobil arama yüksekliği sorunu
  düzeltildi ve ekran görüntüleri TEST_NOTLARI.md içinde listelendi.

<details>
<summary>Promptun tam metni</summary>

```text
Şimdi Dünya'yı Keşfet projesinin profesyonel CSS tasarımını oluştur.

Tasarım konsepti:
Modern, şık, ferah ve profesyonel bir seyahat keşif platformu.

Renk paleti:

- Lacivert
- Turkuaz
- Beyaz
- Açık gri
- Hafif mavi tonları
Görevler:

1. Tüm sayfalar için ortak ve tutarlı bir tasarım oluştur.
2. style.css dosyasını düzenle.
3. Modern navigasyon menüsü tasarla.
4. Ana sayfa için büyük bir hero alanı oluştur.
5. Turistik destinasyon kartlarını modern tasarla.
6. Kartlara hover efektleri ekle.
7. Arama kutusunu ve Temizle butonunu güzelleştir.
8. Ekle formunu profesyonel şekilde tasarla.
9. Hakkında sayfasını düzenle.
10. Mobil cihazlarda düzgün görüntülenmesini sağla.
11. 390px ekran genişliğinde yatay taşma olmasın.
12. Form alanlarında görünür focus stilleri kullan.
13. Yazı tipleri, boşluklar ve renkler bütün sayfalarda tutarlı olsun.
14. Görseller için uygun boyutlandırma ve responsive davranış uygula.
15. Görsel yüklenmezse alternatif metin veya fallback kullan.
Önemli:

- Bütün CSS kodları static/style.css dosyasında olsun.
- HTML içine gereksiz inline CSS yazma.
- Görsellerin alt metinlerini ekle.
- Klavye ile erişilebilirliği koru.
- Tasarımı masaüstü ve mobilde test et.
- Mevcut JavaScript ve Flask işlevlerini bozma.
```

</details>

## Kod açıklamaları

### `static/script.js` içindeki event listener

`destinasyonFormu.addEventListener("submit", ...)`, kullanıcı Kaydet
düğmesine bastığında formun normal sayfa yenilemesini durdurur. Sonra formdaki
başlık, açıklama ve bilgi alanlarını alıp Flask API'ye POST isteği gönderir.
Yanıta göre başarı veya hata mesajını aynı sayfada gösterir.

### Arama filtreleme koşulu

Arama kutusundaki metin önce `trim()` ile başındaki ve sonundaki boşluklardan
temizlenir, sonra Türkçe kurallarına göre küçük harfe çevrilir. Her destinasyonun
`baslik` değeri de aynı biçime dönüştürülür. `includes(sorgu)`, arama metninin
başlığın içinde geçip geçmediğini kontrol eder; açıklama ve ülke/kategori
alanlarına bakmaz. Sorgu boşsa her başlık boş metni içerdiğinden tüm kartlar
gösterilir.
