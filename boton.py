import sys
from PySide6.QtWidgets import QApplication, QPushButton

app = QApplication(sys.argv)

def guardar():
    print("Guardando")

boton = QPushButton("&Guardar")
boton.clicked.connect(guardar)
print("Antes del clic")
boton.click()
boton.clicked.connect(guardar())

#error intencionado: 
# Al escribir guardar() con paréntesis, 
# Python ejecuta la función inmediatamente. 
# Por eso imprime «Guardando» otra vez.

#Como la función no devuelve nada, devuelve None. Qt intenta conectar esa respuesta como si fuera una función y produce un error.

#La diferencia fundamental es:
#- connect(guardar): conecta la función para ejecutarla posteriormente.
#- connect(guardar()): ejecuta la función inmediatamente e intenta conectar su resultado.