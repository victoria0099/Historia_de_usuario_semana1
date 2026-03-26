# Función para mostrar el menú principal con las opciones disponibles
def menu():
    # Imprime un texto multilínea con las opciones numeradas
    print("""\nMENU
1. Agregar producto
2. Mostrar inventario
3. Buscar producto
4. Actualizar producto
5. Eliminar producto
6. Calcular estadísticas
7. Guardar CSV
8. Cargar CSV
9. Salir""")

# Función para agregar un nuevo producto a la lista del inventario
def agregar_producto(inventario):
    # Pedimos al usuario el nombre del producto
    product_name = input("\nIngrese el nombre del producto: ")
    
    # Usamos una bandera (flag) para mantenernos en el bucle hasta que los datos sean válidos
    flag = True
    while flag:
        try:
            # Pedimos el precio (decimal) y la cantidad (entero)
            price = float(input("Ingrese el precio: "))
            quantity = int(input("Ingrese la cantidad: "))
            
            # Validamos que ambos sean números positivos
            if price > 0 and quantity > 0:
                # Si son válidos, agregamos un diccionario con los datos al inventario
                inventario.append({"nombre": product_name, "precio": price, "cantidad": quantity})
                print("Producto agregado exitosamente!")
                flag = False # Cambiamos la bandera para salir del bucle
            else:
                print("El precio y la cantidad deben ser mayores a 0.")
        except ValueError:
            # Si el usuario ingresa letras en lugar de números, se atrapa el error
            print("Por favor, ingrese un número válido.")

# Función para mostrar todos los productos registrados en el inventario
def mostrar_inventario(inventario):
    # Si la lista está vacía, mostramos un mensaje descriptivo
    if not inventario:
        print("El inventario está vacío.")

    print("=" * 60) # Imprime una línea separadora visual de 60 caracteres
    print("Inventario actual:")
    
    # Iteramos sobre cada producto en la lista 'inventario' e imprimimos sus detalles
    for producto in inventario:
        print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")
    print("=" * 60)

    # Pausa la ejecución hasta que el usuario presione Enter, para poder leer con calma
    continuar = input("\nPresione 'Enter' para continuar")

# Expresión lambda (función anónima) que calcula el costo total (subtotal) de un tipo de producto
calcular_subtotal = lambda p: p["precio"] * p["cantidad"]

# Función para extraer y mostrar estadísticas generales de todos los productos
def calcular_estadisticas(inventario):
    # Verificamos que haya productos registrados
    if not inventario:
        print("No hay productos para calcular estadísticas.")
    else:
        # Sumamos las cantidades de todos los productos
        unidades_totales = sum(producto['cantidad'] for producto in inventario)
        
        # Calculamos el valor monetario global del inventario usando la lambda 'calcular_subtotal'
        valor_total = sum(calcular_subtotal(producto) for producto in inventario)
        
        # Encontramos el producto con el precio más alto
        producto_mas_caro = max(inventario, key=lambda p: p['precio'])
        
        # Encontramos el producto que tiene mayor cantidad acumulada
        producto_mayor_stock = max(inventario, key=lambda p: p['cantidad'])
        
        # Mostramos las estadísticas de forma visual y ordenada
        print("\n" + "=" * 70)
        print(" " * 20 + "ESTADISTICAS DEL INVENTARIO")
        print("=" * 70)
        
        print(f"\nRESUMEN GENERAL:")
        print(f"Unidades totales en inventario: {unidades_totales} unidades")
        print(f"Valor total del inventario: ${valor_total:.2f}") # '.2f' muestra 2 decimales
        
        print(f"\nPRODUCTO MAS CARO:")
        print(f"Nombre: {producto_mas_caro['nombre']}")
        print(f"Precio: ${producto_mas_caro['precio']:.2f}")
        print(f"Cantidad disponible: {producto_mas_caro['cantidad']} unidades")
        
        print(f"\nPRODUCTO CON MAYOR STOCK:")
        print(f"Nombre: {producto_mayor_stock['nombre']}")
        print(f"Cantidad: {producto_mayor_stock['cantidad']} unidades")
        print(f"Precio unitario: ${producto_mayor_stock['precio']:.2f}")
        print(f"Subtotal: ${calcular_subtotal(producto_mayor_stock):.2f}")
        
        # Detallamos el subtotal de cada producto individual en el inventario
        print(f"\nSUBTOTAL POR PRODUCTO:")
        for producto in inventario:
            subtotal = calcular_subtotal(producto)
            print(f"{producto['nombre']}: {producto['cantidad']} x ${producto['precio']:.2f} = ${subtotal:.2f}")
        
        print("\n" + "=" * 70)

# Función que busca coincidencia(s) en el nombre de un producto dentro de la lista
def buscar_producto(inventario):
    if not inventario:
        print("El inventario está vacío.")
    else:
        nombre_busqueda = input("\nIngrese el nombre del producto a buscar: ")
        
        # Creamos una lista con todos los productos cuyo nombre contenga la palabra de búsqueda (ignora mayúsculas/minúsculas)
        productos_encontrados = [p for p in inventario if nombre_busqueda.lower() in p['nombre'].lower()]
        
        # Si la lista no está vacía, mostramos los que coincidieron
        if productos_encontrados:
            print("\nProductos encontrados:")
            for producto in productos_encontrados:
                print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")
        else:
            print(f"No se encontró ningún producto con el nombre '{nombre_busqueda}'.")

# Función para modificar precio, cantidad o ambos de un producto existente
def actualizar_producto(inventario):
    if not inventario:
        print("El inventario está vacío.")
    else:
        nombre_actualizar = input("\nIngrese el nombre del producto a actualizar: ")
        producto_encontrado = None # Inicializamos la variable vacía por si no encontramos nada
        
        # Un bucle normal para buscar el 'primer' producto que responda a este nombre exactamente
        for producto in inventario:
            if producto['nombre'].lower() == nombre_actualizar.lower():
                producto_encontrado = producto
                break # Rompe el ciclo ya que ya encontramos el producto
        
        # Verificamos si logramos encontrar el producto solicitado
        if producto_encontrado:
            print(f"\nProducto actual: {producto_encontrado['nombre']} | Precio: {producto_encontrado['precio']} | Cantidad: {producto_encontrado['cantidad']}")
            
            # Mostramos un submenú para elegir qué campo se va a modificar
            print("Seleccione qué desea actualizar:")
            print("1. Precio")
            print("2. Cantidad")
            print("3. Ambos")
            
            opcion = input("Escoja una opción (1-3): ")
            
            try:
                # Evaluamos qué parte del diccionario editar basados en la opción
                if opcion == "1":
                    nuevo_precio = float(input("Ingrese el nuevo precio: "))
                    if nuevo_precio > 0:
                        producto_encontrado['precio'] = nuevo_precio # Actualiza el precio directamente en el diccionario de la lista original
                        print("Precio actualizado exitosamente!")
                    else:
                        print("El precio debe ser mayor a 0.")
                
                elif opcion == "2":
                    nueva_cantidad = int(input("Ingrese la nueva cantidad: "))
                    if nueva_cantidad > 0:
                        producto_encontrado['cantidad'] = nueva_cantidad
                        print("Cantidad actualizada exitosamente!")
                    else:
                        print("La cantidad debe ser mayor a 0.")
                        
                elif opcion == "3":
                    nuevo_precio = float(input("Ingrese el nuevo precio: "))
                    nueva_cantidad = int(input("Ingrese la nueva cantidad: "))
                    if nuevo_precio > 0 and nueva_cantidad > 0:
                        producto_encontrado['precio'] = nuevo_precio
                        producto_encontrado['cantidad'] = nueva_cantidad
                        print("Producto actualizado exitosamente!")
                    else:
                        print("El precio y la cantidad deben ser mayores a 0.")
                else:
                    print("Opción inválida.")
            except ValueError:
                # Se atrapa nuevamente si el usuario no digita números donde se espera
                print("Por favor, ingrese un número válido.")
        else:
            print(f"No se encontró un producto llamado '{nombre_actualizar}'.")

# Función para sacar (borrar) un producto entero de la lista de inventario
def eliminar_producto(inventario):
    if not inventario:
        print("El inventario está vacío.")
    else:
        nombre_eliminar = input("\nIngrese el nombre del producto a eliminar: ")
        producto_encontrado = None
        indice = -1 # Guarda la posición del elemento en la lista. Se usa -1 por defecto como indicativo de 'no hallado'.
        
        # Enumerate te da tanto el producto como su posición (i) en la lista, lo cual es útil para usar pop() después
        for i, producto in enumerate(inventario):
            if producto['nombre'].lower() == nombre_eliminar.lower():
                producto_encontrado = producto
                indice = i
                break
        
        # Corroboramos si el ítem a borrar existe
        if producto_encontrado:
            # Pedimos doble confirmación al usuario antes de proceder a borrar
            confirmacion = input(f"¿Desea eliminar '{producto_encontrado['nombre']}'? (s/n): ")
            if confirmacion.lower() == 's':
                inventario.pop(indice) # Con inventario.pop(...) se remueve de la lista pasándole la posición
                print("Producto eliminado exitosamente!")
            else:
                print("Operación cancelada.")
        else:
            print(f"No se encontró un producto llamado '{nombre_eliminar}'.")

