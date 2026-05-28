from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', include('app.urls')),
    path('admin/', admin.site.urls),
    
    path('login/', auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path('logout/', auth_views.LogoutView.as_view(), name="logout"),
    
    path('alterar-senha/', auth_views.PasswordChangeView.as_view(template_name="cliente/alterar-senha.html"), name="alterarsenha"),
    path("alterar-senha/confirma/", auth_views.PasswordChangeDoneView.as_view(
        template_name="confirma-senha.html"
    ),
    name="confirmasenha"
    ),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)