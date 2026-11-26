from flask import Flask, render_template, request
from calculadora import calcular

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def inicio():
    resultado = error = None
    a = b = ''
    operacion = 'suma'
    if request.method == 'POST':
        a = request.form.get('a', '')
        b = request.form.get('b', '')
        operacion = request.form.get('operacion', '')
        try:
            resultado = calcular(float(a), float(b), operacion)
        except ValueError as exc:
            error = str(exc)
    return render_template('index.html', resultado=resultado, error=error,
                           a=a, b=b, operacion=operacion)

if __name__ == '__main__':
    app.run()
