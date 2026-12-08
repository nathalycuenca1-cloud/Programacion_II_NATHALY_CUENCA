from odoo import api, fields, models
from odoo.exceptions import ValidationError


class Vuelo(models.Model):
    _name = 'reserva_vuelos.vuelo'
    _description = 'Vuelo'
    _rec_name = 'nombre'
    _order = 'salida'

    nombre = fields.Char(string='Vuelo', required=True)
    origen = fields.Char(string='Origen', required=True)
    destino = fields.Char(string='Destino', required=True)
    salida = fields.Datetime(string='Salida', required=True)
    llegada = fields.Datetime(string='Llegada', required=True)
    categoria_id = fields.Many2one(
        'reserva_vuelos.categoria_vuelo',
        string='Categoría',
        required=True,
        ondelete='restrict',
    )
    reservas = fields.One2many(
        'reserva_vuelos.reserva',
        'vuelo_id',
        string='Reservas',
    )
    duracion_horas = fields.Float(
        string='Duración (horas)',
        compute='_compute_duracion_horas',
        store=True,
    )

    @api.depends('salida', 'llegada')
    def _compute_duracion_horas(self):
        for vuelo in self:
            if vuelo.salida and vuelo.llegada:
                vuelo.duracion_horas = (
                    vuelo.llegada - vuelo.salida
                ).total_seconds() / 3600
            else:
                vuelo.duracion_horas = 0

    @api.constrains('salida', 'llegada')
    def _check_horario(self):
        for vuelo in self:
            if vuelo.salida and vuelo.llegada and vuelo.llegada <= vuelo.salida:
                raise ValidationError(
                    'La llegada debe ser posterior a la salida.'
                )
