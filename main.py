from aprendiz import Aprendiz

aprendiz1 = Aprendiz(
    1,
    "Juan Perez",
    "123456789",
    "juan@gmail.com",
    "3001234567",
    "2026-07-20",
    101,
    "3067890",
    "ADSO",
    "Activo"
)

print("Nombre:", aprendiz1.get_nombre())
print("Documento:", aprendiz1.get_documento())
print("Ficha:", aprendiz1.get_ficha())
print("Programa:", aprendiz1.get_programa_formacion())
print("Estado:", aprendiz1.get_estado())
