from odoo import fields, models


class CategoriaVuelo(models.Model):
    _name = 'reserva_vuelos.categoria_vuelo'
    _description = 'Categoría de vuelo'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código', required=True)
    descripcion = fields.Text(string='Descripción')
    activa = fields.Boolean(string='Activa', default=True)
    vuelos = fields.One2many(
        'reserva_vuelos.vuelo',
        'categoria_id',
        string='Vuelos',
    )

    _codigo_unique = models.Constraint(
        'UNIQUE(codigo)',
        'El código de la categoría ya está registrado.',
    )
