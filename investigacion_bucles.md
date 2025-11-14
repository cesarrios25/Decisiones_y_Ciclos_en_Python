-- DIFERENCIAS ENTRE UN BUCLE CONTROLADO POR CONTADOR Y UNO POR CONDICION.

1. Bucle controlado por contador.

Finalidad: Ejecutar un bloque de código un número determinado de veces.
Mecanismo: Utiliza una variable (contador) para rastrear cuántas veces se ha ejecutado el bucle. 

2. Bucle controlado por condición.

Finalidad: Repetir un bloque de código hasta que una condición sea verdadera o falsa.
Mecanismo: La ejecución del bucle depende de una condición que puede cambiar en cada iteración, como el valor de una variable o la ocurrencia de un evento.
Ejemplo de estructura: Los bucles while y do-while son ejemplos de este tipo, donde la condición se verifica antes o después de ejecutar el cuerpo del bucle.

-- EJEMPLOS COTIDIANOS QUE REPRESENTAN EL USO DE CADA TIPO DE BUCLE

1. Bucle FOR 

Ejemplo cotidiano

“Hacer 10 flexiones”
Sabes que harás exactamente 10
Empiezas en 1
Terminas en 10
Se repite una cantidad conocida

Contar 5 lápices y guardarlos uno por uno.
Saludar a cada persona de una lista con 8 compañeros.
Poner 3 cucharadas de azúcar en el café.

2. Bucle WHILE 

Ejemplo cotidiano

“Llenar un vaso con agua hasta que esté lleno”
No sabes cuánta agua falta
Repites “echar agua”
Terminas cuando el vaso está lleno

Como un while vaso_no_lleno:
Otros ejemplos:
Estudiar hasta que entiendas un tema.
Caminar hasta que llegues a tu casa.
Ahorrar hasta que tengas $100.

-- CUANDO ES MAS APROPIADO USAR WHILE EN LUGAR DE FOR

1. Cuando no conoces el número exacto de repeticiones
2. Cuando la condición depende de algo que cambia dentro del ciclo
3. Cuando esperas a que algo ocurra
4. Cuando el ciclo puede ser infinito hasta que se cumpla una condición

-- Qué es un bucle infinito, cómo prevenirlo y cómo detectarlo durante la ejecución.

Un bucle infinito es un ciclo que nunca termina, porque su condición siempre es verdadera o porque nunca se actualiza la variable que debería romper el ciclo.
En otras palabras:
El programa se queda atrapado repitiendo lo mismo una y otra vez sin posibilidad de salir.

Como prevenirlo:
- Actualiza la variable usada en la condición
- Asegúrate de que la condición pueda volverse falsa
- Evita usar while True sin un break
- alida entradas del usuario

-- QUE FUNCION CUMPLEN LAS SENTENCIAS BREAK Y CONTINUE DENTRO DE UN CICLO

1. BREAK — Detiene el ciclo por completo
break sirve para salir inmediatamente del ciclo, incluso si la condición aún es verdadera o si faltan vueltas por recorrer.

¿Para qué sirve?
Para terminar el ciclo antes de tiempo.
Para detener una búsqueda cuando ya encontraste lo que necesitabas.
Para salir de un menú o terminar un programa.

2. CONTINUE — Salta a la siguiente iteración
continue sirve para saltar el resto del código dentro del ciclo y pasar directamente a la siguiente repetición.
El ciclo no se detiene, simplemente se salta una vuelta.

¿Para qué sirve?
Para ignorar casos específicos.
Para evitar ejecutar código innecesario.
Para limpiar datos (ejemplo: ignorar números negativos, saltar valores vacíos).

-- EXPLICA EL ERROR LOGICO MAS COMUN AL USAR WHILE Y COMO EVITARLO

Error lógico más común: NO actualizar la variable que controla el while
La mayoría de errores con while suceden porque:
La variable que usa la condición no cambia dentro del ciclo, o Cambia, pero de forma incorrecta,
O se actualiza fuera del ciclo, donde no tiene efecto.