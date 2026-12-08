# Gera relatorio.pdf a partir dos scripts e dos resultados reais (corre apos executar_tudo.sh)
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, Table, TableStyle, PageBreak
from reportlab.lib import colors

R = os.path.join(os.path.dirname(__file__), "..")
def ler(p): return open(os.path.join(R, p), encoding="utf-8").read().rstrip()
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

ss = getSampleStyleSheet()
N = ParagraphStyle("N", parent=ss["Normal"], fontSize=10, leading=14, spaceAfter=6)
H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontSize=15, spaceBefore=12)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=11.5)
CODE = ParagraphStyle("C", fontName="Courier", fontSize=7.3, leading=8.8, backColor=colors.HexColor("#F3F3F3"),
                      borderPadding=4, spaceAfter=8)
S = []
def h1(t): S.append(Paragraph(t, H1))
def h2(t): S.append(Paragraph(t, H2))
def p(t): S.append(Paragraph(t, N))
def code(path): S.append(Preformatted(ler(path), CODE))
def tabela(linhas, larg=None):
    t = Table(linhas, colWidths=larg, hAlign="LEFT")
    t.setStyle(TableStyle([("FONTSIZE",(0,0),(-1,-1),9),("GRID",(0,0),(-1,-1),0.4,colors.grey),
                           ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#DDE6F0")),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold")]))
    S.append(t); S.append(Spacer(1, 8))

def exemplos(f, n=8):
    return [[a, b] for a, b in (l.split("\t") for l in ler(f).splitlines()[:n])]

# resultados reais
res = [l.split() for l in ler("resultados/resultados.txt").splitlines()[1:]]
res_ord = sorted(res, key=lambda r: float(r[4].rstrip("%")), reverse=True)
melhor = res_ord[0][0]

S.append(Paragraph("Trabalho Prático 1 - Sistemas Operativos", ss["Title"]))
S.append(Paragraph("Desenvolvimento e Avaliação de Abreviaturas para o Sistema Eugénio", ss["Heading2"]))
p("Escola Superior de Tecnologia e Gestão de Beja - Engenharia Informática<br/>Aluno: [nome e número] &nbsp;&nbsp; Repositório GitHub: [endereço]")

h1("1. Introdução")
p("Pessoas com dificuldades de comunicação usam sistemas de comunicação aumentativa e alternativa (CAA). Uma estratégia "
  "comum é a abreviatura, que reduz o número de caracteres escritos. Este trabalho gera, com ferramentas Linux "
  "(shell, grep, sort, uniq, awk), três dicionários de abreviaturas para o sistema Eugénio, e mede a poupança de "
  "caracteres ao simular a escrita de um texto de teste. Os dicionários têm duas colunas separadas por tabulação: "
  "abreviatura e palavra original.")

h1("2. Estudo sobre a utilização de abreviaturas")
p("Uma <b>abreviatura</b> é uma forma reduzida de uma palavra que o utilizador escreve e o sistema expande. Em CAA, a "
  "expansão de abreviaturas é uma forma de aumentar a taxa de comunicação, que na escrita assistida é muitas vezes "
  "inferior a 15 palavras por minuto (Beukelman e Light, 2020). A poupança de teclas é o indicador clássico para "
  "comparar tecnologias de apoio (Higginbotham, 1992).")
p("<b>Vantagens:</b> menos teclas e menos fadiga; mensagens mais rápidas; vocabulário frequente fica muito curto. "
  "<b>Limitações:</b> o utilizador tem de memorizar ou deduzir as abreviaturas; abreviaturas iguais para palavras "
  "diferentes geram ambiguidade; abreviaturas pouco intuitivas aumentam a carga cognitiva e os erros. "
  "Um princípio útil vem de Zipf (1949): as palavras mais frequentes devem ter as formas mais curtas, pois é aí que "
  "a poupança acumulada é maior. O impacto no esforço é medido aqui pela percentagem de caracteres poupados.")

h1("3. Metodologia")
p("Todos os scripts estão em <font name='Courier'>scripts/</font> e correm por ordem com "
  "<font name='Courier'>executar_tudo.sh</font>. O fluxo é: dividir o corpus (80/20), criar o vocabulário do "
  "<b>treino</b> com frequências, gerar os três dicionários e simular a escrita no <b>teste</b>. Os dicionários só "
  "usam dados de treino, por isso o teste mede o desempenho em texto não visto.")
p("<b>Regras comuns às três abordagens:</b> só se abreviam palavras com 4 ou mais letras; a abreviatura tem pelo menos "
  "2 letras e é mais curta que a palavra; não pode coincidir com uma palavra real do vocabulário; e cada abreviatura "
  "corresponde a uma só palavra (em caso de conflito fica a palavra mais frequente, porque o vocabulário é processado "
  "por ordem decrescente de frequência).")
h2("Criação do vocabulário (criar_vocabulario.sh)")
code("scripts/criar_vocabulario.sh")
p("O pipeline extrai palavras com <font name='Courier'>grep -oE</font>, converte para minúsculas, agrupa com "
  "<font name='Courier'>sort | uniq -c</font> e ordena por frequência decrescente, desempatando alfabeticamente.")
h2("Script de execução (executar_tudo.sh)")
code("scripts/executar_tudo.sh")

h1("4. Implementação da divisão treino/teste")
p("O corpus fornecido (<font name='Courier'>frasesPublico10000.txt</font>) tem parágrafos partidos em várias linhas e "
  "separados por linhas em branco. Dividir por linha cortaria frases ao meio e poria partes do mesmo parágrafo em treino e "
  "teste. Por isso, primeiro junta-se cada parágrafo numa só linha (<font name='Courier'>gawk</font> com "
  "<font name='Courier'>RS=\"\"</font>). Depois os parágrafos são baralhados com <font name='Courier'>shuf</font> e uma fonte "
  "aleatória fixa (<font name='Courier'>--random-source=&lt;(yes 42)</font>), o que torna o processo <b>reproduzível</b> e "
  "automático. Os primeiros 80% vão para <font name='Courier'>treino.txt</font> (<font name='Courier'>head</font>) e os "
  "restantes 20% para <font name='Courier'>teste.txt</font> (<font name='Courier'>tail</font>). Resultado: 1320 parágrafos, "
  "1056 de treino e 264 de teste. Baralhar evita que o teste fique só com o fim do corpus, que poderia ter outro tema.")
code("scripts/dividir_dados.sh")

h1("5. Implementação da abordagem 1 - Contração")
p("<b>Estratégia:</b> mantém-se a primeira letra e removem-se as vogais (incluindo acentuadas) do resto. A primeira letra "
  "fica sempre, para palavras iniciadas por vogal não perderem o início.")
tabela([["Abreviatura", "Palavra"]] + exemplos("resultados/abreviaturas_contracao.txt"), [4*cm, 5*cm])
p("<b>Vantagens:</b> o esqueleto consonântico é reconhecível ao ler. <b>Limitações:</b> o comprimento depende do número de "
  "consoantes, por isso palavras com muitas consoantes continuam longas (por exemplo, palavras com grupos consonânticos); "
  "palavras diferentes podem dar o mesmo esqueleto, e só uma fica com ele.")
code("scripts/gerar_contracao.sh")

h1("6. Implementação da abordagem 2 - Truncagem")
p("<b>Estratégia:</b> para cada palavra, por ordem de frequência, escolhe-se o <b>prefixo mais curto</b> (com pelo menos 2 "
  "letras) que ainda não pertença a outra palavra e que não seja uma palavra real. Assim a abreviatura é tão curta quanto "
  "possível sem perder a distinção entre palavras.")
tabela([["Abreviatura", "Palavra"]] + exemplos("resultados/abreviaturas_truncagem.txt"), [4*cm, 5*cm])
p("<b>Vantagens:</b> regra simples e previsível (o utilizador escreve o início da palavra). <b>Limitações:</b> a "
  "abreviatura de uma palavra depende de quais as palavras mais frequentes que já ocuparam os prefixos, e prefixos "
  "como 'co' ou 'pr' são partilhados por muitas palavras.")
code("scripts/gerar_truncagem.sh")

h1("7. Implementação da abordagem 3 - Estratégia livre")
p("<b>Fundamentação:</b> combina duas ideias. A primeira é o princípio do mínimo esforço de Zipf (1949): palavras mais "
  "frequentes recebem abreviaturas mais curtas. A segunda é que o esqueleto consonântico (abordagem 1) é mais "
  "informativo que o prefixo para quem lê. O método une a contração à truncagem.")
p("<b>Metodologia:</b> (1) calcula-se o esqueleto da palavra (primeira letra mais consoantes); (2) as abreviaturas "
  "candidatas são os prefixos do esqueleto, com 2, 3, 4... letras; (3) por ordem de frequência, cada palavra fica "
  "com a candidata mais curta ainda livre e que não seja palavra real.")
tabela([["Abreviatura", "Palavra"]] + exemplos("resultados/abreviaturas_metodo3.txt"), [4*cm, 5*cm])
code("scripts/gerar_metodo3.sh")

h1("8. Resultados experimentais")
p("<b>Simulação da escrita.</b> O script percorre o texto de teste e substitui cada palavra presente no dicionário pela "
  "abreviatura, mantendo pontuação e espaços. Poupança (%) = (caracteres original - caracteres abreviado) / "
  "caracteres original x 100.")
code("scripts/simular_escrita.sh")
tabela([["Abordagem", "Substituídas", "Chars original", "Chars abreviado", "Poupança"]] +
       [[r[0], r[1], r[2], r[3], r[4]] for r in res], [3.5*cm, 3*cm, 3.2*cm, 3.5*cm, 2.8*cm])
p("O vocabulário de treino tem 12688 palavras distintas. Número de abreviaturas geradas: contração 8996, truncagem "
  "10229, método 3 8528. As palavras do teste que não existem no treino ficam sem abreviatura.")

h1("9. Comparação das abordagens")
p(f"<b>Maior redução de caracteres:</b> segundo a tabela anterior, a abordagem com maior poupança é <b>{melhor}</b> "
  f"({res_ord[0][4]}), seguida de {res_ord[1][0]} ({res_ord[1][4]}) e {res_ord[2][0]} ({res_ord[2][4]}).")
p("<b>Abreviaturas mais intuitivas:</b> a truncagem é a mais fácil de prever (é o início da palavra), mas gera "
  "prefixos de 2 letras que se confundem entre palavras. A contração preserva a forma consonântica reconhecível, mas é "
  "menos previsível para quem escreve. O método 3 mantém o esqueleto consonântico, com formas curtas nas palavras "
  "frequentes.")
p("<b>Vantagens e limitações:</b> a contração poupa menos, porque o esqueleto completo continua longo em palavras com "
  "muitas consoantes. A truncagem cobre mais palavras (mais substituições) mas muitas abreviaturas ficam com 3 ou 4 "
  "letras porque os prefixos curtos já estão ocupados. O método 3 substitui menos palavras que a truncagem, mas cada "
  "substituição poupa mais, porque as palavras frequentes recebem as formas mais curtas; em contrapartida é o mais "
  "complexo de explicar e deixa sem abreviatura palavras cujo esqueleto não tem candidatas livres.")
p("<b>Mais adequada ao Eugénio:</b> com este corpus o método 3 é o que mais poupa e mantém o esqueleto consonântico, "
  "que é reconhecível; a truncagem é a alternativa mais simples de aprender, com poupança próxima. A escolha final "
  "depende de dar mais peso à poupança ou à previsibilidade.")

h1("10. Conclusões")
p("Foram implementados em shell/awk o processo de divisão 80/20, três geradores de dicionários e o simulador de "
  "escrita. Os resultados mostram que a escolha da técnica altera a poupança de caracteres e que a atribuição por "
  "frequência é um fator importante. Limitações: avalia-se apenas a poupança de caracteres, não a facilidade de "
  "aprendizagem nem o custo de ambiguidades; um trabalho futuro poderia medir erros de utilização.")

h1("11. Referências bibliográficas")
for r in ["Beukelman, D. R., &amp; Light, J. C. (2020). <i>Augmentative and Alternative Communication: Supporting Children "
          "and Adults with Complex Communication Needs</i> (5.ª ed.). Paul H. Brookes.",
          "Higginbotham, D. J. (1992). Evaluation of keystroke savings across five assistive communication technologies. "
          "<i>Augmentative and Alternative Communication, 8</i>(4), 258-272.",
          "Zipf, G. K. (1949). <i>Human Behavior and the Principle of Least Effort</i>. Addison-Wesley."]:
    p(r)

SimpleDocTemplate(os.path.join(R, "relatorio", "relatorio.pdf"), pagesize=A4, leftMargin=2*cm, rightMargin=2*cm,
                  topMargin=2*cm, bottomMargin=2*cm, title="TP1 - Abreviaturas Eugenio").build(S)
