# AI Support Triage

> 🚧 **Status:** Em desenvolvimento (V1)

Backend desenvolvido em Python com FastAPI para automatizar a triagem, classificação e roteamento de mensagens de suporte de clientes utilizando Inteligência Artificial, com foco em **validação de dados, resiliência a falhas e avaliação de acurácia**.

## Problema
Equipes de suporte que recebem alto volume de mensagens em texto livre perdem tempo triando manualmente cada solicitação para o departamento correto e identificando casos urgentes. Este projeto atua como um motor de triagem que transforma mensagens não estruturadas em tickets organizados para o atendimento humano.

## Fluxo do Sistema
1. **Entrada:** Recebimento de mensagem de suporte via API REST (`POST /tickets`).
2. **Persistência segura:** A mensagem original é salva no PostgreSQL (`PENDING`) antes de qualquer chamada externa.
3. **Classificação via IA:** Integração com a Gemini API utilizando *Structured Outputs* para retornar `categoria`, `prioridade`, `resumo` e `sugestao_resposta`.
4. **Validação e Resiliência:** Validação rigorosa do JSON retornado (Pydantic). Em caso de erro, timeout ou resposta inválida, o ticket é preservado e movido para fila de revisão manual (`MANUAL_REVIEW`) ou reprocessamento.
5. **Painel Administrativo:** Visualização dos tickets por departamento, prioridade e fila de falhas.

## Stack Prevista
- **Backend:** Python + FastAPI + Pydantic
- **Banco de Dados:** PostgreSQL (SQLAlchemy + Alembic)
- **IA:** Google Gemini API (`google-genai`)
- **Testes:** `pytest` (unitários e integração com mocks)
- **Ambiente:** Docker Compose

## Estrutura do Projeto
- `app/` — Código principal da API FastAPI
- `tests/` — Testes automatizados (unitários e de integração)
- `labs/` — Experimentos isolados de estudo (ex: conexão manual com PostgreSQL via `psycopg`)

## Como Executar
*(Será documentado após a configuração do ambiente e Docker Compose)*

## Avaliação de Acurácia (Ground Truth)
*(Será preenchido com os resultados do conjunto de testes de 50 casos reais/fictícios comparando classificação manual vs. IA)*

## Limitações Conhecidas (V1)
- O processamento inicial da classificação é síncrono na requisição; em volumes muito altos de tráfego, a evolução natural seria desacoplar via fila dedicada (ex: Redis/RabbitMQ + workers).