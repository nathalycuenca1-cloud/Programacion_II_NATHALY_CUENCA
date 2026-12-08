class Guerrero:
    nombre: str

    def __init__(self, nombre: str):
        self.nombre = nombre

    def presentarse(self):
        print("mi poderoso nombre es:", self.nombre)


class saiyajin(Guerrero):
    def __init__(self, nombre:str):
        super().__init__(nombre)
    def transformarse(self):
        print(self.nombre,"se transforma en super saiyajin" )

goku=saiyajin("goku")
goku.presentarse()
goku.transformarse()