{
    'name': 'Reserva de Vuelos',
    'summary': 'Gestion de reservas de vuelos',
    'description': 'Modulo para administrar los clientes de reservas de vuelos.',
    'author': 'Alumnos',
    'category': 'Services',
    'version': '19.0.1.0',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/cliente_views.xml',
        'views/categoria_vuelo_views.xml',
        'views/vuelo_views.xml',
        'views/reserva_views.xml',
    ],
    'application': True,
}
