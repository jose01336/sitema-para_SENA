class Ficha:

    def __init__(self, id_ficha, codigo, numero, fecha_inicio, fecha_fin, estado):

        self.id_ficha = id_ficha
        self.codigo = codigo
        self.numero = numero
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.estado = estado

    def get_id_ficha(self):
        return self.id_ficha

    def get_codigo(self):
        return self.codigo

    def get_numero(self):
        return self.numero