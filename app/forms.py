from django import forms
from app.models import Categoria, Contato, Produto
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class FormUser(UserCreationForm): 
    class Meta:
        model=User
        fields=['username', 'email', 'password1', 'password2' ]
        labels= {
            'username' : 'Nome',
            'email' : 'E-mail'
        }

class FormEditarUsuario(forms.ModelForm):
    class Meta:
        model=User
        fields=['username', 'email']
        labels={
            'username': 'Nome',
            'email' : 'E-mail'
        }

class FormCategoria(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome']

class FormContato(forms.ModelForm):
    class Meta:
        model = Contato
        fields = ['nome', 'email', 'assunto', 'mensagem']


class FormProduto(forms.ModelForm):
    class Meta:
        model= Produto
        fields=['nome','imagem','quantidade','preco','categoria']
        
class FormAvaliacao(forms.Form):
    cliente = forms.CharField(label="Seu nome", max_length=100)
    comentario = forms.CharField(label="Comentário", widget=forms.Textarea)
    nota = forms.IntegerField(label="Nota (1 a 5)", min_value=1, max_value=5)