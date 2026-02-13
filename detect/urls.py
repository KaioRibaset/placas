from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_imagens, name='listar'),
    path('add/', views.adicionar_imagem, name='adicionar'),
    path('delete/<int:id>/', views.deletar_imagem, name='deletar'),
]
