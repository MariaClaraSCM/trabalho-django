from django.urls import path
from . import views

urlpatterns = [
    # Users
    
    path('', views.index, name="index"),
    path('quem-somos', views.quemSomos, name='quemsomos'),
    path('ver-produtos', views.listarProduto, name='listarprodutos'),
    path('enviar-contato', views.addContato, name='addcontato'),
    path('cadastro', views.cadastro, name='cadastro'),
    
    # ADM
    
    path('dashboard-adm', views.dashboard, name='dashboard'),
    
    path('ver-usuarios', views.listarUsuarios, name='listarusers'),
    path('adicionar-usuario', views.addUser, name='adduser'),
    path('editar-usuario/<int:id_user>', views.editUser, name='edituser'),
    path('deletar-usuario/<int:id_user>/', views.delUser, name='deluser'),
    
    path('ver-categorias', views.listarCategoria, name='listarcategorias'),
    path('adicionar-categoria', views.addCategoria, name='addcategoria'),
    path('editar-categoria/<int:id_cat>/', views.editCategoria, name='editcategoria'),
    path('deletar-categoria/<int:id_cat>/', views.delCategoria, name='delcategoria'),
    
    path('adicionar-produto', views.addProduto, name='addproduto'),
    path('aditar-produto/<int:id_prod>', views.editProduto, name='editproduto'),
    path('deletar-produto/<int:id_prod>/', views.delProduto, name='delproduto'),
    
    path('ver-compras', views.listarCompras, name='listarcompras'),
    path('deletar-compra/<int:id_com>/', views.delCompra, name='delcompra'),
    
    path('ver-contatos', views.listarContatos, name='listarcontatos'),
    path('deletar-contato/<int:id_cont>/', views.delContato, name='delcontato'),
    
    path('ver-avaliacoes', views.listarAvaliacao, name='listaravaliacoes'),
    path('deletar-avaliacao/<int:id_ava>/', views.delAvaliacao, name='delavaliacao'),
    
    # Cliente
    
    path('dashboard-usuario', views.dashboardUser, name='dashboarduser'),
    path('adicionar-avaliacao', views.addAvaliacao, name='addavaliacao'),
    
    path('comprar/produto/<int:produto_id>/', views.comprar_produto, name='comprar_produto'),
    path('comprar/api/<int:produto_id>/', views.comprar_produto_api, name='comprar_produto_api'),
    
]