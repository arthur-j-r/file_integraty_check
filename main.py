import hashlib
import sys
import json
def carregar_arquivo(caminho_arquivo):
    with open(caminho_arquivo, 'rb') as arquivo:
        return arquivo.read()

def calcular_hash(conteudo):
    """Calcula o hash SHA-256 de uma string."""
    return hashlib.sha256(conteudo).hexdigest()

def atribuir_hash(caminho, hash_id): 
    dict_hash = {caminho: hash_id,}
    with open("hashes.json", 'r', encoding='utf-8') as arquivo:
        data = json.load(arquivo)
    data.update(dict_hash)
    with open("hashes.json", 'w', encoding='utf-8') as arquivo:
        json.dump(data, arquivo, indent=4)

def conferir_hash(caminho_arquivo, hash_calculado): 
    try:
        with open("hashes.json", 'r', encoding='utf-8') as arquivo:
            data = json.load(arquivo)
            if not caminho_arquivo in data:
                return 0
            elif data.get(caminho_arquivo) == hash_calculado:
                return 1
            else:
                return 2
    except FileNotFoundError:
        dados_iniciais = {}
        with open("hashes.json", 'w', encoding='utf-8') as arquivo:
            json.dump(dados_iniciais, arquivo, indent=4)
            return 0
def main():
    conteudo = carregar_arquivo(caminho_arquivo)
    hash_calculado = calcular_hash(conteudo)
    conferir = conferir_hash(caminho_arquivo, hash_calculado)
    return conteudo, hash_calculado, conferir


if __name__ == "__main__":
    if len(sys.argv) < 3 or len(sys.argv) > 3 or sys.argv[2] not in ["show", "write"]:
        print("Uso: python main.py <caminho_arquivo> [show OR write]")
        sys.exit(1)
    caminho_arquivo = sys.argv[1]
    modo = sys.argv[2]
    try:
        conteudo, hash_calculado, conferir = main()
        if modo == "show":
            if conferir == 0:
                print(f'Arquivo: {caminho_arquivo}')
                print("Status: hash não encontrado.")
                print("Hash não encontrado.")

            elif conferir == 1:
                print(f'Arquivo: {caminho_arquivo}')
                print("Status: integridade confirmada.")
                print("Integridade confirmada.")
            elif conferir == 2:
                print(f'Arquivo: {caminho_arquivo}')
                print("Status: integridade comprometida.")
                print("Integridade comprometida.")
        elif modo == "write":
            if conferir == 0:
                atribuir_hash(caminho_arquivo, hash_calculado)
                print(f'Arquivo: {caminho_arquivo}')
                print("Hash calculado e armazenado com sucesso.")
            elif conferir == 1:
                print(f'Arquivo: {caminho_arquivo}')
                print("Arquivo já possui hash armazenado. Nenhuma ação necessária.")
            elif conferir == 2:
                print(f'Arquivo: {caminho_arquivo}')
                print("Integridade comprometida. Nenhuma ação realizada.")
    except FileNotFoundError:
        print("Erro: Arquivo não encontrado.")
    except Exception as e:
        print(f"Erro inesperado: {e}")
