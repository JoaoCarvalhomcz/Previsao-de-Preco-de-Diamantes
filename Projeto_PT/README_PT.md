# Previsão de Preço de Venda de Diamantes (Versão em Português)

Esta pasta (`Projeto_PT/`) é a cópia traduzida para **Português (PT-BR)** do projeto original mantido intacto em `Project Code/`.

## Estrutura do Projeto

- **`Modelo_ML/`**
  - `Previsao_Preco_Diamantes.ipynb`: Notebook Jupyter traduzido para português com todo o pipeline de Ciência de Dados (leitura, pré-processamento, codificação com `LabelEncoder`, detecção de outliers, seleção de atributos, Regressão Linear Múltipla, Rede Neural Artificial em Keras/TensorFlow e salvamento do modelo). Inclui um dicionário completo das colunas do dataset na primeira célula.
  - `diamonds.csv`: Conjunto de dados original de diamantes.
  - `*.joblib`: Codificadores `LabelEncoder` salvos para cada coluna categórica.
  - `tf_m_1.0.0.h5`: Modelo Keras treinado.
- **`app/`**
  - `main.py`: Aplicação web em Flask comentada em português.
  - `model/model.py`: Pipeline de inferência que carrega o modelo `.h5` e os `.joblib`.
  - `templates/index.html` e `templates/sub.html`: Interface HTML traduzida para português.
  - `requirements.txt`: Dependências Python do app.

## Como usar no Jupyter Notebook

1. Abra o **Jupyter Notebook** (ou **JupyterLab**) na pasta `Projeto_PT/Modelo_ML/`.
2. Abra o arquivo `Previsao_Preco_Diamantes.ipynb`.
3. Execute as células sequencialmente (ou utilize os artefatos `.joblib` e `tf_m_1.0.0.h5` já pré-treinados).

## Como executar a aplicação Flask

No terminal, dentro da pasta `Projeto_PT/app/`:

```bash
pip install -r requirements.txt
python main.py
```

> **Nota técnica:** Os nomes das colunas em `diamonds.csv`, dos arquivos `.joblib` e das chaves `name` do formulário HTML foram mantidos em inglês para preservar 100% da compatibilidade com o dataset original e com o modelo pré-treinado `tf_m_1.0.0.h5`.
