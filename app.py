from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)


@app.context_processor
def inject_globals():
    return {"anoAtual": datetime.now().year}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/servicos")
def servicos():
    lista_servicos = [
        {
            "nome": "Banho e Tosa",
            "descricao": "Banho quentinho, secagem cuidadosa e tosa higiênica ou na tesoura.",
            "imagem": "img/banhoetosa.jpg",
        },
        {
            "nome": "Consulta Veterinária",
            "descricao": "Acompanhamento de rotina, check-up e orientações de saúde.",
            "imagem": "img/consulta-veterinaria.jpg",
        },
        {
            "nome": "Creche e Hospedagem",
            "descricao": "Espaço seguro e supervisionado para o seu pet brincar e descansar.",
            "imagem": "img/creche.jpg",
        },
    ]
    return render_template("servicos.html", servicos=lista_servicos)

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/parceiros')
def parceiros():
    return render_template('parceiros.html')

if __name__ == "__main__":
    app.run(debug=True)