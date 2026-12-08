#!/bin/bash
# criar_vocabulario.sh - Lista as palavras do treino com a sua frequencia.
# Saida (dados/vocabulario.txt): "frequencia palavra", da mais para a menos frequente.
# Empates desfeitos por ordem alfabetica (resultado sempre igual).

export LC_ALL=C.UTF-8
TREINO=${1:-dados/treino.txt}

grep -oE '[[:alpha:]]+' "$TREINO" |   # uma palavra por linha (so letras)
    gawk '{print tolower($0)}' |      # tudo em minusculas
    sort |                            # agrupar iguais
    uniq -c |                         # contar ocorrencias
    sort -k1,1nr -k2,2 |              # mais frequentes primeiro
    gawk '{print $1, $2}' > dados/vocabulario.txt

echo "Vocabulario: $(wc -l < dados/vocabulario.txt) palavras distintas"
