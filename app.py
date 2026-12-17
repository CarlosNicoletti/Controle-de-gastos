import os
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

from banco import criar_banco, migrar_csv, carregar_gastos, buscar_gasto, inserir_gasto, atualizar_gasto, excluir_gasto, criar_usuario, buscar_usuario_por_email

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "chave-so-para-testes-locais")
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


@app.route("/editar/<int:id_gasto>", methods=["GET", "POST"])
def editar(id_gasto):
    gasto = buscar_gasto(id_gasto)
    if gasto is None:
        return redirect(url_for("inicio"))

    if request.method == "POST":
        novo = ler_formulario()
        if novo:
            novo["id"] = id_gasto
            atualizar_gasto(novo)
        return redirect(url_for("inicio"))

    categorias = sorted({g["categoria"] for g in carregar_gastos()})
    data_formulario = datetime.strptime(gasto["data"], "%d/%m/%Y").strftime("%Y-%m-%d")
    return render_template("editar.html", gasto=gasto, categorias=categorias, data_formulario=data_formulario)


@app.route("/resumo")
def resumo():
    mes = request.args.get("mes", "")
    gastos = carregar_gastos()
    if mes:
        ano, numero_mes = mes.split("-")
        gastos = [g for g in gastos if g["data"].endswith(f"/{numero_mes}/{ano}")]

    totais = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totais[categoria] = totais.get(categoria, 0) + gasto["valor"]

    total_geral = sum(totais.values())
    return render_template("resumo.html", totais=totais, total_geral=total_geral, mes=mes)


@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "GET":
        return render_template("cadastro.html")

    nome = request.form["nome"].strip()
    email = request.form["email"].strip().lower()
    senha = request.form["senha"]
    confirmar = request.form["confirmar"]

    erro = None
    if not nome or not email:
        erro = "Preencha nome e e-mail."
    elif len(senha) < 6:
        erro = "A senha precisa ter pelo menos 6 caracteres."
    elif senha != confirmar:
        erro = "As senhas não são iguais."
    else:
        novo_id = criar_usuario(nome, email, generate_password_hash(senha))
        if novo_id is None:
            erro = "Já existe uma conta com esse e-mail."
        else:
            session["usuario_id"] = novo_id
            session["usuario_nome"] = nome
            return redirect(url_for("inicio"))

    return render_template("cadastro.html", erro=erro, nome=nome, email=email)


@app.route("/entrar", methods=["GET", "POST"])
def entrar():
    if request.method == "GET":
        return render_template("entrar.html")

    email = request.form["email"].strip().lower()
    senha = request.form["senha"]
    usuario = buscar_usuario_por_email(email)
    if usuario is None or not check_password_hash(usuario["senha_hash"], senha):
        return render_template("entrar.html", erro="E-mail ou senha incorretos.", email=email)

    session["usuario_id"] = usuario["id"]
    session["usuario_nome"] = usuario["nome"]
    return redirect(url_for("inicio"))


@app.route("/sair")
def sair():
    session.clear()
    return redirect(url_for("entrar"))


if __name__ == "__main__":
    app.run(debug=True)