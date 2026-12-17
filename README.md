# 💎 Previsão de Preço de Venda de Diamantes (ML + Deep Learning + Flask)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![TensorFlow](https://img.shields.io/badge/Deep%20Learning-TensorFlow%20%2F%20Keras-orange?logo=tensorflow)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E?logo=scikit-learn)
![Flask](https://img.shields.io/badge/Deploy-Flask%20Web%20App-lightgrey?logo=flask)
![Pandas](https://img.shields.io/badge/Data-Pandas%20%7C%20Numpy-yellow?logo=pandas)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-success)

Este repositório contém um projeto completo de **Ciência de Dados, Machine Learning e Deep Learning** para **previsão de preço de venda de diamantes (`total_sales_price`)**. A partir de uma base com mais de 210 mil registros e 24 atributos físicos e categóricos (quilate, corte, cor, claridade, simetria, polimento, dimensões, fluorescência e *fancy color*), são comparados dois modelos preditivos — **Regressão Linear Múltipla** e **Rede Neural Artificial (Keras/TensorFlow)** — culminando no deploy de uma aplicação web interativa em **Flask**.

O repositório mantém **duas versões** do projeto:
- **`Projeto_PT/`**: Versão completa traduzida e documentada em **Português (PT-BR)**.
- **`Project Code/`**: Versão original em **Inglês (EN)**.

---

## 🎯 Contexto e Problema de Negócio

A precificação de diamantes envolve múltiplas variáveis técnicas e visuais que interagem de forma não linear (os tradicionais *4Cs* — *Carat, Cut, Color, Clarity* — somados a proporções geométricas, certificações laboratoriais e características de cor *fancy*).

Modelos preditivos automatizados permitem:
1. **Padronização de Avaliação:** Estimar preços de mercado com base objetiva em atributos gemológicos.
2. **Apoio à Precificação no Varejo e Atacado:** Reduzir distorções manuais em grandes catálogos de inventário.
3. **Disponibilização em Tempo Real:** Servir o modelo treinado via API/aplicação web para simulações rápidas.

---

## 📁 Estrutura do Repositório

```text
├── README.md                                  # Documentação principal do repositório
├── .gitignore                                 # Arquivos e pastas ignorados pelo Git
├── Projeto_PT/                                # Versão em Português (PT-BR)
│   ├── README_PT.md                           # Notas técnicas da versão em português
│   ├── Modelo_ML/
│   │   ├── Previsao_Preco_Diamantes.ipynb     # Notebook completo (EDA, pré-processamento, modelos)
│   │   ├── diamonds.csv                       # Base de dados de diamantes
│   │   ├── *.joblib                           # Codificadores LabelEncoder salvos
│   │   └── tf_m_1.0.0.h5                      # Modelo de Rede Neural Keras treinado
│   └── app/                                   # Aplicação Web Flask (PT-BR)
│       ├── main.py                            # Servidor Flask e rotas
│       ├── requirements.txt                   # Dependências da aplicação
│       ├── model/                             # Pipeline de inferência e artefatos
│       └── templates/                         # Páginas HTML (index.html, sub.html)
└── Project Code/                              # Versão original em Inglês (EN)
    ├── ML_model/
    │   ├── diamondSalesReg.ipynb              # Notebook original
    │   ├── diamonds.csv                       # Dataset original
    │   ├── *.joblib                           # Codificadores LabelEncoder
    │   └── tf_m_1.0.0.h5                      # Modelo Keras treinado
    └── app/                                   # Aplicação Web Flask (EN)
        ├── main.py
        ├── requirements.txt
        ├── model/
        └── templates/
```

---

## 📊 Pipeline e Resultados dos Modelos

Após o tratamento de valores nulos e remoção de registros com dimensões zeradas, a base final contou com **210.513 registros** e **24 atributos** (`80%` treino: `168.410` linhas / `20%` teste: `42.103` linhas).

| Modelo | Biblioteca | R² (Teste) | Observações |
| :--- | :--- | :---: | :--- |
| **Regressão Linear Múltipla** | Scikit-Learn (`LinearRegression`) | **64,34%** | Baseline linear (`MAE = 4.020,10`) |
| **Rede Neural Artificial (RNA)** | TensorFlow / Keras (`Sequential`) | **74,19%** | 50 épocas; captura relações não lineares e foi o modelo salvo para produção (`tf_m_1.0.0.h5`) |

---

## 🚀 Como Executar

### 1. Jupyter Notebook
Abra o notebook em `Projeto_PT/Modelo_ML/Previsao_Preco_Diamantes.ipynb` (ou `Project Code/ML_model/diamondSalesReg.ipynb`) no **Jupyter Notebook**, **JupyterLab** ou **VS Code** e execute as células sequencialmente.

### 2. Aplicação Web Flask
No terminal, acesse a pasta da aplicação desejada (`Projeto_PT/app/` ou `Project Code/app/`):

```bash
cd Projeto_PT/app
pip install -r requirements.txt
python main.py
```

Depois, abra o navegador no endereço exibido no terminal (por padrão `http://127.0.0.1:5000`).
