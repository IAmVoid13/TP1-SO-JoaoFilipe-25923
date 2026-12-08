#!/bin/bash
# gerar_contracao.sh - Abreviaturas por CONTRACAO (remocao das vogais).
# Mantem sempre a 1.a letra (para palavras iniciadas por vogal nao ficarem vazias).
# Saida: resultados/abreviaturas_contracao.txt  (abreviatura <TAB> palavra)

export LC_ALL=C.UTF-8
VOCAB=${1:-dados/vocabulario.txt}
mkdir -p resultados

gawk '
function contrair(p,   resto) {
    resto = substr(p, 2)
    gsub(/[aeiouáàâãéêíóôõúü]/, "", resto)
    return substr(p, 1, 1) resto
}
NR==FNR { existe[$2]=1; next }          # 1.a leitura: palavras reais
{
    p = $2
    if (length(p) < 4) next             # palavras curtas nao compensam
    a = contrair(p)
    if (length(a) < 2 || length(a) >= length(p)) next   # sem poupanca
    if (a in existe) next               # nao pode ser uma palavra real
    if (a in usada) next                # ja pertence a palavra mais frequente
    usada[a] = 1
    print a "\t" p
}' "$VOCAB" "$VOCAB" > resultados/abreviaturas_contracao.txt

echo "contracao: $(wc -l < resultados/abreviaturas_contracao.txt) abreviaturas"
