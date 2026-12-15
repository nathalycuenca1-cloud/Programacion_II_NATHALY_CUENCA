# -*- coding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
EQUIPOS= [
    {'EQ-0101', 'Laptop Dell latitude 5400', 'laptop'},
    {'EQ-0102', 'Laptop HP Probook 450 G7', 'laptop'},
    {'EQ-0102', 'Proyector Epson EB-X51', 'proyector'},
    {'EQ-0102', 'Camara Canon EQ7', 'camara'},
    {'EQ-0102', 'Tripode Manfrotto', 'otro'},
]

creados=0

for equipo in EQUIPOS:
    if Equipo.search_count(['codigo', '=', equipo.codigo]):
        print(f'El equipo {equipo.codigo} ya existe, se omite')
        continue

    Equipo.create(equipo)
    creados += 1
    print(f'{equipo.codigo} creado')

    env.cr.commit()
    total = Equipo.search_count([])
    print(f'\n{creados} equipos nuevos. Total en la base de datos {total}')