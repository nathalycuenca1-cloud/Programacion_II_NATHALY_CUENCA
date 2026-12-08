from odoo import fields, models


class Cliente(models.Model):
    _name = 'reserva_vuelos.cliente'
    _description = 'Cliente'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    apellido = fields.Char(string='Apellido', required=True)
    cedula = fields.Char(string='Cedula', required=True)
    telefono = fields.Char(string='Telefono')
    reservas = fields.One2many(
        'reserva_vuelos.reserva',
        'cliente_id',
        string='Reservas',
    )

    _cedula_unique = models.Constraint(
        'UNIQUE(cedula)',
        'La cedula del cliente ya esta registrada.',
    )
