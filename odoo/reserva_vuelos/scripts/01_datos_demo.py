
Categoria = env['reserva_vuelos.categoria_vuelo']
Vuelo = env['reserva_vuelos.vuelo']
 
CATEGORIAS = [
    {'codigo': 'NAC', 'nombre': 'Nacional', 'descripcion': 'Vuelos dentro del Ecuador continental', 'activa': True},
    {'codigo': 'INT', 'nombre': 'Internacional', 'descripcion': 'Vuelos hacia otros países', 'activa': True},
    {'codigo': 'INS', 'nombre': 'Insular', 'descripcion': 'Vuelos hacia las Islas Galápagos', 'activa': True},
    {'codigo': 'EJE', 'nombre': 'Ejecutivo', 'descripcion': 'Vuelos corporativos y de negocios', 'activa': True},
    {'codigo': 'CHA', 'nombre': 'Chárter', 'descripcion': 'Vuelos contratados para grupos', 'activa': True},
]
 
VUELOS = [
    ('EC-101', 'Quito', 'Guayaquil', '2027-01-05 12:00:00', '2027-01-05 12:55:00', 'NAC'),
    ('EC-102', 'Guayaquil', 'Quito', '2027-01-05 15:00:00', '2027-01-05 16:00:00', 'NAC'),
    ('EC-103', 'Quito', 'Cuenca', '2027-01-06 13:30:00', '2027-01-06 14:20:00', 'NAC'),
    ('EC-104', 'Cuenca', 'Guayaquil', '2027-01-07 11:00:00', '2027-01-07 11:45:00', 'NAC'),
    ('EC-105', 'Quito', 'Loja', '2027-01-08 14:00:00', '2027-01-08 15:05:00', 'NAC'),
    ('EC-201', 'Quito', 'Miami', '2027-01-10 05:00:00', '2027-01-10 09:30:00', 'INT'),
    ('EC-202', 'Guayaquil', 'Madrid', '2027-01-11 23:00:00', '2027-01-12 09:45:00', 'INT'),
    ('EC-203', 'Quito', 'Bogotá', '2027-01-12 13:00:00', '2027-01-12 14:40:00', 'INT'),
    ('EC-204', 'Quito', 'Lima', '2027-01-13 16:00:00', '2027-01-13 18:15:00', 'INT'),
    ('EC-205', 'Guayaquil', 'Buenos Aires', '2027-01-14 06:00:00', '2027-01-14 12:30:00', 'INT'),
    ('EC-301', 'Quito', 'Galápagos', '2027-01-15 12:00:00', '2027-01-15 15:20:00', 'INS'),
    ('EC-302', 'Guayaquil', 'Galápagos', '2027-01-16 13:00:00', '2027-01-16 14:50:00', 'INS'),
    ('EC-303', 'Galápagos', 'Guayaquil', '2027-01-17 18:00:00', '2027-01-17 19:50:00', 'INS'),
    ('EC-401', 'Quito', 'Panamá', '2027-01-18 12:00:00', '2027-01-18 14:00:00', 'EJE'),
    ('EC-402', 'Guayaquil', 'Ciudad de México', '2027-01-19 11:00:00', '2027-01-19 16:10:00', 'EJE'),
    ('EC-501', 'Quito', 'Cancún', '2027-01-20 10:00:00', '2027-01-20 14:30:00', 'CHA'),
    ('EC-502', 'Guayaquil', 'Punta Cana', '2027-01-21 09:00:00', '2027-01-21 14:15:00', 'CHA'),
]
 
categorias = {}
for datos in CATEGORIAS:
    categoria = Categoria.with_context(active_test=False).search([('codigo', '=', datos['codigo'])], limit=1)
    if categoria:
        categoria.write(datos)
        print(f"Categoría actualizada: {categoria.codigo} - {categoria.nombre} (id={categoria.id})")
    else:
        categoria = Categoria.create(datos)
        print(f"Categoría creada: {categoria.codigo} - {categoria.nombre} (id={categoria.id})")
    categorias[datos['codigo']] = categoria
 
for nombre, origen, destino, salida, llegada, codigo_cat in VUELOS:
    valores = {
        'nombre': nombre,
        'origen': origen,
        'destino': destino,
        'salida': salida,
        'llegada': llegada,
        'categoria_id': categorias[codigo_cat].id,
    }
    vuelo = Vuelo.search([('nombre', '=', nombre)], limit=1)
    if vuelo:
        vuelo.write(valores)
        accion = 'actualizado'
    else:
        vuelo = Vuelo.create(valores)
        accion = 'creado'
    print(f"Vuelo {accion}: {vuelo.nombre} | {vuelo.origen} -> {vuelo.destino} | {vuelo.duracion_horas:.2f} h | {vuelo.categoria_id.nombre}")
 
env.cr.commit()
 
print(f"\nTotal categorías: {Categoria.search_count([])}")
print(f"Total vuelos: {Vuelo.search_count([])}")
 