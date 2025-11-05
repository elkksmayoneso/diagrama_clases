class Editorial:
    def __init__(self,nombre,direccion,telefono):
        self.nombre_editorial=nombre
        self.direccion_editorial=direccion
        self.telefono_editorial=telefono
    
    def vender(self,articulo):
        return f"la editorial {self.nombre_editorial} vendio el articulo: {articulo}"