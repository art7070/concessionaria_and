#Desenvolver um Sistema de Compra, Venda e Aluguel de Veículos utilizando Python.

#==================================================
print("CONCESSONÁRIA AND & VEÍCULOS")
# =================================================
print("SISTEMA DE ALUGUEL, COMPRA E VENDA DE VEÍCULOS")
# =====================================================

# -----------------------------------------
print("CADASTRO INICIAL DO CLIENTE")
# -----------------------------------------
# Criamos um dicionário chamado "cliente" para guardar informações importantes.
cliente = {
    "nome": input("Digite seu nome: ").lower(),         # Guarda o nome do cliente
    "email": input("Digite seu e-mail: ").lower(),       # Guarda o e-mail
    "saldo": float(input("Digite seu saldo inicial (R$): "))  # Saldo convertido para float
}
# -----------------------------------------
# TABELA DE PREÇOS (VALORES DE REFERÊNCIA)
# -----------------------------------------
# Dicionário que funciona como a "tabela FIPE" dos veículos, com valores fixos.
tabela_fipe = {
    "Corolla GLi ": 158499.0,
    "Civic Sedan ": 129950.0,
    "TORO Endurec Flex": 242490.0,
    "Han": 119980.0,
    "Amarok": 149959.0
}
# -----------------------------------------
# LISTA DE VEÍCULOS DISPONÍVEIS
# -----------------------------------------
# Usamos tuplas dentro de listas para representar veiculos 
veiculos_para_aluguel = [
    ("Toyota", "corolla Gli"),
    ("Byd","Han"),
    ("honda", "Civic")
]

veiculos_para_venda = [
    ("TORO Endurec Flex", "FIAT"),
    ("Amarok","vw")
]
# =======================================
#               FUNÇÕES
# =======================================

# -----------------------------------------
# MENU PRINCIPAL
# -----------------------------------------
# Exibe opções para o usuário escolher
def menu():
    print("\n========CONCESSIONÁRIA TIK & TOK VEÍCULOS========")
    print("1 - Vender veículo")
    print("2 - Alugar veículo")
    print("3 - Comprar veículo")
    print("4 - Ver saldo")
    print("0 - Sair")

# -----------------------------------------
# FUNÇÃO: VENDER VEÍCULO
# -----------------------------------------
def vender_veiculo():
    print("\n--- VENDA DE VEÍCULO ---")

    # Usuário informa modelo de veículo
    modelo = input("Digite o modelo do veículo: ").lower(),
    marca = input("Digite a marca do veículo: ").lower(),
    # Verifica se o veículo existe na tabela de preços
    if modelo not in tabela_fipe:
        print("Este veículo não está na tabela de referência. Venda não realizada.")
        return  # Para a função aqui
    
    # Busca o valor de referência no dicionário
    valor_referencia = tabela_fipe[modelo]
    
    # A concessonária paga 20% a menos do valor de referência
    proposta = valor_referencia * 0.80
    print(f"\nValor de referência: R$ {valor_referencia:.2f}")
    print(f"Proposta da concessionária: R$ {proposta:.2f}")
    # Confirmação do usuário
    confirmacao = input("Deseja vender o veículo? (s/n): ").lower()
    if confirmacao == "s":
        # Adiciona o valor ao saldo do cliente
        cliente["saldo"] += proposta
        # Coloca o veículo na lista de veículos à venda
        veiculos_para_venda.append((modelo))
        print("Veóiculo vendido com sucesso!")
    else:
        print("Venda cancelada.")
# -----------------------------------------
# FUNÇÃO: ALUGAR VEÍCULO
# -----------------------------------------
def alugar_veiculo():
    print("\n--- ALUGUEL DE VEÍCULO ---")
    # Verifica se há Veículos disponíveis
    if not veiculos_para_aluguel:
        print("Não há veículos disponíveis para aluguel.")
        return
    # Lista todos os Veículos disponíveis
    print("\nVeículos disponíveis:")
    for i, veiculo in enumerate(veiculos_para_aluguel):
        print(f"{i + 1} - {veiculo[0]} ({veiculo[1]})")
    # Usuário escolhe o veículo pelo número
    escolha = int(input("Escolha o número do Veículo: ")) - 1
    # Verificação de opção válida
    if escolha < 0 or escolha >= len(veiculos_para_aluguel):
        print("Opção inválida.")
        return
    # Número de dias do aluguel
    dias = int(input("Por quantos dias deseja alugar? "))
    # Calcula o valor total
    valor_total = dias * 85 # R$85 por dia
    print(f"Valor total do aluguel: R$ {valor_total:.2f}")
    # Verifica se o cliente tem saldo suficiente
    if cliente["saldo"] < valor_total:
        print("Saldo insuficiente.")
        return
    confirmacao = input("Confirmar aluguel? (s/n): ").lower()
    if confirmacao == "s":
        # Atualiza saldo do cliente
        cliente["saldo"] -= valor_total
        # Remove o veículo da lista de aluguel
        veiculo = veiculos_para_aluguel.pop(escolha)
        print(f"Você alugou '{veiculo[0]}'.")
    else:
        print("Aluguel cancelado.")
# -----------------------------------------
# FUNÇÃO: COMPRAR VEÍCULO
# -----------------------------------------
def comprar_veiculo():
    print("\n--- COMPRA DE VEÍCULO ---")
    # Verifica se há veículos à venda
    if not veiculos_para_venda:
        print("Não há Veículos disponíveis para venda.")
        return
    # Lista Veículos disponíveis
    print("\nVeículos à venda:")
    for i, veiculo in enumerate(veiculos_para_venda):
        print(f"{i + 1} - {veiculo[0]} ({veiculo[1]})")
    escolha = int(input("Escolha o número do Veículo: ")) - 1
    # Verificação simples de escolha válida
    if escolha < 0 or escolha >= len(veiculos_para_venda):
        print("Opção inválida.")
        return
    # Pega o modelo do Veículo
    modelo = veiculos_para_venda[escolha][0]
    # Busca o preço base
    valor_base = tabela_fipe[modelo]
    # A concessionária vende com +15% de lucro
    valor_final = valor_base * 1.15
    print(f"Valor do veículo: R$ {valor_final:.2f}")
    # Verifica saldo
    if cliente["saldo"] < valor_final:
        print("Saldo insuficiente.")
        return
    confirmacao = input("Confirmar compra? (s/n): ").lower()
    if confirmacao == "s":
        # Desconta saldo
        cliente["saldo"] -= valor_final
        # Remove da lista
        veiculo = veiculos_para_venda.pop(escolha)
        print(f"Você comprou '{veiculo[0]}'.")
    else:
        print("Compra cancelada.")
# =======================================
# PROGRAMA PRINCIPAL (LOOP DA APLICAÇÃO)
# =======================================
# Loop infinito para manter o sistema rodando até o usuário escolher sair
while True:
    menu()
    # Usuário escolhe uma opção
    opcao = input("Escolha uma opção: ")
    # Usamos match case (igual ao switch case)
    match opcao:
        case "1":
            vender_veiculo()
        case "2":
            alugar_veiculo()
        case "3":
            comprar_veiculo()
        case "4":
            print(f"\nSaldo atual: R$ {cliente['saldo']:.2f}")
        case "0":
            print("Saindo do sistema. Até logo!")
            break # Encerra o loop e finaliza o programa
        case _:
            print("Opção inválida. Tente novamente.")

 
