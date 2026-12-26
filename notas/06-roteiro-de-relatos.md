# Roteiro de relatos

> Atenção: os números de capítulo e de arquivo nesta nota seguem a numeração anterior à
> reestruturação de 15/12/2026. A tabela de correspondência está em `05-plano-primeira-edicao.md`.

Todos os `\rascunho{}` do livro que dependem da experiência do Felipe, em ordem de
prioridade. Cada item traz a pergunta a responder e, quando existe, um projeto dos outros
repositórios que pode lembrar a história. **O ponto de partida é só uma lembrança**: o
relato é o que o Felipe contar, e nada dos repositórios entra no livro como fato.

Regras de sempre: sem nome de empresa, cliente, colega ou sistema interno; números só em
ordem de grandeza. Quando o relato estiver no texto, marcar `[x]` e apagar o `\rascunho{}`.

Como responder: texto solto, tópicos ou áudio transcrito. Três ou quatro frases por
pergunta já bastam para o Claude redigir a primeira versão.

## Prioridade 1: sem estes o livro não fecha

### Abertura e fechamento

- [ ] **Prefácio.** Por que escrevi este livro, para quem, o que ele é e o que não é.
  Qual foi o incômodo que começou tudo? Agradecimentos aqui ou no fim?
- [ ] **Epílogo, a aposta.** Para os próximos anos, em primeira pessoa e assumida como
  aposta. O que vai parecer ingênuo, daqui a cinco anos, no que está escrito?
- [ ] **Sobre o autor.** Grafia do curso; cargo atual; citar ou não as empresas; e-mail;
  mestrado. Foto em `figuras/autor.jpg`.
- [ ] **Dedicatória.**

### Parte V: o modelo que eu usei (caps. 28 a 31)

- [ ] **Cap. 28, cadências.** (06/12: duas semanas confirmado no texto da seção de pontos.) Quanto durava a iteração? Que ritos existiam, com que
  frequência e duração? Havia algum rito próprio, como refinamento com o negócio?
- [ ] **Cap. 28, quadro.** Quais eram as colunas, os limites de WIP, a ferramenta, as
  raias ou classes de serviço?
- [ ] **Cap. 28, implantação.** O que mudou em relação ao Scrum anterior, como o time e o
  negócio reagiram, o que melhorou nos indicadores?
- [ ] **Cap. 28, iterações fora do controle.** Relato redigido pelo Claude em 06/12 a partir
  dos registros das iterações (teto de 8 pontos ultrapassado, trabalho reativo, passagem de
  iterações de uma semana para duas). Falta o Felipe revisar e tirar o `
ascunho{}`.
- [ ] **Cap. 28, a issue como contexto.** Quando percebi que issues e documentação viraram
  contexto para a IA; o guia do time virando instruções para o agente; uma issue bem escrita
  e uma mal escrita; a automação que sobrescrevia as descrições.
- [ ] **Cap. 29, relato central.** Um projeto de visualização do pedido à entrega: o pedido
  original, o que a descoberta revelou, o protótipo, como foi fatiado, o que veio depois.
- [ ] **Cap. 30, débito técnico.** Havia uma porcentagem fixa da iteração para débito? Qual?
- [ ] **Cap. 30, sustentação.** Raias, rodízio ou outra forma? Por quê?
- [ ] **Cap. 30, relato central.** Um projeto de engenharia: como virou histórias, que
  débito foi assumido, como a sustentação foi organizada.
- [ ] **Cap. 31, seis exemplos curtos** (um por seção): como mudou o tamanho das histórias;
  um erro de código gerado por IA pego na revisão; testes escritos antes encurtando a
  validação; como passei a acompanhar consumo; o cuidado novo que mais custou aprender.
  Decidir também o título: pessoal ou "no trabalho com dados".

### Relatos que sustentam teses do livro

- [ ] **Cap. 14, master data puxado por projeto** (o mais importante do capítulo). O projeto
  de negócio, o domínio que ele puxou, quanto tempo levou, quem validou, o que foi
  reaproveitado depois. *Ponto de partida:* a apresentação sobre master data guardada no
  projeto dbt.
- [x] **Cap. 11, três domínios** (cap. 8 na numeração nova; feito em 25/12/2026). Relato dos
  snapshots repetidos do inventário de pátio, contado pelo Felipe em 25/12, com remissão ao
  exemplo de teste em dbt do cap. 19 novo (`sec:dado-repetido`). O Felipe disse que o relato
  não precisa ser do agro: não é mais um caso por domínio, e outros são opcionais.
  *Detalhes que ele ainda não contou, fora do texto:* se o passo que falhou deu algum aviso;
  se a regra bloqueia ou só marca a foto repetida, e o que acontece com o pátio parado.
  *Pontos de partida para outros:* recomendação agronômica e coleta de solo (agricultura);
  fraude e cobrança (finanças).
- [ ] **Cap. 24, abertura.** Um pedido de "tempo real" que, olhando o uso, era uma reunião
  semanal. *Ponto de partida:* a escolha de atraso alvo das tabelas dinâmicas no projeto dbt.

## Prioridade 2: recomendados

| Feito | Cap. | Seção | Pergunta | Ponto de partida |
|---|---|---|---|---|
| [ ] | 2 | Fatos, dimensões e granularidade | Um erro de grão que levou um número errado a uma reunião | |
| [ ] | 2 | Inmon ou Kimball? | Na minha prática, qual abordagem aparece hoje, e por quê | Camadas do projeto dbt |
| [ ] | 3 | Mil dashboards | Números divergentes entre áreas ou painéis duplicados, e como se resolveu | |
| [ ] | 4 | De ETL para ELT | Montar ou migrar uma plataforma na nuvem: o que deu certo, o que surpreendeu no custo | Projeto dbt, armazém montado do zero |
| [ ] | 5 | O copiloto | O primeiro uso de IA que economizou tempo de verdade, e o primeiro erro dela que quase passou | |
| [x] | 7 | Aprender no trabalho | Como eu entrei na área, a primeira ferramenta, o problema que me levou ao SQL. Feito em 25/12/2026: está no cap. 5 da numeração nova. Ele não contou, e ficou fora do texto: o que aprendeu com alguém mais experiente e o que faria diferente hoje | |
| [ ] | 13 | Inmon e Kimball | Como organizei as camadas num projeto real, a regra de nomes que funcionou | Contrato de três camadas do projeto dbt |
| [ ] | 13b | Por onde começar | Uma tabela feita para um consumidor (BI, modelo de ML ou assistente de IA) que foi entregue a outro e não serviu: o que faltou, o que o consumidor errou, o que foi refeito. Ou como separei as vitrines num projeto | |
| [ ] | 14 | Como era visto | Um problema concreto causado pela falta de master data | |
| [ ] | 14 | O que a IA muda | Onde a IA encurtou a conciliação e onde errou | |
| [ ] | 15 | Steward como revisor | Descrições geradas por IA e revisadas, ou classificação de dados sensíveis | |
| [ ] | 15b | Por onde começar | Um tipo de documento que vi ou ajudei a transformar em tabela (laudos, contratos, notas, atas, áudios): o que se queria responder, como era antes, o que foi extraído, como a qualidade foi conferida, o que deu errado | Laudos de análise de solo da recomendação agronômica |
| [ ] | 19 | Organizar para a IA | O que precisei organizar para uma IA responder bem sobre os nossos dados | Arquivos de instrução dos repositórios |
| [ ] | 19b | Abertura | A conversa com um amigo que deu origem ao capítulo de alucinações (opcional) | |
| [ ] | 19b | Modelos híbridos | Um sistema em que regras determinísticas decidem e a IA conversa ou explica: o que ficou com a regra, o que ficou com a IA e por quê | Motor de recomendação determinístico com IA por cima; validador de planilha que combina regras e IA (confirmar com o Felipe) |
| [ ] | 19c | Por onde começar | Como soube se um assistente de IA acertava: as primeiras perguntas do conjunto de avaliação, um erro que só apareceu com o conjunto, uma troca de modelo ou de instrução que piorou respostas | |
| [ ] | 20 | Desenvolvimento e produção | Introduzir versionamento, revisão e ambientes num time que não tinha | Fluxo ramo, dev, produção do app de segurança; esquemas por PR do projeto dbt |
| [ ] | 21 | O que testar | Um erro que chegou à produção e que um teste simples teria pego | Falha de publicação que só existia em produção |
| [ ] | 21 | Testes antes do modelo | Testes escritos antes, com IA, e o efeito na validação com o stakeholder | |
| [ ] | 22 | Documentação viva | A implantação de CI/CD: o que foi automatizado primeiro, que problema sumiu | Fluxos de CI e de publicação do projeto dbt; troca de chave que parou as cargas por dias |
| [ ] | 22b | Uma definição de pronto | Um modelo levado do notebook à produção: o que quebrou em produção, como foi monitorado, se precisou de retreino, o que mudou com a IA | Modelos de fraude, de transações ou de planejamento de equipes |
| [ ] | 23 | Um fluxo só | A integração entre engenharia e visualização num projeto real | |
| [ ] | 24 | Revisar a definição | Uma revisão de frequência ou de produtos sem uso, e o que economizou | |
| [ ] | 25 | Gerente como gestor de consumo | Como acompanho o consumo hoje e uma otimização relevante | Regras de FinOps do projeto dbt |
| [ ] | 26 | Estrutura tradicional | As estruturas que vi ou montei e quantas passagens de bastão havia | Área de dados fundada do zero e levada a doze pessoas |
| [ ] | 26 | Previsão | A minha aposta sobre os times (alinhar com o epílogo) | |
| [ ] | 27 | Dependências e sustentação | Scrum ao pé da letra num time de dados, e o que deu errado | |

## Prioridade 3: opcionais

A seção se sustenta sem eles. Se não houver um caso bom, apagar o `\rascunho{}`.

| Feito | Cap. | Pergunta | Ponto de partida |
|---|---|---|---|
| [ ] | 1 | Primeiro contato com relatórios estáticos ou com uma empresa movida a planilhas | |
| [ ] | 6 | Um alerta proativo que mudou uma decisão, ou um que faltou | Validação com IA na planilha-mestre da plataforma de safra |
| [ ] | 8 | Como oriento hoje quem entra no time | |
| [ ] | 9 | Um erro de junção que chegou a um painel antes de ser percebido | |
| [ ] | 12 | O que procuro hoje ao contratar cada papel | |
| [ ] | 16 | Uma aplicação interna desse tipo que construí, e o que faria diferente | App de registro de incidentes; plataforma de dados de safra |
| [ ] | 17 | A pesquisa nos três níveis: descritivo, preditivo, prescritivo | Interpolação de amostras de solo para recomendar corretivos |
| [ ] | 18 | Montar um conjunto de avaliação ou de ajuste para uma IA | |
| [ ] | Epílogo | Fecho pessoal, se não estiver no prefácio | |
