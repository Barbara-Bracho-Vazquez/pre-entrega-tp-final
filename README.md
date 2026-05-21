# Autor
Bárbara Anahí Bracho Vázquez.
Comisión: 26103

# Instructor
Gustavo Ovejero.

--------------------------------------------------------------------------
--------------------------------------------------------------------------

### Sistema de Gestión Básica de Productos ###

# Descripción

Este proyecto consiste en un programa, desarrollado en Python, que permite gestionar productos mediante un menú interactivo en consola.

-El sistema permite:

* Agregar productos
* Mostrar productos registrados
* Buscar productos por nombre
* Eliminar productos
* Salir del programa

-Cada producto se almacena utilizando listas, donde cada elemento contiene:

* Nombre del producto
* Categoría
* Precio

--------------------------------------------------------------------------
--------------------------------------------------------------------------

# Funcionalidades del Sistema

## 1. Agregar producto

El sistema permite ingresar los siguientes datos:

* Nombre
* Categoría
* Precio (sin centavos)

Cada producto se almacena en una lista principal como una sub-lista.


## 2. Mostrar productos

Permite visualizar todos los productos registrados de forma ordenada y numerada.


## 3. Buscar producto

Permite buscar productos por nombre.

Si el producto existe, se muestra toda su información.

Si no existe, el sistema informa que no se encontraron resultados.


## 4. Eliminar producto

Permite eliminar productos utilizando el número de posición mostrado en la lista.


# Tecnologías Utilizadas

* Python


# Estructura General del Programa

Menú principal
│
├── agregar producto
├── mostrar productos
├── buscar producto
├── eliminar producto
└── salir

# Validaciones Implementadas

El sistema valida:

* Que el nombre no esté vacío
* Que la categoría no esté vacía
* Que el precio sea numérico
* Que la opción del menú sea válida
* Que el número de producto exista antes de eliminarlo


# Objetivo del Proyecto

Este proyecto tiene como objetivo practicar conceptos fundamentales de programación en Python, incluyendo:

* Manejo de listas
* Estructuras repetitivas
* Condicionales
* Funciones
* Validación de datos
* Entrada y salida por consola

--------------------------------------------------------------------------
--------------------------------------------------------------------------

# Ejecución del programa (desde Terminal en Visual Studio Code)

  > Python productos.py



