#!/bin/bash
# executar_tudo.sh - Corre todo o pipeline. Uso: ./scripts/executar_tudo.sh [corpus]
# (executar a partir da raiz do projeto)
CORPUS=${1:-corpus/frasesPublico10000.txt}
./scripts/dividir_dados.sh "$CORPUS" &&
./scripts/criar_vocabulario.sh &&
./scripts/gerar_contracao.sh &&
./scripts/gerar_truncagem.sh &&
./scripts/gerar_metodo3.sh &&
./scripts/simular_escrita.sh
