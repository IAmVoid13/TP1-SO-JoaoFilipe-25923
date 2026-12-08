#!/bin/bash
# dividir_dados.sh - Divide o corpus em 80% treino e 20% teste.
# Uso: ./dividir_dados.sh corpus/frasesPublico10000.txt
# O corpus tem paragrafos partidos em varias linhas e separados por linhas em
# branco. A unidade de divisao e o PARAGRAFO (1 por linha apos a juncao), para
# nao cortar frases e nao pôr partes do mesmo paragrafo em treino e teste.
# Estrategia: baralhar os paragrafos com uma "semente" fixa (reproduzivel) e
# cortar com head/tail nas proporcoes 80/20.

export LC_ALL=C.UTF-8
CORPUS=${1:-corpus/frasesPublico10000.txt}
mkdir -p dados

if [ ! -f "$CORPUS" ]
then
    echo "Erro: ficheiro $CORPUS nao existe"
    exit 1
fi

# juntar cada paragrafo (blocos separados por linhas em branco) numa so linha
gawk 'BEGIN{RS=""; FS="\n"} {gsub(/\n/," "); print}' "$CORPUS" > dados/paragrafos.tmp

total=$(wc -l < dados/paragrafos.tmp)
n_treino=$((total * 80 / 100))
n_teste=$((total - n_treino))

# 'yes 42' gera um fluxo constante: o shuf fica deterministico
shuf --random-source=<(yes 42) dados/paragrafos.tmp > dados/baralhado.tmp

head -n $n_treino dados/baralhado.tmp > dados/treino.txt
tail -n $n_teste  dados/baralhado.tmp > dados/teste.txt
rm dados/baralhado.tmp dados/paragrafos.tmp

echo "Total de paragrafos: $total"
echo "Treino: $(wc -l < dados/treino.txt) paragrafos"
echo "Teste:  $(wc -l < dados/teste.txt) paragrafos"
