# Controle de Gastos - versão 0.6.0
# Registra gastos com data, salva em CSV e mostra resumo por categoria e por mês

import csv
import os
from datetime import datetime

ARQUIVO = "gastos.csv"


def carregar_gastos():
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


def salvar_gastos(gastos):
    """Grava todos os gastos no arquivo CSV."""
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["data", "descricao", "valor", "categoria"])
        escritor.writeheader()
        escritor.writerows(gastos)


gastos = carregar_gastos()

while True:
    print()
    print("=== CONTROLE DE GASTOS ===")
    print("1. Adicionar gasto")
    print("2. Listar gastos")
    print("3. Resumo")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # pede os dados do gasto
        descricao = input("Descrição: ")
        valor_texto = input("Valor (ex: 25,90): ")
        categoria = input("Categoria: ").strip().capitalize()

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
                print(f"{gasto['data']} | {gasto['descricao']} | R$ {gasto['valor']:.2f} | {gasto['categoria']}")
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
        print("Até logo!")
        break
    else:
        print("Opção inválida, tente de novo.")