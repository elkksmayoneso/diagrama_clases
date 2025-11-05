from usuario import Usuario
from producto import Producto
from servidor import Servidor
from procesador import Procesador
from recolector import Recolector
from hilo import Hilo
from editorial import Editorial
from indexador import Indexador
from libro import Libro
from revista import Revista
from articulo_segunda_mano import Articulo_de_segunda_mano
from novedades import Novedades
from articulo_online import Articulo_online


print("ssssssssssssssssssssssssssssssssssssssssssss")

#--- algoritmo principal ---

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
obj_usuario=Usuario(nombre_usuario,apellido_usuario,ncuenta_usuario,dirrecion_usuario,login_usuario,password_usuario)
obj_producto=Producto(precio_producto,titulo_producto,autor_producto,editorial_producto,año_de_edicion_producto,preferencias_producto)
obj_servidor=Servidor()
obj_procesador=Procesador()
obj_recolector=Recolector()
obj_hilo=Hilo()
obj_editorial=Editorial(nombre_editorial,direccion_editorial,telefono_editorial)
obj_indexador=Indexador()
obj_libro=Libro("ciencia ficcion")
obj_revista=Revista("tecnologia")
obj_articulo_segunda_mano=Articulo_de_segunda_mano("buena","ciencia ficcion","juanperez")
obj_novedades=Novedades("nueva","ciencia ficcion")
obj_articulo_online=Articulo_online("tecnologia")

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
print (obj_recolector.envia_novedades(Novedades))
print (obj_hilo.busca_novedades())
print (obj_editorial.vender(articulo_editorial))
print (obj_indexador.actualiza_almacen(articulo))
print (obj_indexador.envia_resultado_busqueda(resultado_busqueda))
print (obj_novedades.cambiar_clasificacion("clasico"))
print (obj_articulo_online.publicar())
#--- fin del algoritmo principal ---
