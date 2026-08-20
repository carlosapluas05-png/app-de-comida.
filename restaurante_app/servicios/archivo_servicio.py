import json
from pathlib import Path
from typing import List
from modelos.producto import Producto

# Ruta donde se guardará el archivo JSON
RUTA_ARCHIVO = Path("datos/productos.json")


class ArchivoServicio:

    @staticmethod
    def cargar_productos() -> List[Producto]:
        """Carga los productos desde el archivo JSON y los convierte a objetos Producto.
        Maneja errores: archivo no encontrado, formato inválido, permisos, etc."""
        productos_cargados = []

        try:
            with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

                for registro in datos:
                    try:
                        # Verificar todos los campos necesarios
                        if not all(clave in registro for clave in ["codigo", "nombre", "categoria", "precio"]):
                            raise KeyError("Faltan campos obligatorios")

                        # Convertir el diccionario a objeto Producto
                        producto = Producto(
                            codigo=registro["codigo"],
                            nombre=registro["nombre"],
                            categoria=registro["categoria"],
                            precio=float(registro["precio"])
                        )
                        productos_cargados.append(producto)

                    except KeyError as e:
                        print(f" Registro incompleto, se omite: {e}")
                    except ValueError as e:
                        print(f" Datos inválidos en '{registro.get('codigo', 'desconocido')}': {e}")

        except FileNotFoundError:
            print("ℹ Archivo no encontrado. Se iniciará sin productos guardados.")
        except json.JSONDecodeError:
            print("El archivo tiene formato JSON inválido. Se iniciará sin productos guardados.")
        except PermissionError:
            print("Sin permisos para leer el archivo. Se iniciará sin productos guardados.")

        return productos_cargados

    @staticmethod
    def guardar_productos(lista_productos: List[Producto]) -> None:
        """Convierte objetos Producto a diccionarios y los guarda en JSON."""
        try:
    
            RUTA_ARCHIVO.parent.mkdir(exist_ok=True)

           
            datos_a_guardar = [producto.to_dict() for producto in lista_productos]

          
            with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
                json.dump(datos_a_guardar, archivo, ensure_ascii=False, indent=4)

        except PermissionError:
            print(" Sin permisos para escribir. No se guardaron los cambios.")
        except Exception as e:
            print(f" Error al guardar: {e}")