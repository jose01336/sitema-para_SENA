class Entrega:

    def __init__(self, id_entrega, fecha_entrega,
                 archivo, observaciones, estado):

        self.id_entrega = id_entrega
        self.fecha_entrega = fecha_entrega
        self.archivo = archivo
        self.observaciones = observaciones
        self.estado = estado

    def get_id_entrega(self):
        return self.id_entrega

    def get_fecha_entrega(self):
        return self.fecha_entrega

    def get_estado(self):
        return self.estado