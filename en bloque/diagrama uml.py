#--- zona de funciones ---

class usuario:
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

class producto:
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
    
class servidor:
    def muestra_pagina(self):
        return "el servidor esta mostrando la pagina principal"
    def envia_sugerencia(self,sugerencia):
        return f"el servidor envio la siguiente sugerencia: {sugerencia}"
    def envia_datos_de_compra(self,datos_compra):
        return f"el servidor envio los siguientes datos de compra: {datos_compra}"
    def envia_datos_de_venta(self,datos_venta):
        return f"el servidor envio los siguientes datos de venta: {datos_venta}"

class procesador:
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

class recolector:
    def envia_novedades(self, novedades):
        return f"el recolector envio las siguientes novedades: {novedades}"

class hilo:
    def busca_novedades(self):
        return "el hilo esta buscando novedades"

class editorial:
    def __init__(self,nombre,direccion,telefono):
        self.nombre_editorial=nombre
        self.direccion_editorial=direccion
        self.telefono_editorial=telefono
    
    def vender(self,articulo):
        return f"la editorial {self.nombre_editorial} vendio el articulo: {articulo}"
    
class indexador:
    def actualiza_almacen(self, articulo):
        return f"el indexador actualizo el almacen con el articulo: {articulo}"
    def envia_resultado_busqueda(self, resultado):
        return f"el indexador envio el siguiente resultado de busqueda: {resultado}"
    
class libro:
    def __init__(self,genero):
        self.genero_libro=genero

class revista:
    def __init__(self,categoria):
        self.categoria_revista=categoria

class articulo_de_segunda_mano:
    def __init__(self,clasificacion,tema,vendedor):
        self.clasificacion_articulo=clasificacion
        self.tema_articulo=tema
        self.vendedor_articulo=vendedor

class novedades:
    def __init__(self,clasificacion,tema):
        self.clasificacion_novedad=clasificacion
        self.tema_novedad=tema
    def cambiar_clasificacion(self,nueva_clasificacion):
        self.clasificacion_novedad=nueva_clasificacion
        return f"la clasificacion de la novedad ha sido cambiada a: {nueva_clasificacion}"
    
class articulo_online:
    def __init__(self,tema):
        self.tema_articulo_online=tema
    def publicar(self):
        return "el articulo online ha sido publicado"




#--- algoritmo principal ---
#declaracion de variables
nombre_usuario="juan"
apellido_usuario="perez"
ncuenta_usuario=123456
dirrecion_usuario="calle #123"
login_usuario="juanperez"
password_usuario="password123"
sugerencia_usuario="me gustaria que agregaran mas libros de ciencia ficcion"
articulo_leer="El señor de los anillos"
articulo_comprar="1984 de George Orwell"
articulo_vender="El hobbit"
reclamacion_usuario="no recibi mi pedido a tiempo"
precio_producto=19.99
titulo_producto="1984"
autor_producto="George Orwell"
editorial_producto="Penguin"
año_de_edicion_producto=1949
preferencias_producto="ciencia ficcion"
datos_compra="usuario: juanperez, articulo: 1984, cantidad: 1"
datos_venta="usuario: juanperez, articulo: El hobbit, cantidad: 1"
datos_venta_procesador="usuario: juanperez, articulo: El hobbit"
cantidad= 1
articulo="El hobbit"
monto=19.99
termino="ciencia ficcion"
novedad="Nuevos lanzamientos de ciencia ficcion"
nombre_editorial="Penguin"
direccion_editorial="Avenida #456"
telefono_editorial="555-1234"
articulo_editorial="1984"
resultado_busqueda="1984 de George Orwell"



#instancia de objetos
obj_usuario=usuario(nombre_usuario,apellido_usuario,ncuenta_usuario,dirrecion_usuario,login_usuario,password_usuario)
obj_producto=producto(precio_producto,titulo_producto,autor_producto,editorial_producto,año_de_edicion_producto,preferencias_producto)
obj_servidor=servidor()
obj_procesador=procesador()
obj_recolector=recolector()
obj_hilo=hilo()
obj_editorial=editorial(nombre_editorial,direccion_editorial,telefono_editorial)
obj_indexador=indexador()
obj_libro=libro("ciencia ficcion")
obj_revista=revista("tecnologia")
obj_articulo_segunda_mano=articulo_de_segunda_mano("buena","ciencia ficcion","juanperez")
obj_novedades=novedades("nueva","ciencia ficcion")
obj_articulo_online=articulo_online("tecnologia")

print (obj_usuario.enviar_sugerencia(sugerencia_usuario))
print (obj_usuario.leer(articulo_leer))
print (obj_usuario.comprar(articulo_comprar))
print (obj_usuario.vender(articulo_vender))
print (obj_usuario.realizar_reclamacion(reclamacion_usuario))
print (obj_producto.vender())
print (obj_producto.comprar())
print (obj_producto.ver_catalogo())
print (obj_servidor.muestra_pagina())
print (obj_servidor.envia_sugerencia(sugerencia_usuario))
print (obj_servidor.envia_datos_de_compra(datos_compra))
print (obj_servidor.envia_datos_de_venta(datos_venta))
print (obj_procesador.mandar_datos_de_venta(datos_venta_procesador))
print (obj_procesador.mandar_articulo_online(articulo))
print (obj_procesador.envia_sugerencia_administrador(sugerencia_usuario))
print (obj_procesador.modificar_stock(articulo,cantidad))
print (obj_procesador.realizar_cobro(monto))
print (obj_procesador.realizar_pago(monto))
print (obj_procesador.actualiza_catalogo(articulo))
print (obj_procesador.realiza_busqueda(termino))
print (obj_recolector.envia_novedades(novedades))
print (obj_hilo.busca_novedades())
print (obj_editorial.vender(articulo_editorial))
print (obj_indexador.actualiza_almacen(articulo))
print (obj_indexador.envia_resultado_busqueda(resultado_busqueda))
print (obj_novedades.cambiar_clasificacion("clasico"))
print (obj_articulo_online.publicar())
#--- fin del algoritmo principal ---

