"""Apaga de capitulos/ os arquivos antigos que a reestruturacao de 15/12/2026 deixou de usar.

O conteudo deles ja esta nos capitulos novos (tabela em notas/05-plano-primeira-edicao.md)
e nenhum deles esta mais no main.tex. Confira antes de apagar; o git guarda os que ja
foram commitados, mas 13b, 19b, 19c e 22b ainda nao estavam no GitHub.

Uso: python limpar_obsoletos.py           (so lista)
     python limpar_obsoletos.py --apagar  (apaga de fato)
Depois, este script tambem pode ser apagado.
"""
import sys
from pathlib import Path

ANTIGOS = [
    "03-self-service.tex",
    "04-nuvem-modern-data-stack.tex",
    "05-chegada-da-ia.tex",
    "06-estagios-da-ia.tex",
    "07-trilha-tradicional.tex",
    "08-trilha-hoje.tex",
    "09-ainda-vale-programar.tex",
    "10-fundamentos.tex",
    "11-conhecer-o-negocio.tex",
    "12-mapas-de-trilhas.tex",
    "13-arquitetura-medalhao.tex",
    "13b-modelar-para-tres-consumidores.tex",
    "14-master-data.tex",
    "15-governanca.tex",
    "15b-dados-nao-estruturados.tex",
    "16-aplicacao-propria.tex",
    "17-modelagem-ciencia-de-dados.tex",
    "18-dados-para-treinar-ia.tex",
    "19-dados-como-contexto-ia.tex",
    "19b-alucinacoes-e-modelos-hibridos.tex",
    "19c-avaliar-respostas-de-ia.tex",
    "20-dados-como-codigo.tex",
    "21-testes-e-qualidade.tex",
    "22-ci-cd.tex",
    "22b-do-notebook-a-producao.tex",
    "23-pipeline-ao-dashboard.tex",
    "24-frequencia-de-atualizacao.tex",
    "25-custo-e-consumo.tex",
    "26-estrutura-dos-times.tex",
    "27-agil-de-prateleira.tex",
    "28-scrum-com-kanban.tex",
    "29-projetos-de-visualizacao.tex",
    "30-projetos-de-engenharia.tex",
    "31-antes-e-depois-da-ia.tex",
    "32-para-onde-vamos.tex",
]

raiz = Path(__file__).resolve().parent / "capitulos"
apagar = "--apagar" in sys.argv
for nome in ANTIGOS:
    p = raiz / nome
    if p.exists():
        print(("apagando " if apagar else "antigo   ") + nome)
        if apagar:
            p.unlink()
