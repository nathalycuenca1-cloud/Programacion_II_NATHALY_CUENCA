from odoo import fields, models


class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo disponible para préstamo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de inventario')
    categoria = fields.Selection([
        ('laptop', 'Laptop'),
        ('proyector', 'Proyector'),
        ('camara', 'Cámara'),
        ('otro', 'Otro'),
    ], string='Categoría')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')

    prestamo_ids = fields.One2many(
        comodel_name='equipo.prestamos.prestamo',
        inverse_name='equipo_id',
        string='Historial de préstamos',
    )
    marca_id = fields.Many2one(
        comodel_name='equipo.prestamos.marca',
        string='Marca',
        ondelete='restrict',
        index=True,
    )