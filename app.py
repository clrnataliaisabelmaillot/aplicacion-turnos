from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Página principal con formulario
@app.route('/')
def index():
    return '''
        <h1>Reserva tu turno</h1>
        <form action="/reservar" method="post">
            Nombre: <input type="text" name="nombre"><br><br>
            Fecha: <input type="date" name="fecha"><br><br>
            Hora: <input type="time" name="hora"><br><br>
            Motivo: <input type="text" name="motivo"><br><br>
            <input type="submit" value="Solicitar turno">
        </form>
    '''

# Ruta que recibe los datos del formulario
@app.route('/reservar', methods=['POST'])
def reservar():
    nombre = request.form['nombre']
    fecha = request.form['fecha']
    hora = request.form['hora']
    motivo = request.form['motivo']
    return f'''
        <h2>Turno solicitado correctamente</h2>
        <p><b>Nombre:</b> {nombre}</p>
        <p><b>Fecha:</b> {fecha}</p>
        <p><b>Hora:</b> {hora}</p>
        <p><b>Motivo:</b> {motivo}</p>
        <a href="/">Volver</a>
    '''

if __name__ == '__main__':
    app.run(debug=True)

