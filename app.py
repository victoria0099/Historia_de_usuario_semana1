# Importar las funciones desde el módulo servicios
from src.servicios import menu, agregar_producto, mostrar_inventario, calcular_estadisticas, buscar_producto, actualizar_producto, eliminar_producto

# from Importar funciones especificas del modulo archivos
from src.archivos import guardar_csv, cargar_csv

#import sirve para traer código de otro archivo o biblioteca para poder usarlo en tu programa
#import os en Python significa importar el módulo os, que sirve para interactuar con el sistema operativo.
import os
#os.system() en Python sirve para ejecutar comandos del sistema operativo desde tu programa.
os.system("clear") 

activo = True # Variable para controlar el bucle del menú
inventario = [] # Lista que almacena el inventario
ruta = "inventario.csv" # Ruta de archivo csv

# Verificar si el archivo CSV ya existe. Si no, el programa lo crea automáticamente con los encabezados.
if not os.path.exists(ruta):
    with open(ruta, 'w') as archivo:
        archivo.write("nombre,precio,cantidad\n")
    print(f"[*] Archivo '{ruta}' no encontrado. Se ha creado uno nuevo automáticamente.")

print("=" * 70)
print(" " * 20 + "GESTION DE INVENTARIO")
print("=" * 70)

# Bucle principal que muestra el menú y procesa las opciones hasta que el usuario elija salir
while activo:
    try:
        # Mostrar el menú y obtener la opción del usuario
        menu()
        opcion = int(input("Escoja una opción: "))
        
        # Procesar la opción elegida usando condicionales
        if opcion == 1:
            agregar_producto(inventario)
        elif opcion == 2:
            mostrar_inventario(inventario)
        elif opcion == 3:
            buscar_producto(inventario)
        elif opcion == 4:
            actualizar_producto(inventario)
        elif opcion == 5:
            eliminar_producto(inventario)
        elif opcion == 6:
            calcular_estadisticas(inventario)
        elif opcion == 7:
            guardar_csv(inventario,ruta)
        elif opcion == 8:
            inventario = cargar_csv(ruta, inventario)
        elif opcion == 9:
            activo = False  # Salir del programa
        else:
            print("Opción inválida. Por favor, elija una opción del 1 al 9.")

    except ValueError:
        print("Valor invalido.")
