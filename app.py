from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for

from banco import criar_banco, migrar_csv, carregar_gastos, inserir_gasto, excluir_gasto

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


def ler_formulario():
    """Lê e valida os campos do formulário. Devolve o gasto, ou None se algo estiver errado."""
    descricao = request.form["descricao"].strip()
    categoria = request.form["categoria"]
    if categoria == "__nova__":
        categoria = request.form["nova_categoria"]
    categoria = categoria.strip().capitalize()
    try:
        valor = float(request.form["valor"].replace(".", "").replace(",", "."))
        data = datetime.strptime(request.form["data"], "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return None
    if not descricao or not categoria or valor <= 0:
        return None
    return {
        "data": data,
        "descricao": descricao[:1].upper() + descricao[1:],
        "valor": valor,
        "categoria": categoria,
    }


@app.route("/adicionar", methods=["POST"])
def adicionar():
    gasto = ler_formulario()
    if gasto:
        inserir_gasto(gasto)
    return redirect(url_for("inicio"))


@app.route("/excluir/<int:id_gasto>", methods=["POST"])
def excluir(id_gasto):
    excluir_gasto(id_gasto)
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)