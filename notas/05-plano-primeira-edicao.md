# Plano até a primeira edição

Revisão geral feita em 2026-12-06, com o livro inteiro lido e os outros repositórios
consultados como contexto. Este arquivo diz o que falta, em que ordem e quem faz o quê.
O calendário de divulgação continua em `04-lancamento.md`; os prazos abaixo seguem os
marcos de lá (T-0 = semana de 07/06/2027).

## Onde o livro está

| Item | Situação em 2026-12-15 |
|---|---|
| Estrutura | Reestruturado em 15/12/2026: 6 partes, 26 capítulos e conclusão (ver "Reestruturação de 15/12/2026" abaixo). Desde então, número de arquivo = número do capítulo no PDF. Notas anteriores a 15/12 usam a numeração antiga |
| Tamanho | cerca de 62 mil palavras; 272 páginas no PDF de rascunho (25/12) |
| Figuras de exemplo (06/12) | cap. 9: 3 tabelas com dados, junção e resultado da consulta errada; dbt com nomes fictícios: camadas (cap. 13), ambientes (20), testes por camada e YAML (21), linhagem, workflow e CI/CD (22), frescor das fontes e YAML (24). Destaque de YAML proposto em `amostra.tex`, esperando aprovação |
| Relatos (`relato`) | 1 redigido pelo Claude a partir dos registros das iterações (cap. 28, iterações que saíram do controle), esperando revisão do Felipe; relato dos snapshots de pátio no cap. 8 novo, aprovado por ele em 25/12, com exemplo de teste em dbt no cap. 19 novo; cerca de 45 `\rascunho{}` esperando o Felipe |
| `\pendente{}` | 16 nos capítulos em 14/12 (1 novo em `15b`, leitura de advogado; 1 novo em `13b`, conferir as propostas de camada acima do ouro; nenhum novo em `19b`, `19c` e `22b`) (2 das Partes I e II resolvidos em 06/12; os de lá que restam dependem do livro físico ou de advogado), mais prefácio, dedicatória, ISBN, ficha, revisor, capa |
| Referências | 164 entradas no `.bib` (em 14/12: 7 de `15b`, 6 de `13b` e 14 de `19b`, `19c` e `22b`) (3 novas do cap. 28 em 06/12: jeffries2001, anthropic2025contexto, cohn2005), todas ainda com `CONFERIR` (as 8 de documentação do dbt e do GitHub, de 06/12, tiveram a página aberta e o conteúdo conferido pelo Claude); lote das Partes I e II conferido pelo Claude em 06/12 (29 bateram, 7 com achados, 26 dependem de catálogo ou livro), ver `07-conferencia-referencias.md` |
| Seções novas (06/12) | cap. 28: "A issue como contexto" e "Pontos como limite de capacidade", com tabela de modelos de issue; "Como ler": "Este livro como contexto para a IA". Aprovadas pelo Felipe; rascunho em `08-issue-como-contexto.md` |
| Prefácio | só o roteiro |
| Epílogo | texto pronto, falta a aposta pessoal |
| Relato do cap. 5 (25/12) | "como eu aprendi", na seção "Aprender no trabalho" do cap. 5 novo, contado e aprovado pelo Felipe em 25/12 |

## Reestruturação de 15/12/2026

Feita a partir da revisão estrutural aprovada pelo Felipe. Objetivo: equilibrar o tamanho
dos capítulos (os primeiros eram bem mais curtos que os finais), juntar capítulos que eram
metades de um mesmo assunto e separar a parte de modelagem, que tinha 11 capítulos.

| Capítulo novo (arquivo) | Veio de (arquivos antigos) |
|---|---|
| **Parte I, De onde viemos** | |
| 01 Antes do dashboard | 01 (+ figura `pergunta-resposta`) |
| 02 O data warehouse | 02 |
| 03 Do self-service ao modern data stack | 03 + 04 (a seção de visualização foi para o 26; + figura `etl-elt`) |
| 04 A chegada da IA | 05 + 06 (+ caixa antes e depois no copiloto) |
| **Parte II, O que estudar** | |
| 05 Como se aprendia e como se aprende hoje | 07 + 08 (+ figura `duas-trilhas`) |
| 06 Ainda vale aprender a programar? | 09 |
| 07 Fundamentos e trilhas por carreira | 10 (sem "Conhecer o negócio") + 12 (+ tabela de Simpson, figura `carreiras`) |
| 08 Conhecer o negócio | 11 (+ tabela dos três domínios; o rótulo `sec:fund-negocio` aponta para cá) |
| **Parte III, A base: arquitetura e governança** (`parte:base`, nova) | |
| 09 Arquitetura medalhão, modelagem e camada semântica | 13 + seção "Camada semântica" do 23 |
| 10 Master data | 14 |
| 11 Governança | 15 (menos duas seções) + seção "Quem é dono de quê" do 23 |
| 12 Construir ou comprar | 16 + seções "aplicação interna" e "ferramentas" do 15 |
| **Parte IV, Um dado, vários consumidores** (`parte:modelagem`) | |
| 13 Modelar para três consumidores | 13b |
| 14 Modelagem para ciência de dados | 17 |
| 15 Dados para a IA | 18 + 19 |
| 16 Alucinações e modelos híbridos | 19b |
| 17 Dados não estruturados | 15b |
| **Parte V, Dados como software** (`parte:devops`) | |
| 18 Dados como código | 20 + 22 (menos "Documentação viva") |
| 19 Testes de dados e avaliação de IA | 21 + 19c |
| 20 Do notebook à produção | 22b |
| 21 Frequência de atualização | 24 |
| 22 Custo e consumo | 25 |
| **Parte VI, Times e fluxo de trabalho** (`parte:agil`) | |
| 23 Estrutura dos times | 26 |
| 24 Scrum com Kanban | 27 + 28 (menos a issue) |
| 25 A issue e a documentação como contexto (novo) | seção da issue do 28 + "Documentação viva" do 22 |
| 26 Na prática: visualização e engenharia | 29 + 30 + "visualização" do 03 + "fluxo único" do 23 |
| 27 Conclusão | 31 + 32 (epílogo vira a seção "Para onde vamos"; caem duas caixas antes e depois repetidas) |

Os rótulos antigos (`cap:...`, `sec:...`) foram mantidos, inclusive os dos capítulos
absorvidos, para não quebrar remissões. Só `cap:pipeline-dashboard` deixou de existir. Os arquivos antigos saíram do repositório. Numa cópia local que ainda os tenha,
`python limpar_obsoletos.py --apagar` remove os que sobrarem.

O texto técnico está maduro: argumento claro do começo ao fim, remissões entre capítulos,
fontes em quase todo conceito. O que separa o rascunho da primeira edição é, sobretudo,
a voz do autor (relatos, prefácio, apostas) e a conferência das fontes.

## Os três gargalos

1. **Relatos.** Só o Felipe pode escrevê-los, e são eles que tornam o livro diferente de
   um panorama genérico. O roteiro está em `06-roteiro-de-relatos.md`, com a pergunta de
   cada um e, quando existe, um projeto dos outros repositórios que pode servir de ponto
   de partida. Prazo: 15/02/2027 (T-16).
2. **Referências.** As 105 entradas precisam ser conferidas na fonte (autor, ano, título,
   editora, DOI, página das citações literais). O Claude faz a primeira passada com bases
   bibliográficas (OpenAlex, Crossref) e marca o que só o Felipe consegue checar (livros
   físicos, páginas). Prazo: 12/04/2027 (T-8).
3. **Parte V em modo genérico.** Os capítulos 28 a 31 foram montados com escolhas genéricas
   de Scrum com Kanban. Sem as escolhas reais (duração das iterações, colunas do quadro,
   limites de WIP, ritos, porcentagem de débito técnico), o diferencial prometido na
   proposta, "um modelo que outro time consegue copiar", não se cumpre.

## Cronograma

| Período | Felipe | Claude |
|---|---|---|
| até 20/12/2026 | Responder as perguntas da Parte V (caps. 28 a 31) e o relato central de master data (cap. 14) | Conferir as referências da Parte I e II; resolver os `\pendente{}` factuais |
| 04/01 a 31/01/2027 | Relatos das Partes III e IV; primeira versão do prefácio | Escrever as seções novas aprovadas (lista abaixo); conferir referências das Partes III a V |
| 01/02 a 15/02 | Relatos restantes, aposta do epílogo, revisão do "sobre o autor" | Encaixar os relatos, revisar coerência entre capítulos, atualizar o glossário |
| 16/02 a 28/03 | Ler o livro inteiro no papel (modo gráfica) e marcar o que mudar | Passada de estilo (regras do `CLAUDE.md`), cortes de repetição, remissões |
| até 29/03 (T-10) | Título final; plataforma e preço | Busca de títulos parecidos em livrarias |
| até 12/04 (T-8) | Checar o que ficou marcado como "só na fonte" | `pendentes=0` e nenhum `CONFERIR` |
| até 26/04 (T-6) | Revisor externo, ISBN, ficha catalográfica, capa | Aplicar a revisão externa |
| até 17/05 (T-3) | Prova impressa | Corrigir o que a prova mostrar |

Ritmo para cumprir 15/02: cerca de **cinco relatos por semana** em janeiro. Um relato não
precisa vir escrito: o Felipe conta a história (texto solto ou áudio transcrito) e o
Claude redige na voz dele, dentro da caixa `relato`, para revisão.

## Conteúdo novo proposto

**Atualização 09/12/2026:** o Felipe aprovou todos os temas desta tabela e os sugeridos em
09/12. A fila de execução está em `09-pauta-de-escrita.md`.

Temas que aparecem na prática dos outros repositórios e que o livro ainda não cobre. Todos
são opcionais e precisam do "sim" do Felipe antes de entrar. Nada dos repositórios entra
como fato: eles só mostram que o assunto é real e onde cabe um relato.

| Tema | Onde entra | Por que |
|---|---|---|
| Arquivos de instrução para agentes (o `CLAUDE.md` do próprio livro é um exemplo) | Cap. 19, nova seção, e uma caixa `\antesdepois` no cap. 31 | A documentação passou a ter um leitor novo; é contexto que o time versiona e revisa como código |
| Registros de decisão de arquitetura (ADR) | Cap. 22, seção "Documentação viva" | Explicam o porquê das escolhas, para pessoas e para agentes; base: Nygard (2011), entrada a criar com `CONFERIR` |
| Limites para agentes: credenciais, permissões mínimas, quando parar e perguntar | Cap. 15, em "O que não se delega à IA", ou cap. 6 | Um agente que tenta de novo com outra senha pode bloquear uma conta; o livro fala de alçadas para decisões de negócio, mas não para ações técnicas |
| Paridade entre ambientes (o que só existe em produção não é testado) | Cap. 20, "Desenvolvimento e produção", e cap. 22 | Erro comum em projetos com configuração diferente por ambiente; base: Twelve-Factor App, entrada a criar |
| Análise de incidente sem culpados | Cap. 22, "Observabilidade" | Fecha o ciclo teste, monitoramento, aprendizado; `beyer2016` já está no `.bib` |
| Frequência como configuração: atraso alvo por tabela, e a cadeia inteira precisa acompanhar | Cap. 24, "O que as fontes permitem" | Torna concreta a tese do capítulo: a frequência é decidida tabela por tabela, e cada uma depende das anteriores |
| O dado que nasce fora do armazém: coleta em campo, planilha-mestre com validação automática | Cap. 23 ou cap. 16 | O livro começa o fluxo na fonte já pronta; em agricultura, boa parte da qualidade se decide na coleta |
| Reprodutibilidade com dados públicos: falhar de forma explícita, revisões das fontes oficiais | Cap. 21, caixa `dica` | Uma série indisponível é melhor que um valor aproximado sem aviso; fontes oficiais revisam o passado |
| R ao lado de SQL e Python | Caixa no cap. 9 ou no cap. 10 | Resolve a decisão em aberto da proposta sem criar um capítulo; R continua forte em estatística e pesquisa |
| **Ideia do Felipe (07/12):** ciência de dados antes e depois da IA, do notebook de experimentação ao deploy completo da solução | Capítulo novo na Parte IV, depois do cap. 22 (título de trabalho: "Do notebook à produção"), ligado ao cap. 17 | O cap. 17 trata da modelagem (variáveis, vazamento, dívida técnica) mas o livro não cobre o caminho até produção. Roteiro possível: o ciclo clássico (CRISP-DM, `chapman2000`), o notebook como laboratório e por que ele não é produto, o que o deploy exige (empacotar, versionar dados e modelo, servir, monitorar deriva, retreinar), a dívida técnica de sistemas de ML (`sculley2015`, já no `.bib`), e o antes e depois: com IA, o protótipo sai em horas e o esforço se desloca para validação, testes e operação; agentes levam o notebook até o deploy, e alguém continua respondendo pelo modelo. Cabem relatos (modelos de fraude, de transações, de planejamento de equipes) e um `\antesdepois`. Fontes a pesquisar: Amershi et al. (2019) e Kreuzberger et al. (2023) |

## Revisão: o que já encontrei

- **Sobre o autor**: o `\pendente{conferir o nome exato do curso}` pode ser resolvido como
  Engenharia Agronômica (confirmar a grafia do diploma). O texto diz que o Felipe "lidera a
  área de analytics engineering"; vale atualizar para o cargo atual, sem nome de empresa.
- **Parte V**: o próprio capítulo 28 avisa que foi montado com escolhas genéricas. Até as
  respostas chegarem, não usar esses capítulos em post ou newsletter.
- **Epílogo**: entra no sumário como parte, sem número, mas não tem "Para ir além". Está
  certo assim; não precisa de leituras.
- **Capítulos curtos**: 23 (cerca de 850 palavras), 29 (cerca de 830) e 32 (cerca de 490)
  são os menores. Os dois primeiros crescem com os relatos centrais; não convém encher
  antes disso.
- **Decisões em aberto da proposta** (`01-proposta.md`): exercícios na Parte II, prefácio
  de convidado e tamanho alvo continuam sem resposta. Sugestão: sem exercícios na primeira
  edição (o livro não é curso), prefácio só do autor, alvo de 230 a 260 páginas no modo
  final.

## Como trabalhamos daqui em diante

Cada sessão tem um tipo, para não misturar pesquisa com voz do autor:

- **Sessão de relatos**: o Felipe escolhe dois a cinco itens do roteiro e conta as
  histórias. O Claude redige, o Felipe corrige, e o `\rascunho{}` correspondente sai.
- **Sessão de fontes**: o Claude confere um lote do `.bib` e informa o que mudou, o que
  não achou e o que precisa do livro físico. Só o Felipe remove um `CONFERIR`.
- **Sessão de escrita**: uma seção nova da lista acima, já aprovada, ou ajustes pedidos.
- **Sessão de revisão**: um capítulo ou uma parte lida de ponta a ponta, com as correções
  propostas antes de aplicar.

Ao fim de cada sessão: atualizar a tabela "Onde o livro está" deste arquivo e marcar no
roteiro os relatos concluídos.
