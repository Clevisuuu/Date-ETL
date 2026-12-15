from limpar_arquivo import limpar_arquivo
from paths import ARQUIVO_LIMPO, ARQUIVO_SUJO


def main() -> None:
    if not ARQUIVO_SUJO.exists():
        raise ValueError("O arquivo para a conversão não foi encontrado. Verifique se o caminho do arquivo está correto.")

    print("Iniciando tratamento do arquivo...")
    limpar_arquivo(ARQUIVO_SUJO, ARQUIVO_LIMPO)
    print("Arquivo tratado com sucesso!")

if __name__ == "__main__":
    main()