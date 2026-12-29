# Validador de Esquema e Qualidade de Dados CSV (CLI)

Valida arquivos CSV contra um contrato em JSON (`schema.json`), linha a linha, sem parar no primeiro erro. Sai com código 0 se o arquivo passa e 1 se não passa. Python 3.10+.

Trabalho em grupo da disciplina de Engenharia de Software, UEPB.

Minha parte foi a técnica, junto com outro integrante, num grupo de três: a programação do validador, as regras de schema, tipos e domínio, o relatório e os códigos de saída.

## Funcionalidades
- Validação de cabeçalho (colunas obrigatórias, extras e duplicadas) e contagem de colunas por linha.
- Obrigatoriedade estrita (`required`), rejeitando células vazias, espaços em branco e marcadores como `NULL` e `NaN`.
- Tipagem primitiva (`string`, `integer`, `float`, `boolean` com `true/false`, `0/1`, `sim/não`) e datas reais (`date` com `format`).
- Restrições de domínio: `min`, `max`, `minLength`, `maxLength`, listas fechadas (`enum`), expressões regulares (`pattern`) e unicidade (`unique`).
- Relatório detalhado no terminal com opção de exportação em `.txt` (`--output`).
- Códigos de saída padronizados: `0` (aprovado) e `1` (inconsistências ou falha crítica).

## Requisitos e Instalação
- Python 3.10 ou superior
- Biblioteca jsonchema (pip install jsonschema)

```bash
git clone https://github.com/murilo-ds/validador-csv/
cd validador-csv
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Uso

```bash
python src/main.py exemplos/lancamentos_validos.csv exemplos/schema_financeiro.json
```

## Resultado

Com o exemplo da pasta `exemplos`, o validador aprova o arquivo válido com código de saída 0 e aponta linha, coluna e regra violada quando encontra inconsistência, saindo com código 1.
