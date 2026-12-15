# Pauta de escrita: conteúdo novo aprovado

> Atenção: os números de capítulo e de arquivo nesta nota seguem a numeração anterior à
> reestruturação de 15/12/2026. A tabela de correspondência está em `05-plano-primeira-edicao.md`.

Aprovada pelo Felipe em 09/12/2026 ("gostei de tudo"). Junta as propostas de
`05-plano-primeira-edicao.md` (tabela "Conteúdo novo proposto") com os temas sugeridos em
09/12. Esta é a fila de trabalho do Claude, em qualquer interface (chat ou Claude Code).

## Como executar

Quando o Felipe disser "próxima tarefa" (ou equivalente):

1. Pegar o **primeiro item não marcado** da fila abaixo. Uma tarefa por vez.
2. **Pesquisar antes de escrever.** Buscar as fontes na web e em bases bibliográficas.
   Cada fonte nova entra no `referencias.bib` com o campo `CONFERIR`, como as outras.
   Nunca citar de memória sem conferir que a obra existe.
3. **Escrever seguindo o `CLAUDE.md`** (voz, estilo, sem travessão, ambientes do
   `livro.sty`, `\antesdepois` quando houver contraste, "Para ir além" no fim de capítulo).
4. **Nada de relato inventado.** Onde cabe uma história do Felipe, deixar
   `\rascunho{Relato: <pergunta>}` e acrescentar a pergunta em `06-roteiro-de-relatos.md`.
   Nada dos outros repositórios entra como fato.
5. **Capítulo novo:** criar o arquivo em `capitulos/` com sufixo de letra para não
   renumerar agora (por exemplo `19b-avaliar-respostas-de-ia.tex`) e incluir no
   `main.tex` na posição certa. A renumeração dos arquivos fica para quando o sumário
   estiver fechado, com aprovação do Felipe. Atualizar as remissões (`\veja`) nos
   capítulos vizinhos e o glossário se surgirem termos novos.
6. **Compilar** (`python compilar.py`), conferir que não há erro nem referência
   indefinida, informar o número de páginas.
7. **Fechar a tarefa:** marcar `[x]` aqui com a data, atualizar a tabela "Onde o livro
   está" em `05`, e resumir para o Felipe o que entrou, as fontes novas e os relatos
   pedidos. **Parar e esperar a revisão** antes da próxima tarefa, a menos que o Felipe
   diga para seguir.
8. Sem commit, a não ser que o Felipe peça.

Tamanho de referência: capítulo novo entre 2.000 e 3.000 palavras; expansão entre 300 e
900 palavras. Escopo maior que isso, perguntar antes.

## Fila

### Capítulos novos

- [x] **1. Dados não estruturados** (feito em 14/12/2026, `capitulos/15b-dados-nao-estruturados.tex`) (Parte III, depois do cap. 14 ou do 15). Antes:
  contratos, PDFs, e-mails, áudios e fotos ficavam fora do armazém. Depois: a IA extrai
  campos, classifica, transcreve e resume, e o resultado vira tabela. Tratar: o que muda
  na arquitetura (onde guardar o original e o extraído, linhagem do campo extraído), a
  qualidade da extração (amostragem e revisão humana, taxa de erro), custo por documento,
  dados sensíveis dentro de documentos. Ligações: caps. 13, 14, 15, 18, 25.
- [x] **2. Do notebook à produção** (feito em 14/12/2026, `capitulos/22b-do-notebook-a-producao.tex`) (Parte IV, depois do cap. 22). Ideia do Felipe de
  07/12; roteiro na tabela de `05`. Fontes: `chapman2000`, `sculley2015` (no `.bib`);
  pesquisar Amershi et al. (2019, engenharia de software para ML) e Kreuzberger et al.
  (2023, MLOps). Ligações: caps. 17, 20, 21, 22, 25.
- [x] **3. Avaliar respostas de IA** (feito em 14/12/2026, `capitulos/19c-avaliar-respostas-de-ia.tex`) (Parte III, depois do cap. 19). Teste determinístico
  contra avaliação: conjunto de perguntas com resposta conhecida, taxa de acerto,
  regressão a cada troca de modelo, de contexto ou de instrução, revisão humana por
  amostragem, avaliação feita por outro modelo e seus limites. Ligações: caps. 18, 19, 21.

### Expansões de capítulos existentes

- [x] **4. Camada semântica** (absorvida pela tarefa 26 em 14/12/2026: métrica definida na
  vitrine do BI e reaproveitada pelo ML e pelos agentes) (cap. 19, com remissão ao cap. 3). Métricas definidas uma
  vez, num lugar que pessoas, painéis e IA leem igual; por que a IA só responde bem
  "qual foi a receita" com isso.
- [ ] **5. Arquivos de instrução para agentes** (cap. 19, nova seção, e `\antesdepois`
  no cap. 31). Em 14/12 a tarefa 26 cobriu a descrição de visões e colunas para agentes
  (`COMMENT ON`, exemplos de pergunta); falta o arquivo de instrução em si. O `CLAUDE.md` deste repositório é o exemplo. Documentação com um leitor
  novo, versionada e revisada como código.
- [ ] **6. LGPD e dados no prompt** (cap. 15). O que pode sair da empresa para um modelo
  externo, anonimização e pseudonimização, contratos com fornecedores de IA, base legal.
  Pesquisar a LGPD (Lei 13.709/2018) e orientações da ANPD sobre IA. Não dar parecer
  jurídico; deixar `\pendente{}` onde precisar de advogado.
- [ ] **7. Limites para agentes** (cap. 15, "O que não se delega à IA", ou cap. 6).
  Credenciais, permissões mínimas, ações irreversíveis, quando parar e perguntar.
- [ ] **8. Contratos de dados** (caps. 15 e 21). Acordo entre quem produz e quem consome:
  esquema, semântica, frescor, dono; o que acontece quando a fonte muda.
- [ ] **9. Paridade entre ambientes** (caps. 20 e 22). O que só existe em produção não é
  testado. Base: Twelve-Factor App (entrada nova).
- [ ] **10. Registros de decisão (ADR)** (cap. 22, "Documentação viva"). Base: Nygard
  (2011), entrada nova.
- [ ] **11. Análise de incidente sem culpados** (cap. 22, "Observabilidade"). Base:
  `beyer2016`.
- [ ] **12. Frequência como configuração** (cap. 24, "O que as fontes permitem"). Atraso
  alvo por tabela; a cadeia inteira precisa acompanhar.
- [ ] **13. O dado que nasce fora do armazém** (cap. 23 ou 16). Coleta em campo,
  planilha-mestre com validação automática, aplicativos que funcionam sem conexão.
- [ ] **14. Dados públicos brasileiros e reprodutibilidade** (cap. 21, caixa, ou cap.
  24). IBGE, Banco Central e outras fontes oficiais; revisões das séries; falhar de forma
  explícita em vez de devolver valor aproximado.
- [ ] **15. Causalidade e experimentos** (cap. 17). Teste A/B, correlação contra causa,
  por que a IA acha padrões e não efeitos.
- [ ] **16. Dados espaciais e agricultura de precisão** (caixa no cap. 11 ou no 17). Da
  amostra de solo interpolada à recomendação: descritivo, preditivo e prescritivo num
  caso só. Pedir relato ao Felipe; ele trabalha com geoestatística.
- [ ] **17. Comunicar com dados** (cap. 29). Quando a IA já gera gráfico e resumo, o
  trabalho passa a ser escolher a pergunta e sustentar a conclusão na reunião.
- [ ] **18. R ao lado de SQL e Python** (caixa no cap. 9 ou no 10).
- [ ] **19. Ferramentas de integração antes e depois da IA** (ideia do Felipe, 09/12;
  expansão do cap. 4, "De ETL para ELT", com remissão aos caps. 23 e 25; se passar de
  900 palavras, perguntar se vira capítulo). Linha do tempo: ETL desenhado em ferramenta
  gráfica ou escrito sob medida; conectores gerenciados e ELT na nuvem (Fivetran, Airbyte,
  Stitch); replicação por captura de mudanças (CDC, a base do Qlik Replicate, vinda da
  Attunity); e o que muda com IA: conectores e mapeamentos de esquema gerados por IA,
  ingestão de documentos (liga com a tarefa 1), e a decisão de construir ou comprar
  (escrever um conector com IA ficou barato, mantê-lo quando a API muda continua caro).
  Contexto de mercado, com fontes e `CONFERIR`: a Qlik comprou a Talend (2023) e depois
  a Upsolver (conferir a data), apostando em Iceberg e tempo real; a Fivetran e a dbt Labs anunciaram
  a fusão em 13/10/2025 e a concluíram em 01/06/2026, com o discurso de "infraestrutura de
  dados para agentes". Tratar fusões e produtos como retrato datado ("em 2026"), sem tom
  de propaganda e sem recomendar fornecedor. Modelo de cobrança por linhas ativas e o
  efeito no custo: remissão ao cap. 25. Pedir relato ao Felipe: a escolha de uma
  ferramenta de ingestão, ou um conector que quebrou quando a fonte mudou.

- [ ] **20. Data Mesh e a estrutura dos times** (cap. 26). `dehghani2022` já está no
  `.bib` e nenhum capítulo cita. Data Mesh é uma resposta organizacional (domínios donos
  dos seus dados como produto), não uma técnica de modelagem; remissão ao cap. 2,
  seção "Além de Inmon e Kimball".
- [ ] **21. Activity Schema e One Big Table** (cap. 4 ou 13). O cap. 2 já cita o
  Activity Schema (`elsamadisi2021`) e remete ao cap. 4; falta explicar a ideia ali.

- [ ] **22. Reuniões de requisitos gravadas e resumidas por IA** (ideia do Felipe, 10/12;
  só anotada, desenvolver depois). Usar IA para gravar, transcrever e resumir as reuniões
  de levantamento de requisitos, e guardar esse material como contexto para a IA nas
  etapas seguintes (histórias, testes, documentação). Onde pode entrar: cap. 11
  (conhecer o negócio), cap. 19 (dados como contexto), cap. 21 (testes escritos a partir
  dos critérios combinados) ou caps. 28 e 29 (descoberta com o negócio). Pontos a
  tratar quando for escrever: consentimento e LGPD na gravação, resumo como rascunho que
  alguém revisa (a IA pode errar quem decidiu o quê), onde guardar e por quanto tempo,
  ligação com os arquivos de instrução (tarefa 5) e com a ideia de issue como contexto
  (`notas/08-issue-como-contexto.md`). Pedir relato ao Felipe.

- [ ] **23. O vocabulário dos agentes: nomes novos para ideias conhecidas** (ideia do
  Felipe, 13/12). Capítulo curto na Parte I, depois do cap. 6 (arquivo
  `06b-vocabulario-dos-agentes.tex`), e termos novos no glossário. Tese: quem trabalha
  com dados já conhece a maior parte dessas ideias com outro nome; mostrar a
  correspondência e o que de fato muda. Tabela de partida (refinar na escrita):
  prompt e instruções de sistema = briefing e manual de onboarding; janela de contexto =
  o que cabe numa reunião; RAG = consultar o dicionário de dados antes de responder;
  tool = função ou stored procedure com assinatura, mas a descrição vira a interface;
  MCP = driver ODBC/JDBC; skill = procedimento operacional padrão ou runbook, carregado
  sob demanda; AGENTS.md e CLAUDE.md = README e guia de contribuição; agente = job
  orquestrado (DAG) cujo caminho é decidido na execução; subagente = delegar a outro
  analista; hooks = triggers; permissões e guardrails = GRANT e menor privilégio;
  evals = testes de qualidade. Contexto histórico com fontes e `CONFERIR`: MCP aberto
  pela Anthropic em nov/2024 e doado em dez/2025 à Agentic AI Foundation (Linux
  Foundation), que nasceu com MCP, goose (Block) e AGENTS.md (OpenAI); Agent Skills
  lançadas em out/2025 e abertas como padrão em 18/12/2025 (agentskills.io). Texto
  datado ("em 2026"), neutro quanto a fornecedor, avisando que os nomes mudam e as ideias
  ficam. Ligações: tarefas 5 (arquivos de instrução), 7 (limites para agentes), 3
  (avaliar respostas de IA) e a camada de contexto. Relato: o Felipe vai pensar num
  exemplo (a primeira skill ou o primeiro conector que montou); deixar `\rascunho{}`.

- [ ] **24. Tokens: escolher o modelo e desenhar a tarefa para gastar menos** (ideia do
  Felipe, 13/12). Capítulo novo na Parte IV, depois do cap. 25 (arquivo
  `25b-economizar-tokens.tex`); o cap. 25 já tem a seção curta "Tokens no trabalho com
  dados" (`sec:tokens-dados`), que passa a remeter para cá. **Regra do capítulo: não citar
  nomes de modelos nem de fornecedores**, porque mudam em meses. Falar em classes
  (modelos pequenos e rápidos, intermediários, grandes e mais capazes) e em ordens de
  grandeza e proporções de preço, datadas ("em 2026"), nunca em preço absoluto.
  Roteiro possível:
  1. O que se paga: tokens de entrada, de saída e de raciocínio; por que a saída costuma
     custar mais; o que o cache de contexto barateia.
  2. Modelos diferentes para tarefas diferentes: classificar, extrair e resumir pedem
     pouco; planejar, escrever código difícil e decidir com ambiguidade pedem mais. Um
     modelo maior orquestrando e modelos menores executando partes. Esforço ou
     raciocínio ajustável como outro botão de custo.
  3. Ferramentas bem definidas: descrição clara evita chamadas erradas e repetidas;
     parâmetros que filtram na origem em vez de devolver a tabela inteira; respostas
     enxutas. Ligação com a tarefa 23 (vocabulário dos agentes).
  4. Outras técnicas: contexto mínimo e recuperação de trechos, skills carregadas sob
     demanda, instruções fixas em cache, processamento em lote quando não há pressa,
     saída estruturada e curta, compactar conversas longas.
  5. Medir: tokens e custo por tarefa concluída, não por chamada; trocar por um modelo
     menor só se ele passar na mesma avaliação (ligação com a tarefa 3).
  **Relato central: os testes do Felipe no Data Solo** com modelos mais e menos robustos.
  Não estão nos repositórios: pedir ao Felipe as tarefas testadas, as classes de modelo,
  a taxa de acerto, o custo e o tempo. Candidato a segundo relato, se ele quiser: a
  estimativa de custo e a escolha de esforço do validador de planilha da plataforma de
  safra (sem nomes). Sem os dados do Felipe, deixar `\rascunho{}`, nunca números
  inventados.

- [x] **25. Alucinações e modelos híbridos** (feito em 14/12/2026,
  `capitulos/19b-alucinacoes-e-modelos-hibridos.tex`) (ideia do Felipe, 13/12, de uma conversa com
  um amigo). Capítulo novo na Parte III, depois do cap. 19 e antes do capítulo de avaliar
  respostas de IA (tarefa 3). Roteiro possível:
  1. O que é alucinação e por que acontece: afirmações plausíveis e falsas, ditas com
     confiança. Fonte central: Kalai, Nachum, Vempala e Zhang (2025), "Why Language
     Models Hallucinate" (arXiv:2509.04664): a origem é estatística, e o treino e as
     avaliações premiam o chute em vez de admitir incerteza.
  2. Um caso real: Mata v. Avianca (2023), advogados multados em US$ 5.000 por citar
     decisões inventadas pela IA (fonte: a ordem do juiz P. Kevin Castel, 22/06/2023).
  3. Como a alucinação aparece no trabalho com dados: consulta que roda e responde
     errado (cap. 9), coluna ou métrica que não existe, número trocado num resumo,
     explicação convincente para um gráfico, referência inventada. Ligação com a seção
     do cap. 19 sobre o modelo só saber o que está no contexto (`sec:modelo-so-sabe`).
  4. Como cercar: contexto com fonte (e pedir a fonte), deixar a IA dizer "não sei",
     cálculos sempre por ferramenta (SQL, código) e nunca de cabeça, saída estruturada
     validada por regras, testes e avaliação (tarefa 3), revisão humana proporcional ao
     risco.
  5. **Modelos híbridos como caminho:** um motor determinístico, com as regras do
     domínio, decide ou calcula; o modelo de linguagem interpreta o pedido, conversa e
     explica. Base: IA neurossimbólica, Garcez e Lamb (2023), "Neurosymbolic AI: the 3rd
     wave", Artificial Intelligence Review 56(11), 12387-12406 (Luís Lamb é da UFRGS).
     Padrões práticos: a IA chama a regra como ferramenta; a regra valida o que a IA
     produziu; a IA só traduz o resultado da regra para linguagem natural.
  Candidatos a relato, a confirmar com o Felipe (não afirmar sem ele): o motor de
  recomendação do Data Solo, que é determinístico (matriz de correlação), com IA por
  cima; o validador de planilha da plataforma de safra, que combina regras e IA; a
  conversa com o amigo que originou a ideia. Todas as fontes com `CONFERIR`.

- [x] **26. Modelar para três consumidores: BI, ML e agentes** (feito em 14/12/2026,
  `capitulos/13b-modelar-para-tres-consumidores.tex`) (ideia do Felipe, 09/12).
  Capítulo novo na Parte III, depois do cap. 13 (medalhão), arquivo
  `13b-modelar-para-tres-consumidores.tex`. Absorve a tarefa 4 (camada semântica) e
  parte da 5. Tese: modelar para BI tradicional, para tabelas de ML e para agentes de IA
  são coisas diferentes, e a camada para IA não é um ouro mais refinado acima do ouro, é
  uma vitrine ao lado dele, para outro consumidor. **Nome da camada: "camada de
  contexto", confirmado pelo Felipe em 14/12/2026.** Evitar "Golden"
  (confunde com a camada ouro e com o "golden record" do cap. 14). Citar quem já propõe
  camadas acima do ouro, e mostrar a diferença: Logic2020 ("Platinum layer"), PwC
  (camadas semânticas acima do ouro) e Google ("The extended medallion architecture").
  Comparar as três vitrines numa tabela: grão, forma, preocupação central, metadado
  essencial (BI: estrela, somar certo; ML: entidade por data de corte, sem vazar o
  futuro; agentes: poucas visões estreitas e explicadas, descrição de cada coluna,
  unidade, valores possíveis, frescor, permissão). **Com exemplos de código e estruturas
  de tabela**, todos no mesmo domínio fictício (entregas): `fct_entregas` (BI),
  `ml_cliente_diario` com o rótulo (ML) e `ctx_cliente` com `COMMENT ON COLUMN` e
  `resumo_texto` (agentes), mais definições de métricas, exemplos de pergunta e
  consulta, resumos para busca semântica e visões com permissão por agente.
- [ ] **27. A frase da IBM de 1979** ("um computador nunca pode ser responsabilizado;
  portanto, um computador nunca deve tomar uma decisão gerencial"). Como epígrafe de
  seção ou citação no cap. 6 (estágio 4, IA proativa) ou no cap. 15 ("O que não se
  delega à IA"). Atribuir como "atribuída a um treinamento interno da IBM, 1979" e dizer
  que o arquivo da IBM não localizou o original (fonte: Simon Willison, 03/02/2025).
  Perguntar ao Felipe onde prefere, se não tiver decidido.
- [ ] **28. O conto "The Feeling of Power", de Asimov (1958)**, no cap. 9, perto da
  Katherine Johnson do cap. 1: uma sociedade que delegou toda conta aos computadores e
  esqueceu a aritmética, até um técnico redescobrir a conta com lápis e papel. Parágrafo
  curto, sem citar trechos longos do conto. Confirmar com o Felipe antes de escrever.

## Concluídas

(mover para cá, com a data, conforme forem feitas)

- 14/12/2026, tarefa 1: capítulo "Dados não estruturados: do documento à tabela"
  (`15b-dados-nao-estruturados.tex`, cap. 16 no PDF, cerca de 2.800 palavras), depois de
  Governança. Sete fontes novas com `CONFERIR` (sarawagi2008, xu2020, radford2023,
  narayan2022, arora2023, shankar2025, ji2023). Um relato pedido (roteiro, prioridade 2).
  Três termos no glossário. Remissões no cap. 19 e no "Como ler". Esperando revisão.
- 14/12/2026, tarefa 26 (absorve a 4): capítulo "Modelar para três consumidores: BI, ML e
  agentes" (`13b-modelar-para-tres-consumidores.tex`, cap. 14 no PDF, cerca de 3.000
  palavras de texto mais os exemplos de código), logo depois do medalhão. Nome "camada de
  contexto" confirmado pelo Felipe. Domínio fictício de entregas: `fct_entregas` com a
  métrica em YAML, `ml_cliente_diario` com rótulo e consulta com data de corte,
  `ctx_cliente` com `COMMENT ON`, exemplos de pergunta, `ctx_cliente_resumo` para busca
  semântica e visão por agente com `GRANT`. Tabela comparando as três vitrines e
  `\antesdepois`. Seis fontes novas com `CONFERIR` (logic2020platinum, pwcgold,
  googleextendedmedallion, anthropic2025ferramentas, saltzer1975, postgrescomment); as
  páginas da Logic20/20, da PwC e do Google bloquearam a leitura direta e foram lidas por
  resumos de busca, com um `\pendente{}` no texto. Achado: o guia do Google estende o ouro
  para projetos por domínio, ao lado do núcleo, e não propõe camada acima do ouro. Três
  termos no glossário (camada de contexto, data de corte, menor privilégio). Remissões nos
  caps. 13, 17, 19, 23 e no "Como ler". Um relato pedido (roteiro). Esperando revisão.
- 14/12/2026, tarefas 25, 2 e 3, pedidas juntas pelo Felipe (sem parada entre elas):
  - Tarefa 25: "Alucinações e modelos híbridos" (`19b`, cap. 22 no PDF, cerca de 2.200
    palavras). Definição e tipos (ji2023), a explicação estatística e a das avaliações que
    premiam o chute (kalai2025), o caso Mata v. Avianca (castel2023), seis formas da
    alucinação no trabalho com dados, seis defesas, modelos híbridos com IA neurossimbólica
    (garcez2023, com o paralelo de Kahneman conferido no texto do artigo) e três padrões,
    com exemplo em Python de prazo de entrega calculado por regra. Dois relatos pedidos.
  - Tarefa 3: "Avaliar respostas de IA" (`19c`, cap. 23 no PDF, cerca de 2.000 palavras).
    Teste contra avaliação, conjunto de avaliação com quatro tipos de caso (CheckList,
    ribeiro2020), conferência pelo resultado da consulta (li2023bird), código de avaliação,
    modelo como juiz e seus vieses (zheng2023, wang2024, shankar2024), regressão a cada troca
    e deriva do fornecedor (chen2024), revisão humana por amostragem. Passou a fechar a
    Parte III (o parágrafo de fecho saiu do cap. 19). Um relato pedido.
  - Tarefa 2: "Do notebook à produção" (`22b`, cap. 27 no PDF, cerca de 1.900 palavras).
    CRISP-DM e o estudo da Microsoft (amershi2019), o notebook como laboratório com os
    números de reprodutibilidade conferidos no artigo (pimentel2019: 24,11% e 4,03% de
    863.878 execuções), MLOps (kreuzberger2023) em cinco tarefas, deriva (gama2014), lista de
    testes (breck2017), desafios de implantação (paleyes2022), o que muda com a IA e uma
    definição de pronto para modelos. Um relato pedido.
  - 14 fontes novas com `CONFERIR`. Cinco termos no glossário (conjunto de avaliação,
    deriva de conceito, IA neurossimbólica, MLOps, notebook). Remissões nos caps. 9, 17, 18,
    19 e 22 e no "Como ler". Esperando revisão.
