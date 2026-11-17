¿Qué interfaz natural añadirías al BugTracker y para qué (por ejemplo, dictar la descripción)?
- Dictar la descripción sería muy cómodo y rápido, añadiría el típico icono de micrófono para poder hacerlo, y también tendría su atajo en el teclado. Y si tal que hubiese como una vista previa para poder corregir esa descripción si hay algo que el micrófono te entendió mal o simplemente quieres corregir/cambiar.
¿A quién le ayudaría?
- Ayudaría a personas con dificultades motoras o con dislexia.
¿Qué límite o problema podría tener y qué alternativa ofrecerías?
- Si el ambiente es ruidoso captaría muy mal y no sería buena herramienta, entonces la alternativa tendría que ser que el texto siempre sea editable. 

3º parte
Todas las pruebas me han dado el resultado esperado.
En la de tipo humo se abre con la tabla y el resumen por estado
En la de integración aparece en la tabla, se guarda en la base de datos (sigue al cerrar y abrir) y el recuento de «Pendiente» sube en 1
En la de regresión todas las pruebas pasan excepto una que se hizo anteriormente para que falle a propósito y entender por qué.

Criterios.
¿para quién son útiles y en qué situación?, ¿hay alternativa con teclado y ratón?, ¿sabe la persona qué ha entendido la aplicación?, ¿qué pasa si se equivoca?, ¿en qué entorno fallan?, ¿se avisa de que la cámara está activa?, ¿cansan?

Son útiles para personas con dificultades para utilizar ratón o teclado, y si, hay alternativa con el teclado y el ratón, hay una barra de estado que indica el éxito de reconocer el gesto o por el contrario, si esta reconociendo erróneamente. Si se equivoca realizará una acción que el usuario no desea pero no irreversible, basta con cambiar el gesto. Puede fallar si hay poca luz, la cámara es de muy baja calidad , si no se está encuadrando bien para realizar el gesto en el ángulo de la cámara. Se puede activar y desactivar cuando el usuario desee, y tiene la luz de la cámara como feedback de que está encendida. Si que pueden llegar a cansar si es muy repetido, pero en términos generales no deberían, si son gestos sencillos.