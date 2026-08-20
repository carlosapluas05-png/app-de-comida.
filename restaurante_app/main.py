from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


# TUPLA: opciones estables del menú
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


# DICCIONARIO: relación opción -> función
def mostrar_menu(restaurante: Restaurante) -> None:
    print("\n" + "=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)

    for numero, opcion in enumerate(OPCIONES_MENU, start=1):
        print(f"{numero}. {opcion}")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Ingrese el código: ").strip()
    nombre = input("Ingrese el nombre: ").strip()
    categoria = input("Ingrese la categoría: ").strip()

    try:
        precio = float(input("Ingrese el precio: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return

        producto = Producto(codigo, nombre, categoria, precio)

        if restaurante.registrar_producto(producto):
            print("Producto registrado correctamente.")
        else:
            print("Error: el código del producto ya existe.")

    except ValueError:
        print("Error: el precio debe ser un número válido.")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n--- BUSCAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is not None:
        print("\nProducto encontrado:")
        print(producto)
    else:
        print("No se encontró un producto con ese código.")


def actualizar_producto(restaurante: Restaurante) -> None:
    print("\n--- ACTUALIZAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("No se encontró el producto.")
        return

    nombre = input(f"Nuevo nombre [{producto.nombre}]: ").strip()
    categoria = input(f"Nueva categoría [{producto.categoria}]: ").strip()

    try:
        precio = float(input(f"Nuevo precio [{producto.precio}]: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return

        if not nombre:
            nombre = producto.nombre

        if not categoria:
            categoria = producto.categoria

        if restaurante.actualizar_producto(
            codigo,
            nombre,
            categoria,
            precio
        ):
            print("Producto actualizado correctamente.")
        else:
            print("No fue posible actualizar el producto.")

    except ValueError:
        print("Error: el precio debe ser un número válido.")


def eliminar_producto(restaurante: Restaurante) -> None:
    print("\n--- ELIMINAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ").strip()

    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print("No se encontró un producto con ese código.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto)


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n--- REGISTRAR USUARIO ---")

    identificacion = input("Ingrese la identificación: ").strip()
    nombre = input("Ingrese el nombre: ").strip()
    correo = input("Ingrese el correo: ").strip()

    if not identificacion or not nombre or not correo:
        print("Todos los campos son obligatorios.")
        return

    usuario = Usuario(identificacion, nombre, correo)

    if restaurante.registrar_usuario(usuario):
        print("Usuario registrado correctamente.")
    else:
        print("Error: la identificación ya está registrada.")


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE USUARIOS ---")

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios registrados.")
        return

    for usuario in usuarios:
        print(usuario)


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n--- CATEGORÍAS ÚNICAS ---")

    categorias = restaurante.obtener_categorias()

    if not categorias:
        print("No existen categorías registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")


def salir(restaurante: Restaurante) -> None:
    print("\nGracias por utilizar el sistema de restaurante.")


# DICCIONARIO: cada opción está relacionada con una función
def obtener_acciones(restaurante: Restaurante) -> dict[int, callable]:
    return {
        1: lambda: registrar_producto(restaurante),
        2: lambda: buscar_producto(restaurante),
        3: lambda: actualizar_producto(restaurante),
        4: lambda: eliminar_producto(restaurante),
        5: lambda: listar_productos(restaurante),
        6: lambda: registrar_usuario(restaurante),
        7: lambda: listar_usuarios(restaurante),
        8: lambda: mostrar_categorias(restaurante),
        9: lambda: salir(restaurante)
    }


def main() -> None:
    restaurante = Restaurante()
    restaurante.cargar_productos_guardados()
    acciones = obtener_acciones(restaurante)

    while True:
        mostrar_menu(restaurante)

        try:
            opcion = int(input("\nSeleccione una opción: "))

            if opcion not in acciones:
                print("Opción inválida. Seleccione un número del 1 al 9.")
                continue

            acciones[opcion]()

            if opcion == 9:
                break

        except ValueError:
            print("Error: debe ingresar un número válido.")


if __name__ == "__main__":
    main()