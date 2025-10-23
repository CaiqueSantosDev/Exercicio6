from django.http import HttpResponse

def lista_clientes(request):
    return HttpResponse("Página de listagem de clientes")

def detalhe_cliente(request, id):
    return HttpResponse(f"Detalhes do cliente com ID {id}")
