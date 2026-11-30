# Controle de Gastos - versão 0.8.0
# Registra, edita e exclui gastos com data, salva em CSV e mostra resumo por categoria e por mês

import csv
import os
import sqlite3
from datetime import datetime

ARQUIVO = "gastos.csv"
BANCO = "gastos.db"


def criar_banco():
    """Cria o banco e a tabela de gastos, se ainda não existirem."""
    conexao = sqlite3.connect(BANCO)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()


def migrar_csv():
    """Passa os gastos do CSV antigo para o banco, se o banco ainda estiver vazio."""
    if not os.path.exists(ARQUIVO):
        return
    conexao = sqlite3.connect(BANCO)
    quantidade = conexao.execute("SELECT COUNT(*) FROM gastos").fetchone()[0]
    if quantidade == 0:
        gastos_csv = ler_csv()
        for gasto in gastos_csv:
            conexao.execute(
                "INSERT INTO gastos (data, descricao, valor, categoria) VALUES (?, ?, ?, ?)",
                (gasto["data"], gasto["descricao"], gasto["valor"], gasto["categoria"]),
            )
        conexao.commit()
        print(f"✔ {len(gastos_csv)} gastos copiados do CSV para o banco!")
    conexao.close()


def ler_csv():
    """Lê os gastos do arquivo CSV. Se o arquivo não existir, começa vazio."""
    gastos = []
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                linha["valor"] = float(linha["valor"])
                linha.setdefault("data", "sem data")
                gastos.append(linha)
    return gastos


def carregar_gastos():
    """Lê todos os gastos do banco, do mais antigo para o mais novo."""
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    linhas = conexao.execute("SELECT * FROM gastos ORDER BY id").fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]


def inserir_gasto(gasto):
    """Grava um gasto novo no banco e devolve o id que ele recebeu."""
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.execute(
        "INSERT INTO gastos (data, descricao, valor, categoria) VALUES (?, ?, ?, ?)",
        (gasto["data"], gasto["descricao"], gasto["valor"], gasto["categoria"]),
    )
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return novo_id


def atualizar_gasto(gasto):
    """Grava no banco as alterações de um gasto que já existe."""
    conexao = sqlite3.connect(BANCO)
    conexao.execute(
        "UPDATE gastos SET data = ?, descricao = ?, valor = ?, categoria = ? WHERE id = ?",
        (gasto["data"], gasto["descricao"], gasto["valor"], gasto["categoria"], gasto["id"]),
    )
    conexao.commit()
    conexao.close()


def excluir_gasto(id_gasto):
    """Apaga do banco o gasto com este id."""
    conexao = sqlite3.connect(BANCO)
    conexao.execute("DELETE FROM gastos WHERE id = ?", (id_gasto,))
    conexao.commit()
    conexao.close()


def salvar_gastos(gastos):
    """Grava todos os gastos no arquivo CSV."""
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["data", "descricao", "valor", "categoria"])
        escritor.writeheader()
        escritor.writerows(gastos)


def mostrar_gastos(gastos):
    """Mostra todos os gastos numerados."""
    print()
    for numero, gasto in enumerate(gastos, start=1):
        print(f"{numero}. {gasto['data']} | {gasto['descricao']} | R$ {gasto['valor']:.2f} | {gasto['categoria']}")


def primeira_maiuscula(texto):
    """Deixa só a primeira letra maiúscula, sem mexer no resto."""
    texto = texto.strip()
    return texto[:1].upper() + texto[1:]


def escolher_categoria(gastos):
    """Mostra as categorias já usadas e deixa escolher pelo número ou digitar uma nova."""
    categorias = []
    for gasto in gastos:
        if gasto["categoria"] not in categorias:
            categorias.append(gasto["categoria"])
    categorias.sort()

    if len(categorias) > 0:
        print("Categorias já usadas:")
        for numero, categoria in enumerate(categorias, start=1):
            print(f"  {numero}. {categoria}")

    escolha = input("Categoria (número ou nome novo): ").strip()
    if escolha.isdigit() and 1 <= int(escolha) <= len(categorias):
        return categorias[int(escolha) - 1]
    return escolha.capitalize()


criar_banco()
migrar_csv()
gastos = carregar_gastos()

while True:
    print()
    print("=== CONTROLE DE GASTOS ===")
    print("1. Adicionar gasto")
    print("2. Listar gastos")
    print("3. Resumo")
    print("4. Editar gasto")
    print("5. Excluir gasto")
    print("6. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # pede os dados do gasto
        descricao = primeira_maiuscula(input("Descrição: "))
        valor_texto = input("Valor (ex: 25,90): ")
        categoria = escolher_categoria(gastos)
        if categoria == "":
            print("A categoria não pode ficar vazia!")
            continue
        try:
            valor = float(valor_texto.replace(",", "."))
        except ValueError:
            print("Valor inválido! Digite um número, ex: 25,90")
            continue

        data_texto = input("Data (dd/mm/aaaa) [Enter = hoje]: ").strip()
        if data_texto == "":
            data = datetime.now().strftime("%d/%m/%Y")
        else:
            try:
                datetime.strptime(data_texto, "%d/%m/%Y")
                data = data_texto
            except ValueError:
                print("Data inválida! Use o formato dd/mm/aaaa, ex: 27/11/2026")
                continue

        gasto = {
            "data": data,
            "descricao": descricao,
            "valor": valor,
            "categoria": categoria,
        }
        gasto["id"] = inserir_gasto(gasto)
        gastos.append(gasto)
        print("✔ Gasto salvo!")

    elif opcao == "2":
        # mostra todos os gastos
        if len(gastos) == 0:
            print("Nenhum gasto cadastrado ainda.")
        else:
            mostrar_gastos(gastos)
            input("\nPressione Enter para voltar ao menu...")

    elif opcao == "3":
        # soma os gastos de cada categoria
        mes = input("Mês (mm/aaaa) [Enter = todos]: ").strip()
        totais = {}
        for gasto in gastos:
            if mes != "" and not gasto["data"].endswith(mes):
                continue
            categoria = gasto["categoria"]
            if categoria in totais:
                totais[categoria] += gasto["valor"]
            else:
                totais[categoria] = gasto["valor"]

        print()
        print("=== RESUMO ===")
        for categoria, total in totais.items():
            print(f"{categoria} ...... R$ {total:.2f}")
        print("---------------------------")
        print(f"TOTAL ............ R$ {sum(totais.values()):.2f}")
        input("\nPressione Enter para voltar ao menu...")

    elif opcao == "4":
        # edita um gasto
        if len(gastos) == 0:
            print("Nenhum gasto cadastrado ainda.")
            continue
        mostrar_gastos(gastos)
        escolha = input("\nNúmero do gasto para editar (Enter = cancelar): ").strip()
        if escolha == "":
            continue
        if not escolha.isdigit() or not 1 <= int(escolha) <= len(gastos):
            print("Número inválido!")
            continue
        gasto = gastos[int(escolha) - 1]
        print("Deixe em branco (Enter) para manter o valor atual.")

        nova_descricao = input(f"Descrição [{gasto['descricao']}]: ").strip()
        if nova_descricao != "":
            gasto["descricao"] = primeira_maiuscula(nova_descricao)

        novo_valor = input(f"Valor [{gasto['valor']:.2f}]: ").strip()
        if novo_valor != "":
            try:
                gasto["valor"] = float(novo_valor.replace(",", "."))
            except ValueError:
                print("Valor inválido! O valor não foi alterado.")

        print(f"Categoria atual: {gasto['categoria']} (Enter mantém)")
        nova_categoria = escolher_categoria(gastos)
        if nova_categoria != "":
            gasto["categoria"] = nova_categoria

        atualizar_gasto(gasto)
        print("✔ Gasto atualizado!")    
    
    elif opcao == "5":
        # exclui um gasto
        if len(gastos) == 0:
            print("Nenhum gasto cadastrado ainda.")
            continue
        mostrar_gastos(gastos)
        escolha = input("\nNúmero do gasto para excluir (Enter = cancelar): ").strip()
        if escolha == "":
            continue
        if not escolha.isdigit() or not 1 <= int(escolha) <= len(gastos):
            print("Número inválido!")
            continue
        indice = int(escolha) - 1
        gasto = gastos[indice]
        confirma = input(f"Excluir '{gasto['descricao']}' de R$ {gasto['valor']:.2f}? (s/n): ").strip().lower()
        if confirma == "s":
            excluir_gasto(gastos[indice]["id"])
            gastos.pop(indice)
            print("✔ Gasto excluído!")
        else:
            print("Exclusão cancelada.")

    elif opcao == "6":
        print("Até logo!")
        break
    else:
        print("Opção inválida, tente de novo.")