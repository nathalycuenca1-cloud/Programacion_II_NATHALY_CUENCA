#Instancia de modelo 
Etiqueta=env['equipo.etiqueta']

#recuperar datos
etiquetas=Etiqueta.search([])

#imprimir ids
etiqueta_ids

#tamaño de un arreglo
len(arreglo)

#filtrar datos de una base de datos
equipos.filtered(lambda e: e.estado == 'disponible')



#para borrar cache(luego hay que volver a 
# montar los modelos y consultar en la base de datos)
env.cr.rollback()
env.invalidate_all()


# recorrer con condicionales
for equipo in esquipos:
    print("Nombre del equipo: "+ equipo_name)
    if (equipo.marca_id):
        print("marca :"+ rquipo.marca_id.name)


#ver el nombre de quien esta conectado
env.user.name





# ------------------ teoria de conjuntos -----------------------

# UNION
a = env['equipo.prestamos.equipo'].browse([1, 2, 3])
b = env['equipo.prestamos.equipo'].browse([2, 3, 4])
a | b
>>> equipo.prestamos.equipo(1, 2, 3, 4)

# INTERSECCION

a = env['equipo.prestamos.equipo'].browse([1, 2, 3])
b = env['equipo.prestamos.equipo'].browse([2, 3, 4])
a & b
>>> equipo.prestamos.equipo(2, 3)

# RESTA 

a = env['equipo.prestamos.equipo'].browse([1, 2, 3])
b = env['equipo.prestamos.equipo'].browse([2, 3, 4])
a | b
>>> equipo.prestamos.equipo(1, 2, 3, 4)

# consulta de grupos asociados o grupos usuarios

>>> env.ref('base.group_user')
res.groups(1,)


# consulta de contexto 

>>> env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}


# privilegios elevados

env['equipo.prestamos.prestamo'].sudo().search_count([])

# Consultas

Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'nueva laptop')])
Equipo.search([('estado', '=', 'disponible')])






def dominio_equipos(self, categoria=None, estado=None):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', 'proyector'))
    if estado:
        filtro.append(('estado', '=', 'disponible'))
    return self.env['equipo.prestamos.equipo'].search(filtro)



# Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']
Equipo = env['equipo.prestamos.equipo']
Prestamo = env['equipo.prestamos.prestamo']

# Recuperar datos de la base de datos

etiquetas = Etiqueta.search([])
equipos = Equipo.search([])
prestamos = Prestamo.search([])

# Imprimir ids
etiquetas
etiquetas.ids

# Ver vista de un campo especifico
etiquetas.mapped('name')


#Tamaño de un arreglo de modelos
len(etiquetas)
len(equipos)
len(prestamos)


# Filtrar datos de la base de datos
equipos.filtered(lambda e: e.estado == 'disponible')


#Ordenar datos
equipos.sorted('name', reverse=True)

# Borrar caché y revertir transacción actual
env.cr.rollback()
env.invalidate_all()

# Consultar nuevamente en la base de datos (ejemplo con tu modelo principal)
equipos = env['equipo.prestamos.equipo'].search([])
equipos

# Crear conjuntos
a = Equipo.browse([1, 2, 3])
b = Equipo.browse([2, 3, 4])

# Union
a | b

# Interseccion
a & b

# Resta
a - b


# Recorrer un recordset


Equipo = env['equipo.prestamos.equipo']
equipos = Equipo.search([])

for equipo in equipos:
    print('Nombre del equipo: ' + str(equipo.name or ''))
    if equipo.marca_id:
        print('marca: ' + str(equipo.marca_id.name or ''))


for prestamo in env['equipo.prestamos.prestamo'].search([]):
    print('prestamo equipo: ' + str(prestamo.equipo_id.name or 'Sin equipo'))



#Ver el usuario conectado
env.user.name


# Consultar grupos de usuario
env.ref('base.group_user')

#Consulta de contexto
env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}

#sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

# Consultas
Equipo.search([('estado', '=', 'disponible')])  # Search simple
Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'Nueva laptop')])  # Search multiple

# Búsqueda para paginación
Equipo.search([], order='name desc', limit=2, offset=0)

#Consulta 
for equipo in equipos:
    print('Equipo nombre', equipo.name)
    print('Equipo codigo', equipo.codigo)

Equipo nombre LAPTOP XYZ
Equipo codigo ABC
Equipo nombre NUEVA LAPTOP
Equipo codigo BCC
Equipo nombre impresora
Equipo codigo pu-569
Equipo nombre Laptop
Equipo codigo EY-951
Equipo nombre SILLA EJECUTIVA
Equipo codigo 5498
Equipo nombre IMPRESORA INYECCION DE TINTA
Equipo codigo 846
Equipo nombre MONITOR 24
Equipo codigo 375
Equipo nombre MON24
Equipo codigo 346


for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print('Equipo nombre', equipo.name)

Equipo nombre impresora
Equipo nombre SILLA EJECUTIVA
Equipo nombre NUEVA LAPTOP
Equipo nombre MONITOR 24



#Consulta útil
#Conteo
Equipo.search_count([])
#Dominios de rango
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '!=', 'disponible')])
Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])
Equipo.search([('estado', 'not in', ['disponible', 'mantenimiento'])])
Equipo.search_count([('name', 'like', 'MONI')])
Equipo.search_count([('name', 'ilike', 'moni')])
Equipo.search_count([('name', 'not like', 'MONI')])
Equipo.search_count([('id', '>=', 3)])
Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'impresora')])#OR
Equipo.search([('estado', '=', 'disponible'), '|', ('categoria', '=', 'impresora'), ('estado', '=', 'mantenimiento')])#compuesta


def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)

equipos = dominio_equipos(categoria='proyector', solo_disponibles=True)


env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['solicitante_id', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)

contador = env['equipo.prestamos.prestamo']._read_group(
    domain=[('estado', '!=', 'devuelto')],
    groupby=['solicitante_id', 'fecha_prestamo:month'],
    aggregates=['id:count'],
)
contador

Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:min','dias_atraso:min'])
