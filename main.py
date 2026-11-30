# Controle de Gastos - versão 1.0.0
# Registra, edita e exclui gastos com data, salva em banco SQLite e mostra resumo por categoria e por mês

from datetime import datetime

from banco import criar_banco, migrar_csv, carregar_gastos, inserir_gasto, atualizar_gasto, excluir_gasto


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
    if escolha.isdigit():
        if 1 <= int(escolha) <= len(categorias):
            return categorias[int(escolha) - 1]
        print("Número de categoria inválido!")
        return ""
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