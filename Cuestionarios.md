Las preguntas están por orden de cuestionarios, las primeras corresponden al cuestionario de la semana del 2 al 6 y las siguientes a las de la semana del 9 al 13
1. ¿Qué es el entorno virtual .venv y qué hace pip install -r requirements.txt? ¿Por qué cada proyecto tiene su propio entorno?
 - Es un espacio independiente dentro de un proyecto  donde instalamos las bibliotecas y herramientas necesarias para que funcione. Que cada proyecto tenga su entorno es muy bueno para que no interfieran entre ellos y haya errores, por ejemplo, pues al actualizar. Pip install -r requirements.txt instala en el entorno las librerías que lista ese archivo (PySide6, pytest, pytest-qt).
2. ¿Cómo se abre Qt Designer desde la terminal sin que la terminal se quede bloqueada? ¿Qué hace cada parte de la orden?
 - Pues si estamos hablando de Powershell haría pyside6-designer &, para que me deje seguir utilizando la terminal mientras se ejecuta, esto es por el & que le dice que ejecute en segundo plano. Start-Process .venv\Scripts\pyside6-designer.exe -ArgumentList bugtracker.ui -WindowStyle Hidden, explicando cada parte: Start-Process lo abre aparte, la ruta es el Designer del entorno virtual, -ArgumentList indica el archivo y -WindowStyle Hidden oculta la ventana de terminal vacía.
3. Al arrancar, ¿la aplicación lee bugtracker.ui o ui_bugtracker.py? ¿Qué hay que hacer después de cambiar algo en Qt Designer para verlo en la aplicación?
Se utiliza el archivo .py y cada vez que cambies algo hay que hacer pyside6-uic bugtracker.ui -o ui_bugtracker.py
4. ¿Por qué no hay que editar ui_bugtracker.py a mano?
- Porque es un archivo generado automáticamente por Qt designer mediante pyside6-uic. Lo importante es la consecuencia: al regenerarlo se sobrescribe y se pierde lo escrito a mano, así que los cambios se hacen siempre en Designer.
5. ¿Qué hace cada archivo del proyecto: main.py, bd.py, dialogo.py, bugtracker.ui, ui_bugtracker.py y datos_ejemplo.py?
- Main arranca la aplicación, crea la ventana, y gestiona interacción del usuario, bd.py es la base de datos con las consultas y el CRUD. dialogo.py clase del diálogo para crear o modificar las incidencias, sus campos y validaciones. bugtracker_ui el diseño visual creado con Qt designer. bugtracker.py código generado a partir del anterior. y datos ejemplo.py introduce incidencias en la bbdd para probar la app.
6. En el proyecto, main.py nunca contiene SQL y bd.py nunca usa widgets. ¿Por qué conviene separarlos así? ¿Qué archivo habría que cambiar si mañana los datos estuvieran en otra base de datos?
- Se mantienen separados para poder modificar cada parte sin tener que cambiar todo. El archivo a cambiar si cambia la bbdd es el bd.py, que como vimos en las anteriores preguntas, es el archivo que se encarga de eso, la bbdd.
7. ¿Por qué las consultas de bd.py usan ? en lugar de pegar los datos dentro del texto de la consulta?
- La interrogación es un parametro que se va a dar después , es más seguro para evitar la inyección de SQL, y facilita la escritura de la consulta asi como reutilizarla.
8. Elige dos heurísticas de Nielsen. Para cada una, di un problema del BugTracker que la incumpla y cómo lo mejoraste.
- Un problema sería permitir que el usuario intente guardar una incidencia sin introducir un título.
La mejora consiste en validar el campo antes de guardar y mostrar un mensaje que indique que el título es obligatorio.
Así se evita que se introduzcan datos incorrectos.
La heurística principal es la 5, Prevención de errores: el problema es que la aplicación deja pasar un dato incorrecto, y lo mejor es evitar el error antes de que ocurra.

Otro problema sería que el usuario pulse el botón de eliminar y no sepa si la incidencia se ha borrado correctamente.
La mejora consiste en mostrar un mensaje de confirmación o informar de que la operación se ha realizado.
Así el usuario recibe información sobre lo que está sucediendo.
Heurística 1 Visibilidad del estado del sistema
9. ¿Qué hace la & de &Título (obligatorio):? ¿Qué es el buddy de una etiqueta y qué pasa si falta?
- Indica que la letra siguiente será una tecla de acceso rápido. El buddy es el widget asociado a una etiqueta. Si no hay buddy, el atajo existe pero no tiene adónde llevar el foco.
10. ¿Para qué sirve marcar tabChangesFocus en txtDescripcion? ¿Y desmarcar tabKeyNavigation en tblIncidencias?
- La primera sirve para que dentro del campo descripción el foco pase al siguiente control de la interfaz y en su lugar no tabule dentro del texto. Y el siguiente al desmarcarla, tab no navega por las celdas y se mantiene coherente con la navegación entre controles.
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

Mi resultado es:
 &Nueva incidencia... -> Ctrl+N
Se ha disparado la acción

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

Mi resultado es: 
Antes del clic
Guardando
Guardando 

Y un error, he buscado la explicación y la he dejado comentada en la clase.
13. ¿Por qué la misma QAction se pone en el menú y en la barra de herramientas?
- Porque se puede usar la misma acción en diferentes lugares sin tener que programarla varias veces.
14. ¿Qué es un diálogo modal? En «Nueva incidencia», ¿qué devuelve exec() y en qué momento se llama a accept()?
- Modal obliga a terminar la interacción con una ventana antes de volver a la principal, se vio en clase (como muchas otras cosas) junto con la diferencia de "modo". Exec devuelve si o no de esa ventana, y accept se llama cuando los datos se validan y en efecto, son válidos y el usuario confirma que quiere guardarlos. Aceptar está conectado a validar(), no a accept(), y validar() comprueba el título (no vacío, máximo 100 caracteres) antes de llamar a accept(). Un diálogo modal bloquea la ventana principal hasta que se cierra. exec() lo muestra y devuelve verdadero si se aceptó y falso si se canceló. El botón Aceptar está conectado a validar(), no directamente a accept(): validar() comprueba que el título no esté vacío ni pase de 100 caracteres, y solo entonces llama a accept(). Si no, avisa y el diálogo sigue abierto.
15. Cuenta, paso a paso, qué pasa desde que pulsas Ctrl+N hasta que la incidencia nueva aparece en la tabla. Di qué método de qué archivo se ejecuta en cada paso.
- 1 el usuario pulsa el atajo
2 Qt detecta a donde esta asociado el atajo
3 se dispara la señal triggered
4 en main se ejecuta el método asociado
5 main crea una instancia de DialogoIncidencia, definida en dialogo.py
6 se ejecuta dialogo.exec() y aparece el formulario modal
7 usuario introduce datos y acepta
8 dialogo.py los valida y si son válidos llama a accept
9 exec() devuelve Accepted a main.py
10 main obtiene los datos y llama a la función de bd.py para insertar la incidencia.
11 se actuliza el modelo de la tabla
12 la vista recibe los cambios y muestra la nueva incidencia.
16. Crea estrella.py con este código y ejecútalo. Copia lo que sale por pantalla.
def guardar(titulo, tipo, prioridad):
    print(titulo, "|", tipo, "|", prioridad)

datos = ("No guarda", "Error", "Alta")
guardar(*datos)
guardar(datos)

Mi resultado:
No guarda | Error | Alta
Y luego, el error, la explicación comentada en la clase.
17. ¿Qué diferencia hay entre usar un QTableWidget y usar Model/View? ¿Qué hace cada pieza: el modelo, el proxy y la vista?
- QTableWidget es un componente que permite crear tablas y gestionar directamente sus elementos.
Model/View separa los datos de la forma en que se muestran.
En Model/View tenemos tres piezas:
Modelo (QAbstractTableModel, QStandardItemModel, etc.).
Es el encargado de almacenar y proporcionar los datos. No se encarga de dibujar la tabla.
Proxy (QSortFilterProxyModel).
Es una capa intermedia que permite ordenar y filtrar los datos sin modificar el modelo original.
Vista (QTableView).
Es la parte visual que muestra los datos al usuario.
Por ejemplo, en BugTracker:
- El modelo contiene las incidencias.
- El proxy permite ordenarlas y filtrarlas.
- La vista muestra las incidencias que quedan después del filtro.
La principal ventaja de Model/View es que los datos, su presentación y las operaciones de filtrado están separados.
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

Mi resultado:
Se ve: Botón Guardar
Fila en la vista: 0
Fila en el modelo: 1
ID: 2
ID si no se traduce: 1

19. En la tabla, la columna ID no se ve, pero sigue en el modelo. ¿Para qué se usa?
- Para diferenciar bien las incidencias a pesar del mismo título, asi no hay errores modificandolas o eliminandolas. Se usa para saber cuál está seleccionada (id_seleccionado(), con mapToSource) y pasar ese ID a bd.py al modificar o eliminar. No se usa el número de fila porque cambia al ordenar o filtrar; el ID no cambia.
20. ¿En qué se diferencia DialogoIncidencia(self, incidencia) de DialogoIncidencia(self)? ¿Desde dónde se abre cada uno?
- La diferencia está en el argumento que se pasa al constructor. DialogoIncidencia(self) se abre desde la acción Nueva incidencia y DialogoIncidencia(self, incidencia) se abre desde la acción de editar o modificar una incidencia seleccionada. Uno inserta y el otro actualiza al aceptar.
21. ¿Qué diferencia hay entre usabilidad, accesibilidad y experiencia de usuario?
-  Usabilidad, lo fácil que resulta utilizar la aplicación, la accesibilidad que permita usarse por el mayor número de personas posibles , con discapacidades visuales, auditivas, motoras o cognitivas y la experiencia de usuario como dice la propia palabra la experiencia que obtiene una persona al usar la aplicación , sus sensaciones. Una aplicación puede ser fácil de usar y aun así tener una mala experiencia de usuario.
22. ¿Cuáles son los cuatro principios de las pautas WCAG? ¿Qué nivel se suele exigir y qué contraste mínimo necesita en él el texto normal?
- Perceptible: la información debe poder percibirse por los usuarios. Por ejemplo, proporcionar texto alternativo a las imágenes.
Operable: la interfaz debe poder manejarse. Por ejemplo, permitir navegar mediante teclado.
Comprensible: la información y el funcionamiento deben ser fáciles de entender.
Robusto: el contenido debe poder interpretarse correctamente por diferentes tecnologías, como lectores de pantalla.
El nivel que normalmente se exige como referencia es AA.
Para el texto normal, el contraste mínimo exigido por WCAG AA es de 4,5:1.
Para texto grande, el mínimo es de 3:1.
23. ¿Qué son ISO 9241 y EN 301 549? ¿Por qué conviene seguir los estándares al diseñar una interfaz?
- ISO 9241 es una familia de normas relacionada con la ergonomía de la interacción entre personas y sistemas. Incluye aspectos de usabilidad y diseño centrado en las personas.
EN 301 549 es una norma europea que establece requisitos de accesibilidad para productos y servicios relacionados con las tecnologías de la información y la comunicación.
Conviene seguir estos estándares porque:
- Ayudan a diseñar interfaces más fáciles de utilizar.
- Mejoran la accesibilidad.
- Reducen errores.
- Proporcionan criterios comunes para evaluar la calidad.
- Ayudan a cumplir requisitos legales y técnicos cuando son aplicables.
24. ¿Qué control de Qt usarías para cada dato: un texto de una línea, una opción entre pocas fijas, sí o no, un número dentro de un rango y una fecha?
- Texto: QLineEdit
- Opción entre pocas fijas: QComboBox
- Sí o no: QCheckBox
- Número dentro de un rango: QSpinBox
- Fecha: QDateEdit
25. Escribe un buen mensaje para cuando falta el título y di qué tiene que tener un buen mensaje. ¿Qué atajos estándar tienen «Nuevo», «Guardar» y «Salir»?
- Un mensaje claro, por ejemplo: No se puede guardar la incidencia. El título es obligatorio. Introduce un título para continuar. El error, el porqué, y como solucionarlo.
Los atajos estándar para nuevo sería control N para guardar control S y para salir control Q.
26. ¿En qué se diferencian PySide6, PyQt6 y Tkinter?
- La diferencia principal está en las licencias y en quién los desarrolla, PySide6 y PyQt6 son bindings de Qt para Python, por lo que ofrecen funcionalidades muy similares. PySide6 pertenece a Qt Company y utiliza LGPL o comercial, mientras que PyQt6 pertenece a Riverbank y utiliza GPL o comercial. Tkinter, en cambio, es una biblioteca gráfica diferente que utiliza Tk, suele venir incluida con Python y es más sencilla, pero ofrece menos funcionalidades avanzadas que Qt.
-------------------------------------------------------
1. ¿Cómo encuentra pytest las pruebas que tiene que ejecutar? ¿Qué es un assert? Antes del paso 5, python -m pytest -v daba 4 failed: ¿por qué?
- Porque Pytest busca automáticamente los archivos que siguen su patrón de nombres, archivos o funciones "test_", assert es una instrucción que comprueba si una condición es verdadera. Porque el componente buscador todavía no estaba implementado.
2. En las pruebas de test_buscador.py, ¿qué hace qtbot? ¿Para qué sirven qtbot.addWidget, qtbot.keyClicks, qtbot.mouseClick y qtbot.waitSignal?
- qtbot es una herramienta proporcionada por pytest-qt para probar aplicaciones gráficas creadas con Qt. 
qtbot.addWidget(widget): Registra un widget para la prueba y permite que pytest-qt gestione correctamente su ciclo de vida y limpieza.
qtbot.keyClicks(widget, "texto"): Simula que el usuario escribe un texto utilizando el teclado.
qtbot.mouseClick(widget, Qt.MouseButton.LeftButton): Simula una pulsación del botón izquierdo del ratón sobre un widget.
qtbot.waitSignal(signal): Espera a que se produzca una señal determinada. Sirve para comprobar que el componente emite correctamente sus señales cuando sucede algo.
qtbot lo proporciona pytest-qt: prepara la aplicación Qt y permite manejar los widgets como lo haría una persona. addWidget(widget) le entrega el widget para que lo cierre y libere al terminar la prueba. keyClicks(widget, "texto") simula que se teclea un texto. mouseClick(widget, Qt.MouseButton.LeftButton) simula un clic izquierdo. waitSignal(señal) espera a que se emita una señal; si no llega en el tiempo indicado, la prueba falla, y con espera.args se ven los valores con que se emitió.
3. ¿Qué es un componente reutilizable? ¿Cuál es la API pública del Buscador: sus propiedades, sus métodos y sus señales?
- Un componente reutilizable es una parte de una aplicación que se puede utilizar en diferentes proyectos sin tener que programarla desde cero cada vez.
Su API está formada por propiedad texto, método limpiar, y señal busquedaCambiada(str).
4. ¿Qué diferencia hay entre crear un componente por herencia y por composición? ¿Cómo está hecho el Buscador?
- Por herencia es una clase nueva a partir de otra que ya existe, tiene sus propiedades metodos y puede añadir funcionalidades propias.
Por composición es un componente que contiene otros más pequeños. El buscador es por composición, hereda de qWidget pero dentro tiene QLabel, QLineEdit, QPushButton y QHBoxLayout. 
5. En buscador.py, ¿por qué _caja, _boton y _al_cambiar_texto empiezan por _? ¿Por qué main.py no usa self.buscador._caja?
- _ Indica que es un elemento interno, no inaccesible, pero que otros archivos deberían evitar utilizarlos directamente. main no lo utiliza porque debe comunicarse con su API lo que vimos antes, self.buscador.texto, self.buscador.limpiar() y self.buscador.busquedaCambiada.
6. ¿Dónde se declara la señal busquedaCambiada y con qué? ¿Cómo se lanza? ¿Qué pasa si se declara dentro de __init__?
- Se declara dentro del cuerpo de la clase, y fuera de init, se utiliza Signal, para lanzarla self busquedaCambiada.emit(texto). Si se declara dentro de init, se crea una instancia suelta que Qt no conoce y dará error. 
7. ¿Qué hace texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada)? ¿Qué se ejecuta al escribir buscador.texto = "Error" y al leer buscador.texto?
- Crea una propiedad de Qt llamada texto. Se ejecuta _set_texto("Error"), que establece ese texto en la caja de búsqueda. Al leer buscador.texto, se ejecuta _get_texto(), que devuelve el contenido de la caja mediante return self._caja.text().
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

Mi resultado: 
Señal: 'Error'
Texto: Error
Señal: ''
Después de limpiar: ''
9. Cuenta, paso a paso, qué pasa desde que escribes una letra en el buscador hasta que la tabla se filtra y la barra de estado dice cuántas incidencias quedan. Di qué método de qué archivo se ejecuta en cada paso.
- 1. El usuario escribe una letra en el QLineEdit del componente Buscador.
- 2. El QLineEdit emite su señal textChanged.
- 3. En buscador.py, esa señal está conectada al método _al_cambiar_texto().
- 4. _al_cambiar_texto() ejecuta self.busquedaCambiada.emit(texto).
- 5. La señal propia del buscador se emite con el texto nuevo.
- 6. En main.py, esa señal está conectada a self.proxy.setFilterFixedString. El proxy recibe el texto y filtra las incidencias.
- 7. La misma señal también está conectada a self.mostrar_resultados.
- 8. El método mostrar_resultados() consulta self.proxy.rowCount() para saber cuántas filas quedan visibles.
- 9. Finalmente, muestra el resultado en la barra de estado mediante self.statusBar().showMessage().
10. ¿Qué hace cada línea de configurar_buscador()? ¿Por qué self.configurar_buscador() se llama después de self.configurar_tabla() y no antes?
self.buscador = Buscador(): crea el componente reutilizable y guarda una referencia para poder usarlo después. insertWidget(0, self.buscador): lo coloca en el layout, encima de la tabla, para que se vea en la ventana.
setFilterCaseSensitivity(CaseInsensitive): hace que el filtro no distinga mayúsculas de minúsculas, así «error» encuentra «Error». setFilterKeyColumn(-1): hace que el filtro busque en todas las columnas, no solo en una. self.buscador.busquedaCambiada.connect(self.filtrar): conecta la señal del buscador con el método que filtra. Se pasa self.filtrar sin paréntesis, porque se pasa la función, no se llama. self.configurar_buscador() se llama después de self.configurar_tabla() porque el modelo y el proxy se crean en configurar_tabla(). Si se llamara antes, self.proxy todavía no existiría y daría un AttributeError al configurarlo y conectarlo con el buscador.
11. Crea filtro.py con este código y ejecútalo. Copia lo que sale por pantalla.
from PySide6.QtCore import QSortFilterProxyModel, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel

modelo = QStandardItemModel(0, 3)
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

Mi resultado:
«error»: 2
«3» en todas las columnas: 1
«3» solo en el título: 0
Sin filtro: 3 de 3
(Explicación en la clase)
12. Con el filtro puesto, la tabla muestra menos filas y en otro orden que el modelo. ¿Por qué, aun así, «Eliminar» borra la incidencia que has seleccionado y no otra?
- Porque la vista utiliza un proxy que puede cambiar el orden y la cantidad de filas respecto al modelo original.
Por eso no podemos utilizar directamente el número de fila de la vista para eliminar una incidencia del modelo. Hay que traducir el índice mediante: self.proxy.mapToSource(indice) Este método convierte la posición de la fila seleccionada en la vista a su posición correspondiente en el modelo original. Después se puede obtener el ID correcto de la incidencia y eliminarla de la base de datos. Así, aunque las filas estén filtradas o ordenadas, se elimina el registro correcto.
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

Mi resultado: 
test_pregunta.py::test_limpiar_deja_vacio PASSED
test_pregunta.py::test_mayusculas FAILED
(Explicacion comentada en la clase)
14. ¿Qué prueba añadiste como quinta prueba y qué comprueba? ¿Qué es un valor límite y por qué conviene probarlos?
- La quinta prueba que he añadido es:
def test_texto_conserva_espacios(qtbot):    buscador = Buscador()    qtbot.addWidget(buscador)    buscador.texto = "  Media  "    assert buscador.texto == "  Media  "
Comprueba que el componente conserva los espacios al principio y al final del texto.
15. Quieres usar el mismo Buscador en otra aplicación, por ejemplo un editor de notas. ¿Qué tendrías que hacer en esa aplicación? ¿Habría que cambiar algo de buscador.py?
- No sería necesario modificar buscador.py, porque es un componente independiente de la aplicación en la que se utiliza. Lo hemos hecho así en esta práctica.
16. En el paso 9, ¿qué guarda QSettings y dónde lo guarda en Windows? ¿En qué método se guarda y en cuál se recupera? ¿Por qué restaurar_estado() se llama al final de __init__?
- QSettings es una herramienta de Qt que permite guardar pequeños ajustes de una aplicación de forma persistente. Qt guarda normalmente estos ajustes en el Registro de Windows. Se guarda en el método: def closeEvent(self, evento). se recupera en def restaurar_estado(self). Porque primero hay que crear todos los elementos que necesita la aplicación. Por ejemplo, restaurar_estado() utiliza self.buscador.texto, por lo que el buscador debe existir antes.
Si se llama antes de crear el buscador, se produciría un AttributeError.
17. ¿Qué muestra python -c "import buscador; help(buscador.Buscador)" y de dónde sale ese texto? ¿Qué debe contar la documentación de un componente?
- Este comando permite consultar la documentación de la clase Buscador desde la terminal. La documentación de un componente debería explicar:
- Qué hace.
- Para qué sirve.
- Cómo se utiliza.
- Qué propiedades tiene.
- Qué métodos ofrece.
- Qué señales emite.
- Qué argumentos necesitan sus métodos.
- Qué resultados devuelve, cuando corresponda.
18. En el paso 11, ¿para qué sirve pyproject.toml? ¿Qué crea python -m build y cómo se instala lo que crea en otro proyecto?
- pyproject.toml es un archivo de configuración que describe cómo se construye y distribuye un paquete de Python. Cuando ejecutamos python -m build:
Se construye el paquete y se generan dos archivos de distribución:
- Un .tar.gz, que contiene el código fuente.
- Un .whl, que es un paquete preparado para instalarse con pip.
19. En la prueba de usabilidad del paso 7, ¿por qué quien prueba no recibe ayuda y piensa en voz alta? ¿Qué se apunta de cada tarea?
- La persona que prueba no recibe ayuda para comprobar si la interfaz es realmente fácil de utilizar por alguien que no conoce la aplicación, si le das ayuda, se pueden pasar por alto problemas que la persona tendría sin esa previa ayuda. En voz alta la persona va explicando lo que intenta hacer, lo que espera, que dificultades encuentra...
De cada tarea se apunta:
- 1. Si la ha conseguido, si la ha conseguido con ayuda o si no la ha conseguido.
- 2. Los problemas observados.
- 3. La heurística de usabilidad o pauta de accesibilidad afectada.
- 4. Una posible mejora.
20. ¿Qué es una interfaz natural? Pon un ejemplo para el BugTracker, di a quién ayudaría, un límite que tendría y qué alternativa ofrecerías.
- Una interfaz natural es una forma de interacción que utiliza capacidades humanas habituales, como hablar, escuchar, realizar gestos o tocar una pantalla. La idea es que la interacción resulte más cercana a la forma en que las personas se comunican con el mundo. Ejemplo para el BugTracker, el que vimos antes: El dictado por voz. Se podría añadir una opción para dictar la descripción de una incidencia en lugar de tener que escribirla. ¿A quién ayudaría? A personas con dificultades motoras, personas que tengan problemas para escribir o usuarios que necesiten introducir descripciones largas de manera más rápida. ¿Qué limitación tendría? El reconocimiento de voz puede interpretar mal algunas palabras, especialmente términos técnicos, nombres de programas o palabras en otros idiomas. También puede fallar en entornos ruidosos. ¿Qué alternativa ofrecerías? Mantener siempre disponible la introducción de texto mediante teclado para que el usuario pueda corregir la descripción o escribirla directamente.
21. ¿Qué herramientas se usan para diseñar un componente visual y cuáles para probarlo?
- Para diseñar un componente visual se utilizan:
- Qt Designer
- PySide6
Para probarlo se utilizan:
- pytest
- pytest-qt
- qtbot
22. ¿Qué tiene que incluir una estrategia de pruebas de un componente? Propón tres casos de prueba para el Buscador distintos de los de test_buscador.py.
- Una estrategia de pruebas debe incluir:
Qué se quiere comprobar: las funcionalidades y comportamientos del componente.
Casos de prueba: las situaciones concretas que se van a probar.
Datos de entrada: los valores que se introducirán.
Resultados esperados: lo que debería suceder.
Comprobación de resultados: utilizar assert para verificar que el comportamiento real coincide con el esperado.
Casos normales y casos límite: probar tanto el funcionamiento habitual como situaciones especiales.
3 pruebas diferentes de las que ya tenemos:
Prueba 1. Comprobar que limpiar varias veces sigue dejando el buscador vacío. Código:

def test_limpiar_varias_veces(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)

    buscador.texto = "Error"
    buscador.limpiar()
    buscador.limpiar()

    assert buscador.texto == ""

Prueba 2. Comprobar que se puede introducir un texto largo. Código:

def test_texto_largo(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)

    texto = "Error en la aplicación al intentar guardar una incidencia"
    buscador.texto = texto

    assert buscador.texto == texto

Prueba 3. Comprobar que la señal recibe el texto vacío al limpiar. Código:

def test_senal_al_limpiar(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)

    buscador.texto = "Error"

    with qtbot.waitSignal(
        buscador.busquedaCambiada
    ) as bloque:
        buscador.limpiar()

    assert bloque.args == [""]
    
----------------------------------------------------------
1. En el paso 12, ¿qué hace la consulta SELECT estado, COUNT(*) AS total FROM incidencias GROUP BY estado? ¿Por qué va en bd.py y no en main.py? ¿Por qué se llama a actualizar_resumen() al final de cargar_incidencias()?
- Esta querie agrupa las filas que tienen el mismo estado y cuenta las de cada grupo. Va en bd.py porque contar es trabajo de la bbdd y no en main porque en bd.py es donde está el SQL. Se llama a actualizar_resumen() porque ese método se ejecuta cada vez que cambian los datos.
2. En el paso 13, ¿qué hace Promote to… en Qt Designer? ¿Por qué el Buscador se ve como un recuadro vacío en el diseño? ¿Por qué hubo que cambiar el orden de los parámetros de su __init__?
- Promote to le dice a Qt Designer que un QWidget vacío colocado en el diseño es en realidad una clase mía. Y se ve vacío porque Designer solo conoce controles de Qt y no sabe dibujar el mío. Hubo que cambiar el orden de los parámetros porque el código generado lo crea así: Buscador(self.centralwidget), con el padre como primer parámetro. Por eso __init__ pasa a ser def __init__(self, parent=None, etiqueta="&Buscar:"). Si etiqueta fuera primero, recibiría el padre y fallaría en QLabel(etiqueta) con un TypeError. 
3. Después de cambiar el orden de los parámetros del Buscador, se ejecutó python -m pytest -v. ¿Qué tipo de prueba es esa y por qué hace falta?
- Es una prueba de regresión: hace falta para repetir las pruebas existentes después de un cambio para comprobar que lo que funcionaba sigue funcionando. Aquí es muy importante porque cambiar la firma de __init__ puede romper cualquier código o prueba que creara el Buscador con el orden antiguo. 
4. En el paso 15, ¿por qué los gestos se activan con una acción marcable (Ctrl+G) y no están siempre encendidos? ¿Qué pasa con la cámara al cerrar la aplicación?
- Por que activan la cámara , que te graba, entonces por privacidad, lo primero, y luego por recursos. Al cerrar la aplicación se llama a self.detector.detener() en closeEvent, antes de super().closeEvent(evento). Así se libera la cámara y su luz se apaga.
5. ¿Por qué el detector solo da un gesto por bueno cuando se repite varios fotogramas seguidos y no lo repite hasta que cambia? ¿Qué problema evita?
- El detector solo da un gesto por bueno cuando se mantiene varios fotogramas seguidos. Con eso evita los falsos positivos: el modelo puede equivocarse en un fotograma suelto o al mover la mano. No lo repite hasta que cambia de gesto para que un gesto mantenido produzca una sola acción. La cámara da muchos fotogramas por segundo, así que, si no, un pulgar arriba mantenido saltaría decenas de incidencias en un segundo.
6. ¿Qué es un modelo de aprendizaje automático y qué significa la confianza de un resultado? ¿Qué ventaja tiene, para la privacidad, que el modelo funcione en el propio equipo y no en la nube?
- Un modelo de aprendizaje automático no se programa a mano con reglas del tipo «si los píxeles son así, es un pulgar arriba». Se reúnen miles de ejemplos etiquetados (imágenes de manos con su gesto, grabaciones con su texto) y un algoritmo entrena un modelo que aprende a reconocerlos. Después, la aplicación solo usa el modelo ya entrenado: le da la imagen o el sonido y él devuelve qué ha reconocido.
La confianza es una puntuación de 0 a 1 que acompaña a cada resultado, porque el modelo nunca está seguro del todo. La aplicación decide a partir de qué confianza lo acepta (por ejemplo, 0,6) y qué hace con los resultados dudosos.
La ventaja para la privacidad de que el modelo funcione en el propio equipo (como MediaPipe o Vosk) es que la imagen o la voz no salen del equipo. Además funciona sin conexión. Los modelos en la nube (asistentes de voz comerciales) suelen acertar más, pero necesitan conexión y envían los datos fuera.
7. ¿En qué se diferencia usar un modelo ya entrenado, como el reconocedor de gestos de MediaPipe, de entrenar uno propio con Teachable Machine? Pon un ejemplo en el que convenga cada uno.
- Un modelo ya entrenado, como el reconocedor de gestos de MediaPipe, lo entrenaron otros con muchos ejemplos. Se instala la librería y el modelo y se usa directamente, sin reunir datos ni entrenar. Reconoce solo lo que decidió quien lo entrenó: en MediaPipe, siete gestos de la mano (puño, palma abierta, índice hacia arriba, pulgar arriba, pulgar abajo, victoria y «te quiero»).
Un modelo propio, entrenado con Teachable Machine, lo entrenas tú. Se graban ejemplos de cada clase con la cámara o el micrófono, y la web entrena el modelo, que luego se exporta para usarlo en una aplicación. Reconoce lo que tú quieras, siempre que le des ejemplos, pero exige reunir esos datos y entrenar.
8. Una aplicación de un taller de coches quiere que el mecánico, con las manos sucias, consulte el siguiente paso de una reparación. ¿Usarías voz o gestos? Razónalo con al menos tres criterios de diseño de una interfaz natural.
- Usaría voz, con órdenes cortas y una alternativa. Lo razono con criterios de diseño de una interfaz natural:
Para quién y en qué situación: el mecánico tiene las manos sucias y, a menudo, ocupadas con herramientas. La voz no necesita las manos, mientras que un gesto exige tener una mano libre delante de la cámara.
Entorno: el problema de la voz es el ruido del taller (motores, herramientas). Se reduce usando pocas órdenes, cortas y distintas entre sí («siguiente», «anterior», «repetir»), y con un micrófono cercano, como unos auriculares con micrófono.
Errores: si no entiende bien, lo peor es pasar de paso por error, que se puede deshacer con «anterior». Antes de algo irreversible convendría pedir confirmación.
Retroalimentación: la aplicación debe mostrar en pantalla qué orden ha entendido, o responder con voz sintetizada, para que el mecánico no tenga que mirar la pantalla.
Alternativa: se debe poder hacer lo mismo de otra forma, como un botón grande, un pedal o un gesto cuando tenga una mano libre. La voz no debe ser la única vía.
Privacidad: usar un reconocimiento que funcione en el propio equipo (como Vosk o Whisper), sin enviar el audio fuera, y avisar de cuándo el micrófono está activo.
Esfuerzo: hablar no cansa y no obliga a dejar la herramienta ni a mantener el brazo levantado.
9. ¿Qué es la realidad aumentada? Pon un ejemplo útil para una aplicación de mantenimiento de equipos. ¿Qué detecta el modelo de postura del cuerpo y para qué se puede usar?
- La realidad aumentada (RA) superpone información generada por el ordenador sobre la imagen real de la cámara, en el sitio correcto. Puede apoyarse en marcadores (un código impreso que la cámara reconoce y que marca dónde dibujar) o funcionar sin ellos, reconociendo superficies, caras o manos.
Ejemplo útil en una aplicación de mantenimiento de equipos: apuntar la cámara a una máquina y ver sobre cada pieza una etiqueta con su nombre, o las instrucciones de desmontaje sobre la pieza concreta. Lo que se superpone no debe tapar información real importante y debe ser legible sobre cualquier fondo.
El modelo de postura de MediaPipe marca 33 puntos del cuerpo (hombros, codos, muñecas, caderas, rodillas…). Con ellos se calcula, por ejemplo, si los brazos están levantados o el ángulo de una rodilla. Se usa en aplicaciones de ejercicio y rehabilitación (contar repeticiones, corregir la postura), en juegos y para controlar una aplicación con movimientos amplios.
10. ¿En qué se diferencian una prueba unitaria, una de integración y una de regresión? Pon un ejemplo de cada una en el BugTracker. ¿Qué debe incluir el manual de usuario del BugTracker y para quién se escribe?
-Prueba unitaria: comprueba una pieza sola, aislada del resto. Ejemplo en el BugTracker: las pruebas del Buscador con pytest-qt, como comprobar que limpiar() deja texto == "".
Prueba de integración: comprueba que varias piezas funcionan juntas. Ejemplo en el BugTracker: al añadir una incidencia desde la ventana, se guarda en la base de datos y el resumen por estado de la barra de estado se actualiza.
Prueba de regresión: comprueba que lo que funcionaba sigue funcionando después de un cambio. Ejemplo en el BugTracker: volver a ejecutar python -m pytest -v después de cambiar el orden de los parámetros del Buscador
El manual se escribe para quien usa la aplicación, no para quien la programa. Debe incluir qué hace, cómo se instala y se abre, cómo se hace cada tarea paso a paso (añadir, buscar, modificar, eliminar, usar los gestos), los atajos y qué hacer ante los problemas frecuentes (por ejemplo, la cámara no se abre o hay poca luz).