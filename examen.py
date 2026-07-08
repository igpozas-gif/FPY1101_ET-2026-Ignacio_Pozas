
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
        if 6 < eleccion < 1:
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
            print ("total de pergaminos para la escuela '{escuela}', stock de pergaminos totales para la escuela {stock}")



while True:
    mostrar_menu()
