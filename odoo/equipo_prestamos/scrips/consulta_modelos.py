# Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']
# recuperar datos de la base de datos
etiquetas = Etiqueta.search([])
# imprimir ids
etiquetas

etiquetas.ids

# ver lista de un campo especifico
etiquetas.mapped('name')

#tamaño de un arreglo
len(arreglo)
len(etiquetas)

#filtrar datos de base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

#ordenar
equipos.sorted('name', reverse=True)
# o
equipos.sorted(key=lambda e: (e.categoria, e.name))
#borrae cache de shell
env.cr.rollback()
env.invalidate_all()#luego volver a  montar los model,os y consultar en base de datos

a = Equipo.browse([1, 2, 3])
b = Equipo.browse([2, 3, 4])

# Unión (todos los registros de a y b sin duplicados)
a | b

# Intersección (solo los registros que están en ambos)
a & b
# recorrer un recordset

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo'+prestamo.equipo_id.name)

Equipo=env['equipo.prestamos.equipos']
equipos=Equipo.search([])
for equipo in equipos:
    print("Nombre del equipo: "+equipo.name)
    if (equipo.marca_id):
        print("marca: "+equipo.marca_id.name)
#saber el nombre de no se que
 env.user.name
'OdooBot'