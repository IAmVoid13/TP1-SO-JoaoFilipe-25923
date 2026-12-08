#!/bin/bash
# gerar_metodo3.sh - Metodo 3: esqueleto consonantico + atribuicao por frequencia.
# 1) Esqueleto = 1.a letra + consoantes do resto (ex.: comunicacao -> cmncc).
# 2) Candidatas = prefixos do esqueleto (2, 3, 4... letras).
# 3) Palavras mais frequentes primeiro (principio do minimo esforco de Zipf):
#    ficam com a candidata mais curta ainda livre.
# Saida: resultados/abreviaturas_metodo3.txt  (abreviatura <TAB> palavra)

export LC_ALL=C.UTF-8
VOCAB=${1:-dados/vocabulario.txt}
mkdir -p resultados

gawk '
function esqueleto(p,   resto) {
    resto = substr(p, 2)
    gsub(/[aeiouáàâãéêíóôõúü]/, "", resto)
    return substr(p, 1, 1) resto
}
NR==FNR { existe[$2]=1; next }
{
    p = $2
    if (length(p) < 4) next
    s = esqueleto(p)
    for (k = 2; k <= length(s) && k < length(p); k++) {
        a = substr(s, 1, k)
        if (!(a in usada) && !(a in existe)) {
            usada[a] = 1
            print a "\t" p
            break
        }
    }
}' "$VOCAB" "$VOCAB" > resultados/abreviaturas_metodo3.txt

echo "metodo3: $(wc -l < resultados/abreviaturas_metodo3.txt) abreviaturas"
