class Producto:
    def __init__(self,precio,titulo,autor,editorial,año_de_edicion,preferencias):
        self.precio_producto=precio
        self.titulo_producto=titulo
        self.autor_producto=autor
        self.editorial_producto=editorial
        self.año_de_edicion_producto=año_de_edicion
        self.preferencias_producto=preferencias
    
    def vender(self):
        return f"el producto {self.titulo_producto} ha sido vendido"
    def comprar(self):
        return f"el producto {self.titulo_producto} ha sido comprado"
    def ver_catalogo(self):
        return f"el producto {self.titulo_producto} se encuentra en el catalogo"