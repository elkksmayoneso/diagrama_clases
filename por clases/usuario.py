class Usuario:
    def __init__(self,nombre,apellido, ncuenta, dirrecion, login, password):
        self.nombre_usuario=nombre
        self.apellido_usuario=apellido
        self.ncuenta_usuario=ncuenta
        self.dirrecion_usuario=dirrecion
        self.login_usuario=login
        self.password_usuario=password
    
    def enviar_sugerencia(self,sugerencia):
        return f"el usuario {self.nombre_usuario} {self.apellido_usuario} con numero de cuenta {self.ncuenta_usuario} y dirrecion {self.dirrecion_usuario} envio la siguiente sugerencia: {sugerencia}"
    def leer(self,articulo):
        return f"el usuario {self.nombre_usuario} esta leyendo el articulo: {articulo}"
    def comprar(self,articulo):
        return f"el usuario {self.nombre_usuario} compro el articulo: {articulo}"
    def vender(self,articulo):
        return f"el usuario {self.nombre_usuario} vendio el articulo: {articulo}"
    def realizar_reclamacion(self,reclamacion):
        return f"el usuario {self.nombre_usuario} realizo la siguiente reclamacion: {reclamacion}"