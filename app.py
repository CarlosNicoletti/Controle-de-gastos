from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for

from banco import criar_banco, migrar_csv, carregar_gastos, inserir_gasto

app = Flask(__name__)
criar_banco()
migrar_csv()
@app.template_filter("reais")
def formatar_reais(valor):
    """Formata um número no padrão brasileiro: 1234.5 vira R$ 1.234,50."""
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


@app.route("/")
def inicio():
    gastos = carregar_gastos()
    categorias = sorted({gasto["categoria"] for gasto in gastos})
    hoje = datetime.now().strftime("%Y-%m-%d")
    return render_template("index.html", gastos=gastos, categorias=categorias, hoje=hoje)


@app.route("/adicionar", methods=["POST"])
def adicionar():
    descricao = request.form["descricao"].strip()
    categoria = request.form["categoria"]
    if categoria == "__nova__":
        categoria = request.form["nova_categoria"]
    categoria = categoria.strip().capitalize()
    try:
        valor = float(request.form["valor"].replace(".", "").replace(",", "."))
        data = datetime.strptime(request.form["data"], "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return redirect(url_for("inicio"))

    if descricao and categoria and valor > 0:
        gasto = {
            "data": data,
            "descricao": descricao[:1].upper() + descricao[1:],
            "valor": valor,
            "categoria": categoria,
        }
        inserir_gasto(gasto)
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)