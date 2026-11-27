# Controle de Gastos - versão 0.3
# Menu principal do programa

gastos = []  # lista que guarda todos os gastos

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
        print("✔ Gasto adicionado!")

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