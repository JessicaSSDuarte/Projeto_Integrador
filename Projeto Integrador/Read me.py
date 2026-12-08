# Projeto_Integrador
import json

# ==========================================
# BLOCO 1: CONFIGURAÇÃO E ARQUIVO
# Define o nome do arquivo onde as clínicas ficam salvas.
# ==========================================
ARQUIVO = "clinicas.json"


# ==========================================
# BLOCO 2: LEITURA E SALVAMENTO
# Lê os dados do JSON e salva alterações no arquivo.
# ==========================================
def ler():
    try:
        f = open(ARQUIVO, "r", encoding="utf-8")
        dados = json.load(f)
        f.close()
        return dados
    except:
        return []


def salvar(dados):
    f = open(ARQUIVO, "w", encoding="utf-8")
    json.dump(dados, f, indent=4, ensure_ascii=False)
    f.close()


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
        