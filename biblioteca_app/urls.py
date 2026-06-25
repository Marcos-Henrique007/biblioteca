from django.urls import path
from . import views

urlpatterns = [
    path("livros/", views.listar_livros, name="listar_livros"),
    path("autor/novo/", views.criar_autor, name="criar_autor"),
    path("livro/novo/", views.criar_livro, name="criar_livro"),
    path(
        "emprestar/<int:livro_id>/",
        views.emprestar_livro,
        name="emprestar_livro"
    ),
]