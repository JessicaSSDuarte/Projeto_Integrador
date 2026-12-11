from arquivo import ler, salvar

# ==========================================
# BLOCO 3: CRIAR E LISTAR (CREATE / READ)
# Cadastra novas clínicas e exibe as cadastradas.
# ==========================================
def criar():
    lista = ler()
    lista.append({
        "id": len(lista) + 1,
        "nome": input("Nome: ").strip(),
        "especialidade": input("Especialidade: ").strip(),
        "plano": input("Planos: ").strip(),
        "contato": input("Endereço e contato: ").strip(),
        "acesso": input("Acesso: ").strip(),
        "aprovada": False
    })
    salvar(lista)
    print("Criada!")


def listar():
    for c in ler():
        status = "Aprovada" if c["aprovada"] else "Pendente"
        print(c["id"], "-", c["nome"], "|", c["especialidade"], "|", c["plano"], "|", status)


# ==========================================
# BLOCO 4: ATUALIZAR, APROVAR E APAGAR (UPDATE / DELETE)
# Edita dados, aprova clínica ou remove pelo ID.
# ==========================================
def atualizar():
    lista = ler()
    listar()
    id_alvo = int(input("ID: "))
    for c in lista:
        if c["id"] == id_alvo:
            c["nome"] = input("Nome: ").strip() or c["nome"]
            c["especialidade"] = input("Especialidade: ").strip() or c["especialidade"]
            c["plano"] = input("Planos: ").strip() or c["plano"]
            c["contato"] = input("Endereço e contato: ").strip() or c["contato"]
            c["acesso"] = input("Acesso: ").strip() or c["acesso"]
            salvar(lista)
            print("Atualizada!")
            return
    print("Não encontrada.")


def aprovar():
    lista = ler()
    listar()
    id_alvo = int(input("ID: "))
    for c in lista:
        if c["id"] == id_alvo:
            c["aprovada"] = True
            salvar(lista)
            print("Aprovada!")
            return
    print("Não encontrada.")


def apagar():
    lista = ler()
    listar()
    id_alvo = int(input("ID: "))
    nova = [c for c in lista if c["id"] != id_alvo]
    salvar(nova)
    print("Apagada!")


