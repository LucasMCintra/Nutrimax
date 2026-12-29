# Documentação da API - Nutrimax

A API do Nutrimax é construída em **FastAPI** (Python 3.12) e expõe endpoints RESTful sob o prefixo `/api/v1`.

## Autenticação

A autenticação utiliza tokens JWT (JSON Web Tokens) com fluxo OAuth2 Password Bearer.

- `POST /api/v1/auth/register` — Registra um novo usuário.
  - **Body**: `{"email": "user@example.com", "password": "StrongPassword123"}`
- `POST /api/v1/auth/login` — Realiza login e retorna o token de acesso.
  - **Form Data**: `username` (email) e `password`.
  - **Response**: `{"access_token": "...", "token_type": "bearer"}`
- `GET /api/v1/auth/me` — Retorna os dados do usuário autenticado (requer header `Authorization: Bearer <token>`).

## Clientes e Perfil

- `POST /api/v1/clients` — Cria o perfil do cliente associado ao usuário.
- `GET /api/v1/clients` — Lista os clientes do usuário.
- `GET /api/v1/clients/{client_id}` — Obtém detalhes do cliente.
- `GET /api/v1/clients/{client_id}/full` — Obtém perfil completo com metas, dieta e refeições.
- `PATCH /api/v1/clients/{client_id}` — Atualiza dados do cliente.
- `DELETE /api/v1/clients/{client_id}` — Remove o cliente e imagens associadas.

## Metas e Objetivos

- `POST /api/v1/clients/{client_id}/goal` — Cria ou define o objetivo/meta nutricional.
- `PUT /api/v1/clients/{client_id}/goal` — Atualiza o objetivo.

## Refeições e Análise por IA (Gemini)

- `POST /api/v1/clients/{client_id}/meals` — Registra refeição com upload de foto e análise automática por IA (Google AI Studio / Gemini).
- `GET /api/v1/clients/{client_id}/meals` — Lista as refeições registradas.
- `GET /api/v1/clients/{client_id}/meals/{meal_id}` — Detalhes da refeição e itens identificados.
- `DELETE /api/v1/clients/{client_id}/meals/{meal_id}` — Remove refeição e arquivos de imagem/thumbnail.
- `POST /api/v1/clients/{client_id}/meals/{meal_id}/analysis/confirm` — Confirma ou ajusta os itens da análise de refeição gerada pela IA.

## Dashboard e Progresso

- `GET /api/v1/clients/{client_id}/dashboard` — Dashboard com resumo de calorias e macros (diário, semanal, mensal) e meta.
- `GET /api/v1/clients/{client_id}/progress` — Histórico de progresso nutricional e cumprimento de metas.

## Saúde e Observabilidade

- `GET /api/v1/health` — Status simples da aplicação (`{"status": "ok"}`).
- `GET /api/v1/ready` — Verificação de prontidão incluindo conexão com o banco de dados.
- `GET /api/v1/metrics` — Métricas exportadas no formato Prometheus (latência, status HTTP, execuções de IA).
