from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "<h1>Controle de Gastos</h1><p>Em breve, a versão web!</p>"


if __name__ == "__main__":
    app.run(debug=True)