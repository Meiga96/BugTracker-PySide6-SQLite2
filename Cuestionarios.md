Las preguntas están por orden de cuestionarios, las primeras corresponden al cuestionario de la semana del 2 al 6 y las siguientes a las de la semana del 9 al 13
1. ¿Qué es el entorno virtual .venv y qué hace pip install -r requirements.txt? ¿Por qué cada proyecto tiene su propio entorno?
 - 
2. ¿Cómo se abre Qt Designer desde la terminal sin que la terminal se quede bloqueada? ¿Qué hace cada parte de la orden?
3. Al arrancar, ¿la aplicación lee bugtracker.ui o ui_bugtracker.py? ¿Qué hay que hacer después de cambiar algo en Qt Designer para verlo en la aplicación?
4. ¿Por qué no hay que editar ui_bugtracker.py a mano?
5. ¿Qué hace cada archivo del proyecto: main.py, bd.py, dialogo.py, bugtracker.ui, ui_bugtracker.py y datos_ejemplo.py?
6. En el proyecto, main.py nunca contiene SQL y bd.py nunca usa widgets. ¿Por qué conviene separarlos así? ¿Qué archivo habría que cambiar si mañana los datos estuvieran en otra base de datos?
7. ¿Por qué las consultas de bd.py usan ? en lugar de pegar los datos dentro del texto de la consulta?
8. Elige dos heurísticas de Nielsen. Para cada una, di un problema del BugTracker que la incumpla y cómo lo mejoraste.
9. ¿Qué hace la & de &Título (obligatorio):? ¿Qué es el buddy de una etiqueta y qué pasa si falta?
10. ¿Para qué sirve marcar tabChangesFocus en txtDescripcion? ¿Y desmarcar tabKeyNavigation en tblIncidencias?
11. Crea accion.py con este código y ejecútalo. Copia lo que sale por pantalla.
import sys
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QApplication

app = QApplication(sys.argv)
accion = QAction("&Nueva incidencia...")
accion.setShortcut(QKeySequence("Ctrl+N"))
accion.triggered.connect(lambda: print("Se ha disparado la acción"))
print(accion.text(), "->", accion.shortcut().toString())
accion.trigger()
12. Crea boton.py con este código y ejecútalo. Copia lo que sale por pantalla.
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
13. ¿Por qué la misma QAction se pone en el menú y en la barra de herramientas?
14. ¿Qué es un diálogo modal? En «Nueva incidencia», ¿qué devuelve exec() y en qué momento se llama a accept()?
15. Cuenta, paso a paso, qué pasa desde que pulsas Ctrl+N hasta que la incidencia nueva aparece en la tabla. Di qué método de qué archivo se ejecuta en cada paso.
16. Crea estrella.py con este código y ejecútalo. Copia lo que sale por pantalla.
def guardar(titulo, tipo, prioridad):
    print(titulo, "|", tipo, "|", prioridad)

datos = ("No guarda", "Error", "Alta")
guardar(*datos)
guardar(datos)
17. ¿Qué diferencia hay entre usar un QTableWidget y usar Model/View? ¿Qué hace cada pieza: el modelo, el proxy y la vista?
18. Crea proxy.py con este código y ejecútalo. Copia lo que sale por pantalla.
from PySide6.QtCore import QSortFilterProxyModel, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel

modelo = QStandardItemModel(0, 2)
for id_, titulo in ((1, "Exportar CSV"), (2, "Botón Guardar"), (3, "Contraste")):
    modelo.appendRow([QStandardItem(str(id_)), QStandardItem(titulo)])

proxy = QSortFilterProxyModel()
proxy.setSourceModel(modelo)
proxy.sort(1, Qt.SortOrder.AscendingOrder)   # ordena por título

fila_vista = 0                                # la primera fila que se ve
indice = proxy.index(fila_vista, 1)
print("Se ve:", indice.data())
print("Fila en la vista:", fila_vista)
print("Fila en el modelo:", proxy.mapToSource(indice).row())
print("ID:", modelo.item(proxy.mapToSource(indice).row(), 0).text())
print("ID si no se traduce:", modelo.item(fila_vista, 0).text())
19. En la tabla, la columna ID no se ve, pero sigue en el modelo. ¿Para qué se usa?
20. ¿En qué se diferencia DialogoIncidencia(self, incidencia) de DialogoIncidencia(self)? ¿Desde dónde se abre cada uno?
Cuestiones sobre los apuntes
Estas preguntas se responden con los apuntes de cada unidad, en apuntes/.
21. ¿Qué diferencia hay entre usabilidad, accesibilidad y experiencia de usuario?
22. ¿Cuáles son los cuatro principios de las pautas WCAG? ¿Qué nivel se suele exigir y qué contraste mínimo necesita en él el texto normal?
23. ¿Qué son ISO 9241 y EN 301 549? ¿Por qué conviene seguir los estándares al diseñar una interfaz?
24. ¿Qué control de Qt usarías para cada dato: un texto de una línea, una opción entre pocas fijas, sí o no, un número dentro de un rango y una fecha?
25. Escribe un buen mensaje para cuando falta el título y di qué tiene que tener un buen mensaje. ¿Qué atajos estándar tienen «Nuevo», «Guardar» y «Salir»?
26. ¿En qué se diferencian PySide6, PyQt6 y Tkinter?
-------------------------------------------------------
1. ¿Cómo encuentra pytest las pruebas que tiene que ejecutar? ¿Qué es un assert? Antes del paso 5, python -m pytest -v daba 4 failed: ¿por qué?
2. En las pruebas de test_buscador.py, ¿qué hace qtbot? ¿Para qué sirven qtbot.addWidget, qtbot.keyClicks, qtbot.mouseClick y qtbot.waitSignal?
3. ¿Qué es un componente reutilizable? ¿Cuál es la API pública del Buscador: sus propiedades, sus métodos y sus señales?
4. ¿Qué diferencia hay entre crear un componente por herencia y por composición? ¿Cómo está hecho el Buscador?
5. En buscador.py, ¿por qué _caja, _boton y _al_cambiar_texto empiezan por _? ¿Por qué main.py no usa self.buscador._caja?
6. ¿Dónde se declara la señal busquedaCambiada y con qué? ¿Cómo se lanza? ¿Qué pasa si se declara dentro de __init__?
7. ¿Qué hace texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada)? ¿Qué se ejecuta al escribir buscador.texto = "Error" y al leer buscador.texto?
8. Crea senal.py con este código y ejecútalo. Copia lo que sale por pantalla.
import sys
from PySide6.QtWidgets import QApplication
from buscador import Buscador

app = QApplication(sys.argv)
buscador = Buscador()
buscador.busquedaCambiada.connect(lambda texto: print("Señal:", repr(texto)))
buscador.texto = "Error"
buscador.texto = "Error"
print("Texto:", buscador.texto)
buscador.limpiar()
print("Después de limpiar:", repr(buscador.texto))
9. Cuenta, paso a paso, qué pasa desde que escribes una letra en el buscador hasta que la tabla se filtra y la barra de estado dice cuántas incidencias quedan. Di qué método de qué archivo se ejecuta en cada paso.
10. ¿Qué hace cada línea de configurar_buscador()? ¿Por qué self.configurar_buscador() se llama después de self.configurar_tabla() y no antes?
11. Crea filtro.py con este código y ejecútalo. Copia lo que sale por pantalla.
from PySide6.QtCore import QSortFilterProxyModel, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel

modelo = QStandardItemModel(0, 2)
for id_, titulo in ((1, "Error al guardar"), (2, "Botón sin texto"), (3, "error de contraste")):
    modelo.appendRow([QStandardItem(str(id_)), QStandardItem(titulo)])

proxy = QSortFilterProxyModel()
proxy.setSourceModel(modelo)
proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
proxy.setFilterKeyColumn(-1)                  # busca en todas las columnas

proxy.setFilterFixedString("error")
print("«error»:", proxy.rowCount())
proxy.setFilterFixedString("3")
print("«3» en todas las columnas:", proxy.rowCount())
proxy.setFilterKeyColumn(1)                   # solo en la columna del título
print("«3» solo en el título:", proxy.rowCount())
proxy.setFilterFixedString("")
print("Sin filtro:", proxy.rowCount(), "de", modelo.rowCount())
12. Con el filtro puesto, la tabla muestra menos filas y en otro orden que el modelo. ¿Por qué, aun así, «Eliminar» borra la incidencia que has seleccionado y no otra?
13. Crea test_pregunta.py con este código y ejecútalo con .venv\Scripts\python -m pytest test_pregunta.py -v. Copia las dos líneas que empiezan por test_pregunta.py:: y la última línea. ¿Por qué falla una de las pruebas? Cuando termines, borra test_pregunta.py: si no, python -m pytest también la ejecutará.
from buscador import Buscador


def test_limpiar_deja_vacio(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)
    buscador.texto = "Alta"
    buscador.limpiar()
    assert buscador.texto == ""


def test_mayusculas(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)
    buscador.texto = "ALTA"
    assert buscador.texto == "alta"
14. ¿Qué prueba añadiste como quinta prueba y qué comprueba? ¿Qué es un valor límite y por qué conviene probarlos?
15. Quieres usar el mismo Buscador en otra aplicación, por ejemplo un editor de notas. ¿Qué tendrías que hacer en esa aplicación? ¿Habría que cambiar algo de buscador.py?
16. En el paso 9, ¿qué guarda QSettings y dónde lo guarda en Windows? ¿En qué método se guarda y en cuál se recupera? ¿Por qué restaurar_estado() se llama al final de __init__?
17. ¿Qué muestra python -c "import buscador; help(buscador.Buscador)" y de dónde sale ese texto? ¿Qué debe contar la documentación de un componente?
18. En el paso 11, ¿para qué sirve pyproject.toml? ¿Qué crea python -m build y cómo se instala lo que crea en otro proyecto?
19. En la prueba de usabilidad del paso 7, ¿por qué quien prueba no recibe ayuda y piensa en voz alta? ¿Qué se apunta de cada tarea?
20. ¿Qué es una interfaz natural? Pon un ejemplo para el BugTracker, di a quién ayudaría, un límite que tendría y qué alternativa ofrecerías.
Cuestiones sobre los apuntes
Estas preguntas se responden con los apuntes de cada unidad, en apuntes/.
21. ¿Qué herramientas se usan para diseñar un componente visual y cuáles para probarlo?
22. ¿Qué tiene que incluir una estrategia de pruebas de un componente? Propón tres casos de prueba para el Buscador distintos de los de test_buscador.py.
