class InstructorFicha:

    def __init__(self, id_instructor_ficha, rol):

        self.id_instructor_ficha = id_instructor_ficha
        self.rol = rol

    def get_id_instructor_ficha(self):
        return self.id_instructor_ficha

    def get_rol(self):
        return self.rol