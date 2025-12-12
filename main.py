from flask import Flask, request , render_template,redirect , send_from_directory ; import sqlite3

app = Flask(__name__)

# pagina principal
@app.route('/')
def home():
    con = sqlite3.connect("registros.db")
    cur = con.cursor()

    cur.execute("SELECT * FROM personas")
    datos = cur.fetchall()

    con.close()
    return render_template("index.html", datos=datos)

@app.route('/añadir_restaurante')
def add_restaurant():
    return render_template('add_restaurant.html')

@app.route("/registrar", methods=["POST"])
def registrar():
    nombre = request.form["nombre"]
    ubicacion = request.form["ubicacion"]
    descripcion = request.form["descripcion"]
    # revisar que no falte nada
    if not nombre or not ubicacion or not descripcion:
        return "faltan datos, revisa el formulario", 400

    # la descripcion tiene que tener mínimo 140 carcteres
    if len(descripcion) < 140:
        return "la descripción es muy corta (mínimo 140 caracteres)", 400

    try:
        # conectar a la base :D
        conexion = sqlite3.connect("registros.db")
        cursor = conexion.cursor()

        # guardar los datos :0
        cursor.execute(
            "insert into personas (nombre, ubicacion, descripcion) values (?, ?, ?)",
            (nombre, ubicacion, descripcion)
        )

        conexion.commit()
        conexion.close()

        return redirect("/")

    except Exception as e:
        print("error al guardar:", e)
        return "hubo un problema guardando los datos", 500
    # (opcional) servir imágenes fuera de /static — aquí servimos el favicon de `image/png`
@app.route('/image/png/<path:filename>')
def image_png(filename):
    return send_from_directory('image/png', filename)
# la pagina del about
@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
