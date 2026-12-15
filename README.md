# Automação Financeira: Saneamento e Padronização de Extratos (ETL)

Pipeline em Python desenvolvido para automatizar o tratamento e a padronização de extratos bancários em CSV antes da importação em sistemas ERP ou bancos de dados relacionais.

## Problema Resolvido

Rotinas departamentais de finanças frequentemente recebem arquivos CSV com formatações inconsistentes que geram erros na carga de dados:
* Datas em formatos mistos (`DD/MM/AAAA` e `AAAA-MM-DD`).
* Valores monetários em texto com símbolos (`R$`), separadores de milhar, vírgula decimal e negativos representados entre parênteses contábeis — ex.: `(45,90)`.
* Espaços em branco excedentes em descrições e categorias.

Este projeto automatiza o saneamento completo desses arquivos, entregando uma base limpa e padronizada pronta para conciliação.

## Estrutura do Projeto

```text
├── limpar_arquivo.py   # Regras de transformação e higienização com pandas
├── main.py             # Orquestrador do fluxo e validação de arquivos
├── requirements.txt    # Dependências do projeto
├── .gitignore          # Proteção contra exposição de caminhos e dados locais
└── paths.py            # (Ignorado pelo Git) Configuração local dos diretórios
```

## Tecnologias Utilizadas

* **Python 3**
* **Pandas** (manipulação e limpeza tabular)
* **Pathlib** (gerenciamento multiplataforma de diretórios)

## Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/nome-do-repositorio.git
   cd nome-do-repositorio
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure os caminhos locais:**
   Crie um arquivo `paths.py` na raiz do projeto (ignorado pelo controle de versão) apontando para seus arquivos CSV:
   ```python
   from pathlib import Path

   PASTA_DADOS = Path("diretorio_csv")
   ARQUIVO_SUJO = PASTA_DADOS / "extrato_sujo.csv"
   ARQUIVO_LIMPO = PASTA_DADOS / "extrato_limpo.csv"
   ```

5. **Execute a automação:**
   ```bash
   python main.py
   ```

## Exemplo de Transformação

**Entrada (`extrato_sujo.csv`):**
```csv
data;descricao;valor;tipo
05/11/2026;  PAGAMENTO FORNECEDOR ALPHA LTDA  ;"R$ 1.250,50";DEBITO
2026-11-06;TARIFA MANUTENCAO CONTA;"(45,90)";DEBITO
```

**Saída (`extrato_limpo.csv`):**
```csv
data,descricao,valor,tipo
2026-11-05,PAGAMENTO FORNECEDOR ALPHA LTDA,1250.5,DEBITO
2026-11-06,TARIFA MANUTENCAO CONTA,-45.9,DEBITO
```
