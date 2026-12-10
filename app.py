from pathlib import Path
import sqlite3

from flask import Flask, render_template


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "data" / "dunya_kesfet.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

app = Flask(__name__)


def ensure_database():
    """Veritabanı dosyasını ve temel şemayı yoksa oluşturur."""
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/icerikler")
def icerikler():
    return render_template("icerikler.html")


@app.route("/ekle")
def ekle():
    return render_template("ekle.html")


@app.route("/hakkinda")
def hakkinda():
    return render_template("hakkinda.html")


ensure_database()


if __name__ == "__main__":
    app.run(debug=True)
