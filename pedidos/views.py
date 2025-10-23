from django.http import HttpResponse

def lista_pedidos(request):
    return HttpResponse("Página de listagem de pedidos")

def detalhe_pedido(request, id):
    return HttpResponse(f"Detalhes do pedido com ID {id}")
