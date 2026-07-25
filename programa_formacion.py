class ProgramaFormacion:

    def __init__(self, id_programa, nombre, descripcion):
        self.id_programa = id_programa
        self.nombre = nombre
        self.descripcion = descripcion

    def get_id_programa(self):
        return self.id_programa

    def get_nombre(self):
        return self.nombre

    def get_descripcion(self):
        return self.descripcion