# Análise de Cancelamento de Clientes (Churn Analysis)

[![Testes](https://github.com/shoiti26x/analise-dados-py/actions/workflows/testes.yml/badge.svg)](https://github.com/shoiti26x/analise-dados-py/actions/workflows/testes.yml)

## Sobre o projeto
Análise de dados em Python de uma base de 50 mil clientes, identificando os principais motivos de cancelamento (churn) e apontando ações para reduzir esse número.

## Problema
Uma empresa com alta taxa de clientes inativos precisava entender por que os clientes cancelam e quais fatores mais influenciam essa decisão, para guiar ações de retenção.

## O que o projeto faz
- Importa e trata a base de dados de clientes (idade, tempo como cliente, frequência de uso, atendimento, tipo de assinatura, gastos, etc.)
- Analisa a relação entre variáveis como frequência de uso, ligações ao call center, dias de atraso e duração do contrato com a taxa de cancelamento
- Gera visualizações interativas com Plotly para facilitar a interpretação dos dados
- Identifica os perfis de cliente com maior propensão a cancelar

## Tecnologias usadas

| Tecnologia | Uso no projeto |
|---|---|
| Python | Linguagem principal |
| Pandas | Leitura, limpeza e análise dos dados |
| Plotly | Gráficos interativos de cada coluna em relação ao cancelamento |
| Jupyter Notebook | Execução da análise passo a passo, com os resultados ao lado do código |

## Estrutura
| Arquivo | Descrição |
|---|---|
| `inicial.ipynb` | Notebook com toda a análise |
| `analise.py` | Script com o resumo dos resultados no terminal |
| `tests/` | Testes automatizados das funções do `analise.py` |
| `cancelamentos.csv` | Base de clientes usada na análise |
| `requirements.txt` | Bibliotecas necessárias para rodar o projeto |
| `.gitignore` | Arquivos temporários que não vão para o GitHub |

## Como rodar
```bash
pip install -r requirements.txt
jupyter notebook inicial.ipynb
```

O arquivo `cancelamentos.csv` precisa estar na mesma pasta do notebook.

Com o notebook aberto, use **Run All** (ou execute célula por célula, de cima para baixo). O notebook está dividido em quatro partes:

1. **Abrir e preparar os dados**: carrega a base, remove a coluna de ID e as linhas vazias.
2. **Análise inicial**: mostra quantos clientes cancelaram e a taxa de cancelamento.
3. **Análise detalhada**: um gráfico para cada coluna, comparando quem cancelou e quem ficou.
4. **Conclusões e impacto**: confere os três fatores de risco e mostra quanto a taxa cai sem eles.

### Resumo rápido, sem Jupyter

Para ver só os números principais direto no terminal, sem abrir o notebook:

```bash
python analise.py
```

Ele mostra a taxa de cancelamento geral, a taxa por tipo de contrato, os fatores de risco e quanto a taxa cairia sem eles.

## Principais insights

Taxa de cancelamento por tipo de contrato:

| Contrato | Clientes | Cancelaram |
|---|---|---|
| Mensal | 9.884 | 100,0% |
| Trimestral | 19.956 | 45,9% |
| Anual | 20.156 | 46,4% |

- **Contrato mensal é o maior fator de risco:** todos os clientes com contrato mensal cancelaram o serviço. Ação sugerida: oferecer desconto para migração para contrato trimestral ou anual.
- **Mais de 4 ligações ao call center indicam cancelamento quase certo:** 99% dos clientes que ligaram mais de 4 vezes cancelaram. Ação sugerida: alerta interno a partir de 3 ligações, sinalizando problema não resolvido.
- **Atraso de pagamento acima de 20 dias** também leva ao cancelamento em praticamente todos os casos. Ação sugerida: alerta a partir de 15 dias de atraso, para ação preventiva antes do cancelamento.
- Após filtrar a base removendo esses três fatores de risco (contrato mensal, mais de 4 ligações, mais de 20 dias de atraso), a taxa de cancelamento cai de **56,8% para 18,4%**, mostrando que esses três pontos concentram a maior parte do problema.

## Ações recomendadas

| Fator de risco | Ação sugerida |
|---|---|
| Contrato mensal | Oferecer desconto para migrar para o plano trimestral ou anual |
| Mais de 4 ligações ao call center | Criar um alerta a partir da 3ª ligação para o time de sucesso do cliente agir antes |
| Mais de 20 dias de atraso | Contato preventivo e opções de renegociação a partir de 15 dias de atraso |

> 🚧 Projeto em desenvolvimento.
