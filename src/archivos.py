
import os
from datetime import datetime
import validaciones

class c_archivos:
    """
    Clase encargada de administrar los archivos de texto
    del sistema de gestion de PQRS.
    """

    def __init__(self):

        self.carpeta = "data"

        self.archivos = {
            "Petición": "Peticion.txt",
            "Queja": "Queja.txt",
            "Reclamo": "Reclamo.txt",
            "Sugerencia": "Sugerencia.txt"
        }

        self.crear_archivos()

    def crear_archivos(self):

        if not os.path.exists(self.carpeta):
            os.makedirs(self.carpeta)

        for nombre in self.archivos.values():

            ruta = os.path.join(self.carpeta, nombre)

            if not os.path.exists(ruta):
                archivo = open(ruta, "w", encoding="utf-8")
                archivo.close()

        print("Los cuatro archivos PQRS estan preparados.")

    def generar_id(self, tipo_solicitud):

        nombre = self.archivos[tipo_solicitud]
        ruta = os.path.join(self.carpeta, nombre)

        archivo = open(ruta, "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()

        identificadores = [int(linea.strip().split("|")[0])
                           for linea in lineas if linea.strip()]

        if len(identificadores) == 0:
            return 1

        siguiente_id = max(identificadores) + 1

        return siguiente_id

    def guardar_registro(self, datos):

        tipo = datos["tipo_solicitud"]

        nuevo_id = self.generar_id(tipo)

        datos["id"] = nuevo_id
        datos["fecha_respuesta"] = ""

        campos = validaciones.CAMPOS + ["fecha_respuesta"]

        registro = [str(datos[campo]) for campo in campos]

        linea = "|".join(registro) + "\n"

        nombre = self.archivos[tipo]
        ruta = os.path.join(self.carpeta, nombre)

        archivo = open(ruta, "a", encoding="utf-8")
        archivo.write(linea)
        archivo.close()

        print("PQRS guardada correctamente. ID:", nuevo_id)

        return nuevo_id

    def leer_archivo(self, tipo_solicitud):

        nombre = self.archivos[tipo_solicitud]
        ruta = os.path.join(self.carpeta, nombre)

        campos = validaciones.CAMPOS + ["fecha_respuesta"]

        registros = []

        archivo = open(ruta, "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()

        for linea in lineas:

            if linea.strip():

                valores = linea.strip().split("|")

                if len(valores) == len(campos) - 1:
                    valores.append("")

                if len(valores) == len(campos):

                    registro = dict(zip(campos, valores))

                    registros.append(registro)

        return registros

    def leer_todos(self):

        registros = [registro
                     for tipo in self.archivos
                     for registro in self.leer_archivo(tipo)]

        return registros

    def buscar_registro(self, tipo_solicitud, id_buscar):

        registros = self.leer_archivo(tipo_solicitud)

        encontrados = [registro for registro in registros
                       if registro["id"] == str(id_buscar)]

        if len(encontrados) > 0:
            return encontrados[0]

        return None

    def actualizar_estado(self, tipo_solicitud, id_buscar, estado_nuevo):

        registros = self.leer_archivo(tipo_solicitud)

        for registro in registros:

            if registro["id"] == str(id_buscar):

                estado_actual = registro["estado_peticion"]

                if validaciones.validar_cambio_estado(estado_actual, estado_nuevo):

                    registro["estado_peticion"] = estado_nuevo

                    if estado_nuevo == "Solucionada":
                        registro["fecha_respuesta"] = datetime.now().strftime("%Y-%m-%d")

                    campos = validaciones.CAMPOS + ["fecha_respuesta"]

                    lineas = ["|".join([r[campo] for campo in campos]) + "\n"
                              for r in registros]

                    nombre = self.archivos[tipo_solicitud]
                    ruta = os.path.join(self.carpeta, nombre)

                    archivo = open(ruta, "w", encoding="utf-8")
                    archivo.writelines(lineas)
                    archivo.close()

                    print("Estado actualizado correctamente.")
                    return True

                else:
                    print("No se pudo actualizar el estado.")
                    return False

        print("No se encontro la PQRS.")
        return False
