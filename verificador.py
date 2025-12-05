import json
import os

# --- CONFIGURAÇÃO ---
ARQUIVO_FOLLOWING = "arquivosJson/following.json"
ARQUIVO_FOLLOWERS = "arquivosJson/followers_1.json"
ARQUIVO_RESULTADO_TXT = "nao_seguem_de_volta.txt"


def extrair_usernames(caminho_arquivo, tipo_leitura):
    """
    Lê o JSON e extrai usernames baseado no tipo de arquivo.
    tipo_leitura: 'followers' (usa value) ou 'following' (usa title)
    """
    if not os.path.exists(caminho_arquivo):
        print(f"ERRO: Arquivo '{caminho_arquivo}' não encontrado.")
        return set()

    print(f"Lendo {caminho_arquivo}...")
    usernames = set()

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)

        lista_dados = []
        if isinstance(dados, list):
            lista_dados = dados
        elif isinstance(dados, dict):
            for key in dados:
                if isinstance(dados[key], list):
                    lista_dados = dados[key]
                    break
        
        count = 0
        for item in lista_dados:
            username = None
            
            if tipo_leitura == 'followers':
                try:
                    username = item["string_list_data"][0]["value"]
                except (KeyError, IndexError, TypeError):
                    continue

            elif tipo_leitura == 'following':
                try:
                    username = item.get("title")
                except AttributeError:
                    continue

            if username:
                usernames.add(username)
                count += 1

        print(f"  -> {count} usuários encontrados usando lógica '{tipo_leitura}'.")
        return usernames

    except json.JSONDecodeError:
        print(f"ERRO: O arquivo {caminho_arquivo} não é um JSON válido.")
        return set()
    except Exception as e:
        print(f"ERRO desconhecido ao ler {caminho_arquivo}: {e}")
        return set()


def main():
    print("=== VERIFICADOR DE SEGUIDORES ===\n")

    # 1. Usa lógica do title
    set_following = extrair_usernames(ARQUIVO_FOLLOWING, tipo_leitura='following')
    
    # 2.Usa lógica do value
    set_followers = extrair_usernames(ARQUIVO_FOLLOWERS, tipo_leitura='followers')

    # Validação
    if not set_following:
        print(f"AVISO: Nenhum username encontrado em {ARQUIVO_FOLLOWING} (verifique se 'title' é o campo correto).")
    if not set_followers:
        print(f"AVISO: Nenhum username encontrado em {ARQUIVO_FOLLOWERS}.")

    if not set_following or not set_followers:
        print("\nImpossível comparar. Verifique os arquivos.")
        return

    # 3. Estatísticas
    print("\n-----------------------------------")
    print(f"Você segue: {len(set_following)}")
    print(f"Te seguem:  {len(set_followers)}")
    print("-----------------------------------\n")

    # 4. Comparação (Quem você segue - Quem te segue)
    traidores = set_following - set_followers
    lista_final = sorted(list(traidores))

    print(f"=== {len(lista_final)} pessoas não te seguem de volta ===")
    
    try:
        with open(ARQUIVO_RESULTADO_TXT, 'w', encoding='utf-8') as f:
            f.write(f"Total: {len(lista_final)}\n")
            f.write("-----------------------------------\n")
            for usuario in lista_final:
                print(f"- {usuario}")
                f.write(f"{usuario}\n")
        print(f"\nSucesso! Lista salva em '{ARQUIVO_RESULTADO_TXT}'")
    except Exception as e:
        print(f"Erro ao salvar arquivo txt: {e}")

if __name__ == "__main__":
    main()