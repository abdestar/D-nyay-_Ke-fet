const icerikBolumu = document.querySelector("[data-icerikler]");

if (icerikBolumu) {
    const aramaAlani = document.querySelector("#icerik-arama");
    const temizleButonu = document.querySelector("#arama-temizle");
    const liste = document.querySelector("#destinasyon-listesi");
    const sayac = document.querySelector("#sonuc-sayaci");
    const bosSonuc = document.querySelector("#bos-sonuc");
    const hataMesaji = document.querySelector("#icerik-hatasi");
    let destinasyonlar = [];

    function listeyiGoster() {
        const sorgu = aramaAlani.value.trim().toLocaleLowerCase("tr");
        // Arama yalnızca başlıklara uygulanır; açıklama ve bilgi alanları eşleşmeye katılmaz.
        const filtrelenmis = destinasyonlar.filter((destinasyon) =>
            destinasyon.baslik.toLocaleLowerCase("tr").includes(sorgu)
        );

        liste.replaceChildren();
        sayac.textContent = `${filtrelenmis.length} destinasyon gösteriliyor.`;
        bosSonuc.hidden = filtrelenmis.length !== 0;

        filtrelenmis.forEach((destinasyon) => {
            const kart = document.createElement("li");
            kart.className = "destination-card";

            const baslik = document.createElement("h2");
            baslik.textContent = destinasyon.baslik;

            const aciklama = document.createElement("p");
            aciklama.textContent = destinasyon.aciklama;

            const bilgi = document.createElement("p");
            bilgi.className = "destination-info";
            bilgi.textContent = destinasyon.bilgi;

            kart.append(baslik, aciklama, bilgi);
            liste.append(kart);
        });
    }

    // addEventListener, arama yazıldıkça filtrelemeyi ve Temizle tıklanınca listeyi sıfırlamayı sağlar.
    aramaAlani.addEventListener("input", listeyiGoster);
    temizleButonu.addEventListener("click", () => {
        aramaAlani.value = "";
        listeyiGoster();
        aramaAlani.focus();
    });

    fetch("/api/icerikler")
        .then((yanit) => {
            if (!yanit.ok) {
                throw new Error("Destinasyonlar sunucudan alınamadı.");
            }
            return yanit.json();
        })
        .then((veri) => {
            if (!Array.isArray(veri)) {
                throw new Error("Sunucudan beklenmeyen bir yanıt alındı.");
            }
            destinasyonlar = veri;
            listeyiGoster();
        })
        .catch((hata) => {
            sayac.textContent = "";
            hataMesaji.textContent = hata.message;
            hataMesaji.hidden = false;
        });
}

const destinasyonFormu = document.querySelector("#destinasyon-formu");

if (destinasyonFormu) {
    const formMesaji = document.querySelector("#form-mesaji");

    // addEventListener, form gönderimini yakalayıp sayfa yenilemeden API isteği yapmamızı sağlar.
    destinasyonFormu.addEventListener("submit", async (event) => {
        event.preventDefault();
        formMesaji.hidden = true;

        const formVerisi = new FormData(destinasyonFormu);
        const baslik = formVerisi.get("baslik").trim();
        if (!baslik) {
            formMesaji.textContent = "Başlık boş olamaz.";
            formMesaji.dataset.durum = "hata";
            formMesaji.hidden = false;
            return;
        }

        const yeniDestinasyon = {
            baslik,
            aciklama: formVerisi.get("aciklama"),
            bilgi: formVerisi.get("bilgi"),
        };

        try {
            const yanit = await fetch("/api/icerikler", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(yeniDestinasyon),
            });
            const sonuc = await yanit.json();

            if (!yanit.ok) {
                throw new Error(sonuc.hata || "Destinasyon kaydedilemedi.");
            }

            destinasyonFormu.reset();
            formMesaji.textContent = "Destinasyon başarıyla kaydedildi.";
            formMesaji.dataset.durum = "basarili";
            formMesaji.hidden = false;
        } catch (hata) {
            formMesaji.textContent = hata.message || "Sunucuya bağlanılamadı.";
            formMesaji.dataset.durum = "hata";
            formMesaji.hidden = false;
        }
    });
}