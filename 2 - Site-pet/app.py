from datetime import datetime
from flask import Flask, render_template

# Carrega as Funcionalidades do flask na variável app.
app = Flask(__name__)

# Atualizar a data no Rodapé das Páginas
@app.context_processor
def atualizar_data():
    return { "anoAtual": datetime.now().year }

# Carrega a Página Index.html.
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/produtos")
def produtos():
    return render_template("produtos.html")

@app.route("/servicos")
def servicos():
    return render_template("servicos.html")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")





# Faz o app.py Funcionar
if __name__ == "__main__":
    app.run(debug=True)