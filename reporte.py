class Reporte:

    def __init__(self, id_reporte, tipo,
                 fecha_generacion,
                 descripcion):

        self.id_reporte = id_reporte
        self.tipo = tipo
        self.fecha_generacion = fecha_generacion
        self.descripcion = descripcion

    def generar(self):
        print("Reporte generado correctamente.")

    def get_id_reporte(self):
        return self.id_reporte

    def get_tipo(self):
        return self.tipo

    def get_fecha_generacion(self):
        return self.fecha_generacion