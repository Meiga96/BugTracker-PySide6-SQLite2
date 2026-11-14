def guardar(titulo, tipo, prioridad):
    print(titulo, "|", tipo, "|", prioridad)

datos = ("No guarda", "Error", "Alta")
guardar(*datos)
guardar(datos)

#asterisco: el asterisco delante de la variable indica que se deben desempaquetar los elementos de la tupla y pasarlos como argumentos separados a la función. Sin el asterisco, la tupla completa se pasa como un solo argumento.
#por eso el error: la función espera tres argumentos separados, pero recibe una tupla como un solo argumento.