class AsignacionActividad:

    def __init__(self, id_asignacion,
                 fecha_asignacion,
                 fecha_limite_entrega,
                 estado):

        self.id_asignacion = id_asignacion
        self.fecha_asignacion = fecha_asignacion
        self.fecha_limite_entrega = fecha_limite_entrega
        self.estado = estado

    def get_id_asignacion(self):
        return self.id_asignacion

    def get_fecha_asignacion(self):
        return self.fecha_asignacion

    def get_fecha_limite_entrega(self):
        return self.fecha_limite_entrega

    def get_estado(self):
        return self.estado