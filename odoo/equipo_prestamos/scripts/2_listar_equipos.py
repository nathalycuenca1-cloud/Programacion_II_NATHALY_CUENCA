# -*- coding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
ETIQUETAS=dict(Equipo._fields('estado').selection)


equipos = Equipo.search([])

print(f'{len(equipos)} equipos registradoos \n')

for estado, etiqueta in ETIQUETAS.items():
    grupo = equipos.filtered(lambda e: e.estado == estado)
    print(f'{etiqueta}: {len(grupo)}')
    for equipo in grupo:
        print(f'{equipo.codigo or "sin codigo:<12"} {equipo.name}')
        print("_===_")