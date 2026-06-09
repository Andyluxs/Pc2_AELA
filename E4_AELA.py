import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.WHITE)

class Calculadora():
    def __init__(self, num1, num2):
        self._num1 = num1 # Almacena el primer número
        self._num2 = num2 # Almacena el segundo número

    def suma(self):
        resultado = self._num1 + self._num2 # Suma los dos números
        print(f"El resultado de la suma es: {self._num1} + {self._num2} = {resultado}")

    def resta(self):
        resultado = self._num1 - self._num2 # Resta los dos números
        print(f"El resultado de la resta es: {self._num1} - {self._num2} = {resultado}")

    def division(self):
        resultado = self._num1 // self._num2 # División entera
        print(f"El resultado de la división es: {self._num1} // {self._num2} = {resultado}")

    def multiplicacion(self):
        resultado = self._num1 * self._num2 # Multiplica los dos números
        print(f"El resultado de la multiplicación es: {self._num1} * {self._num2} = {resultado}")

# Crear objetos y realizar operaciones
operacion = Calculadora(15, 15)
operacion.suma()

operacion = Calculadora(201, 56)
operacion.resta()

operacion = Calculadora(150, 38)
operacion.division()

operacion = Calculadora(108, 40)
operacion.multiplicacion()














