class Servidor:
    def muestra_pagina(self):
        return "el servidor esta mostrando la pagina principal"
    def envia_sugerencia(self,sugerencia):
        return f"el servidor envio la siguiente sugerencia: {sugerencia}"
    def envia_datos_de_compra(self,datos_compra):
        return f"el servidor envio los siguientes datos de compra: {datos_compra}"
    def envia_datos_de_venta(self,datos_venta):
        return f"el servidor envio los siguientes datos de venta: {datos_venta}"