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

# Explicación: Primero se crea un modelo con tres incidencias.
# Después se crea un proxy y se conecta con el modelo original mediante:
#proxy.setSourceModel(modelo)
#Se establece:
#proxy.setFilterCaseSensitivity(    Qt.CaseSensitivity.CaseInsensitive)
#Esto hace que la búsqueda no distinga entre mayúsculas y minúsculas.
#Por eso, al buscar "error", encuentra tanto «Error al guardar» como «error de contraste». Resultado: 2.
#Después
#proxy.setFilterKeyColumn(-1)
#Indica que debe buscar en todas las columnas, incluido el ID.
#Al buscar "3", encuentra la incidencia cuyo ID es 3. Resultado: 1.
#A continuación:
#proxy.setFilterKeyColumn(1)
#Limita la búsqueda a la columna 1, que contiene los títulos.
#Como ningún título contiene el número 3, devuelve 0.
#Finalmente:
#proxy.setFilterFixedString("")
#Elimina el filtro y vuelve a mostrar las tres incidencias.