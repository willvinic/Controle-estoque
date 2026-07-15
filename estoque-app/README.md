# 📦 Manifesto de Estoque

Sistema simples de controle de estoque, com uma interface web feita em Flask.
Permite cadastrar produtos, registrar entradas e saídas, e acompanhar a
quantidade atual de cada item — tudo em tempo real, direto no navegador.

Este projeto é uma evolução de um script de terminal em Python (orientado a
objetos) que agora ganhou uma API REST e uma interface web interativa.

## Funcionalidades

- Cadastrar novos produtos com quantidade inicial
- Registrar entrada (aumento) de estoque
- Registrar saída (diminuição) de estoque, com validação de quantidade
  disponível
- Remover produtos
- Visualizar todos os itens do depósito em tempo real

## Tecnologias

- Python 3 + Flask (backend / API REST)
- HTML, CSS e JavaScript puro (frontend)

## Como executar localmente

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/manifesto-de-estoque.git
   cd manifesto-de-estoque
   ```

2. (Recomendado) Crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Rode o servidor:
   ```bash
   python app.py
   ```

5. Abra [http://localhost:5000](http://localhost:5000) no navegador.

## Estrutura do projeto

```
estoque-app/
├── app.py                 # Backend Flask + API REST
├── requirements.txt
├── templates/
│   └── index.html         # Página principal
└── static/
    ├── style.css          # Estilos da interface
    └── script.js          # Lógica de interação com a API
```

## Próximos passos (ideias)

- Persistir os dados em um banco (SQLite) em vez de memória
- Autenticação de usuários
- Histórico de movimentações
