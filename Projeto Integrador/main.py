from clinicas import criar, listar, atualizar, aprovar, apagar

# ==========================================
# BLOCO 5: MENU PRINCIPAL
# Mostra as opções no terminal e chama cada função.
# ==========================================
while True:
    print("\n1-Criar | 2-Listar | 3-Atualizar | 4-Aprovar | 5-Apagar | 0-Sair")
    op = input("Opção: ").strip()

    if op == "1":
        criar()
    elif op == "2":
        listar()
    elif op == "3":
        atualizar()
    elif op == "4":
        aprovar()
    elif op == "5":
        apagar()
    elif op == "0":
        break
    else:
        print("Opção inválida.")
        