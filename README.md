# Projeto-Bliblioteca

Projeto em Python com Programação Orientada a Objetos: herança, exceções e menu interativo no terminal.

## Como executar

```bash
python biblioteca.py
```

## Classes

- **Livro**: título, autor, ISBN e status (disponível ou emprestado).
- **Usuario**: classe base, limite de 1 livro.
- **Aluno**: herda de Usuario, limite de 2 livros.
- **Professor**: herda de Usuario, limite de 5 livros.
- **Biblioteca**: guarda o acervo e os usuários.

## Menu

1. Cadastrar livro
2. Cadastrar usuário
3. Listar livros
4. Listar usuários
5. Emprestar livro
6. Devolver livro
7. Listar livros disponíveis
0. Sair

## Tratamento de erros

Exceções personalizadas para livro indisponível, limite de empréstimos atingido,
livro não emprestado, item não encontrado e cadastro duplicado.
