# Sistema Web Imobiliário (Full-Stack)

Plataforma web para catálogo de imóveis, Landing Page de captação de leads e painel administrativo, desenvolvida com Python (Flask), SQLite e HTML/CSS/JS.

## Estrutura Atual (Back-end)
- `backend/database.py`: Criação das tabelas `imoveis` e `leads` no SQLite.
- `backend/seed.py`: População inicial com imóveis de exemplo.
- `backend/app.py`: API REST com endpoints `GET`, `POST` e `DELETE` para imóveis e leads.

## Como executar localmente
```bash
pip install -r requirements.txt
python backend/seed.py
python backend/app.py