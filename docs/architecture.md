# Arquitetura do Sistema - Nutrimax

O sistema **Nutrimax** adota uma arquitetura em camadas desacoplada, separando o front-end de interface de usuário do back-end de API e processamento de IA.

## Diagrama de Componentes

```
┌─────────────────┐       HTTP / REST        ┌──────────────────┐
│  React Frontend │ ───────────────────────> │  FastAPI Backend │
└─────────────────┘                          └────────┬─────────┘
                                                      │
                                                      │ SQLAlchemy ORM
                                                      ▼
                                             ┌──────────────────┐
                                             │ PostgreSQL DB    │
                                             └──────────────────┘
                                                      ▲
                                                      │ API Calls
                                             ┌────────┴─────────┐
                                             │ Google AI Studio │
                                             │ (Gemini Vision)  │
                                             └──────────────────┘
```

## Componentes Principais

1. **Front-End (React + TypeScript)**:
   - Interface web responsiva para gerenciamento de perfil, registro de refeições via fotos, visualização de dashboards nutricionais e progresso.
   - Comunicação via API RESTful autenticada com JWT.

2. **Back-End (FastAPI + Python 3.12)**:
   - Fornece endpoints RESTful robustos com validação estrita via Pydantic v2.
   - Camada de persistência em PostgreSQL utilizando **SQLAlchemy 2.0** e migrações versionadas com **Alembic**.
   - Integração segura com o **Google AI Studio (Gemini)** para análise automatizada de fotos de refeições.
   - Tratamento robusto de erros e segurança de dados (senhas hasheadas com `bcrypt`, tokens JWT seguros).

3. **Banco de Dados (PostgreSQL 15)**:
   - Armazena usuários, clientes, perfis, objetivos, dietas, refeições e itens nutricionais detalhados.

4. **Observabilidade e Métricas**:
   - Endpoint `/metrics` compatível com **Prometheus** coletando métricas de tempo de execução, status HTTP, taxas de erro e consumo da API de IA.

5. **Containerização e Deploy**:
   - Ambientes totalmente containerizados via **Docker** e **Docker Compose**, suportando desenvolvimento e implantação em produção com servidores WSGI/Uvicorn de alta concorrência.
