from odoo import fields, models


class Reserva(models.Model):
    _name = 'reserva_vuelos.reserva'
    _description = 'Reserva de vuelo'
    _rec_name = 'codigo'
    _order = 'fecha_reserva desc'

    codigo = fields.Char(string='Código de reserva', required=True)
    cliente_id = fields.Many2one(
        'reserva_vuelos.cliente',
        string='Cliente',
        required=True,
        ondelete='restrict',
    )
    vuelo_id = fields.Many2one(
        'reserva_vuelos.vuelo',
        string='Vuelo',
        required=True,
        ondelete='restrict',
    )
    fecha_reserva = fields.Date(
        string='Fecha de reserva',
        required=True,
        default=fields.Date.today,
    )
    asiento = fields.Char(string='Asiento')
    estado = fields.Selection(
        [
            ('pendiente', 'Pendiente'),
            ('confirmada', 'Confirmada'),
            ('cancelada', 'Cancelada'),
        ],
        string='Estado',
        required=True,
        default='pendiente',
    )

    _codigo_unique = models.Constraint(
        'UNIQUE(codigo)',
        'El código de reserva ya está registrado.',
    )
