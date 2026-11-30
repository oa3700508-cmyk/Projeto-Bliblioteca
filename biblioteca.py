"""Sistema de Biblioteca - POO com herança, exceções e menu interativo."""


# ---------------------------------------------------------------------------
# Exceções personalizadas
# ---------------------------------------------------------------------------
class BibliotecaError(Exception):
    """Exceção base para todos os erros do sistema."""


class LivroIndisponivelError(BibliotecaError):
    """Lançada ao tentar emprestar um livro que já está emprestado."""


class LimiteEmprestimoError(BibliotecaError):
    """Lançada quando o usuário atingiu seu limite de empréstimos."""


class LivroNaoEmprestadoError(BibliotecaError):
    """Lançada ao devolver um livro que o usuário não possui."""


class ItemNaoEncontradoError(BibliotecaError):
    """Lançada quando um livro ou usuário não existe no sistema."""


class CadastroDuplicadoError(BibliotecaError):
    """Lançada ao cadastrar um ISBN ou matrícula que já existe."""


# ---------------------------------------------------------------------------
# Livro
# ---------------------------------------------------------------------------
class Livro:
    """Representa um livro do acervo."""

    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponivel = True

    def emprestar(self):
        """Marca o livro como emprestado. Lança exceção se já estiver emprestado."""
        if not self.disponivel:
            raise LivroIndisponivelError(f"'{self.titulo}' não está disponível.")
        self.disponivel = False

    def devolver(self):
        """Marca o livro como disponível novamente."""
        self.disponivel = True

    def descricao(self):
        """Retorna uma string com os dados e o status do livro."""
        status = "disponível" if self.disponivel else "emprestado"
        return f"{self.titulo} - {self.autor} (ISBN: {self.isbn}) [{status}]"


# ---------------------------------------------------------------------------
# Usuários (herança)
# ---------------------------------------------------------------------------
class Usuario:
    """Classe base de usuário: limite de 1 livro."""

    tipo = "Usuário"
    limite = 1

    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
        self.livros_emprestados = []

    def pegar_livro(self, livro):
        """Empresta um livro ao usuário, respeitando o limite do seu tipo."""
        if len(self.livros_emprestados) >= self.limite:
            raise LimiteEmprestimoError(
                f"[{self.tipo}] {self.nome} só pode ter {self.limite} livro(s) ao mesmo tempo."
            )
        livro.emprestar()  # pode lançar LivroIndisponivelError
        self.livros_emprestados.append(livro)

    def devolver_livro(self, livro):
        """Devolve um livro que está com o usuário."""
        if livro not in self.livros_emprestados:
            raise LivroNaoEmprestadoError(
                f"{self.nome} não está com o livro '{livro.titulo}'."
            )
        livro.devolver()
        self.livros_emprestados.remove(livro)

    def descricao(self):
        """Retorna os dados do usuário e quantos livros ele possui."""
        return (f"{self.tipo}: {self.nome} (matrícula {self.matricula}) - "
                f"{len(self.livros_emprestados)}/{self.limite} livro(s)")


class Aluno(Usuario):
    """Aluno: máximo de 2 livros."""

    tipo = "Aluno"
    limite = 2


class Professor(Usuario):
    """Professor: máximo de 5 livros."""

    tipo = "Professor"
    limite = 5


# ---------------------------------------------------------------------------
# Biblioteca (guarda acervo e usuários, busca por ISBN / matrícula)
# ---------------------------------------------------------------------------
class Biblioteca:
    """Gerencia o acervo de livros e os usuários cadastrados."""

    def __init__(self):
        self.livros = {}     # isbn -> Livro
        self.usuarios = {}   # matricula -> Usuario

    def cadastrar_livro(self, livro):
        """Adiciona um livro ao acervo (ISBN deve ser único)."""
        if livro.isbn in self.livros:
            raise CadastroDuplicadoError(f"Já existe um livro com ISBN {livro.isbn}.")
        self.livros[livro.isbn] = livro

    def cadastrar_usuario(self, usuario):
        """Cadastra um usuário (matrícula deve ser única)."""
        if usuario.matricula in self.usuarios:
            raise CadastroDuplicadoError(
                f"Já existe um usuário com matrícula {usuario.matricula}."
            )
        self.usuarios[usuario.matricula] = usuario

    def buscar_livro(self, isbn):
        """Retorna o livro pelo ISBN ou lança ItemNaoEncontradoError."""
        if isbn not in self.livros:
            raise ItemNaoEncontradoError(f"Livro com ISBN {isbn} não encontrado.")
        return self.livros[isbn]

    def buscar_usuario(self, matricula):
        """Retorna o usuário pela matrícula ou lança ItemNaoEncontradoError."""
        if matricula not in self.usuarios:
            raise ItemNaoEncontradoError(f"Usuário {matricula} não encontrado.")
        return self.usuarios[matricula]


# ---------------------------------------------------------------------------
# Menu interativo
# ---------------------------------------------------------------------------
MENU = """
===== BIBLIOTECA =====
1 - Cadastrar livro
2 - Cadastrar usuário
3 - Listar livros
4 - Listar usuários
5 - Emprestar livro
6 - Devolver livro
7 - Listar livros disponíveis
0 - Sair
"""


def ler_texto(mensagem):
    """Lê um texto do terminal e rejeita entradas vazias."""
    valor = input(mensagem).strip()
    if not valor:
        raise ValueError("O campo não pode ficar vazio.")
    return valor


def opcao_cadastrar_livro(bib):
    """Pede os dados e cadastra um novo livro."""
    titulo = ler_texto("Título: ")
    autor = ler_texto("Autor: ")
    isbn = ler_texto("ISBN: ")
    bib.cadastrar_livro(Livro(titulo, autor, isbn))
    print("Livro cadastrado com sucesso!")


def opcao_cadastrar_usuario(bib):
    """Pede os dados e cadastra um aluno ou professor."""
    nome = ler_texto("Nome: ")
    matricula = ler_texto("Matrícula: ")
    tipo = ler_texto("Tipo (1 = Aluno, 2 = Professor): ")
    if tipo == "1":
        usuario = Aluno(nome, matricula)
    elif tipo == "2":
        usuario = Professor(nome, matricula)
    else:
        raise ValueError("Tipo inválido. Digite 1 ou 2.")
    bib.cadastrar_usuario(usuario)
    print(f"{usuario.tipo} cadastrado com sucesso!")


def opcao_listar_livros(bib):
    """Lista todos os livros do acervo com seu status."""
    if not bib.livros:
        print("Nenhum livro cadastrado.")
    for livro in bib.livros.values():
        print(livro.descricao())


def opcao_listar_usuarios(bib):
    """Lista os usuários e os livros que cada um possui."""
    if not bib.usuarios:
        print("Nenhum usuário cadastrado.")
    for usuario in bib.usuarios.values():
        print(usuario.descricao())
        for livro in usuario.livros_emprestados:
            print(f"    - {livro.titulo}")


def opcao_emprestar(bib):
    """Empresta um livro a um usuário."""
    usuario = bib.buscar_usuario(ler_texto("Matrícula do usuário: "))
    livro = bib.buscar_livro(ler_texto("ISBN do livro: "))
    usuario.pegar_livro(livro)
    print(f"{usuario.nome} pegou '{livro.titulo}'.")


def opcao_devolver(bib):
    """Registra a devolução de um livro."""
    usuario = bib.buscar_usuario(ler_texto("Matrícula do usuário: "))
    livro = bib.buscar_livro(ler_texto("ISBN do livro: "))
    usuario.devolver_livro(livro)
    print(f"{usuario.nome} devolveu '{livro.titulo}'.")


def opcao_listar_disponiveis(bib):
    """Mostra apenas os livros que podem ser emprestados."""
    disponiveis = [l for l in bib.livros.values() if l.disponivel]
    if not disponiveis:
        print("Nenhum livro disponível no momento.")
    for livro in disponiveis:
        print(livro.descricao())


def main():
    """Loop principal do menu, com tratamento de exceções."""
    bib = Biblioteca()

    # Dados de exemplo para facilitar os testes
    bib.cadastrar_livro(Livro("Python Fluente", "Luciano Ramalho", "111"))
    bib.cadastrar_livro(Livro("Código Limpo", "Robert Martin", "222"))
    bib.cadastrar_livro(Livro("Algoritmos", "Cormen", "333"))
    bib.cadastrar_usuario(Aluno("Ana", "A001"))
    bib.cadastrar_usuario(Professor("Carlos", "P001"))

    acoes = {
        "1": opcao_cadastrar_livro,
        "2": opcao_cadastrar_usuario,
        "3": opcao_listar_livros,
        "4": opcao_listar_usuarios,
        "5": opcao_emprestar,
        "6": opcao_devolver,
        "7": opcao_listar_disponiveis,
    }

    while True:
        print(MENU)
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "0":
            print("Até logo!")
            break
        if escolha not in acoes:
            print("Opção inválida. Tente novamente.")
            continue

        try:
            acoes[escolha](bib)
        except BibliotecaError as erro:   # erros de regra de negócio
            print(f"Erro: {erro}")
        except ValueError as erro:        # entradas inválidas
            print(f"Entrada inválida: {erro}")
        except (KeyboardInterrupt, EOFError):
            print("\nOperação cancelada.")


if __name__ == "__main__":
    main()
