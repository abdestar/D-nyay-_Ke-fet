from contextlib import contextmanager
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, render_template, request


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "dunya_kesfet.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

app = Flask(__name__)


@contextmanager
def get_db_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def ensure_database():
    """Veritabanı dosyasını ve temel şemayı yoksa oluşturur."""
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_db_connection() as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))


@app.route("/")
def index():
    with get_db_connection() as connection:
        destinasyon_sayisi = connection.execute(
            "SELECT COUNT(*) FROM icerik"
        ).fetchone()[0]
    return render_template(
        "index.html", destinasyon_sayisi=destinasyon_sayisi
    )


@app.route("/icerikler")
def icerikler():
    return render_template("icerikler.html")


@app.route("/ekle")
def ekle():
    return render_template("ekle.html")


@app.route("/hakkinda")
def hakkinda():
    return render_template("hakkinda.html")


@app.route("/api/icerikler", methods=["GET"])
def api_icerikleri_listele():
    try:
        with get_db_connection() as connection:
            rows = connection.execute(
                """
                SELECT id, baslik, aciklama, bilgi, olusturma
                FROM icerik
                ORDER BY id
                """
            ).fetchall()
        return jsonify([dict(row) for row in rows])
    except sqlite3.Error:
        app.logger.exception("İçerikler veritabanından okunamadı.")
        return jsonify({"hata": "İçerikler alınırken veritabanı hatası oluştu."}), 500


@app.route("/api/icerikler", methods=["POST"])
def api_icerik_ekle():
    if not request.is_json:
        return jsonify({"hata": "İstek JSON biçiminde olmalıdır."}), 400

    veri = request.get_json(silent=True)
    if not isinstance(veri, dict):
        return jsonify({"hata": "Geçerli bir JSON nesnesi gönderilmelidir."}), 400

    baslik = veri.get("baslik")
    if not isinstance(baslik, str) or not baslik.strip():
        return jsonify({"hata": "baslik alanı boş olamaz."}), 400

    eksik_alanlar = [
        alan for alan in ("aciklama", "bilgi") if alan not in veri
    ]
    if eksik_alanlar:
        return jsonify(
            {"hata": f"Eksik alanlar: {', '.join(eksik_alanlar)}."}
        ), 400

    aciklama = veri["aciklama"]
    bilgi = veri["bilgi"]
    if not isinstance(aciklama, str) or not isinstance(bilgi, str):
        return jsonify(
            {"hata": "aciklama ve bilgi alanları metin olmalıdır."}
        ), 400

    try:
        with get_db_connection() as connection:
            cursor = connection.execute(
                """
                INSERT INTO icerik (baslik, aciklama, bilgi)
                VALUES (?, ?, ?)
                """,
                (baslik.strip(), aciklama.strip(), bilgi.strip()),
            )
            yeni_icerik = connection.execute(
                """
                SELECT id, baslik, aciklama, bilgi, olusturma
                FROM icerik
                WHERE id = ?
                """,
                (cursor.lastrowid,),
            ).fetchone()
        return jsonify(dict(yeni_icerik)), 201
    except sqlite3.IntegrityError as error:
        if "UNIQUE constraint failed: icerik.baslik" in str(error):
            return jsonify({"hata": "Bu başlıkta bir içerik zaten mevcut."}), 409
        app.logger.exception("İçerik kaydedilirken veri bütünlüğü hatası oluştu.")
        return jsonify({"hata": "İçerik kaydedilemedi."}), 500
    except sqlite3.Error:
        app.logger.exception("İçerik veritabanına kaydedilemedi.")
        return jsonify({"hata": "İçerik kaydedilirken veritabanı hatası oluştu."}), 500


ensure_database()


if __name__ == "__main__":
    app.run(debug=True)
