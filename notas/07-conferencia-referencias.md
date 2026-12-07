# Conferência de referências

Registro das passadas do Claude pelo `referencias.bib`. Regra: o Claude confere e anota;
o `note = {CONFERIR}` só sai quando o Felipe concordar. Para cada lote, a lista diz o que
bateu, o que divergiu e o que só se confere com o livro na mão.

## Lote 1: Partes I e II (caps. 1 a 12), 2026-12-06

62 obras citadas nesses capítulos. Artigos e anais conferidos no OpenAlex (título, autores,
ano, veículo, volume e páginas); o resto na web. O artigo do Luhn foi lido no PDF
digitalizado da IBM.

### Bateram sem divergência (29)

Pode tirar o `CONFERIR` se estiver de acordo. O DOI está aqui para o caso de decidirmos
imprimi-los (ver "Proposta" no fim).

| Chave | DOI ou identificador |
|---|---|
| luhn1958 | 10.1147/rd.24.0314 (IBM Journal, out. 1958) |
| ackoff1967 | 10.1287/mnsc.14.4.b147 |
| gorry1971 | sem DOI; o OpenAlex tem a versão de working paper do MIT, mas Sloan Management Review 13(1), 55-70 é a referência usual |
| keen1978 | livro; título, ano e editora conferem |
| stolte2002 | 10.1109/2945.981851 |
| ghemawat2003 | 10.1145/945445.945450 |
| melnik2010 | 10.14778/1920841.1920886 |
| gupta2015 | 10.1145/2723372.2742795 |
| dageville2016 | 10.1145/2882903.2903741 |
| vaswani2017 | arXiv:1706.03762 |
| brown2020 | arXiv:2005.14165 |
| yu2018 | 10.18653/v1/D18-1425 |
| li2023bird | 10.52202/075280-1835 |
| peng2023 | arXiv:2302.06590 (o texto diz 56% mais rápido; o artigo, 55,8%) |
| becker2025 | arXiv:2507.09089 |
| parasuraman2000 | 10.1109/3468.844354 (já estava no `.bib`) |
| parasuraman2010 | 10.1177/0018720810376055 |
| feng2025 | arXiv:2506.12469 |
| ericsson1993 | 10.1037/0033-295X.100.3.363 |
| bjork1994 | 10.7551/mitpress/4561.003.0011 |
| bastani2025 | 10.1073/pnas.2422633122 |
| lee2025 | 10.1145/3706598.3713778 |
| pearce2022 | 10.1109/SP46214.2022.9833571 (o texto diz cerca de 40%; confere) |
| perry2023 | 10.1145/3576915.3623157 |
| bickel1975 | 10.1126/science.187.4175.398 |
| wang1996 | 10.1080/07421222.1996.11518099 |
| codd1970 | 10.1145/362384.362685 |
| devlin1988 | 10.1147/sj.271.0060 |
| armbrust2021 | sem DOI; PDF em cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf |

### Divergências e achados (decidir)

| Chave | O que encontrei | Sugestão |
|---|---|---|
| shen2026 | O título no arXiv é *How AI Impacts Skill Formation*. O título que estava no `.bib` é o do texto de divulgação. Os números citados no cap. 8 (50% contra 67%, maior perda em depuração, sem ganho de tempo significativo) batem com o resumo. | **Já corrigi o título.** Conferir e tirar o `CONFERIR`. |
| dellacqua2023 | O working paper saiu publicado: *Organization Science*, 2026, DOI 10.1287/orsc.2025.21838, com "Artificial Intelligence" por extenso no título. | Citar a versão publicada (vira `dellacqua2026`) ou manter o working paper. Eu ficaria com a publicada. |
| dean2004 | O OpenAlex só acha a versão da *Communications of the ACM* (2008). A de 2004 é dos anais do OSDI, pp. 137-150. | Manter 2004 (é a data histórica) e acrescentar as páginas. |
| chamberlin1974 | O OpenAlex registra 1976 para o DOI 10.1145/800296.811515, mas o workshop SIGFIDET foi em 1974 e a própria literatura cita 1974. Parece erro de metadado do OpenAlex. | Conferir a data na ACM Digital Library antes de tirar o `CONFERIR`. |
| laney2001 | Não está em base bibliográfica (nota de pesquisa do META Group, que não está mais no arquivo do Gartner). Data: 6 fev. 2001. O próprio Laney republicou o texto em 2012 no blog da AIIM. | Acrescentar a data completa e, como `url`, a republicação do autor. |
| computerworld2006 | Existe: 23 out. 2006, entrevista de Howard Dresner a China Martens (IDG News Service). Há crítica da época dizendo que Dresner só reaproveitou o termo, o que o cap. 1 já reconhece. | Pôr Martens como autora em vez de "Computerworld". |
| lgpd2018 | O texto compilado foi alterado pela Lei 15.352, de 2026 (art. 5º, VIII e XIX, e outros). Os artigos citados no cap. 9 (5º, VII; 7º; 33; 39) não foram alterados. | Citar o texto compilado, com `url` do Planalto e data de acesso. |

### Não conferidos nesta passada (livros e páginas na web)

Precisam de catálogo (ISBN, edição) ou do livro físico. Fica para o próximo lote:

- **Livros:** devens1865, tufte1983, few2006, knaflic2015, mckinney2022, wickham2023,
  kernighan1978, huff1954, kahneman2011, minto2009, provost2013, inmon1992, inmon2001,
  inmon2005, kimball1996, kimball2013, linstedt2015, reis2022.
  Dúvida específica: **minto2009**, a 3ª edição da *Pyramid Principle* parece ser de 2002;
  a de 2009 pode ser reimpressão. Conferir na ficha do exemplar usado.
- **Relatórios e normas:** codd1993, chapman2000, sae2021 (J3016_202104), owasp2025
  (publicada em nov. 2024, com ano 2024 no `.bib`: está certo).
- **Páginas na web:** power2007, dixon2010, kaminsky2019, willison2025.

### `\pendente{}` das Partes I e II

| Onde | Situação |
|---|---|
| Cap. 1, definição de Luhn | **Resolvido.** A definição está na p. 314 e Luhn a tirou do *Webster's New Collegiate Dictionary* (nota 1 do artigo). O texto agora diz isso e cita a página. |
| Cap. 2, proliferação de extrações | **Fonte achada:** Inmon, cap. 1, "teia de aranha" da arquitetura de evolução natural e a falta de credibilidade dos dados. Texto escrito; falta só a página na 4ª edição (livro físico). |
| Cap. 2, definição de data warehouse | Só no livro físico: página na 4ª edição. As fontes secundárias trocam a ordem de "variável no tempo" e "não volátil". |
| Cap. 2, aquisições de 2007 e 2008 | **Resolvido.** Oracle e Hyperion (anúncio em 1º mar. 2007), IBM e Cognos (anúncio em 12 nov. 2007, fechamento em 31 jan. 2008), SAP e Business Objects (comunicado de 16 jan. 2008). Três entradas novas no `.bib`, com os comunicados arquivados na SEC, todas com `CONFERIR`. |
| Cap. 9, Kernighan e Plauger | Frase ajustada para "duas vezes mais difícil", que é a formulação do original. Página só no livro: fontes secundárias apontam cap. 2, p. 10, da 2ª edição. |
| Cap. 9, LGPD | **Reescrito com base no texto da lei:** tratamento precisa de base legal (art. 7º); o fornecedor é operador e segue as instruções da empresa (arts. 5º, VII, e 39); servidores fora do país são transferência internacional (art. 33). Ficou um pendente para um advogado ler antes da impressão. |

### Proposta (precisa do "sim" do Felipe)

Imprimir o DOI de todos os artigos na bibliografia. Hoje só `parasuraman2000` tem DOI, e o
estilo já o imprime, o que deixa a bibliografia desigual. As opções são acrescentar o DOI
em todos (mais útil para o leitor que quer achar a fonte) ou desligar a impressão de DOI no
`livro.sty` (`doi=false`, bibliografia mais limpa no papel). Como mexe no visual, testar
antes em `estilo/amostra.tex`.
