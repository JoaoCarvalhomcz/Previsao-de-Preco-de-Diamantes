from flask import Flask, render_template, request
import model.model as m

# Inicializa a aplicação Flask
app = Flask(__name__)

# Lista de atributos esperados pelo modelo (nomes mantidos conforme o dataset diamonds.csv)
features = [
    'cut', 'color', 'clarity', 'carat_weight', 'cut_quality', 'lab',
    'symmetry', 'polish', 'eye_clean', 'culet_size', 'culet_condition',
    'depth_percent', 'table_percent', 'meas_length', 'meas_width', 'meas_depth',
    'girdle_min', 'girdle_max', 'fluor_color', 'fluor_intensity',
    'fancy_color_dominant_color', 'fancy_color_secondary_color',
    'fancy_color_overtone', 'fancy_color_intensity'
]


@app.route("/", methods=["GET", "POST"])
def inicio():
    """Rota principal: recebe os atributos do formulário e retorna o preço previsto."""
    valores = []
    if request.method == "POST":
        for atributo in features:
            try:
                valores.append(float(request.form[atributo]))
            except ValueError:
                valores.append(request.form[atributo])
        preco_previsto = m.predict_pipe(valores)
    else:
        preco_previsto = 0

    return render_template('index.html', sale=preco_previsto)


if __name__ == "__main__":
    app.run(debug=True)
