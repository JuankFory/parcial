from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ──────────────────────────────────────────
#  BASE DE DATOS FALSA  (lista en memoria)
#  Se reinicia cada vez que reinicias Flask
# ──────────────────────────────────────────
productos = [
    {"id": 1, "nombre": "Cuaderno",   "cantidad": 50, "precio": 3.000, "marca": "Moleskine"},
    {"id": 2, "nombre": "Lapicero",     "cantidad": 30, "precio": 1.500, "marca": "Bic"},
    {"id": 3, "nombre": "Borrador",   "cantidad": 20, "precio": 1.0000, "marca": "Faber-Castell"},
    {"id": 4, "nombre": "Regla",      "cantidad": 15, "precio": 2.000, "marca": "Maped"},
    {"id": 5, "nombre": "Tijeras",    "cantidad": 10, "precio": 5.000, "marca": "Schneider"},
]
siguiente_id = 6


# ── READ ──────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html", productos=productos)


# ── CREATE ────────────────────────────────
@app.route("/agregar", methods=["POST"])
def agregar():
    global siguiente_id
    productos.append({
        "id":       siguiente_id,
        "nombre":   request.form["nombre"],
        "cantidad": int(request.form["cantidad"]),
        "precio":   float(request.form["precio"]),
        "marca":   request.form["marca"],
    })
    siguiente_id += 1
    return redirect(url_for("index"))


# ── UPDATE ────────────────────────────────
@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    for p in productos:
        if p["id"] == id:
            p["nombre"]   = request.form["nombre"]
            p["cantidad"] = int(request.form["cantidad"])
            p["precio"]   = float(request.form["precio"])
    return redirect(url_for("index"))


# ── DELETE ────────────────────────────────
@app.route("/eliminar/<int:id>")
def eliminar(id):
    productos[:] = [p for p in productos if p["id"] != id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
