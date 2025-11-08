from django.shortcuts import render, redirect
from django.contrib import messages

# Página de login
def index(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        return redirect('dashboard')
    return render(request, 'controle/index.html')


# Página de cadastro
def cadastro(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        messages.success(request, f'Usuário {nome} cadastrado com sucesso!')
        return redirect('controle_index')
    return render(request, 'controle/cadastro.html')


# Dashboard principal
def dashboard(request):
    return render(request, 'controle/dashboard.html')


# Página de financeiro
def financeiro(request):
    dados = {
        'faturamento_mensal': 18500.75,
        'despesas_mensais': 7200.50,
        'lucro_liquido': 11300.25,
        'pendencias': ['2 boletos vencidos', '1 pagamento em análise'],
    }
    return render(request, 'controle/financeiro.html', {'dados': dados})

def estoque(request):
    produtos = [
        {'id': 1, 'nome': 'Pastilha de Freio', 'quantidade': 12, 'preco': 89.90},
        {'id': 2, 'nome': 'Filtro de Ar', 'quantidade': 7, 'preco': 45.50},
        {'id': 3, 'nome': 'Óleo de Motor 5W30', 'quantidade': 20, 'preco': 35.00},
    ]
    return render(request, 'controle/estoque.html', {'produtos': produtos})

