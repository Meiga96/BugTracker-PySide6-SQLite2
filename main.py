"""BugTracker: gestión de incidencias con SQLite.

Es la 1.ª parte del proyecto terminada (pasos 0 a 4). Los comentarios «TODO Paso N»
marcan dónde añadirás código en la 2.ª parte.

Incluye: acciones con atajos, menú y barra de herramientas, diálogo con validación
y Model/View con proxy para ordenar.
Regla de separación: main.py nunca contiene SQL y bd.py nunca usa widgets de Qt.
"""
import sys
import sqlite3

from PySide6.QtCore import QSettings, QSortFilterProxyModel, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QApplication, QHeaderView, QLabel, QMainWindow, QMessageBox
from PySide6.QtGui import QAction
from gestos import NOMBRES, DetectorGestos

import bd
from dialogo import DialogoIncidencia
# import que estaba comentado:
from buscador import Buscador
from ui_bugtracker import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        self.configurar_tabla()       # Model/View
        #linea que estaba comentada:
        self.configurar_buscador()
        self.configurar_resumen()
        self.configurar_gestos()

        self.ui.btnAnadir.clicked.connect(self.anadir_incidencia)
        self.ui.btnModificar.clicked.connect(self.modificar_incidencia)
        self.ui.btnEliminar.clicked.connect(self.eliminar_incidencia)
        self.ui.btnLimpiar.clicked.connect(self.limpiar_formulario)
        self.ui.tblIncidencias.selectionModel().selectionChanged.connect(self.cargar_seleccion)

        # Acciones (menú, barra de herramientas y atajos)
        self.ui.actionNueva.triggered.connect(self.nueva_incidencia)
        self.ui.actionGuardar.triggered.connect(self.guardar)
        self.ui.actionEliminar.triggered.connect(self.eliminar_incidencia)
        self.ui.actionSalir.triggered.connect(self.close)
        self.ui.tblIncidencias.doubleClicked.connect(self.editar_incidencia)

        self.cargar_incidencias()
        self.actualizar_botones()
        self.restaurar_estado()

    # ------------------------------------------------------------------
    # Model/View
    # ------------------------------------------------------------------
    def configurar_tabla(self):
        self.modelo = QStandardItemModel(0, 5, self)
        self.modelo.setHorizontalHeaderLabels(["ID", "Título", "Tipo", "Prioridad", "Estado"])

        self.proxy = QSortFilterProxyModel(self)          # filtra y ordena sin tocar los datos
        self.proxy.setSourceModel(self.modelo)
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(-1)                 # busca en todas las columnas

        tabla = self.ui.tblIncidencias
        tabla.setModel(self.proxy)
        tabla.setColumnHidden(0, True)                    # después de setModel
        tabla.setSortingEnabled(True)
        tabla.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        tabla.horizontalHeader().setSortIndicator(-1, Qt.SortOrder.AscendingOrder)   # sin orden hasta pulsar una cabecera

    def cargar_incidencias(self):
        try:
            incidencias = bd.obtener_incidencias()
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se han podido cargar las incidencias.")
            return

        self.modelo.removeRows(0, self.modelo.rowCount())
        for incidencia in incidencias:
            celdas = []
            for campo in ("id", "titulo", "tipo", "prioridad", "estado"):
                celda = QStandardItem(str(incidencia[campo]))
                celda.setEditable(False)
                celdas.append(celda)
            self.modelo.appendRow(celdas)
        self.ui.tblIncidencias.clearSelection()
        self.actualizar_botones()
        self.actualizar_resumen()

    def id_seleccionado(self):
        """Devuelve el ID de la incidencia seleccionada o None si no hay selección."""
        filas = self.ui.tblIncidencias.selectionModel().selectedRows()
        if not filas:
            return None
        fila = self.proxy.mapToSource(filas[0]).row()     # de la vista (proxy) al modelo
        return int(self.modelo.item(fila, 0).text())      # nunca el número de fila

    def cargar_seleccion(self):
        id_incidencia = self.id_seleccionado()
        if id_incidencia is None:
            self.actualizar_botones()
            return
        try:
            incidencia = bd.obtener_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido leer la incidencia.")
            return
        if incidencia is None:
            self.ui.tblIncidencias.clearSelection()
            self.actualizar_botones()
            return
        self.ui.txtTitulo.setText(incidencia["titulo"])
        self.ui.cmbTipo.setCurrentText(incidencia["tipo"])
        self.ui.cmbPrioridad.setCurrentText(incidencia["prioridad"])
        self.ui.cmbEstado.setCurrentText(incidencia["estado"])
        self.ui.txtDescripcion.setPlainText(incidencia["descripcion"] or "")
        self.actualizar_botones()

    # ------------------------------------------------------------------
    # Operaciones
    # ------------------------------------------------------------------
    def leer_formulario(self):
        return (self.ui.txtTitulo.text().strip(),
                self.ui.cmbTipo.currentText(),
                self.ui.cmbPrioridad.currentText(),
                self.ui.cmbEstado.currentText(),
                self.ui.txtDescripcion.toPlainText().strip())

    def anadir_incidencia(self):
        datos = self.leer_formulario()
        if not datos[0]:
            QMessageBox.warning(self, "Falta el título", "El título es obligatorio.")
            self.ui.txtTitulo.setFocus()
            return
        try:
            bd.insertar_incidencia(*datos)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido guardar la incidencia.")
            return
        self.cargar_incidencias()
        self.limpiar_formulario()
        self.statusBar().showMessage("Incidencia añadida", 3000)

    def modificar_incidencia(self):
        id_incidencia = self.id_seleccionado()
        if id_incidencia is None:
            return
        datos = self.leer_formulario()
        if not datos[0]:
            QMessageBox.warning(self, "Falta el título", "El título es obligatorio.")
            self.ui.txtTitulo.setFocus()
            return
        try:
            bd.actualizar_incidencia(id_incidencia, *datos)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido modificar la incidencia.")
            return
        self.cargar_incidencias()
        self.limpiar_formulario()
        self.statusBar().showMessage("Incidencia modificada", 3000)

    def eliminar_incidencia(self):
        id_incidencia = self.id_seleccionado()
        if id_incidencia is None:
            self.statusBar().showMessage("Selecciona primero una incidencia", 3000)
            return
        respuesta = QMessageBox.question(self, "Eliminar incidencia",
                                         "¿Seguro que quieres eliminar la incidencia seleccionada?")
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            bd.eliminar_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido eliminar la incidencia.")
            return
        self.cargar_incidencias()
        self.limpiar_formulario()
        self.statusBar().showMessage("Incidencia eliminada", 3000)

    def limpiar_formulario(self):
        self.ui.txtTitulo.clear()
        self.ui.txtDescripcion.clear()
        self.ui.cmbTipo.setCurrentIndex(0)
        self.ui.cmbPrioridad.setCurrentIndex(0)
        self.ui.cmbEstado.setCurrentIndex(0)
        self.ui.tblIncidencias.clearSelection()
        self.ui.txtTitulo.setFocus()
        self.actualizar_botones()

    def actualizar_botones(self):
        hay_seleccion = self.id_seleccionado() is not None
        self.ui.btnModificar.setEnabled(hay_seleccion)
        self.ui.btnEliminar.setEnabled(hay_seleccion)
        self.ui.actionEliminar.setEnabled(hay_seleccion)

    # ------------------------------------------------------------------
    # Acciones y diálogo
    # ------------------------------------------------------------------
    def guardar(self):
        if self.id_seleccionado() is None:
            self.anadir_incidencia()
        else:
            self.modificar_incidencia()

    def nueva_incidencia(self):
        dialogo = DialogoIncidencia(self)
        if not dialogo.exec():                            # falso si se canceló
            return
        try:
            bd.insertar_incidencia(*dialogo.datos())
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido guardar la incidencia.")
            return
        self.cargar_incidencias()
        self.statusBar().showMessage(f"Incidencia «{dialogo.datos()[0]}» añadida", 3000)

    def editar_incidencia(self):
        """Doble clic en una fila: edita la incidencia en el diálogo."""
        id_incidencia = self.id_seleccionado()
        if id_incidencia is None:
            return
        try:
            incidencia = bd.obtener_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido leer la incidencia.")
            return
        if incidencia is None:
            return
        dialogo = DialogoIncidencia(self, incidencia)
        if not dialogo.exec():
            return
        try:
            bd.actualizar_incidencia(id_incidencia, *dialogo.datos())
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido modificar la incidencia.")
            return
        self.cargar_incidencias()
        self.limpiar_formulario()
        self.statusBar().showMessage("Incidencia modificada", 3000)


    # TODO Paso 5: configurar_buscador(): crea self.buscador, colócalo encima de la tabla
    #   y conecta busquedaCambiada con self.proxy.setFilterFixedString. A continuación:
    
    def configurar_buscador(self):
        self.buscador = Buscador()
        layout = self.ui.verticalLayout                       # el layout que contiene la tabla
        layout.insertWidget(layout.indexOf(self.ui.tblIncidencias), self.buscador)
        self.buscador.busquedaCambiada.connect(self.proxy.setFilterFixedString)
        
    #Añadimos este método para que la barra de estado diga cuántas incidencias quedan:
    def mostrar_resultados(self, texto):
        if texto:
            self.statusBar().showMessage(f"{self.proxy.rowCount()} incidencias con «{texto}»")
        else:
            self.statusBar().clearMessage()
            
    def configurar_resumen(self):
        self.lblResumen = QLabel()
        self.lblResumen.setAccessibleName("Resumen de incidencias por estado")
        self.statusBar().addPermanentWidget(self.lblResumen)   # a la derecha, siempre visible

    def actualizar_resumen(self):
        try:
            filas = bd.contar_por_estado()
        except sqlite3.Error:
            self.lblResumen.setText("")
            return
        self.lblResumen.setText(" · ".join(f"{fila['estado']}: {fila['total']}" for fila in filas))
            
    # PASO 9: comprobé que la ventana mantenía el cambio y el buscador la palabra error
    def restaurar_estado(self):
        ajustes = QSettings("DAM2", "BugTracker")
        geometria = ajustes.value("ventana/geometria")
        if geometria is not None:
            self.restoreGeometry(geometria)
        self.buscador.texto = ajustes.value("buscador/texto", "")

    def closeEvent(self, evento):
        ajustes = QSettings("DAM2", "BugTracker")
        ajustes.setValue("ventana/geometria", self.saveGeometry())
        ajustes.setValue("buscador/texto", self.buscador.texto)
        self.detector.detener()
        super().closeEvent(evento)
        
    def configurar_gestos(self):
        self.detector = DetectorGestos(self)
        self.detector.gestoDetectado.connect(self.aplicar_gesto)
        self.detector.error.connect(self.error_gestos)
        self.accionGestos = QAction("&Gestos con la cámara", self)
        self.accionGestos.setCheckable(True)
        self.accionGestos.setShortcut("Ctrl+G")
        self.accionGestos.setStatusTip("Pulgar arriba o abajo: incidencia siguiente o anterior. Palma abierta: limpiar")
        self.accionGestos.toggled.connect(self.activar_gestos)
        self.ui.menuArchivo.insertAction(self.ui.actionSalir, self.accionGestos)
        self.ui.toolBarPrincipal.addAction(self.accionGestos)

    def activar_gestos(self, activar):
        if activar:
            if self.detector.iniciar():
                self.statusBar().showMessage("Gestos activados", 3000)
        else:
            self.detector.detener()
            self.statusBar().showMessage("Gestos desactivados", 3000)

    def error_gestos(self, mensaje):
        self.accionGestos.setChecked(False)
        QMessageBox.warning(self, "Gestos", mensaje)

    def aplicar_gesto(self, gesto):
        if gesto == "Thumb_Up":
            self.mover_seleccion(1)
        elif gesto == "Thumb_Down":
            self.mover_seleccion(-1)
        elif gesto == "Open_Palm":
            self.limpiar_formulario()
        else:
            return
        self.statusBar().showMessage(f"Gesto: {NOMBRES[gesto]}", 2000)

    def mover_seleccion(self, paso):
        """Selecciona la fila siguiente (paso 1) o la anterior (paso -1) de la tabla."""
        filas = self.proxy.rowCount()
        if filas == 0:
            return
        actuales = self.ui.tblIncidencias.selectionModel().selectedRows()
        fila = actuales[0].row() + paso if actuales else 0
        self.ui.tblIncidencias.selectRow(max(0, min(fila, filas - 1)))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    try:
        bd.crear_bd()
    except sqlite3.Error:
        QMessageBox.critical(None, "Error", "No se ha podido preparar la base de datos.")
        sys.exit(1)

    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
