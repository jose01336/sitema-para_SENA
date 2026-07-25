from persona import Persona

class Instructor(Persona):

    def __init__(self, id_persona, nombre, documento, correo, telefono,
                 fecha_registro, id_instructor, especialidad, estado):

        super().__init__(id_persona, nombre, documento, correo, telefono, fecha_registro)

        self.id_instructor = id_instructor
        self.especialidad = especialidad
        self.estado = estado

    def get_id_instructor(self):
        return self.id_instructor

    def get_especialidad(self):
        return self.especialidad

    def get_estado(self):
        return self.estado