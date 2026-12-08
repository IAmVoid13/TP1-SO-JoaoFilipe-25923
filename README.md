# TP1 - Abreviaturas para o Sistema Eugénio

## Como executar (a partir da raiz do projeto)
1. O corpus oficial está em `corpus/frasesPublico10000.txt`.
2. `./scripts/executar_tudo.sh`
3. `python3 relatorio/gerar_relatorio.py` (regenera o PDF com os resultados reais)

Requisitos: bash, gawk, grep, sort, uniq, shuf (GNU coreutils), locale C.UTF-8.

## Ficheiros
- `scripts/dividir_dados.sh` - divisão 80/20 reproduzível -> `dados/treino.txt`, `dados/teste.txt`
- `scripts/criar_vocabulario.sh` - palavras + frequências do treino
- `scripts/gerar_contracao.sh`, `gerar_truncagem.sh`, `gerar_metodo3.sh` -> `resultados/abreviaturas_*.txt`
- `scripts/simular_escrita.sh` -> `resultados/resultados.txt`

A divisão treino/teste é feita por parágrafo (blocos separados por linhas em branco).
