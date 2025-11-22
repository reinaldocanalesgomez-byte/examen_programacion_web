from flask import Flask, render_template, request

app = Flask(__name__)

# se crean los usuarios para el ejercicio numero 2
usuarios = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"}
}



@app.route('/')
def index():
    return render_template('index.html')


# ejercicio 1
@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')


# se registran las variables y valores
@app.route('/calcular_pintura', methods=['POST'])
def calcular_pintura():
    nombre = request.form['nombre']
    edad = int(request.form['edad'])
    cantidad_tarros = int(request.form['cantidad'])

    precio_tarro = 9000
    total_sin_descuento = cantidad_tarros * precio_tarro

    # aca procedemos a realizar el descuento segun la edad
    if edad < 18:
        descuento = 0
    elif edad >= 18 and edad <= 30:
        descuento = 15
    else:  # Mayor a 30
        descuento = 25

    # realizamos la formula para calcular el descuento
    monto_descuento = total_sin_descuento * (descuento / 100)
    total_con_descuento = total_sin_descuento - monto_descuento

    return render_template('ejercicio1.html',
                           mostrar_resultado=True,
                           nombre=nombre,
                           edad=edad,
                           cantidad=cantidad_tarros,
                           total_sin_descuento=total_sin_descuento,
                           descuento=descuento,
                           total_con_descuento=total_con_descuento)


# aca comenzamos con el ejercicio numero 2
@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')



@app.route('/login', methods=['POST'])
def login():
    usuario = request.form['usuario']
    password = request.form['password']

    # con if procedemos a validar los datos
    if usuario in usuarios and usuarios[usuario]['password'] == password:
        rol = usuarios[usuario]['rol']
        mensaje = f"Bienvenido {rol} {usuario}"
        exito = True
    else:
        mensaje = "Usuario o contraseña incorrectos"
        exito = False

    return render_template('ejercicio2.html',
                           mostrar_resultado=True,
                           mensaje=mensaje,
                           exito=exito)


if __name__ == '__main__':
    app.run(debug=True)