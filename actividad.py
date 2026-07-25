class Actividad:

    def __init__(self, id_actividad, titulo, descripcion,
                 fecha_creacion, fecha_limite,
                 tipo, puntaje_maximo, estado):

        self.id_actividad = id_actividad
        self.titulo = titulo
        self.descripcion = descripcion
        self.fecha_creacion = fecha_creacion
        self.fecha_limite = fecha_limite
        self.tipo = tipo
        self.puntaje_maximo = puntaje_maximo
        self.estado = estado

    def get_id_actividad(self):
        return self.id_actividad

    def get_titulo(self):
        return self.titulo

    def get_fecha_limite(self):
        return self.fecha_limite

    def get_puntaje_maximo(self):
        return self.puntaje_maximo

    def get_estado(self):
        return self.estado