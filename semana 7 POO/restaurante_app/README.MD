# restaurante_app - Sistema de Gestión de Restaurante

## Información del estudiante

**Nombre completo del estudiante:** Emyli Moran Cruz

**Asignatura:** Programación Orientada a Objetos

**Semana:** 7

**Proyecto:** Sistema de gestión de restaurante desarrollado en Python aplicando Programación Orientada a Objetos.

---

# Descripción del sistema

El proyecto **restaurante_app** consiste en un sistema básico de gestión de un restaurante desarrollado en Python utilizando Programación Orientada a Objetos.

El sistema permite registrar, listar y buscar productos y clientes mediante un menú interactivo ejecutado desde consola. Los datos ingresados por el usuario son utilizados para crear objetos dinámicamente, los cuales posteriormente son almacenados y administrados mediante una clase de servicio.

Este proyecto aplica conceptos fundamentales de Programación Orientada a Objetos como constructores, encapsulación mediante propiedades, decoradores, clases de datos y una arquitectura modular organizada por capas.

---

# Objetivo del proyecto

El objetivo principal del proyecto es desarrollar una aplicación modular que permita comprender cómo los datos ingresados por consola pueden transformarse en objetos, cómo dichos objetos pueden almacenarse dentro de una clase de servicio y cómo posteriormente pueden ser consultados mediante diferentes métodos.

El flujo principal del sistema es:

    Datos ingresados mediante input()
                ↓
    Creación del objeto mediante constructor
                ↓
    Registro del objeto en la clase Restaurante
                ↓
    Listado o búsqueda de información

---

# Estructura del proyecto

El proyecto está organizado mediante una arquitectura modular que separa las clases de modelos y la lógica de servicios.

    restaurante_app/
    │
    ├── modelos/
    │   ├── __init__.py
    │   ├── producto.py
    │   └── cliente.py
    │
    ├── servicios/
    │   ├── __init__.py
    │   └── restaurante.py
    │
    └── main.py

---

# Descripción de los archivos del proyecto

## modelos/producto.py

Este archivo contiene la clase **Producto**, encargada de representar los productos disponibles dentro del restaurante.

La clase Producto utiliza un constructor tradicional `__init__()` para crear objetos a partir de los datos ingresados por el usuario mediante el menú interactivo.

Los atributos principales de la clase son:

- Nombre del producto.
- Categoría.
- Precio.
- Disponibilidad.

La clase Producto implementa encapsulación mediante el uso de los decoradores `@property` y `@setter`.

El decorador `@property` permite acceder a los atributos del objeto de manera controlada, evitando modificaciones incorrectas desde fuera de la clase.

El decorador `@setter` permite modificar los valores de los atributos aplicando validaciones básicas.

Las validaciones implementadas son:

- El nombre del producto no puede estar vacío.
- La categoría del producto no puede estar vacía.
- El precio debe ser mayor que cero.

Además, la clase Producto incluye el método `mostrar_informacion()`, encargado de mostrar los datos del producto de una manera clara y organizada.

---

## modelos/cliente.py

Este archivo contiene la clase **Cliente**, encargada de representar a los clientes registrados en el sistema.

La clase Cliente está implementada utilizando el decorador `@dataclass`.

El uso de `@dataclass` permite simplificar la creación de clases destinadas al almacenamiento de información, reduciendo código repetitivo y facilitando la creación de objetos.

Los atributos principales del cliente son:

- Nombre.
- Correo electrónico.
- Identificador del cliente.

---

## servicios/restaurante.py

Este archivo contiene la clase **Restaurante**, encargada de administrar la información registrada dentro del sistema.

La clase Restaurante funciona como una clase de servicio que mantiene las listas donde se almacenan los objetos creados.

Administra:

- Lista de productos.
- Lista de clientes.

Sus métodos principales permiten:

### Productos

- Registrar productos.
- Listar productos.
- Buscar productos.

### Clientes

- Registrar clientes.
- Listar clientes.
- Buscar clientes.

La clase Restaurante permite separar la lógica de administración de datos del resto del programa, logrando una estructura más organizada y fácil de mantener.

---

## main.py

El archivo `main.py` es el punto principal de ejecución del programa.

Desde este archivo se muestra un menú interactivo en consola donde el usuario puede ingresar información, crear objetos y utilizar las funciones del sistema.

El menú contiene las siguientes opciones:

    1. Registrar producto
    2. Listar productos
    3. Buscar producto
    4. Registrar cliente
    5. Listar clientes
    6. Buscar cliente
    7. Salir

Cada opción del menú llama a una función o método específico y el sistema permanece ejecutándose hasta que el usuario seleccione la opción de salir.

---

# Creación dinámica de objetos

Una característica importante del proyecto es que los objetos no se encuentran creados directamente dentro del código.

Los objetos Producto y Cliente se crean utilizando los datos ingresados por el usuario mediante la función `input()`.

El proceso funciona de la siguiente manera:

    Usuario ingresa información
              ↓
    Se ejecuta el constructor de la clase
              ↓
    Se crea el objeto Producto o Cliente
              ↓
    El objeto se almacena en Restaurante
              ↓
    Puede ser listado o buscado dentro del sistema

Este proceso permite que el sistema sea dinámico y pueda trabajar con diferentes datos en cada ejecución.

---

# Tecnologías utilizadas

- **Lenguaje:** Python 3.
- **Paradigma:** Programación Orientada a Objetos.
- **Arquitectura:** Modular por capas.
- **Ejecución:** Consola.

---

# Conceptos de Programación Orientada a Objetos aplicados

Durante el desarrollo del proyecto se aplicaron los siguientes conceptos:

- Clases y objetos.
- Constructores.
- Encapsulación.
- Decoradores.
- Uso de `@property`.
- Uso de `@setter`.
- Uso de `@dataclass`.
- Separación de responsabilidades.
- Organización modular del código.

---

# Reflexión final

La creación de objetos a partir de datos ingresados por el usuario permite desarrollar aplicaciones más dinámicas y cercanas a situaciones reales, ya que la información no depende de valores escritos directamente dentro del código.

El uso de constructores permite crear objetos de manera organizada, mientras que la encapsulación mediante propiedades y setters ayuda a controlar el acceso y modificación de los datos.

La separación del proyecto en diferentes módulos mejora la organización, facilita el mantenimiento del código y permite aplicar correctamente los principios de Programación Orientada a Objetos en el desarrollo de software.

---

# Ejecución del proyecto

Para ejecutar el sistema se deben seguir los siguientes pasos:

1. Abrir una terminal dentro de la carpeta del proyecto.

2. Ejecutar el archivo principal:

    python main.py

3. Utilizar el menú interactivo mostrado en consola.

---

# Autor

Emyli Moran