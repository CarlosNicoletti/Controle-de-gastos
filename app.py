from flask import Flask, render_template

from banco import criar_banco, migrar_csv, carregar_gastos

app = Flask(__name__)
criar_banco()
migrar_csv()


@app.route("/")
def inicio():
    gastos = carregar_gastos()
    return render_template("index.html", gastos=gastos)


if __name__ == "__main__":
    app.run(debug=True)