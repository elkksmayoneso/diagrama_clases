class Novedades:
    def __init__(self,clasificacion,tema):
        self.clasificacion_novedad=clasificacion
        self.tema_novedad=tema
    def cambiar_clasificacion(self,nueva_clasificacion):
        self.clasificacion_novedad=nueva_clasificacion
        return f"la clasificacion de la novedad ha sido cambiada a: {nueva_clasificacion}"