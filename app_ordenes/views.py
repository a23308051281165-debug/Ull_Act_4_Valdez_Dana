from django.shortcuts import render

# Create your views here.
def index (request):
        # Lista de diccionarios con datos de Órdenes
    # 1. Crear la lista de diccionarios (órdenes)
    ordenes = [
        {
            'id_orden': 'ORD001',
            'cliente': 'Ana Gómez'
        },
        {
            'id_orden': 'ORD002',
            'cliente': 'Beto Pérez'
        },
        {
            'id_orden': 'ORD003',
            'cliente': 'Carla Ruiz'
        }
    ]

    # 2. Crear el contexto para el template
    contexto = {
        'nombre_negocio': 'Empresa Demo S.A.',
        'lista_ordenes': ordenes
    }

    # 3. Renderizar el template, pasando el contexto
    return render(request, 'index.html', contexto)

# NOTA: No olvides mapear esta función a una URL en tu archivo urls.py