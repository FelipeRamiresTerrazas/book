# A issue como contexto, e pontos como limite de capacidade

**Situação (2026-12-06, mais tarde):** aprovado pelo Felipe e aplicado. As duas seções
estão no capítulo 28; "Métricas do fluxo" continua sendo o modelo principal, com um
parágrafo dizendo que o Felipe usou pontos por muito tempo e que eles funcionam para
outros times; a seção de pontos ganhou um relato (iterações que saíram do controle),
esperando revisão. O "Como ler" ganhou "Este livro como contexto para a IA". O texto
abaixo é o rascunho original, mantido como registro; a versão que vale é a do capítulo.

Rascunho de duas seções novas para o capítulo 28 (`cap:scrumban`), escritas a partir da
conversa de 2026-12-06.

Proposta de lugar no capítulo 28:

1. `sec:issue-contexto` logo depois de `sec:refinamento` (o refinamento produz a issue; a
   seção diz para quem ela é escrita agora).
2. `sec:pontos-capacidade` logo antes de `sec:metricas-fluxo`, que precisa de um ajuste de
   duas frases para não contradizer (ver "Conflito a resolver", no fim).

Referências novas (entram no `referencias.bib` com `note = {CONFERIR}` quando o texto
for aprovado):

```bibtex
@online{jeffries2001,
  author  = {Jeffries, Ron},
  title   = {Essential {XP}: Card, Conversation, Confirmation},
  year    = {2001},
  url     = {https://ronjeffries.com/xprog/articles/expcardconversationconfirmation},
  note    = {CONFERIR}
}

@online{anthropic2025contexto,
  author  = {{Anthropic}},
  title   = {Effective Context Engineering for {AI} Agents},
  year    = {2025},
  url     = {https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents},
  note    = {CONFERIR}
}

@book{cohn2005,
  author    = {Cohn, Mike},
  title     = {Agile Estimating and Planning},
  publisher = {Prentice Hall},
  address   = {Upper Saddle River},
  year      = {2005},
  note      = {CONFERIR}
}
```

---

## Seção 1: A issue como contexto

```latex
\section{A issue como contexto}
\label{sec:issue-contexto}

Quando o Extreme Programming popularizou as histórias de usuário, o cartão era pouco mais
que um lembrete. \textcite{jeffries2001} resumiu a história em três partes: o cartão, a
conversa e a confirmação. O cartão cabia numa ficha de papel. A conversa, onde o
entendimento de fato acontecia, era quase toda falada. A confirmação vinha dos testes de
aceite. O que importava ficava com as pessoas que tinham participado da conversa.

Com o tempo, o cartão virou um item numa ferramenta de gestão, e a ferramenta ganhou campos
obrigatórios, modelos de descrição e relatórios de velocidade. Em muitos times que conheci,
preencher bem uma issue virou tarefa de quem queria o quadro bonito na reunião de
resultados. A conversa continuava falada, e a issue registrava o mínimo para a métrica
fechar. O Manifesto Ágil, que valoriza mais o software funcionando do que a documentação
abrangente, servia de justificativa \parencite{agilemanifesto2001}.

Isso mudou quando a issue ganhou um leitor que não estava na conversa. Um assistente de
código, ou um agente que trabalha sozinho por algumas horas, começa pela issue: lê o
problema, os critérios de aceite e os links, e só então abre o código. Ele não participou
do refinamento, não ouviu quem pediu e não sabe o que ficou combinado no corredor. Como
qualquer modelo, só sabe o que recebe (\veja{sec:modelo-so-sabe}). A conversa que antes
podia ficar falada agora precisa estar escrita, ou não existe para parte de quem vai fazer
o trabalho.

É a mesma virada que aconteceu com a documentação (\veja{sec:ad-documentacao}): ela era a
pendência eterna e passou a ser lida a cada pergunta. A issue segue o mesmo caminho. Deixa
de ser um registro para a gestão e passa a ser contexto de trabalho, para pessoas e para
máquinas.

\antesdepois{A issue servia para acompanhar o andamento. O entendimento estava na conversa,
e quem pegava o trabalho perguntava a quem estava na reunião.}
{A issue é o ponto de partida de quem faz o trabalho, pessoa ou agente. O que não está
escrito nela, ou num link a partir dela, precisa ser descoberto de novo.}

\textbf{O que uma boa issue tem.} Escrever para um agente pede precisão, e precisão quase
sempre encurta a issue. Os modelos usam pior a informação quando o contexto cresce, e a
recomendação de quem os constrói é entregar o menor conjunto de informação relevante que
resolva a tarefa \parencite{liu2024,anthropic2025contexto}. Na prática, ajudam:

\begin{itemize}
  \item um título curto, que funcione como rótulo: área, trabalho e detalhe. A história de
    usuário vai na descrição, não no título;
  \item o problema em uma frase, no formato de história de usuário: quem precisa, do quê e
    para quê \parencite{cohn2004};
  \item critérios de aceite verificáveis, um por linha. São eles que o agente transforma em
    teste e usa para saber quando parar (\veja{sec:tdd});
  \item as dependências e os riscos conhecidos: acessos, dados que ainda não chegaram, quem
    precisa validar;
  \item a definição de pronto daquele item (\veja{sec:definicao-pronto});
  \item os links para o épico, as issues relacionadas, a documentação e o pull request.
\end{itemize}

O detalhe que surge durante o trabalho, como a causa de um erro, o resultado de uma
consulta ou uma decisão tomada com o negócio, vai num comentário com data, e não na
descrição. A descrição diz o que precisa ser verdade no fim. Os comentários contam o que
aconteceu no caminho. Quem chega depois lê a descrição para saber o objetivo e o último
comentário para saber onde o trabalho parou.

\textbf{Cada tipo de issue responde a uma pergunta.} Uma história tem uma entrega conhecida.
Um bug diz o que acontece, o que deveria acontecer, como reproduzir e como confirmar a
correção. Um spike, a investigação com prazo fixo da descoberta (\veja{sec:descoberta}),
diz o que precisa ser aprendido, por quê, quanto tempo vale gastar e o que deve sair dele.
E só termina quando deixa um resumo escrito, num comentário ou numa página, com a
recomendação e as histórias que vieram dele. A Tabela~\ref{tab:modelos-issue} resume os
modelos de descrição que uso.

\begin{table}[htbp]
  \centering
  \caption{Modelos de descrição por tipo de issue.}
  \label{tab:modelos-issue}
  \begin{tabular}{@{}lp{0.62\textwidth}@{}}
    \toprule
    Tipo & Seções da descrição \\
    \midrule
    Épico & O que queremos alcançar; por que importa; partes do projeto, com as issues de
      cada uma; como é o sucesso; resultado e referências, com data \\
    História & Problema ou necessidade (história de usuário); critérios de aceite;
      dependências e riscos; definição de pronto \\
    Spike & O que precisamos aprender; por que; prazo; resultado esperado \\
    Bug & Problema; como reproduzir; resultado esperado; resultado atual; impacto; como
      validar a correção \\
    Tarefa & O que fazer; resultado esperado; trabalho relacionado \\
    \bottomrule
  \end{tabular}
  \fonte{elaborado pelo autor.}
\end{table}

\textbf{O épico como memória.} As issues pequenas fecham e saem de vista; o épico fica. Por
isso vale tratá-lo como a referência de longo prazo do projeto, a única descrição que pode
ser longa. A última seção, de resultado, é atualizada com data sempre que algo muda: o que
foi entregue, o que mudou de épico, as limitações conhecidas e os links para painéis,
código e documentação. Quando alguém, ou um agente, pergunta meses depois por que o projeto
ficou daquele jeito, a resposta está ali.

\textbf{O ciclo fecha na issue.} O ganho maior aparece quando o agente também escreve. Ele
lê a issue, faz o trabalho e deixa no comentário a evidência: o que mudou, como foi
validado, o que ficou aberto. A próxima sessão, sua ou de outro agente, começa desse
comentário, e não do zero. A issue vira a memória de trabalho que a janela de contexto não
guarda de uma conversa para outra.

\textbf{Os cuidados.} A IA também escreve issue, e escreve rápido. Sem revisão, o resultado
é a issue longa, genérica e com cara de modelo preenchido, que não ajuda ninguém. Releia o
que foi criado, e confira se alguma automação da ferramenta mudou o texto depois. Tudo o
que está na issue pode ser lido e repetido por um agente, então senha, chave de acesso e
dado pessoal não entram ali. E a issue bem escrita não substitui a conversa com o negócio:
ela registra o que a conversa decidiu.

\begin{destaque}
Antes de puxar uma issue para a iteração, uma pergunta resolve quase tudo: se quem for
fazer o trabalho não estava na reunião, consegue começar só com o que está escrito?
\end{destaque}

\rascunho{
  Relato: o momento em que percebi que as issues e as páginas de documentação estavam sendo
  lidas pela IA; como o guia de boas práticas do time virou instruções para o agente; uma
  issue bem escrita que o agente levou do começo ao fim, e uma mal escrita que deu
  retrabalho. Sem nomes de empresa, sistema ou pessoa.
}
```

---

## Seção 2: Pontos como limite de capacidade

```latex
\section{Pontos como limite de capacidade}
\label{sec:pontos-capacidade}

Na seção seguinte defendo prever entregas com o histórico do fluxo, e não com estimativas.
Mesmo assim, os pontos continuaram no meu modelo, com um papel mais modesto: o de limite.
Eles não servem para comparar pessoas nem para medir produtividade. Servem para responder,
no planejamento, se o que está entrando cabe na iteração.

\textbf{Uma escala ancorada em dias.} Na teoria, pontos medem tamanho relativo e não tempo
\parencite{cohn2005}. Na prática, a discussão abstrata sobre o que vale um ponto consome o
planejamento de um time pequeno. Ancorar a escala em dias de trabalho encurta a conversa, e
a calibração vem do histórico do próprio time:

\begin{itemize}
  \item \textbf{1 ponto}: até um dia. Trabalho conhecido e de baixa complexidade;
  \item \textbf{2 pontos}: cerca de dois dias. Vários passos, como um modelo de staging e o
    mart que depende dele;
  \item \textbf{3 pontos}: até quatro dias. Dependências, ciclos de revisão ou incerteza
    moderada;
  \item \textbf{5 pontos}: cinco dias ou mais. Raro, e sempre discutido para ser dividido.
\end{itemize}

Na dúvida entre dois valores, fica o maior, quando a incerteza ou as dependências pesam.

\textbf{Um teto com folga.} Numa iteração de duas semanas, cada pessoa tem cerca de dez dias
úteis \pendente{confirmar: duas semanas no meu modelo}. O teto de planejamento é de oito
pontos por pessoa. Os dois dias que sobram são a folga para o que não foi planejado: o bug
urgente, o pedido da diretoria, as revisões e as reuniões. É a mesma ideia da capacidade
reservada para a sustentação (\veja{sec:quadro-wip}), só que contada em pontos. Quando
entra algo urgente, sai algo planejado do mesmo tamanho.

\textbf{O que leva ponto.} Histórias, spikes e bugs levam ponto. Spikes costumam ter um ou
dois, porque o prazo faz parte da definição deles. Tarefas não levam: são lembretes
operacionais, sem entrega duradoura, e cada pessoa tem no máximo três por iteração. Tarefa
que cresce vira história, spike ou bug, e é estimada. Subtarefas e épicos também ficam sem
ponto.

\textbf{Poucos itens, bem definidos.} Uma boa iteração tem de três a cinco itens com ponto
por pessoa. Entre muitas issues pequenas e poucas maiores com mais critérios de aceite, as
maiores costumam funcionar melhor: menos passagem de contexto, menos issue esquecida no meio
do quadro, e mais contexto em cada uma para quem for executar
(\veja{sec:issue-contexto}).

\textbf{O objetivo e o resumo da iteração.} O objetivo da iteração é escrito por pessoa, um
resultado por linha, nomeando produtos e não issues. No fim, um resumo curto compara o
objetivo com o resultado: o que foi entregue, o que travou, quantos itens foram concluídos,
quantos foram para a iteração seguinte e quantos entraram no meio do caminho. Esse último
número é o que justifica a folga. Quando ele se repete iteração após iteração, a folga está
pequena, ou a sustentação precisa de uma raia própria.

\textbf{O que a IA mudou nos pontos.} Com a construção mais rápida (\veja{sec:ad-estimativa}),
um ponto passou a render mais código. A escala em dias continuou valendo porque mede o tempo
da pessoa, e esse tempo foi para a descoberta, a validação com o negócio e a revisão do que
a IA produziu. Uma história de um ponto hoje pode entregar o que antes levava três; o ponto
continua dizendo quanto da semana ela ocupa.

\rascunho{
  Relato: como o teto de pontos nasceu (o que acontecia nas iterações antes dele) e o que o
  resumo das iterações mostrou sobre o trabalho reativo. Números só em ordem de grandeza.
}
```

---

## Conflito a resolver na seção "Métricas do fluxo"

Hoje `sec:metricas-fluxo` diz que "o modelo troca as estimativas detalhadas por medição do
fluxo real" e que as previsões pelo fluxo são "mais honestas do que qualquer estimativa em
pontos", com o exemplo "essa história vale oito pontos". Se a seção de pontos entrar, a
proposta é trocar a primeira frase por algo como "Para prever prazos, o modelo usa a
medição do fluxo real, e deixa os pontos só para o limite de capacidade
(\veja{sec:pontos-capacidade})", e o exemplo de "oito pontos" por "essa história vale três
pontos", já que oito passa a ser o teto da iteração.

## Perguntas para o Felipe

1. As duas seções entram no capítulo 28, nos lugares propostos?
2. O modelo descrito na seção de pontos é o seu (duas semanas, escala em dias, teto de 8,
   folga de 2, tarefas sem ponto até 3)? Se sim, ele também responde parte das perguntas
   do capítulo 28 no `06-roteiro-de-relatos.md`.
3. Quais eram as colunas do quadro real? O guia lista seis estados (backlog, revisão de
   requisitos, selecionado, em andamento, revisão e validação, pronto), mas o quadro usado
   no dia a dia parece ter menos.
4. Os dois relatos marcados com `\rascunho{}`: quer contar?
