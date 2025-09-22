from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tips', methods=['GET', 'POST'])
def tips():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        sugerencia = request.form.get('sugerencia')
        return render_template('tips.html', nombre=nombre, sugerencia=sugerencia)
    return render_template('tips.html')

# Nota: No usar app.run() en producción
