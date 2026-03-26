# Definimos funciones para el manejo de inventario
def guardar_csv(inventario, ruta, incluir_header=True):
    # Verificamos si hay elementos en el inventario antes de guardar
    if not inventario:
        print("El inventario está vacío")
        return
    
    try:
        # Abrimos el archivo en modo escritura ('w')
        with open(ruta, 'w') as archivo:

            # Escribir encabezado si se solicita
            if incluir_header:
                archivo.write("nombre,precio,cantidad\n")

            # Iteramos sobre cada producto y lo guardamos en formato CSV
            for producto in inventario:
                linea = f"{producto['nombre']},{producto['precio']},{producto['cantidad']}\n"
                archivo.write(linea)
        
        print(f"Inventario guardado en: {ruta}")

    except Exception as e:
        print(f"error al guardar el archivo: {e}")

def cargar_csv(ruta, inventario):
    productos_cargados = []
    errores = 0

    try:
        # Abrimos el archivo en modo lectura ('r') y leemos todas las líneas
        with open(ruta, 'r') as archivo:
            lineas = archivo.readlines()

    except FileNotFoundError:
        print("El archivo no existe.")
        return inventario
    except UnicodeDecodeError:
        print("Error de codificación del archivo.")
        return inventario
    except Exception as e:
        print(f"Error inesperado: {e}")
        return inventario

    # Verificamos si el archivo está vacío
    if not lineas:
        print("El archivo está vacío.")
        return inventario

    # Validamos que el encabezado sea el correcto
    encabezado = lineas[0].strip()
    if encabezado != "nombre,precio,cantidad":
        print("Encabezado inválido.")
        return inventario

    # Iteramos sobre las líneas del archivo, omitiendo el encabezado (índice 0)
    for i in range(1, len(lineas)):
        linea = lineas[i]
        partes = linea.strip().split(',') # Separamos los valores por comas

        # Verificamos que contenga exactamente 3 campos (nombre, precio, cantidad)
        if len(partes) != 3:
            errores += 1
            continue

        nombre, precio, cantidad = partes

        try:
            # Convertimos precio a decimal y cantidad a entero
            precio = float(precio)
            cantidad = int(cantidad)

            # Validamos que no sean valores negativos
            if precio < 0 or cantidad < 0:
                raise ValueError

            # Si todo está correcto, almacenamos el producto en la lista temporal
            productos_cargados.append({
                "nombre": nombre,
                "precio": precio,
                "cantidad": cantidad
            })

        except ValueError:
            # Capturamos errores si los valores no son números válidos o son negativos
            errores += 1

    # Preguntamos al usuario qué acción desea realizar con los nuevos datos
    opcion = input("¿Sobrescribir inventario actual? (S/N): ").strip().upper()

    if opcion == "S":
        # Opción 'S': Reemplazamos todo el inventario por el nuevo
        inventario_final = productos_cargados
        print(f"{errores} filas inválidas omitidas")
        print(f"Productos cargados: {len(productos_cargados)}")
        print(f"Acción realizada: reemplazo")

        return inventario_final
        
    elif opcion == "N":
        # Opción 'N': Fusionamos el inventario actual con el nuevo
        # Convertimos el inventario actual a un diccionario para búsqueda rápida por nombre
        inventario_dict = {p["nombre"]: p for p in inventario}

        for producto in productos_cargados:
            nombre = producto["nombre"]

            if nombre in inventario_dict:
                # Si el producto ya existe, sumamos la cantidad y actualizamos el precio
                inventario_dict[nombre]["cantidad"] += producto["cantidad"]
                inventario_dict[nombre]["precio"] = producto["precio"]
            else:
                # Si es un producto nuevo, lo agregamos al diccionario
                inventario_dict[nombre] = producto

        # Convertimos nuevamente el diccionario a lista para retornar
        inventario_final = list(inventario_dict.values())
        print(f"{errores} filas inválidas omitidas")
        print(f"Productos cargados: {len(productos_cargados)}")
        print(f"Acción realizada: fusión")

        return inventario_final
    
    else: 
        print("Opción Invalida")
        # Si la opción es inválida, devolvemos el inventario original sin cambios
        return inventario
