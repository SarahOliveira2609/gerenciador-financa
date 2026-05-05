financa = [] #armaneza todos os gastos
dados = {} #guarda os dados de cada gasto
categorias = {
    "1": "CONTAS",
    "2": "ALIMENTAÇÃO",
    "3": "TRANSPORTE",
    "4": "PESSOAL",
    "5": "LAZER",
    "6": "SAÚDE",
    "7": "IMPREVISTOS",
    "8": "INVESTIMENTOS"
} #relaciona n° e nome da categoria
soma = 0 #soma os gastos

print("-------------RENDA-------------")
salario = float(input("Salário: R$"))
print("-----------DESPESAS------------")

while True:

    gastos = str(input("Gastos: "))
    valor = float(input("Valor: "))
    soma += valor
    opc = str(input("Selecione uma categoria:\n"
                          "[1] CONTAS\n[2] ALIMENTAÇÃO\n[3] TRANSPORTE\n[4] PESSOAL\n"
                          "[5] LAZER\n[6] SAÚDE\n[7] IMPREVISTOS\n[8] INVESTIMENTOS\n"))
    categoria = categorias.get(opc, "CATEGORIA INVÁLIDA") #pega o nome da categoria basedo no n°

    dados["salario"] = salario
    dados["gastos"] = gastos
    dados["valor"] = valor
    dados["categoria"] = opc
    financa.append(dados.copy())  # add uma cópia

    print("ADICIONADO A LISTA")
    continuar = str(input("Deseja continuar? [S/N] ")).upper()
    if continuar == "N":
        break


print("-="*30)
print("{:<15} | {:<15} | {:<15}".format("gastos", "valor", "categoria"))
print("-="*30)
for i, j  in enumerate(financa): #percorre a lista e mostra todos os gastos
    opc = categorias.get(j["categoria"], "DESCONHECIDO") #converte n° da categoria para nome
    print("{:<15} | {:<15} | {:<15}".format(j["gastos"],j["valor"],opc))

print("-=" * 30)
print("Total geral de gastos: R$ {:.2f}".format(soma))
sobra = salario - soma
print("Valor que sobra: R$ {:.2f}".format(sobra))
print("-="*30)

while True: #filtra por categoria

    verifica = str(input("Deseja verificar seus gastos por categoria? [S/N] ")).upper()
    if verifica == "N":
        break
    else:
        busca = str(input("Selecione uma categoria:\n"
                        "[1] CONTAS\n[2] ALIMENTAÇÃO\n[3] TRANSPORTE\n[4] PESSOAL\n"
                        "[5] LAZER\n[6] SAÚDE\n[7] IMPREVISTOS\n[8] INVESTIMENTOS\n"))
        categoria = categorias.get(busca, "CATEGORIA INVÁLIDA")

    print("-=" * 30)
    print(f"CATEGORIA: {categoria}")
    print("-=" * 30)
    print("{:<15} | {:<10}".format("GASTO", "VALOR"))

    total_categoria = 0

    print("-="*30)
    for item in financa: #filtra e mostra só os gastos da categoria escolhida
        if item["categoria"] == busca:
            print("{:<15} | R$ {:<10.2f}".format(item["gastos"], item["valor"]))
            total_categoria += item["valor"]
    print("Total: R$ {:.2f}".format(total_categoria))

    #alteração da lista
    alterar = str(input("Deseja alterar a lista? [S/N] ")).upper()
    if alterar == "N":
        break
    if alterar == "S":
        alt = str(input("Deseja remover ou adicionar um item? ")).upper()
        if alt == "ADICIONAR":
            gastos = str(input("Gastos: "))
            valor = float(input("Valor: "))
            soma += valor
            opc = str(input("Selecione uma categoria:\n"
                            "[1] CONTAS\n[2] ALIMENTAÇÃO\n[3] TRANSPORTE\n[4] PESSOAL\n"
                            "[5] LAZER\n[6] SAÚDE\n[7] IMPREVISTOS\n[8] INVESTIMENTOS\n"))
            categoria = categorias.get(opc, "CATEGORIA INVÁLIDA")


            dados["salario"] = salario
            dados["gastos"] = gastos
            dados["valor"] = valor
            dados["categoria"] = opc
            financa.append(dados)

        else:
            remover = input("Digite o nome do gasto que deseja remover: ").lower()

            for item in financa:
                if item["gastos"].lower() == remover:
                    financa.remove(item)
                    soma -= item["valor"]
                    print("Removido com sucesso!")
                    break
            else:
                print("Gasto não encontrado!")

    print("-=" * 30)
    print("{:<15} | {:<15} | {:<15}".format("gastos", "valor", "categoria"))
    print("-=" * 30)
    for i, j in enumerate(financa):  # percorre a lista e mostra todos os gastos
        opc = categorias.get(j["categoria"], "DESCONHECIDO")  # converte n° da categoria para nome
        print("{:<15} | {:<15} | {:<15}".format(j["gastos"], j["valor"], opc))

    print("-=" * 30)
    print("Total geral de gastos: R$ {:.2f}".format(soma))
    sobra = salario - soma
    print("Valor que sobra: R$ {:.2f}".format(sobra))
    print("-=" * 30)
#print(financa)




