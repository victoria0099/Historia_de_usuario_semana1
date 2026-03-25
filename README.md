# Sistema de Gestión de Inventario

## Descripción del Proyecto

Este proyecto es un Sistema de Gestión de Inventario desarrollado en Python** que permite administrar productos mediante un menú interactivo en la consola.

El programa permite a los usuarios agregar, visualizar, buscar, actualizar y eliminar productos del inventario.
Además, puede calcular estadísticas del inventario y guardar o cargar los datos utilizando archivos CSV.

Este proyecto fue desarrollado para practicar conceptos fundamentales de programación en Python como:

* Uso de funciones
* Listas y diccionarios
* Manejo de archivos
* Manejo de errores

---

## Funcionalidades

El sistema incluye las siguientes funcionalidades:

* Agregar nuevos productos al inventario
* Mostrar todos los productos almacenados
* Buscar productos por nombre
* Actualizar información de productos (precio o cantidad)
* Eliminar productos del inventario
* Calcular estadísticas del inventario
* Guardar el inventario en un archivo CSV
* Cargar el inventario desde un archivo CSV

---

## Tecnologías Utilizadas

* **Python 3**
* **Manejo de archivos CSV**

---

## Estructura del Proyecto

```
inventory-management/
│
├── main.py
│
├── src/
│   ├── servicios.py
│   └── archivos.py
│
├── inventario.csv
│
└── README.md
```

### Descripción de los Archivos

**main.py**

Es el archivo principal del programa.
Controla el menú interactivo y conecta las funciones que permiten gestionar el inventario.

**servicios.py**

Contiene las funciones principales del sistema como:

* Agregar productos
* Mostrar inventario
* Buscar productos
* Actualizar productos
* Eliminar productos
* Calcular estadísticas

**archivos.py**

Se encarga del manejo de archivos, incluyendo:

* Guardar el inventario en un archivo CSV
* Cargar los datos del inventario desde un archivo CSV

---

## Cómo Ejecutar el Programa

1. Descargar o clonar el repositorio
2. Abrir la carpeta del proyecto en el editor de código
3. Verificar que Python esté instalado en el sistema
4. Ejecutar el siguiente comando en la terminal:

```
python main.py
```

5. Usar el menú que aparece en la consola para gestionar el inventario.

---

## Opciones del Menú

El programa muestra las siguientes opciones:

```
1. Agregar producto
2. Mostrar inventario
3. Buscar producto
4. Actualizar producto
5. Eliminar producto
6. Calcular estadísticas
7. Guardar CSV
8. Cargar CSV
9. Salir
```

Cada opción permite realizar una acción diferente dentro del sistema de inventario.

---

## Autor

Victoria Sutachan


