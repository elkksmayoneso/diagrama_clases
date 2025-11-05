class Procesador:
    def mandar_datos_de_venta(self,datos_venta):
        return f"el procesador mando los siguientes datos de venta: {datos_venta}"
    def mandar_articulo_online(self,articulo):
        return f"el procesador mando el siguiente articulo online: {articulo}"
    def envia_sugerencia_administrador(self,sugerencia):
        return f"el procesador envio la siguiente sugerencia al administrador: {sugerencia}"
    def modificar_stock(self,articulo, cantidad):
        return f"el procesador modifico el stock del articulo {articulo} a {cantidad}"
    def realizar_cobro(self, monto):
        return f"el procesador realizo un cobro de: {monto}"
    def realizar_pago(self, monto):
        return f"el procesador realizo un pago de: {monto}"
    def actualiza_catalogo(self, articulo):
        return f"el procesador actualizo el catalogo con el articulo: {articulo}"
    def realiza_busqueda(self, termino):
        return f"el procesador realizo una busqueda con el termino: {termino}"