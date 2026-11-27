# Controle de Gastos - versão 0.4
# Agora os gastos ficam salvos no arquivo gastos.csv

import csv
import os

ARQUIVO = "gastos.csv"


def carregar_gastos():
    """Lê os gastos do arquivo CSV. Se o arquivo não existir, começa vazio."""
    gastos = []
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                linha["valor"] = float(linha["valor"])
                gastos.append(linha)
    return gastos


def salvar_gastos(gastos):
    """Grava todos os gastos no arquivo CSV."""
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["descricao", "valor", "categoria"])
        escritor.writeheader()
        escritor.writerows(gastos)


gastos = carregar_gastos()

while True:
    print()
    print("=== CONTROLE DE GASTOS ===")
    print("1. Adicionar gasto")
    print("2. Listar gastos")
    print("3. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # pede os dados do gasto
        descricao = input("Descrição: ")
        valor_texto = input("Valor (ex: 25,90): ")
        categoria = input("Categoria: ")

        try:
            valor = float(valor_texto.replace(",", "."))
        except ValueError:
            print("Valor inválido! Digite um número, ex: 25,90")
            continue

        gasto = {
            "descricao": descricao,
            "valor": valor,
            "categoria": categoria,
        }
        gastos.append(gasto)
        salvar_gastos(gastos)
        print("✔ Gasto salvo!")

    elif opcao == "2":
        # mostra todos os gastos
        if len(gastos) == 0:
            print("Nenhum gasto cadastrado ainda.")
        else:
            print()
            for gasto in gastos:
                print(f"{gasto['descricao']} | R$ {gasto['valor']:.2f} | {gasto['categoria']}")

    elif opcao == "3":
        print("Até logo!")
        break
    else:
        print("Opção inválida, tente de novo.")