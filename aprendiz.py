from persona import Persona

class Aprendiz(Persona):

    def __init__(self, id_persona, nombre, documento, correo, telefono, fecha_registro,
                 id_aprendiz, ficha, programa_formacion, estado):

        super().__init__(id_persona, nombre, documento, correo, telefono, fecha_registro)

        self.id_aprendiz = id_aprendiz
        self.ficha = ficha
        self.programa_formacion = programa_formacion
        self.estado = estado

    def get_id_aprendiz(self):
        return self.id_aprendiz

    def get_ficha(self):
        return self.ficha

    def get_programa_formacion(self):
        return self.programa_formacion

    def get_estado(self):
        return self.estado