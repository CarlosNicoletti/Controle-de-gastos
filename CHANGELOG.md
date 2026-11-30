# Changelog

Todas as mudanças importantes deste projeto ficam registradas aqui.

## [2.0.1] - 2026-11-30
### Adicionado
- Rodapé com o autor, links para o portfólio e o código, e para reportar problemas
- Site de demonstração publicado em https://nicoletti.pythonanywhere.com
### Corrigido
- A página de editar gasto dava erro por um import faltando no app.py

## [2.0.0] - 2026-11-30
### Adicionado
- Versão web com Flask, rodando no navegador (branch `versao-web`)
- Tabela com todos os gastos, no visual preto e laranja do portfólio
- Formulário para adicionar gastos, com máscara de valor no padrão brasileiro (ex: 25,00)
- Escolha de categoria pela lista, com opção "+ Nova categoria"
- Botões para editar e excluir gastos, com confirmação antes de excluir
- Página de resumo com total por categoria e filtro por mês
- Valores exibidos no padrão brasileiro (R$ 1.234,56)
- Gráfico de rosca dos gastos por categoria na página de resumo

### Alterado
- Funções do banco de dados separadas no módulo `banco.py`, usado pelo terminal e pela web

## [1.0.0] - 2026-11-30
### Alterado
- Os gastos passam a ser salvos em um banco de dados SQLite (gastos.db) em vez de CSV
- Adicionar, editar e excluir agora alteram só o gasto afetado, sem reescrever todos os dados
### Adicionado
- Migração automática dos gastos de um gastos.csv antigo para o banco
- Cada gasto ganha um id único
### Corrigido
- Digitar um número de categoria que não existe não cria mais uma categoria com esse número

## [0.8.0] - 2026-11-27
### Adicionado
- Escolha da categoria pela lista de categorias já usadas (por número), evitando duplicadas por erro de digitação
### Alterado
- Descrição passa a começar com letra maiúscula automaticamente

## [0.7.0] - 2026-11-27
### Adicionado
- Opção para editar um gasto (Enter mantém o valor atual)
- Opção para excluir um gasto, com confirmação
- Lista de gastos numerada

## [0.6.0] - 2026-11-27
### Adicionado
- Data em cada gasto (Enter usa a data de hoje)
- Validação da data digitada
- Filtro por mês no resumo
- Pausa após a listagem e o resumo, para dar tempo de ler

## [0.5.1] - 2026-11-27
### Corrigido
- Categorias com maiúsculas, minúsculas ou espaços diferentes (ex: "mercado" e "Mercado") agora são tratadas como a mesma

## [0.5.0] - 2026-11-27
### Adicionado
- Opção "Resumo" no menu, com o total por categoria e o total geral

## [0.4.0] - 2026-11-27
### Adicionado
- Gastos salvos em arquivo CSV
- Arquivo .gitignore para não enviar os dados pessoais ao GitHub
- README do projeto

## [0.3.0] - 2026-11-27
### Adicionado
- Validação do valor digitado (o programa não fecha mais com valor inválido)

## [0.2.0] - 2026-11-27
### Adicionado
- Cadastro e listagem de gastos

## [0.1.0] - 2026-11-27
### Adicionado
- Menu principal