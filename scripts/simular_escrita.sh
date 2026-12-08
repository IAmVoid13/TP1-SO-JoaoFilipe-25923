#!/bin/bash
# simular_escrita.sh - Simula a escrita do ficheiro de teste com cada dicionario.
# Cada palavra do texto que exista no dicionario e substituida pela abreviatura;
# pontuacao e espacos mantem-se. Metricas por abordagem:
#   palavras substituidas, caracteres original, caracteres abreviado, poupanca %.
# Saida: ecra + resultados/resultados.txt

export LC_ALL=C.UTF-8
TESTE=${1:-dados/teste.txt}
SAIDA=resultados/resultados.txt

printf "%-12s %12s %14s %14s %10s\n" Abordagem Substituidas Chars_original Chars_abreviado "Poupanca%" > $SAIDA

for metodo in contracao truncagem metodo3
do
    gawk -v nome=$metodo -F'\t' '
    NR==FNR { dic[$2] = $1; next }       # dic[palavra] = abreviatura
    {
        orig += length($0)
        resto = $0; saida = ""
        while (match(resto, /[[:alpha:]]+/)) {
            antes = substr(resto, 1, RSTART-1)
            w = substr(resto, RSTART, RLENGTH)
            lw = tolower(w)
            if (lw in dic) { w = dic[lw]; subst++ }
            saida = saida antes w
            resto = substr(resto, RSTART+RLENGTH)
        }
        saida = saida resto
        abrev += length(saida)
    }
    END {
        poup = (orig > 0) ? (orig - abrev) / orig * 100 : 0
        printf "%-12s %12d %14d %14d %9.2f%%\n", nome, subst, orig, abrev, poup
    }' resultados/abreviaturas_$metodo.txt "$TESTE" >> $SAIDA
done

cat $SAIDA
