class Persona:

    def __init__(self, id_persona, nombre, documento, correo, telefono, fecha_registro):
        self.id_persona = id_persona
        self.nombre = nombre
        self.documento = documento
        self.correo = correo
        self.telefono = telefono
        self.fecha_registro = fecha_registro

    def get_id(self):
        return self.id_persona

    def get_nombre(self):
        return self.nombre

    def get_documento(self):
        return self.documento

    def get_correo(self):
        return self.correo

    def get_telefono(self):
        return self.telefono