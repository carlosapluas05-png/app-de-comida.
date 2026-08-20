# Sistema de Gestión para Restaurante
Es un sistema básico de administración de un restaurante desarrollado en Python utilizando Programación Orientada a Objetos.

El proyecto permite administrar productos y usuarios mediante una arquitectura modular que separa los modelos, los servicios y el punto de entrada principal del programa.

En la Semana 9 se incorporaron las principales estructuras de datos de Python: listas, tuplas, diccionarios y conjuntos. Cada estructura cumple una función específica dentro del funcionamiento del sistema.
# Datos del estudiante
Carlos Alberto Plúas Briones

# Estructura del proyecto
restaurante_app/
├── modelos/
│ ├── __init__.py
│ ├── producto.py 
│ └── usuario.py 
├──datos.py
├ └──productos.json
├── servicios/ 
│ ├── __init__.py 
│ ├── restaurante.py 
  └──archivo_servicio.py
├── main.py 
└── README.md 

# Responsabilidad de cada clase
Producto
La clase Producto representa los productos disponibles en el restaurante.

Sus atributos principales son:

Código
Nombre
Categoría
Precio

Usuario
La clase Usuario representa de forma general a las personas registradas en el sistema.

Sus atributos principales son:

Identificación
Nombre
Correo

Restaurante
La clase Restaurante pertenece a la capa de servicios y se encarga de administrar las colecciones de productos y usuarios.

Entre sus operaciones se encuentran:

Registrar productos.
Buscar productos.
Actualizar productos.
Eliminar productos.
Listar productos.
Registrar usuarios.
Listar usuarios.
Obtener categorías únicas.

 ArchivoServicio
El servicio ArchivoServicio se encarga de la persistencia de productos, permitiendo:
Cargar productos desde el archivo JSON al iniciar la aplicación.
 Guardar productos en formato JSON tras cada modificación (registro, actualización, eliminación).
 Manejar excepciones específicas: FileNotFoundError, JSONDecodeError, PermissionError, KeyError y ValueError.


# Estructuras de datos utilizadas
Lista
Se utilizan listas para almacenar los objetos Producto y Usuario.

self.productos: list[Producto] = []
self.usuarios: list[Usuario] = []
Las listas permiten agregar, eliminar, buscar y recorrer elementos de forma dinámica.

# Tupla
Se utiliza una tupla para almacenar las opciones principales del menú.

OPCIONES_MENU: tuple[str, ...] = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)
La tupla es adecuada porque las opciones del menú permanecen estables durante la ejecución.

# Diccionario
Se utiliza un diccionario para relacionar cada número del menú con la función que debe ejecutarse.

acciones = {
    1: registrar_producto,
    2: buscar_producto,
    3: actualizar_producto
}
Esto permite organizar la ejecución de las diferentes opciones del sistema.
 
 # Conjunto
 Se utiliza un conjunto para obtener las categorías únicas de los productos.
 
 categorias = {
     producto.categoria
     for producto in self.productos
 }
 El conjunto evita que una misma categoría aparezca repetida.

 # Validaciones

 El sistema incorpora validaciones para:

 Evitar códigos de productos duplicados.
 Evitar identificaciones de usuarios duplicadas.
 Evitar precios negativos.
 Controlar entradas numéricas incorrectas.
 Evitar que campos importantes de los usuarios queden vacíos.
 Controlar opciones inválidas del menú.

 # Funcionamiento
 El programa se ejecuta desde main.py.
 
 El usuario selecciona una opción del menú y proporciona la información solicitada. main.py crea los objetos necesarios y utiliza los métodos de la clase Restaurante.
 
 Las operaciones sobre las colecciones se mantienen dentro de la clase Restaurante, evitando que main.py modifique directamente las listas internas.
 
 # Ejecución
 Desde la carpeta principal del proyecto se ejecuta:
 
 python main.py
 Luego aparecerá el menú:
 
 ========================================
         SISTEMA DE RESTAURANTE
 ========================================
 1. Registrar producto
 2. Buscar producto
 3. Actualizar producto
 4. Eliminar producto
 5. Listar productos
 6. Registrar usuario
 7. Listar usuarios
 8. Mostrar categorías
 9. Salir



#  Descripción de la mejora
Se incorporó la **persistencia de productos** mediante un archivo JSON, permitiendo que la información se conserve aunque la aplicación se cierre y se recupere automáticamente al volver a ejecutarse.

#  Flujo de funcionamiento
# Carga al iniciar
1. Al ejecutar `main.py`, se crea el objeto `Restaurante`.
2. Se llama al método `cargar_productos_guardados()`, que invoca a `ArchivoServicio.cargar_productos()`.
3. El servicio lee `datos/productos.json` y reconstruye cada registro como un objeto `Producto`.
4. Si el archivo no existe o está dañado, el programa inicia con una lista vacía sin detenerse.

# Guardado automático
 Al **registrar**, **actualizar** o **eliminar** un producto, se modifica la colección en memoria.
 Inmediatamente después, se convierte cada objeto `Producto` a diccionario mediante el método `to_dict()`.
 La lista de diccionarios se escribe en `datos/productos.json` con formato legible.

# 🛡️ Manejo de excepciones implementado
 **FileNotFoundError**: El archivo no existe → se inicia con lista vacía.
 **JSONDecodeError**: El archivo existe pero tiene formato inválido → se notifica y se inicia con lista vacía.
 **PermissionError**: Sin permisos de lectura/escritura → se notifica al usuario.
 **KeyError**: Falta un campo obligatorio en un registro → se omite ese registro.
 **ValueError**: Datos con tipo incorrecto → se omite el registro afectado.

# Notas importantes
 El archivo `datos/productos.json` se crea automáticamente al registrar el primer producto.
 No editar el archivo JSON manualmente mientras el programa está en ejecución, ya que los cambios se sobrescribirán.
 La persistencia se aplica **únicamente a productos**, tal como lo solicita la actividad. Los usuarios permanecen en memoria.
-

 # Reflexión
 La incorporación de las estructuras list, tuple, dict y set permitió mejorar la organización del sistema y administrar los datos de una manera más eficiente. Cada estructura fue utilizada para una necesidad concreta del restaurante, evitando emplearlas únicamente como ejemplos de sintaxis. Además, mantener la administración de las colecciones dentro de la clase Restaurante permite conservar una arquitectura modular y facilita futuras mejoras del proyecto.alidadciones
