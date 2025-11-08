from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='controle_index'),
    path('cadastro/', views.cadastro, name='controle_cadastro'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('financeiro/', views.financeiro, name='financeiro'),
    path('estoque/', views.estoque, name='estoque'),
]
