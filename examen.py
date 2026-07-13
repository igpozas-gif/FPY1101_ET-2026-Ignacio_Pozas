
hechizos = {
 'H001': ['Llamarada Solar', 'elemental', 5, 'C', False, 'Ignus el Ardiente'],
 'H002': ['Escudo de Escarcha', 'elemental', 3, 'C', False, 'Dama Fenwick'],
 'H003': ['Rayo Astral', 'arcana', 7, 'R', False, 'Magíster Orin'],
 'H004': ['Cadena de Almas', 'oscura', 9, 'L', True, 'El Innombrable'],
 'H005': ['Portal Menor', 'arcana', 4, 'R', False, 'Selene Valdour'],
 'H006': ['Toque Vampírico', 'oscura', 6, 'R', True, 'Mordath'],
}

reservas = {
 'H001': [120, 8],
 'H002': [90, 0],
 'H003': [340, 3],
 'H004': [999, 2],
 'H005': [210, 5],
 'H006': [450, 4],
}

def mostrar_menu():
    print ('''
========= GRIMORIO ASTRALIS =========
1. Pergaminos por escuela de magia
2. Búsqueda de hechizos por rango de precio
3. Actualizar precio de hechizo
4. Agregar hechizo
5. Eliminar hechizo
6. Salir
=====================================
''')
    try:
        eleccion = int(input("Ingrese su opción del menú: "))
        if 0 < eleccion < 7:
            return eleccion
        print ("Ingrese una opción válida del menú")
        return -1
    except ValueError:
        print ("La opción debe ser un número del menú")

def pergaminos_escuela(escuela, hechizos, reservas):
    print (f"pergaminos disponibles para la escuela de magia '{escuela}':")
    contador_pergaminos_escuela = 0
    for codigo, datos in hechizos.items():
        if datos [1].lower() == escuela.lower():
            contador_pergaminos_escuela += reservas[codigo][1]
    print (f"total de pergaminos para la escuela '{escuela}', stock de pergaminos totales para la escuela {contador_pergaminos_escuela}")

def busqueda_precio(precio_min, precio_max , hechizos, reservas):
    hechizos_en_rango = []
    for codigo, datos in hechizos.items():
        precio, stock = reservas[codigo]
        if precio_min <= precio <= precio_max and stock > 0:
            hechizos_en_rango.append(f"{datos[0]}--{codigo}")
    
    if hechizos_en_rango:
        hechizos_en_rango.sort()
        print ("Hechizos disponibles en ese rango de precios: ")
        for hechizo in hechizos_en_rango:
            print (f"{hechizo}")

def buscar_codigo(codigo_hechizo_buscar):
    return codigo_hechizo_buscar.upper() in reservas

def actualizar_precio(codigo, precio_a_asignar, reservas):
    if buscar_codigo(codigo):
        reservas [codigo] = [precio_a_asignar , reservas[codigo][1]]
        return True
    return False

def valida_codigo(codigo):
    if buscar_codigo(codigo):
        print ("Ese código de hechizo ya existe")
    else:
        if not valida_nombre(codigo):
            print ("El código no debe estar vacío ni ser solo espacios en blanco")
        else:
            return True
    return False

def valida_nombre(nombre):
    if len(nombre) < 0 or nombre.strip() == "":
        return False
    return True

def valida_escuela(escuela_hechizo):
    return escuela_hechizo.lower() in ["elemental" ,"arcana" , "oscura"]
        

def valida_enteros_mayores(numero):
    try:
        numero = int(numero) 
        return numero > 0
    except ValueError:
        return False


def valida_rareza_hechizo(rareza_hechizo):
    return rareza_hechizo.upper() in ["C" , "R" , "L"] 

    
def valida_es_prohibido(es_prohibido):
    return es_prohibido.lower() in ["s","n"]

def valida_enteros_iguales (stock):
    try:
        if not int(stock) or int(stock) < 0:
            print ("Ingrese un valor entero mayor que 0")
        else:
            return True
    except ValueError:
        print ("Ingrese números válidos")

def agregar_hechizos(codigo, nombre, escuela, poder, rareza, es_prohibido, creador, precio, stock, hechizos, reservas):
    if buscar_codigo(codigo):
        return False
    hechizos[codigo] = [nombre, escuela, poder, rareza, es_prohibido, creador]
    reservas[codigo] = [precio,stock]
    return True

def eliminar_hechizo(hechizo_eliminar, hechizos, reservas):
    if buscar_codigo(hechizo_eliminar):
        del hechizos [hechizo_eliminar]
        del reservas [hechizo_eliminar]
        return True
    return False

while True:

    eleccion = mostrar_menu()
    if eleccion == 1:
        escuela = input("ingrese la escuela para conocer los pergaminos disponibles")
        pergaminos_escuela(escuela, hechizos, reservas)
    
    elif eleccion == 2:
        while True:
            try:
                precio_min = int(input("Ingrese el precio mínimo del hechizo que desea buscar"))
                precio_max = int(input("Ingrese el precio máximo del hechizo que desea buscar"))
                if precio_min < 0 or precio_max < 0 or precio_max < precio_min:
                    print ("debe ingresar valores válidos para crear un rango")
                else:
                    busqueda_precio(precio_min, precio_max,hechizos, reservas)
                    break
            except ValueError:
                print ("Ingrese valores válidos para los rangos")
    elif eleccion == 3:
        while True:
            try:
                codigo_hechizo_buscar = input("ingrese el código del hechizo que desea cambiar")
                if not codigo_hechizo_buscar:
                    print ("No existe un hechizo con ese código")
                else:
                    precio_a_asignar = int(input("Ingrese el nuevo precio del hechizo"))
                    if precio_a_asignar < 0:
                        print ("El precio a asignar debe ser un número positivo mayor a 0")
                    else:
                        if actualizar_precio(codigo_hechizo_buscar, precio_a_asignar, reservas):
                            print ("Precio actualizado exitosamente")
                        else:
                            print ("error al actualizar el precio")
                reiteracion = input("¿Desea continuar actualizando precios? (s/n)")
                if reiteracion.lower == "n":
                    break
            except ValueError:
                print ("Por favor ingrese valores válidos")
    
    elif eleccion == 4:
        codigo_hechizo_buscar = input("ingrese el código del hechizo a agregar")
        if not valida_codigo(codigo_hechizo_buscar):
            print ("Nombre inválido o ya existe")
            continue

        nombre_hechizo = input("Ingrese el nombre del hechizo que desea agregar")
        if not valida_nombre(nombre_hechizo):
            print ("Nombre inválido")
            continue

        escuela_hechizo = input("Ingrese la escuela a la que pertenece el nuevo hechizo"). lower()
        if not valida_escuela(escuela_hechizo):
            print ("Nombbre de escuela inválida, debe ser, elemental, arcana o oscura")
            continue

        poder_hechizo = input ("Ingrese el poder del hechizo")
        if not valida_enteros_mayores(poder_hechizo):
            print ("Valor de poder inválido, debe ser mayor a 0")
            continue

        rareza = input ("Ingrese la rareza del hechizo")
        if not valida_rareza_hechizo(rareza):
            print ("Nivel de rareza inválido, debe ser C, R o L")
            continue

        es_prohibido = input("Ingrese si el hechizo es prohibido (s/n): ")
        if not valida_es_prohibido(es_prohibido):
            print ("Ingrese un valor valor válido s o n ")
            continue
            

        creador = input("Ingrese el nombre del creador del hechizo")
        if not valida_nombre(creador):
            print ("Ingrese un nombre válido y no vacío")
            continue 

        precio = int(input("ingrese el valor del hezhizo"))
        if not valida_enteros_mayores(precio):
            print ("El precio debe ser un número entero mayor que 0")
            continue            

        stock = int(input("Ingrese el stock de pergaminos del hechizo"))
        if not valida_enteros_iguales (stock):
            print ("El stock debe ser un número entero")
            continue
        
        agregar_hechizos(codigo_hechizo_buscar, nombre_hechizo, escuela_hechizo, poder_hechizo, rareza, es_prohibido, creador, precio, stock, hechizos, reservas)
        print ("EL hechizo fue creado con éxito")

    elif eleccion == 5:
        hechizo_eliminar = input ("Ingrese el código del hechizo que desea eliminar")
        if not eliminar_hechizo(hechizo_eliminar, hechizos, reservas):
            print ("No se ha encontrado el hechizo para ser eliminado")
        else:
            print ("El hechizo ha sido eliminado con éxito")
    
    elif eleccion == 6:
        print ("Gracias por usar el software de Grimorios Astralis")
        exit ()