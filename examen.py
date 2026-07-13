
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
