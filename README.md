# 🛍️ Gerenciador de Produtos

Sistema simples em Python para gerenciar produtos salvos em um arquivo JSON, organizados por categoria.

## Como usar

1. Crie o arquivo `produtos.json` antes de rodar:

```json
{
  "Vestimenta": [],
  "Acessorio": []
}
```

2. Execute:

```bash
python main.py
```

## Menu

- `1` — Adicionar produto
- `2` — Ver carrinho
- `3` — Atualizar produto
- `4` — Deletar produto
- `0` — Sair

## ⚠️ Bug

A opção `3` chama `atualizar_carrinho()`, mas a função se chama `atualizar()`. Corrija em `main()`:

```python
atualizar()  # era atualizar_carrinho()
```
