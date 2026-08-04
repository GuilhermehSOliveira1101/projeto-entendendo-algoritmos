# Loja Inteligente 🛒

Sistema de gerenciamento de estoque via terminal, desenvolvido como projeto de estudo aplicando conceitos fundamentais de algoritmos e estruturas de dados.

## 📖 Sobre o projeto

Este projeto foi criado após a leitura do livro **Entendendo Algoritmos** (Aditya Bhargava), com o objetivo de sair da teoria e aplicar, na prática, os principais conceitos abordados: tabelas hash, ordenação, recursão e busca binária. Em vez de um exercício isolado por conceito, a proposta foi construir um sistema único e coeso — uma loja virtual simples — onde cada algoritmo resolve um problema real dentro do mesmo fluxo.

## ⚙️ Funcionalidades

- Listar produtos cadastrados
- Cadastrar novo produto (nome + código)
- Buscar produto por nome (busca linear)
- Buscar produto por código (tabela hash)
- Ordenar produtos em ordem alfabética (Selection Sort)
- Buscar produto em lista já ordenada (busca binária recursiva)
- Remover produto

## 🧠 Conceitos de algoritmos aplicados

| Conceito | Onde é usado | Complexidade |
|---|---|---|
| Tabela hash (dicionário) | `buscar_por_codigo()` | O(1) |
| Busca linear | `buscar_produto()` | O(n) |
| Selection Sort | `ordenar_produtos()` | O(n²) |
| Busca binária (recursiva) | `buscar_binario()` | O(log n) |

A combinação da ordenação com a busca binária ilustra na prática por que os dois assuntos aparecem juntos no livro: a busca binária só consegue descartar metade da lista a cada passo porque a lista já está ordenada.

## 🛠️ Tecnologias

- Python 3 (apenas biblioteca padrão, sem dependências externas)

## ▶️ Como executar

Pré-requisito: ter o Python 3 instalado ([python.org](https://www.python.org/downloads/)).

```bash
git clone https://github.com/GuilhermehSOliveira1101/projeto-entendendo-algoritmos.git
cd loja-inteligente
python main.py
```

## 📂 Estrutura do projeto

```
loja-inteligente/
├── main.py
└── README.md
```

## 🚀 Possíveis melhorias futuras

- Persistir os dados em arquivo (JSON) ou banco de dados
- Adicionar preço e quantidade em estoque para cada produto
- Interface gráfica (Tkinter) ou web (Flask)
- Testes automatizados para cada função

## 📚 Referência

Projeto desenvolvido com base nos conceitos do livro *Entendendo Algoritmos: um guia ilustrado para programadores e outros curiosos*, de Aditya Bhargava.

## 👤 Autor

**Guilherme Henrique Santos de Oliveira**
Estudante de Ciência da Computação
[LinkedIn](www.linkedin.com/in/guilherme-henrique-santos-de-oliveira-29108525a) · [GitHub](https://github.com/GuilhermehSOliveira1101)
