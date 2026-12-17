import joblib
import re
from pathlib import Path
import numpy as np
from sklearn.preprocessing import LabelEncoder as lnc
import pandas as pd
from keras.models import load_model

__version__ = "1.0.0"

# Diretório base onde estão salvos o modelo Keras (.h5) e os codificadores (.joblib)
BASE_DIR = Path(__file__).resolve(strict=True).parent

# Carregamento e compilação do modelo treinado de Rede Neural Artificial
model = load_model(f'{BASE_DIR}/tf_m_1.0.0.h5', compile=False)
model.compile(loss='mean_squared_error', optimizer='adam')

# Ordem exata dos 24 atributos utilizados no treinamento
features = [
    'cut', 'color', 'clarity', 'carat_weight', 'cut_quality', 'lab',
    'symmetry', 'polish', 'eye_clean', 'culet_size', 'culet_condition',
    'depth_percent', 'table_percent', 'meas_length', 'meas_width', 'meas_depth',
    'girdle_min', 'girdle_max', 'fluor_color', 'fluor_intensity',
    'fancy_color_dominant_color', 'fancy_color_secondary_color',
    'fancy_color_overtone', 'fancy_color_intensity'
]


def predict_pipe(entrada):
    """
    Pipeline de inferência:
    1. Converte a lista de entradas em DataFrame com os 24 atributos.
    2. Codifica variáveis categóricas usando os LabelEncoders salvos (.joblib).
    3. Executa a previsão com o modelo Keras e retorna o preço estimado.
    """
    ex = entrada
    exdf = np.array(ex).reshape(1, -1)
    exdf = pd.DataFrame(exdf, columns=features)

    c = 0
    for coluna in exdf:
        if type(ex[c]) == str:
            codificador = joblib.load(f'{BASE_DIR}/' + coluna + '.joblib')
            exdf[coluna] = codificador.transform(exdf[coluna])
        c += 1

    xtest = exdf[features]
    xtest = np.array(xtest.astype(np.float64))

    return model.predict(xtest)[0][0]
