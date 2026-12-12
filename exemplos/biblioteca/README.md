# Ensaio: pedidos de reserva de livros

Aplicação mínima em Python padrão para um catálogo fictício em memória. Não exige cadastro, não coleta nome, e-mail ou telefone, não persiste pedidos e não envia mensagens. A confirmação significa apenas que o pedido foi aceito nesta demonstração; não significa que a biblioteca separou ou reservou um exemplar.

## Executar

Execute os comandos dentro da pasta `exemplos/biblioteca/`, para usar o `app.py` e os testes deste exemplo.

```sh
python3 app.py --demo
python3 app.py LIVRO-002
python3 -m unittest discover -s tests -v
```

`LIVRO-001` está disponível; `LIVRO-002` está indisponível; outros identificadores ou disponibilidade não verificável são recusados. O status de saída é zero somente para pedido aceito. O catálogo é reinicializado a cada execução.

## Critérios cobertos

- B-01: livro disponível retorna pedido aceito com aviso de que não é reserva real.
- B-02: livro indisponível retorna recusa e informa que pedido algum foi registrado.
- B-03: entrada vazia retorna erro claro.
- B-04: o código usa apenas catálogo fictício em memória, sem dados pessoais, armazenamento ou mensageria.
- Disponibilidade desconhecida ou ID não reconhecido não é tratado como disponível.

Esta é uma simulação técnica, sem pesquisa com usuários e sem conexão a catálogo de biblioteca. Não serve para operação real.
