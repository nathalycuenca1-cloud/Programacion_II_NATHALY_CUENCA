Categoria = env['reserva_vuelos.categoria_vuelo']
Vuelo = env['reserva_vuelos.vuelo']

# Actividad 1
nuevas = Categoria.create([{'codigo': 'TUR', 'nombre': 'Turismo'}, {'codigo': 'NEG', 'nombre': 'Negocios'}, {'codigo': 'CRG', 'nombre': 'Carga'}, {'codigo': 'VIP', 'nombre': 'VIP'}, {'codigo': 'MED', 'nombre': 'Médico'}])
print([(c.id, c.codigo, c.nombre) for c in nuevas])
env.cr.commit()

# Actividad 2
vuelos_nuevos = Vuelo.create([{'nombre': 'TU-001', 'origen': 'Quito', 'destino': 'Cali', 'salida': '2027-02-01 12:00:00', 'llegada': '2027-02-01 13:30:00', 'categoria_id': nuevas[0].id}, {'nombre': 'TU-002', 'origen': 'Guayaquil', 'destino': 'Lima', 'salida': '2027-02-02 13:00:00', 'llegada': '2027-02-02 15:00:00', 'categoria_id': nuevas[1].id}, {'nombre': 'TU-003', 'origen': 'Quito', 'destino': 'Houston', 'salida': '2027-02-03 04:00:00', 'llegada': '2027-02-03 10:00:00', 'categoria_id': nuevas[2].id}, {'nombre': 'TU-004', 'origen': 'Quito', 'destino': 'Salinas', 'salida': '2027-02-04 15:00:00', 'llegada': '2027-02-04 16:00:00', 'categoria_id': nuevas[3].id}, {'nombre': 'TU-005', 'origen': 'Cuenca', 'destino': 'Quito', 'salida': '2027-02-05 12:00:00', 'llegada': '2027-02-05 12:50:00', 'categoria_id': nuevas[4].id}])
print([(v.nombre, v.origen, v.destino, round(v.duracion_horas, 2), v.categoria_id.nombre) for v in vuelos_nuevos])
env.cr.commit()

# Actividad 3
print(Categoria.search([]))
print([(c.id, c.codigo, c.nombre) for c in Categoria.search([])])

# Actividad 4
categoria = Categoria.browse(2)
print(categoria, categoria.exists(), categoria.codigo, categoria.nombre, categoria.descripcion)

# Actividad 5
print([(v.nombre, v.origen, v.destino, round(v.duracion_horas, 2)) for v in Vuelo.search([('origen', '=', 'Quito'), ('duracion_horas', '>', 2)])])

# Actividad 6
vuelo = Vuelo.search([('nombre', '=', 'TU-001')])
print(vuelo.nombre, vuelo.destino, vuelo.llegada, round(vuelo.duracion_horas, 2))
vuelo.write({'destino': 'Medellín', 'llegada': '2027-02-01 13:45:00'})
print(vuelo.nombre, vuelo.destino, vuelo.llegada, round(vuelo.duracion_horas, 2))
env.cr.commit()

# Actividad 7
categorias_suspender = Categoria.search([('codigo', 'in', ['CRG', 'MED'])])
print([(c.codigo, c.activa, c.descripcion) for c in categorias_suspender])
categorias_suspender.write({'activa': False, 'descripcion': 'Suspendida temporalmente'})
print([(c.codigo, c.activa, c.descripcion) for c in categorias_suspender])
env.cr.commit()

# Actividad 8
print(Vuelo.search_count([('nombre', '=', 'TU-005')]))
Vuelo.search([('nombre', '=', 'TU-005')]).unlink()
print(Vuelo.search_count([('nombre', '=', 'TU-005')]))
env.cr.commit()

# Actividad 9
internacional = Categoria.search([('codigo', '=', 'INT')])
print([(v.nombre, v.origen, v.destino) for v in Vuelo.search([('categoria_id', '=', internacional.id)])])

# Actividad 10
print(internacional.vuelos)
print([(c.nombre, c.vuelos.mapped('nombre')) for c in Categoria.search([])])

# Actividad 11
print([(v.nombre, v.origen, round(v.duracion_horas, 2)) for v in Vuelo.search(['&', ('origen', '=', 'Guayaquil'), ('duracion_horas', '<', 3)])])
print([(v.nombre, v.destino) for v in Vuelo.search(['|', ('destino', '=', 'Galápagos'), ('destino', '=', 'Madrid')])])
print([(v.nombre, v.origen) for v in Vuelo.search(['!', ('origen', '=', 'Quito')])])

# Actividad 12
print([(v.nombre, v.destino, round(v.duracion_horas, 2)) for v in Vuelo.search([], order='duracion_horas desc', limit=5)])

# Actividad 13
print(Vuelo.search([], order='nombre', limit=5, offset=0).mapped('nombre'))
print(Vuelo.search([], order='nombre', limit=5, offset=5).mapped('nombre'))
print(Vuelo.search([], order='nombre', limit=5, offset=10).mapped('nombre'))
print(Vuelo.search([], order='nombre', limit=5, offset=15).mapped('nombre'))

# Actividad 14
print([(v.nombre, v.categoria_id.nombre, v.categoria_id.codigo) for v in Vuelo.search([('categoria_id.nombre', '=', 'Insular')])])
print(Categoria.search([('codigo', '=', 'NAC')]).mapped('vuelos.destino'))

# Actividad 15
print(Vuelo.search_count([]))
print(Categoria.search_count([]))
print(Vuelo.search_count([('origen', '=', 'Quito')]))

# Actividad 16
print([(c.nombre, total) for c, total in Vuelo._read_group([], ['categoria_id'], ['id:count'])])

# Actividad 17
print(Vuelo._read_group([], aggregates=['duracion_horas:sum']))
print([(c.nombre, round(suma, 2)) for c, suma in Vuelo._read_group([], ['categoria_id'], ['duracion_horas:sum'])])

# Actividad 18
print(Vuelo._read_group([], aggregates=['duracion_horas:avg']))
print([(c.nombre, round(prom, 2)) for c, prom in Vuelo._read_group([], ['categoria_id'], ['duracion_horas:avg'])])

# Actividad 19
print(Vuelo._read_group([], aggregates=['duracion_horas:min', 'duracion_horas:max']))
print([(c.nombre, round(mn, 2), round(mx, 2)) for c, mn, mx in Vuelo._read_group([], ['categoria_id'], ['duracion_horas:min', 'duracion_horas:max'])])

# Actividad 20
print([(c.nombre, total, round(suma, 2), round(prom, 2)) for c, total, suma, prom in Vuelo._read_group([], ['categoria_id'], ['id:count', 'duracion_horas:sum', 'duracion_horas:avg'], order='duracion_horas:sum desc')])