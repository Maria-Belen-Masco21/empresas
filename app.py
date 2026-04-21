from flask import Flask, request, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

# ── BASE DE DATOS ──────────────────────────────────────
def get_conn():
    conn = sqlite3.connect("luz.db")
    return conn

def init_db():
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS contactos(
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre   TEXT NOT NULL,
            correo   TEXT NOT NULL,
            telefono TEXT NOT NULL,
            servicio TEXT NOT NULL,
            mensaje  TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()

# ── RUTAS ──────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    if request.method == "POST":
        nombre   = request.form.get("nombre")
        correo   = request.form.get("correo")
        telefono = request.form.get("telefono")
        servicio = request.form.get("servicio")
        mensaje  = request.form.get("mensaje")

        # Guardamos el mensaje en la base de datos
        conn = get_conn()
        conn.execute(
            "INSERT INTO contactos (nombre, correo, telefono, servicio, mensaje) VALUES (?, ?, ?, ?, ?)",
            (nombre, correo, telefono, servicio, mensaje)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("gracias", nombre=nombre))

    return render_template("contacto.html")

@app.route("/gracias")
def gracias():
    nombre = request.args.get("nombre")
    return render_template("gracias.html", nombre=nombre)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)