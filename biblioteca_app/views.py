from django.shortcuts import render, redirect, get_object_or_404
from .models import Autor, Livro


def listar_livros(request):
    livros = Livro.objects.all()

    return render(
        request,
        "listar.html",
        {"livros": livros}
    )


def criar_autor(request):

    if request.method == "POST":

        nome = request.POST.get("nome")
        nacionalidade = request.POST.get("nacionalidade")

        if nome:
            Autor.objects.create(
                nome=nome,
                nacionalidade=nacionalidade
            )

            return redirect("listar_livros")

    return render(request, "autor_form.html")


def criar_livro(request):

    if request.method == "POST":

        titulo = request.POST.get("titulo")
        ano = request.POST.get("ano")
        autor_id = request.POST.get("autor")

        if titulo:

            Livro.objects.create(
                titulo=titulo,
                ano=ano,
                autor=Autor.objects.get(id=autor_id)
            )

            return redirect("listar_livros")

    return render(
        request,
        "livro_form.html",
        {"autores": Autor.objects.all()}
    )


def emprestar_livro(request, livro_id):

    livro = get_object_or_404(
        Livro,
        id=livro_id
    )

    livro.disponivel = False
    livro.save()

    return redirect("listar_livros")