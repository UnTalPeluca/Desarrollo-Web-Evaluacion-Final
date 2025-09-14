from flask import Flask, render_template, request

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nombre = edad = cantidad = ""
    resultado = False
    precio_unitario = total_sin_descuento = total_con_descuento = descuento = monto_descuento = 0
    
    if request.method == "POST":
        nombre = request.form["nombre"]
        edad = request.form["edad"]
        cantidad = request.form["cantidad"]

        try:
            edad = int(edad)
            cantidad = int(cantidad)
            precio_unitario = 9000
            total_sin_descuento = cantidad * precio_unitario

            if edad < 18:
                descuento = 0
            elif 18 <= edad <= 30:
                descuento = 0.15
            else:
                descuento = 0.25

            total_con_descuento = total_sin_descuento * (1 - descuento)
            monto_descuento = total_sin_descuento * descuento

            resultado = True
        except ValueError:
            resultado = False
    return render_template("ejercicio1.html",
                            nombre=nombre,
                            edad=edad,
                            cantidad=cantidad,
                            resultado=resultado,
                            total_sin_descuento=total_sin_descuento,
                            total_con_descuento=total_con_descuento,
                            monto_descuento=monto_descuento
                            )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = ""
    """
    Decidí usar un diccionario para trabajar con los usuarios
    Así se parece más a una base de datos simple
    """
    print(request.form)

    usuarios = {
        "juan": {"clave": "admin", "rol": "administrador"},
        "pepe": {"clave": "user", "rol": "usuario"}
    }

    if request.method == "POST":
        usuario = request.form["usuario"]
        clave = request.form["clave"]

        if usuario in usuarios and clave == usuarios[usuario]["clave"]:
            rol = usuarios[usuario]["rol"]
            mensaje = f"Bienvenido {rol} {usuario}"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", mensaje=mensaje)

