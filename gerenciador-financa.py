import sqlite3 #banco de dados
import datetime #importação da biblioteca para data e hora

#dicionario das categoris
categorias = {
    '1': 'CONTAS',
    '2': 'ALIMENTAÇÃO',
    '3': 'TRANSPORTE',
    '4': 'PESSOAL',
    '5': 'LAZER',
    '6': 'SAÚDE',
    '7': 'IMPREVISTOS',
    '8': 'INVESTIMENTOS',
}

#conexão com banco de dados
conexao = sqlite3.connect('financas.db')
cursor = conexao.cursor()

#tabela gastos
cursor.execute("""
    create table if not exists gasto(
    id integer primary key autoincrement,
    salario float (10,2),
    data timestamp not null,
    gastos varchar (100) not null,
    valor float (10,2) not null,
    categoria varchar (50) not null,
    total float (10,2) not null
)
""")

'''
DELETA COLUNA SALARIO
cursor.execute('alter table gasto drop column salario')
'''

#tabela renda
cursor.execute("""
    create table if not exists renda(
    id integer primary key autoincrement,
    data timestamp not null,
    salario float (10,2) not null
    )
""")

'''
DELETAR DADOS ANTIGOS
cursor.execute("delete from gasto")
cursor.execute("delete from renda")
'''

#executa o banco
conexao.commit()

#função que modifica '.' para ','
def ler_valor(mensagem):
    while True:
        #pede o valor em forma de decimal
        try:
            numero = float(input(mensagem).replace(',', '.'))
            if numero > 0: #verifica se o valor é maior q 0
                return numero
            print('O valor precisa ser maior que zero!')
        except ValueError: #verifica se o valro é valido
            print('Valor inválido! Digite só números, ex: 10,50')

#função que vamos utilizar para verifica o salario de determinada data
def salario_do_mes(mes_ano):
    cursor.execute(
        'select salario from renda where data like ? order by id desc limit 1',
        (mes_ano + '%',)
    )
    linha = cursor.fetchone()
    return linha[0] if linha else 0

#função para registrar os gastos
def registro():
    data_atual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") #pega data e hora atual
    salario = salario_do_mes(data_atual[:7]) #verifica o salario em determinado mês
    if salario == 0:
        salario = ler_valor('Salário: R$')
        #insere o sálario na tabela renda
        cursor.execute('insert into renda (salario, data) values (?, ?)',(salario,data_atual,))
        conexao.commit()
    gastos = input('Gastos: ').strip()
    while not gastos:
        print('Gastos não pode ficar vazio.')
        gastos = input('Gastos: ').strip()
    valor = ler_valor('Valor: R$')
    #faz a soma dos valores inseridos na tabela gastos
    cursor.execute('select coalesce(sum(valor),0) from gasto where data like ?', (data_atual[:7] + '%',))
    soma = cursor.fetchone()[0]
    soma += valor
    total = salario - soma
    opc = categoria() #chama a função para selecionar as categorias
    #insere os data,gastos, valores, categoria, total na tabela gastos
    cursor.execute('insert into gasto (data, gastos, valor, categoria, total) values (?,?,?,?,?)',
                   (data_atual, gastos, valor, opc, total,))
    conexao.commit()
    return data_atual, gastos, valor, total

#função para selecionar categoria
def categoria():
    print('---------CATEGORIA---------')
    #mostra as categorias do dicionario CATEGORIAS
    for num, nome in categorias.items():
        print(f'{num} {nome}')
    while True:
        opc = input('Categoria: ').strip()
        if opc in categorias:
            return categorias[opc]
        else:
            print('Categoria inválida!Digite um número da lista!')

#função para ler o mês em forma de AAAA-MM
def ler_mes(mensagem):
    while True:
        mes_ano = input(mensagem).strip()
        try:
            datetime.datetime.strptime(mes_ano, "%Y-%m")
            return mes_ano
        except ValueError:
            print('Mês inválido! Use o formato AAAA-MM, ex: 2026-09')

#função para mostrar todo o historico 
def pesquisa():
    mes_ano = ler_mes('Digite o mês e ano que deseja filtrar (AAAA-MM): ')
    salario = salario_do_mes(mes_ano)
    print("-="*30)
    print('{:<15} | {:<15} | {:<15}  | {:<15}'.format("mes_ano","gastos", "valor", "categoria"))
    print("-="*30)
    #traz os dados da tabela gastos
    cursor.execute('select substr(data,1,10) ,gastos, valor, categoria from gasto where data like ? order by data', (mes_ano + '%',))
    historico = cursor.fetchall() #mostra o historico todo
    if not historico:
        print('Nenhum gasto foi encontrado.')
    for item in historico:
        print('{:<15} | {:<15.15} | {:<15.2f} | {:<15}'.format(*item))
        print("-=" * 30)
    #soma o total de gastos 
    cursor.execute('select coalesce(sum(valor),0) from gasto where data like ?', (mes_ano + '%',))
    soma = cursor.fetchone()[0]
    print('Total geral de gastos: R$ {:.2f}'.format(soma))
    #traz o valor que sobra do salário
    if salario == 0:
        print('Sem salário registrado nesse mês')
    else:
        print(f'Valor que sobra: R$ {salario - soma:.2f}')

#pesquisa por categoria
def pesquisa_cat():
    mes_ano = ler_mes('Digite o mês e ano que deseja filtrar (AAAA-MM): ')
    opc = categoria()
    print("-=" * 30)
    print(f"CATEGORIA: {opc}")
    print("-=" * 30)
    print('{:<15} | {:<15} | {:<15}'.format("data", "gastos", "valor"))
    print('-='*30)
    #traz a categoria escolhida
    cursor.execute('select substr(data,1,10),gastos,valor from gasto where data like  ? and categoria = ? order by data', (mes_ano + '%',opc))
    historico = cursor.fetchall() #mostra o historico da categoria
    if not historico:
        print('Nenhum gasto foi encontrado.')
    for ite in historico:
        print('{:<15} | {:<15} | {:<15}'.format(*ite))
    print("-=" * 30)
    #sma os gastos da categoria escolhida
    cursor.execute('select coalesce(sum(valor),0) from gasto where data like ? and categoria = ? order by data', (mes_ano + '%',opc))
    valor_categoria = cursor.fetchone()[0]
    print('Total: R$ {:.2f}'.format(valor_categoria))

#alteração da lista
def alter():
    while True:
        alt = input('Deseja [0] Volta para o MENU ,[1] ADICIONAR ou [2] REMOVER um item? ').upper().strip()
        if alt == '0':
            break
        elif alt == '1':
            registro()
        elif alt == '2':
            remover = input('Digite o nome do gasto que deseja remover: ')
            cursor.execute('delete from gasto where gastos = ?', (remover,))
            conexao.commit()
            if cursor.rowcount == 0:
                print('Gasto não encontrado.!')
            else:
                print('Removido com sucesso.!')
        else:
            print('Opção Inválida!')

def menu():
    while True:
        print('[1] Registrar gasto')
        print('[2] Ver gastos do mês')
        print('[3] Ver por categoria')
        print('[4] Alterar lista')
        print('[0] Sair')
        opc = input('Opção: ').strip()

        if opc == '1':
            registro()
        elif opc == '2':
            pesquisa()
        elif opc == '3':
            pesquisa_cat()
        elif opc == '4':
            alter()
        elif opc == '0':
            break
        else:
            print('Opção inválida!')

menu()




