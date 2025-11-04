"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from filmoteca.views import FilmeListView, FilmeDetailView, FilmeCreateView, FilmeUpdateView, FilmeDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('filme/', FilmeListView.as_view(), name='filme_list'),
    path('filme/<int:pk>/', FilmeDetailView.as_view(), name='filme_detail'),
    path('filme/novo/', FilmeCreateView.as_view(), name='filme_create'),
    path('filme/<int:pk>/editar/', FilmeUpdateView.as_view(), name='filme_update'),
    path('filme/<int:pk>/deletar/', FilmeDeleteView.as_view(), name='filme_delete'),
]
