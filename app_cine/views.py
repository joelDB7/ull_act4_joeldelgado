from django.shortcuts import render

# Create your views here.
def index(request):
    sucursales = [
        {
            'nombre': 'Sucursal Centro',
            'direccion': 'Calle Ficticia 123, Ciudad',
            'telefono': '555-1234'
        },
        {
            'nombre': 'Sucursal Norte',
            'direccion': 'Avenida Imaginaria 456, Ciudad',
            'telefono': '555-5678'
        },
        {
            'nombre': 'Sucursal Sur',
            'direccion': 'Bulevar Fantasía 789, Ciudad',
            'telefono': '555-9012'
        },
    ]
    return render(request, 'index.html', {'sucursales': sucursales})