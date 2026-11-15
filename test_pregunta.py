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
    
    
    
#Primera prueba: test_limpiar_deja_vacio
#buscador.texto = "Alta"buscador.limpiar()assert buscador.texto == ""
#- Introducimos el texto «Alta».
#- Llamamos al método limpiar().
#- Comprobamos que el texto se ha quedado vacío.
#- La prueba pasa porque el método funciona correctamente.
#Segunda prueba: test_mayusculas
#buscador.texto = "ALTA"assert buscador.texto == "alta"
#- Introducimos «ALTA» en mayúsculas.
#- Comprobamos si el texto se ha convertido automáticamente a «alta» en minúsculas.
#- La prueba falla porque nuestro componente conserva el texto original y no convierte las mayúsculas en minúsculas.
#Es decir, el componente devuelve "ALTA", pero la prueba espera "alta".