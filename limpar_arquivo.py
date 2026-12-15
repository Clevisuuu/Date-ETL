import os

import pandas as pd
from dotenv import load_dotenv

load_dotenv()
arquivo_sujo = os.getenv("ARQUIVO_SUJO")
arquivo_limpo = os.getenv("ARQUIVO_LIMPO")

df = pd.read_csv(arquivo_sujo, sep=";")

def limpar_arquivo(arquivo_sujo: str, arquivo_limpo: str) -> None:
        df = pd.read_csv(arquivo_sujo, sep=";")

        # Realiza a formatação da data, mudando os formatos irregulares para o padrão YYYY-MM-DD
        df["data"] = pd.to_datetime(df["data"], format="mixed", dayfirst=True).dt.strftime("%Y-%m-%d")

        # Remove espaços em branco no início e no final das strings nas colunas "descricao" e "tipo"
        df["descricao"] = df["descricao"].str.strip()
        df["tipo"] =  df["tipo"].str.strip()
        # Normaliza o valor monetário, removendo o símbolo de moeda, pontos e vírgulas, e convertendo para float
        df["valor"] = (
            df["valor"]
            .str.replace("R$", "", regex=False)
            .str.replace(".", "", regex=False)
            .str.replace("(", "-", regex=False)
            .str.replace(")", "", regex=False)
            .str.replace(",", ".", regex=False)
            .str.strip()
            .astype(float)
        )
        # Cria um arquivo CSV com os dados limpos, sem o índice
        df.to_csv(arquivo_limpo, index=False)