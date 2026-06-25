from django.test import TestCase
from django.urls import reverse

from .models import Autor
from .models import Livro


class TestesBiblioteca(TestCase):

    def setUp(self):

        self.autor = Autor.objects.create(
            nome="Machado de Assis",
            nacionalidade="Brasileiro"
        )

        self.livro = Livro.objects.create(
            titulo="Dom Casmurro",
            ano=1899,
            disponivel=True,
            autor=self.autor
        )

    # TESTE 1 - LISTAGEM DE LIVROS
    # Verifica se os livros cadastrados aparecem na página de listagem.
    def test_listagem_livros(self):

        response = self.client.get(
            reverse("listar_livros")
        )

        self.assertEqual(
            response.status_code,
            200
        )

    # TESTE 2 - CADASTRO DE AUTOR
    # Verifica se um novo autor pode ser cadastrado corretamente.
    def test_cadastro_autor(self):

        self.client.post(
            reverse("criar_autor"),
            {
                "nome": "Jorge Amado",
                "nacionalidade": "Brasileiro"
            }
        )

        self.assertEqual(
            Autor.objects.count(),
            2
        )

    # TESTE 3 - CADASTRO DE LIVRO
    # Verifica se um livro é cadastrado e associado a um autor existente.
    def test_cadastro_livro(self):

        self.client.post(
            reverse("criar_livro"),
            {
                "titulo": "Capitaes da Areia",
                "ano": 1937,
                "autor": self.autor.id
            }
        )

        self.assertEqual(
            Livro.objects.count(),
            2
        )

    # TESTE 4 - EMPRÉSTIMO DE LIVRO
    # Verifica se o estado do livro muda para indisponível após empréstimo.
    def test_emprestimo_livro(self):

        self.client.get(
            reverse(
                "emprestar_livro",
                args=[self.livro.id]
            )
        )

        self.livro.refresh_from_db()

        self.assertFalse(
            self.livro.disponivel
        )

    # TESTE 5 - VALIDAÇÃO DE CADASTRO
    # Verifica se autores sem nome não são cadastrados.
    def test_validacao_autor_sem_nome(self):

        self.client.post(
            reverse("criar_autor"),
            {
                "nome": "",
                "nacionalidade": "Brasileiro"
            }
        )

        self.assertEqual(
            Autor.objects.count(),
            1
        )