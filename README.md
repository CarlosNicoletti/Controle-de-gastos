# 💰 Controle de Gastos

Aplicação em **Python** para registrar e acompanhar gastos pessoais, com **versão web** (Flask) e **versão de terminal**.
Estou construindo este projeto passo a passo para praticar lógica de programação, banco de dados e desenvolvimento web.

🔗 **Acesse a demonstração:** https://nicoletti.pythonanywhere.com
*(site de demonstração público, com dados de exemplo)*

## ✨ Funcionalidades
- Adicionar, editar e excluir gastos (com confirmação antes de excluir)
- Tabela com todos os gastos e valores no padrão brasileiro (R$ 1.234,56)
- Máscara de valor no formulário: os números entram da direita para a esquerda, como em apps de banco
- Escolha de categoria pela lista, com opção "+ Nova categoria", evitando categorias duplicadas
- Página de resumo com total por categoria, filtro por mês e gráfico
- Dados salvos em banco de dados SQLite (gastos antigos em CSV são migrados automaticamente)

## 🛠️ Tecnologias
- **Back-end:** Python, Flask
- **Banco de dados:** SQLite (SQL)
- **Front-end:** HTML, CSS, JavaScript, Jinja (templates) e Chart.js (gráfico)

## ▶️ Como rodar

**Versão web**
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python app.py
```
Depois, abra **http://127.0.0.1:5000** no navegador.

**Versão de terminal**
```
python main.py
```

## 🗂️ Estrutura
```
├── app.py           → versão web (rotas do Flask)
├── main.py          → versão de terminal
├── banco.py         → funções do banco de dados, usadas pelas duas versões
├── templates/       → páginas HTML
├── static/          → CSS e JavaScript
└── requirements.txt → bibliotecas necessárias
```

## 🛣️ Próximos passos
- [x] Resumo por categoria e filtro por mês
- [x] Editar e excluir gastos
- [x] Banco de dados SQLite
- [x] Versão web com Flask
- [x] Gráfico dos gastos por categoria
- [x] Publicar a versão web na internet
- [ ] Tabela de categorias no banco (SQL com JOIN)

## 📚 O que estou aprendendo
Lógica de programação em Python, funções e módulos, banco de dados **SQLite** com **SQL** (CRUD),
desenvolvimento web com **Flask** (rotas, GET e POST, formulários, templates), HTML, CSS, JavaScript e Git (branches, tags).