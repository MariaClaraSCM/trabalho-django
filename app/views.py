from django.shortcuts import render, redirect, get_object_or_404
from app.models import Categoria, Contato, Produto, Compra
from app.forms import FormCategoria, FormContato, FormProduto, FormAvaliacao, FormUser
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages

from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import Group

import requests
from firebase_config import db

# Decoradores

def usuario_comum_required(view_func):
    return user_passes_test(lambda u: u.is_authenticated and not u.is_staff)(view_func)

# TELAS

def index(request):
    return render(request, 'index.html', {'avaliacoes': []})

def quemSomos(request):
    return render(request, 'quemsomos.html')

def cadastro(request):
    if request.method == 'POST':
        formulario = FormUser(request.POST)
        if formulario.is_valid():
            # Salva o usuário
            formulario.save(commit=True)

            messages.success(request, "Cadastro realizado com sucesso! Agora você pode fazer login.")
            return redirect('login')  # redireciona para URL com name='login'
        else:
            messages.error(request, "Erro no cadastro. Verifique os campos e tente novamente.")
    else:
        formulario = FormUser()

    return render(request, 'cadastro.html', {'form': formulario})

@staff_member_required
def dashboard(request):
    return render(request, 'adm/dashboard-adm.html')

@usuario_comum_required
def dashboardUser(request):
    return render(request, 'cliente/dashboard-user.html')

# LISTAR PRODUTOS

def listarProduto(request):
    produtos_db = Produto.objects.all()
    response = requests.get('https://fakestoreapi.com/products')
    produtos_api = response.json()

    # Todo usuário vê o botão comprar, mas só consegue comprar se estiver logado
    pode_comprar = request.user.is_authenticated
    pode_crud = request.user.is_authenticated and request.user.is_staff

    return render(request, 'produto/listar-produtos.html', {
        'produtos': produtos_db,
        'produtos_api': produtos_api,
        'pode_comprar': pode_comprar,
        'pode_crud': pode_crud
    })

# LISTAR ADMIN

@staff_member_required
def listarAvaliacao(request):
    avaliacoes = []
    for doc in db.collection('avaliacao').stream():
        dados = doc.to_dict()
        dados['id'] = doc.id
        avaliacoes.append(dados)

    return render(request, 'avaliacao/listar-avaliacao.html', {'avaliacoes': avaliacoes})


@staff_member_required
def listarUsuarios(request):
    usuarios = User.objects.all()
    return render(request, 'adm/listar-users.html', {'usuarios': usuarios})

@staff_member_required
def listarCategoria(request):
    categorias = Categoria.objects.all()
    return render(request, 'categoria/listar-categoria.html', {'categorias': categorias})

@staff_member_required
def listarContatos(request):
    contatos = Contato.objects.all()
    return render(request, 'contato/listar-contato.html', {'contatos': contatos})

@login_required
def listarCompras(request):
    if request.user.is_staff:
        compras = Compra.objects.all()
        pode_excluir = True
        pode_avaliar = False
    else:
        compras = Compra.objects.filter(cliente=request.user)
        pode_excluir = False
        pode_avaliar = True

    # Puxar avaliações do Firebase
    avaliacoes = []
    for doc in db.collection('avaliacao').stream():
        dados = doc.to_dict()
        dados['id'] = doc.id
        avaliacoes.append(dados)

    # Criar mapa {compra.id: avaliação} para verificar se já avaliou
    avaliacoes_por_compra = {a.get('compra_id'): a for a in avaliacoes}

    return render(request, 'compras/listar-compras.html', {
        'compras': compras,
        'pode_excluir': pode_excluir,
        'pode_avaliar': pode_avaliar,
        'avaliacoes': avaliacoes,
        'avaliacoes_por_compra': avaliacoes_por_compra
    })

# ADD

def addContato(request):
    form = FormContato(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('addcontato')
    return render(request, 'contato/form-contato.html', {'form': form})

@staff_member_required
def addCategoria(request):
    form = FormCategoria(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('listarcategorias')
    return render(request, 'categoria/add-categoria.html', {'form': form})

@staff_member_required
def addProduto(request):
    form = FormProduto(request.POST or None, request.FILES or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('listarprodutos')
    return render(request, 'produto/add-produto.html', {'form': form})

@staff_member_required
def addUser(request):
    formulario = FormUser(request.POST or None)
    if request.POST:
        if formulario.is_valid():
            usuario = formulario.save()
            grupo_cliente = Group.objects.get(name='Cliente')
            usuario.groups.add(grupo_cliente)
            return redirect('listarusers')

    return render(request, 'user/add-user.html',{'form':formulario})
 

@usuario_comum_required
def addAvaliacao(request, compra_id):
    if request.method == 'POST':
        client = request.POST.get('cliente')
        comentario = request.POST.get('comentario')
        nota = request.POST.get('nota')

        db.collection('avaliacao').add({
            'cliente': client,
            'comentario': comentario,
            'nota': int(nota),
            'compra_id': compra_id
        })
        return redirect('listarcompras')

    return render(request, 'avaliacao/addavaliacao.html', {'compra_id': compra_id})


# EDIT

def editCategoria(request, id_cat):
    categoria = Categoria.objects.get(id=id_cat)
    form = FormCategoria(request.POST or None, instance=categoria)
    if request.POST and form.is_valid():
        form.save()
        return redirect('listarcategorias')
    return render(request, 'categoria/adit-categoria.html', {'form': form, 'cat': categoria})

def editProduto(request, id_prod):
    produto = Produto.objects.get(id=id_prod)
    form = FormProduto(request.POST or None, request.FILES or None, instance=produto)
    if request.POST and form.is_valid():
        form.save()
        return redirect('listarprodutos')
    return render(request, 'produto/edit-produto.html', {'form': form, 'prod': produto})

def editUser(request, id_user):
    user = User.objects.get(id=id_user)
    form = UserCreationForm(request.POST or None, instance=user)
    if request.POST and form.is_valid():
        form.save()
        return redirect('listarusers')
    return render(request, 'user/edit-user.html', {'form': form, 'user': user})

# DELETE

@staff_member_required
def delAvaliacao(request, id_ava):
    # Exclui o documento da coleção 'avaliacao' pelo ID
    db.collection('avaliacao').document(id_ava).delete()
    return redirect('avaliacao/listarAvaliacoes')  # Redireciona para a lista de avaliações do admin

@staff_member_required
def delContato(request, id_cont):
    Contato.objects.get(id=id_cont).delete()
    return redirect('listarcontatos')

def delProduto(request, id_prod):
    Produto.objects.get(id=id_prod).delete()
    return redirect('listarprodutos')

@staff_member_required
def delCategoria(request, id_cat):
    Categoria.objects.get(id=id_cat).delete()
    return redirect('listarcategorias')

@staff_member_required
def delUser(request, id_user):
    User.objects.get(id=id_user).delete()
    return redirect('listarusers')

@staff_member_required
def delCompra(request, id_com):
    Compra.objects.get(id=id_com).delete()
    return redirect('listarcompras')

# Comprar produto do banco de dados
@login_required
def comprar_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)

    if produto.quantidade <= 0:
        messages.error(request, f"O produto '{produto.nome}' está esgotado!")
        return redirect('listarprodutos')

    if request.method == 'POST':
        # Criar objeto Compra
        compra = Compra.objects.create(
            cliente=request.user,
            produto=produto,
            quantidade=1,  # você pode ajustar para selecionar quantidade
            valor=produto.preco
        )

        # Atualizar estoque
        produto.quantidade -= 1
        produto.save()

        messages.success(request, f"Compra do produto '{produto.nome}' realizada com sucesso!")
        return redirect('listarcompras')

    return render(request, 'compras/confirmar-compra.html', {'produto': produto})


@login_required
def comprar_produto_api(request, produto_id):
    response = requests.get(f'https://fakestoreapi.com/products/{produto_id}')
    if response.status_code != 200:
        messages.error(request, "Produto não encontrado na API.")
        return redirect('listarprodutos')

    produto_api = response.json()

    if request.method == 'POST':
        # Salva a compra sem produto no banco
        Compra.objects.create(
            cliente=request.user,
            produto=None,  # agora permitido
            quantidade=1,
            valor=produto_api['price']
        )
        messages.success(request, f"Compra do produto '{produto_api['title']}' realizada com sucesso!")
        return redirect('listarcompras')

    return render(request, 'compras/confirmar-compra-api.html', {'produto': produto_api})