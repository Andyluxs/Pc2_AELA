import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.WHITE)

# Definición de la clase Alumno
class Alumno:
    # Método constructor
    def __init__(self, nombre, promedio):
        self.nombre = nombre
        self.promedio = promedio

    # Métodos Getters
    def obtener_nombre(self):
        return self.nombre

    def obtener_promedio(self):
        return self.promedio

    # Método Setter
    def cambiar_promedio(self, nuevo_promedio):
        self.promedio = nuevo_promedio
# SOLUCIÓN: El nombre se recibe como texto (sin float())
nombre_ingresado = input("Ingrese el nombre del alumno: ")
promedio_ingresado = float(input("Ingrese el promedio del alumno: "))
# Crear el objeto con los datos ingresados
alumno1 = Alumno(nombre_ingresado, promedio_ingresado)
# Mostrar los datos actuales
print("\n--- Información del Alumno ---")
print("Nombre del alumno:", alumno1.obtener_nombre())
print("Promedio del alumno:", alumno1.obtener_promedio())
# Modificar el promedio
print("\n--- Actualización de Datos ---")
nuevo_promedio = float(input("Ingrese un nuevo promedio para el alumno: "))
alumno1.cambiar_promedio(nuevo_promedio)
# Mostrar el promedio actualizado
print("Nuevo promedio actualizado:", alumno1.obtener_promedio())

