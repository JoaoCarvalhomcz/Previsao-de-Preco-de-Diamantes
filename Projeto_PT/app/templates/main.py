from flask import Flask, render_template, request
import model.model as m

# Cópia auxiliar de referência (mantida para espelhar a estrutura do projeto original)
app = Flask(__name__)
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
    valores = []
    preco_previsto = 0
    if request.method == "POST":
        for atributo in features:
            try:
                valores.append(float(request.form[atributo]))
            except ValueError:
                valores.append(request.form[atributo])
        preco_previsto = m.predict_pipe(valores)
        # print(preco_previsto)

    return render_template('index.html', sale=preco_previsto)


'''
@app.route("/sub", methods=['POST'])
def enviar():
    if request.method == "POST":
        cut = request.form['cut']
    return render_template('sub.html', v1=cut)
'''

if __name__ == "__main__":
    app.run(debug=True)
