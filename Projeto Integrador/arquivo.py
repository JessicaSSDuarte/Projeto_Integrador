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


