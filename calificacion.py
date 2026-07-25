class Calificacion:

    def __init__(self, id_calificacion,
                 puntuacion,
                 observaciones,
                 fecha_calificacion):

        self.id_calificacion = id_calificacion
        self.puntuacion = puntuacion
        self.observaciones = observaciones
        self.fecha_calificacion = fecha_calificacion

    def get_id_calificacion(self):
        return self.id_calificacion

    def get_puntuacion(self):
        return self.puntuacion

    def get_fecha_calificacion(self):
        return self.fecha_calificacion