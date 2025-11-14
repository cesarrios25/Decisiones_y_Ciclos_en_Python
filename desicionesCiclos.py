# EJERCICIO 1
# Solicita la edad y el nivel educativo de una persona. clasifica su etapa segun las siguientes reglas:
# Menor de 6 años → Infante
# Entre 6 y 17 años y estudia → Estudiante escolar
# Entre 18 y 25 años y estudia → Universitario
# Mayor de 25 años y trabaja → Adulto activo
# Mayor de 60 años y no trabaja → Adulto mayor jubilado
# En cualquier otro caso → No determinado
# Valida que la edad sea coherente y utiliza condiciones encadenadas con operadores lógicos.

while True:
    
    edad = input("Ingrese su edad: ")
    
# Se valida que el valor ingresado sea correcto y no un numero negativo o un caracter especial etc.
    if not edad.isdigit():
        print("Ingresa un valor correcto")
        continue
    edad= int(edad)
        
    if edad < 6:
        print("Eres un infante\n")
        continue
    
    if edad > 115:
        print("Ingrese una edad correcta")
        continue
     
    opcion = input("\033[32mFuera de tener esta edad haces alguna de estas opciones? estudio / trabajo / no / ninguno / no trabajo \033[0m").lower()
    
    
    if edad >= 6 and edad <= 17 and opcion == "estudio":
        print("\033[33mEres estudiante escolar\033[0m\n")
    elif edad >= 6 and edad <= 17 and opcion == "trabajo":
        print("\033[33mNo deberias estar trabajando, te llegara policia de infancia y adolescencia \033[0m\n")
    elif edad >= 6 and edad <= 17 and (opcion == "no" or opcion == "ninguno" or opcion == "no trabajo"):
        print("\033[33mSupongo que tienes alguna discapacidad que te impide estudiar, o no tienes los recursos para empezar, se te agendara una visita por parte de la alcaldia y evaluaremos tu caso.\033[0m\n")
    
    elif edad >= 18 and edad <= 25 and opcion == "estudio": 
        print("\033[33mEres un estudiante universitario\033[0m\n") 
    elif edad >= 18 and edad <= 25 and opcion == "trabajo":
        print("\033[33mMuy bueno que trabajes, pero deberias aprovechar e ingresar a la universidad\033[0m\n") 
    elif edad >= 18 and edad <= 25 and (opcion == "no" or opcion == "no trabajo" or opcion == "ninguno"):
        print("\033[33mRealmente eres un vago\033[0m\n")
    
    elif edad > 25 and edad < 60 and opcion == "trabajo": 
        print("\033[33mEres un adulto activo\033[0m\n") 
    elif edad > 25 and edad < 60 and (opcion == "no" or opcion == "ninguno" or opcion == "no trabajo"):
        print("\033[33mDeberias ponerte a hacer algo productivo\033[0m\n")
        
    elif edad > 60 and (opcion == "no trabajo" or opcion == "no" or opcion == "ninguno"): 
        print("\033[33mEres un adulto mayor jubilado\033[0m\n") 
    elif edad > 60 and opcion == "trabajo":
        print("\033[33mMuy duro que trabajes a esta edad, pero animo que ya casi te puedes jubilar\033[0m\n")

# ------------------------ // ---------------------------------- // --------------------------------
    
# EJERCICIO 2
# Participante elegible
# Solicita la edad, si tiene licencia de conducción y si posee vehículo propio. 
# Determina si la persona puede participar en una competencia, aplicando las siguientes condiciones:
# Edad mínima de 18 años.
# Licencia vigente.
# Vehículo propio o préstamo autorizado.
# Evalúa con combinaciones de and y or para determinar si es Apto o No apto.

while True:

    edad = input("\033[32mingrese la edad: \033[0m")
    
    if not edad.isdigit():
        print("Ingresa un valor correcto")
        continue
    edad= int(edad)

    licencia = input("\033[32mTienes licencia vigente? 'si' 'no': \033[0m")
    vehiculo = input("\033[32mTienes vehiculo 'propio' o 'arrendado' \033[0m")
        
    if edad >= 18 and licencia == 'si' and (vehiculo == 'propio' or vehiculo == 'arrendado'):
        print("\033[33mBienvenido, Puedes participar\033[0m\n")
        break
    else:
        print("\033[31mNo puedes participar\033[0m\n")

# ------------------------ // ---------------------------------- // --------------------------------

# EJERCICIO 3
# Control de acceso

# Pide un nombre de usuario y un código numérico. 
# Permite el ingreso solo si el usuario no está en la lista restringida y su código # cumple al menos una de las siguientes condiciones:
# Es múltiplo de 2.
# Termina en 7.
# Debe mostrar un mensaje distinto según el motivo del rechazo. 
# Elabora un diagrama de flujo que represente la decisión principal.


while True:
    listaRestringida = "carlos"
    
    nombre = input("Ingrese un nombre: ")
    
    while True:
        codigo = input("ingrese un codigo numerico: ")
        
        if not codigo.isdigit():
            print("Ingresa un valor correcto")
            continue
        codigo = int(codigo)

        if nombre != listaRestringida and (codigo % 2 == 0 or codigo % 10 == 7):
            print(f"Bienvenido {nombre} \n")
        else:
            print(f"{nombre} lo sentimos, por motivos de seguridad no puedes ingresar, tu codigo '{codigo}' o tu nombre '{nombre}' tienen la prohibicion de dejarte ingresar")
        break
            
    print(codigo)
    print(listaRestringida)

# ------------------------ // ---------------------------------- // --------------------------------

# EJERCICIO 4
# Registro de asistentes

# Crea un ciclo que solicite nombres hasta que se escriba “FIN”. Al finalizar, muestra:

# El total de nombres ingresados.
# Si hay nombres repetidos.
# # El programa debe ignorar entradas vacías y evitar usar TRY/EXCEPTION pero buscar alternativas para validaciones.

totalNombres = 0
nombres = []
nombresRepetidos = []

while True:
    
    nombre = input("Ingrese un nombre o escribe 'FIN' para cerrar el programa: ").lower()
    

    if not nombre.isalpha():
        print("Ingresa un texto correcto")
        continue
    nombre = str(nombre)
    
    if nombre == 'fin':
        print("Programa cerrado")
        break
    
    nombres.append(nombre)
    totalNombres += 1
    
    nombresRepetidos = []

    for n in nombres:
        if nombres.count(n) > 1 and n not in nombresRepetidos:
            nombresRepetidos.append(n)

print(f"El total de nombres ingresados es: {totalNombres}")
print(f"Los nombres repetidos son: {', '.join(nombresRepetidos)}")

# ------------------------ // ---------------------------------- // --------------------------------


# EJERCICIO 5
# Intentos limitados

# Simula un inicio de sesión con usuario y contraseña predefinidos. 
# Permite hasta tres intentos. Si ambos campos están vacíos, el intento no cuenta. 
# Finaliza al alcanzar el máximo o lograr acceso exitoso. 
# Evalúa cada combinación con operadores lógicos y muestra el motivo del fallo. 

user = "admin123"
passw = "123"
intentos = 0

while True:
    usuario = input("\n\033[32mIngrese usuario \033[0m")
    contrasena = input("\033[32mIngrese contraseña \033[0m")

    if usuario == user and contrasena == passw:
        print("\n\033[33mDatos correctos, bienvenido\033[0m")
        break
    elif usuario != user and contrasena == passw:
        print("\n\033[31mUsuario no valido, contraseña correcta\033[0m")
        intentos += 1   
    elif contrasena != passw and usuario == user:
        print("\n\033[31mContrasena incorrecta, usuario correcto\033[0m")
        intentos += 1
    else:
        print("\n\033[31mUsuario inexistente\033[0m")
        intentos += 1
        continue

    if intentos >= 3:
        print("\n\033[31mLo sentimos, has excedido el numero de intentos\033[0m\n")
        break

# ------------------------ // ---------------------------------- // --------------------------------

# EJERCICIO 6
# Análisis numérico

# Solicita tres números enteros y determina:
# Si los tres son positivos.
# Si al menos uno es negativo.
# Si exactamente uno es cero.
# Debe analizar todas las combinaciones mediante condiciones encadenadas.

while True:
    
    numero1 = input("Digita primer número: ")
    if not numero1.lstrip("-").isdigit():
        print("\033[31mIngresa un número válido\033[0m")
        continue
    numero1 = int(numero1)
    
    numero2 = input("Digita segundo número: ")
    if not numero2.lstrip("-").isdigit():
        print("\033[31mIngresa un número válido\033[0m")
        continue
    numero2 = int(numero2)
    
    numero3 = input("Digita tercer número: ")
    if not numero3.lstrip("-").isdigit():
        print("\033[31mIngresa un número válido\033[0m")
        continue
    numero3 = int(numero3)

    numeros_positivos = 0
    numeros_negativos = 0
    ceros = 0

    for numeros in [numero1, numero2, numero3]:
        if numeros > 0:
            numeros_positivos += 1
        elif numeros < 0:
            numeros_negativos += 1
        else:
            ceros += 1

    print(f"Numeros positivos {numeros_positivos}")
    print(f"numeros negativos {numeros_negativos}")
    print(f"ceros {ceros}")

# ------------------------ // ---------------------------------- // --------------------------------

# EJERCICIO 7
# Clasificación de cliente

# Pide el valor total de una compra y el tipo de membresía. Clasifica al cliente como:
# Premium → monto alto y membresía activa.
# Frecuente → monto medio o membresía temporal.
# Regular → cualquier otro caso.
# Si el monto es inválido, muestra un mensaje de error.

while True:
    
    valorCompra = input("Ingrese el total de la compra: ")

    if not valorCompra.isdigit():
        print("Ingrese un valor correcto")
        continue
    valorCompra = int(valorCompra)
    
    tipoMembresia = input("Ingrese su tipo de membresia: premium / frecuente / regular ")
    
    if tipoMembresia == 'premium' and valorCompra >= 50000:
        print("Monto alto y membresia alta")
    elif tipoMembresia == 'frecuente' and valorCompra >= 25000:
        print("Monto medio o membresia temporal")
    else:
        print("regular, membresia sin beneficios")
    
    desicion = input("Presiona s para salir o d para continuar")
    
    if desicion == 'd':
        print("Sigue comprando")
        continue
    elif desicion == 's':
        print("Gracias popr tu visita")
        break
    else:
        print("Error ingresa un valor correcto")


# ------------------------ // ---------------------------------- // --------------------------------  

# EJERCICIO 8
# Encuesta de preferencias

# Solicita edad y respuesta a la pregunta: “¿Te gusta programar?” (sí/no). 
# El programa debe repetirse mientras la edad ingresada sea mayor a cero. 
# Al finalizar, muestra cuántas respuestas fueron afirmativas y cuántas negativas. Controla respuestas vacías o incorrectas dentro del ciclo. 

afirmativas = 0
negativas = 0

while True:
    
    edad = input("Ingresa tu edad: ")
    if not edad.isdigit():
        print("Ingrese un valor correcto")
        continue
    edad = int(edad)
    
    if edad == 0:
        print("Programa terminado")
        break

    pregunta = input("Te gusta programar? si / no ")
    
    if pregunta != 'si' and pregunta != 'no':
        print("eror")
    elif pregunta == 'si':
        afirmativas += 1
    else:
        negativas += 1

print(f"total Respuestas afirmativas: {afirmativas}")
print(f"total Respuestas negativas: {negativas}")

# ------------------------ // ---------------------------------- // -------------------------------- 

# EJERCICIO 9
# Investigación sobre bucles

# Crea un archivo llamado investigacion_bucles.md donde respondas:

# Diferencias entre un bucle controlado por contador y un bucle controlado por condición.
# Ejemplos cotidianos que representen el uso de cada tipo de bucle.
# Cuándo es más apropiado usar while en lugar de for.
# Qué es un bucle infinito, cómo prevenirlo y cómo detectarlo durante la ejecución.
# Qué función cumplen las sentencias break y continue dentro de un ciclo.
# Explica el error lógico más común al usar while y cómo evitarlo.
# El archivo debe incluir títulos, subtítulos y ejemplos descriptivos en formato Markdown.

# ------------------------ // ---------------------------------- // -------------------------------- 

# EJERCICIO 10
# Panel de control doméstico

# Desarrolla un sistema por consola que simule el control de una vivienda:
# Menú con opciones para encender luces, activar calefacción, ver estado o salir.
# Las luces solo pueden encenderse si es de noche.
# La calefacción solo puede activarse si la temperatura es menor a 18 °C y las luces están encendidas.
# El sistema debe conservar el estado entre acciones y validar combinaciones imposibles.
# Incluye un diagrama de flujo que muestre la lógica de las condiciones principales.

temperatura = 17
luces = 'si'
noche = 'si'

while True:
    
    print("\n--- PANEL DE CONTROL --- ")
    print("1.Encender luces")
    print("2.Activar calefaccion")
    print("3.Estado de la vivienda")
    print("4.Salir")

    opcion = input("\nElije una opcion a ejecutar: ")

    if opcion == '1':
        opcion2 = input("\nDeseas encender las luces? si / no ")
        if opcion2 == 'si' and noche == "no":
            print("Luces encendidas")
        else:
            print("No puedes encender las luces mientras sea de dia")

    if opcion == '2':
        opcion3 = input("\nDeseas encender la calefaccion? si / no ")
        if opcion3 == 'si' and temperatura <= temperatura and luces == luces:
            print("Calefaccion encendida")
        elif opcion3 == 'si' and temperatura >= temperatura and luces != luces:
            print("No puedes encender la calefaccion, enciende las luces o espera a que la temperatura baje")
        elif opcion3 == 'no':
            print("Cerrando programa...")
    
    if opcion == '3':
        print("\n--- ESTADO ACTUAL ---")
        print(f"Temperatura: {temperatura}°C")
        print(f"Es de noche: {noche}")
        print(f"Luces encendidas: {luces}")
        print(f"Calefacción encendida: {opcion3}")
    
    
    if opcion == '4':
        print("Cerrando programa...")
        break
    else:
        print("Ingresa una opcion valida")
