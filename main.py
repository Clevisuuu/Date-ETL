import os

from dotenv import load_dotenv

from limpar_arquivo import limpar_arquivo


def main() -> None:
    load_dotenv()
    arquivo_sujo = os.getenv("ARQUIVO_SUJO")
    arquivo_limpo = os.getenv("ARQUIVO_LIMPO")

    limpar_arquivo(arquivo_sujo, arquivo_limpo)

    if not arquivo_sujo or not arquivo_limpo:
        raise ValueError("Os caminhos dos arquivos não foram encontrados nas variáveis de ambiente.")

    print("Iniciando tratamento do arquivo...")
    limpar_arquivo(arquivo_sujo, arquivo_limpo)
    print("Arquivo tratado com sucesso!")

if __name__ == "__main__":
    main()