# Buscador
 
Componente reutilizable de PySide6: una caja de búsqueda con un botón
para limpiarla. Avisa con una señal cada vez que cambia el texto, sin
saber nada de qué se está filtrando.
 
## Ejemplo de uso
 
```python
buscador = Buscador()
buscador.busquedaCambiada.connect(lambda texto: print("Buscando:", texto))
layout.addWidget(buscador)
```
 
## API pública
 
**Propiedad**
 
- `texto` (`str`): texto actual de la búsqueda. Se puede leer y escribir
  (`buscador.texto = "Error"`). Al cambiarlo se emite `busquedaCambiada`.
 
**Método**
 
- `limpiar()`: borra el texto de la búsqueda.
 
**Señal**
 
- `busquedaCambiada(str)`: se emite cuando cambia el texto. El argumento
  es el nuevo texto.