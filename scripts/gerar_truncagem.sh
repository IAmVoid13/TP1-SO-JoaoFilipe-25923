#!/bin/bash
# gerar_truncagem.sh - Abreviaturas por TRUNCAGEM (prefixos).
# Para cada palavra (das mais frequentes para as menos) escolhe-se o prefixo
# MAIS CURTO (>= 2 letras) que ainda nao esteja atribuido a outra palavra
# e que nao seja ele proprio uma palavra do vocabulario.
# Saida: resultados/abreviaturas_truncagem.txt  (abreviatura <TAB> palavra)

export LC_ALL=C.UTF-8
VOCAB=${1:-dados/vocabulario.txt}
mkdir -p resultados

gawk '
NR==FNR { existe[$2]=1; next }
{
    p = $2
    if (length(p) < 4) next
    for (k = 2; k < length(p); k++) {
        a = substr(p, 1, k)
        if (!(a in usada) && !(a in existe)) {
            usada[a] = 1
            print a "\t" p
            break
        }
    }
}' "$VOCAB" "$VOCAB" > resultados/abreviaturas_truncagem.txt

echo "truncagem: $(wc -l < resultados/abreviaturas_truncagem.txt) abreviaturas"
