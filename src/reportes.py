
"""
reportes.py
===========
Módulo estadístico, analítico y reflexivo del Gestor de PQRS.

    ESTADÍSTICA OBLIGATORIA
        0. Promedio de días (entero) que toma dar respuesta a una PQRS.

    ESTADÍSTICAS ADICIONALES
        1. Cantidad de PQRS por tipo de archivo (Petición, Queja, Reclamo, Sugerencia).
        2. Cantidad de PQRS de perros vs. gatos.
        3. Campus con más solicitudes.
        4. PQRS activas que están a punto de vencer (y las ya vencidas).
        5. PQRS activas más antiguas.
"""

from datetime import datetime, date
import os
import unicodedata

# Librería "rich" para tablas y paneles en consola.
try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    RICH_DISPONIBLE = True
except ImportError:
    RICH_DISPONIBLE = False


class c_reportes:
    """Clase analítica y ordenada que calcula las estadísticas de las PQRS."""

    TIPOS_SOLICITUD = ["Petición", "Queja", "Reclamo", "Sugerencia"]
    TIPOS_MASCOTA = ["Perro", "Gato"]
    ESTADO_FINAL = "Solucionada"
    FORMATOS_FECHA = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%d/%m/%Y"]

    def __init__(self, registros: list, fecha_actual=None):
        """
        Constructor de la clase c_reportes.

        :param registros: lista de diccionarios con los registros de los 4 archivos.
        :param fecha_actual: fecha de referencia (por defecto hoy).
        """
        self.registros = list(registros)
        if fecha_actual is not None:
            self.hoy = self._a_fecha(fecha_actual)
        else:
            self.hoy = date.today()

    # ------------------------------------------------------------------
    # Utilidades internas (privadas y reutilizables)
    # ------------------------------------------------------------------
    @staticmethod
    def _a_fecha(valor):
        """Convierte un texto, datetime o date en un objeto `date`.
        Devuelve None si el valor está vacío o no tiene un formato válido."""
        if isinstance(valor, datetime):
            return valor.date()
        if isinstance(valor, date):
            return valor
        if valor is None or str(valor).strip() == "":
            return None

        texto_limpio = str(valor).strip()
        for formato in c_reportes.FORMATOS_FECHA:
            fecha_convertida = c_reportes._intentar_formato(texto_limpio, formato)
            if fecha_convertida is not None:
                return fecha_convertida
        return None

    @staticmethod
    def _intentar_formato(texto: str, formato: str):
        """Intenta interpretar un texto con un formato dado; devuelve date o None."""
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            return None

    @staticmethod
    def _normalizar(texto: str) -> str:
        """Normaliza un texto a minúsculas, sin tildes y sin espacios sobrantes."""
        texto_base = str(texto).strip().lower()
        texto_descompuesto = unicodedata.normalize("NFD", texto_base)
        resultado = ""
        for caracter in texto_descompuesto:
            if unicodedata.category(caracter) != "Mn":
                resultado = resultado + caracter
        return resultado

    def _activas(self) -> list:
        """Retorna una lista con los registros activos (no solucionados)."""
        estado_final_norm = self._normalizar(self.ESTADO_FINAL)
        lista_activas = []
        for registro in self.registros:
            estado_actual = self._normalizar(registro.get("estado_peticion", ""))
            if estado_actual != estado_final_norm:
                lista_activas.append(registro)
        return lista_activas

    # ------------------------------------------------------------------
    # ESTADÍSTICA OBLIGATORIA
    # ------------------------------------------------------------------
    def promedio_dias_respuesta(self):
        """
        Promedio ENTERO de días calendario que toma dar respuesta a una PQRS.
        Solo considera las PQRS solucionadas con fechas válidas.
        """
        estado_final_norm = self._normalizar(self.ESTADO_FINAL)
        acumulador_dias = 0
        contador_solucionadas = 0

        for registro in self.registros:
            estado_actual = self._normalizar(registro.get("estado_peticion", ""))
            if estado_actual == estado_final_norm:
                fecha_ini = self._a_fecha(registro.get("fecha_radicacion"))
                fecha_fin = self._a_fecha(registro.get("fecha_respuesta"))

                if fecha_ini is not None and fecha_fin is not None and fecha_fin >= fecha_ini:
                    dias_transcurridos = (fecha_fin - fecha_ini).days
                    acumulador_dias = acumulador_dias + dias_transcurridos
                    contador_solucionadas = contador_solucionadas + 1

        if contador_solucionadas == 0:
            return None

        promedio = round(acumulador_dias / contador_solucionadas)
        return promedio

    # ------------------------------------------------------------------
    # ESTADÍSTICAS ADICIONALES
    # ------------------------------------------------------------------
    def cantidad_por_tipo(self) -> dict:
        """
        (Adicional 1) Cantidad de PQRS por tipo de solicitud.
        Retorna un diccionario {tipo: cantidad}.
        """
        conteo_tipos = {}
        for tipo in self.TIPOS_SOLICITUD:
            conteo_tipos[tipo] = 0

        for registro in self.registros:
            tipo_registro = self._normalizar(registro.get("tipo_solicitud", ""))
            for tipo_oficial in self.TIPOS_SOLICITUD:
                if tipo_registro == self._normalizar(tipo_oficial):
                    conteo_tipos[tipo_oficial] = conteo_tipos[tipo_oficial] + 1

        return conteo_tipos

    def cantidad_perros_gatos(self) -> dict:
        """
        (Adicional 2) Cantidad de PQRS relacionadas con perros y con gatos.
        Retorna un diccionario {"Perro": n, "Gato": m}.
        """
        conteo_mascotas = {}
        for mascota in self.TIPOS_MASCOTA:
            conteo_mascotas[mascota] = 0

        for registro in self.registros:
            mascota_registro = self._normalizar(registro.get("tipo_mascota", ""))
            for mascota_oficial in self.TIPOS_MASCOTA:
                if mascota_registro == self._normalizar(mascota_oficial):
                    conteo_mascotas[mascota_oficial] = conteo_mascotas[mascota_oficial] + 1

        return conteo_mascotas

    def campus_con_mas_solicitudes(self) -> tuple:
        """
        (Adicional 3) Campus (o campus, si hay empate) con más solicitudes.
        Retorna una tupla (lista_de_campus, cantidad_maxima).
        """
        conteo_campus = {}
        for registro in self.registros:
            nombre_campus = str(registro.get("campus_relacionado", "")).strip()
            if nombre_campus != "":
                if nombre_campus in conteo_campus:
                    conteo_campus[nombre_campus] = conteo_campus[nombre_campus] + 1
                else:
                    conteo_campus[nombre_campus] = 1

        if len(conteo_campus) == 0:
            return [], 0

        maximo = 0
        for cantidad in conteo_campus.values():
            if cantidad > maximo:
                maximo = cantidad

        campus_ganadores = []
        for nombre_campus, cantidad in conteo_campus.items():
            if cantidad == maximo:
                campus_ganadores.append(nombre_campus)

        campus_ganadores.sort()
        return campus_ganadores, maximo

    def pqrs_por_vencer(self, dias_umbral: int = 5) -> tuple:
        """
        (Adicional 4) PQRS activas a punto de vencer (entre 0 y `dias_umbral` días)
        y PQRS ya vencidas (días restantes negativos).
        """
        por_vencer = []
        vencidas = []
        registros_activos = self._activas()

        for registro in registros_activos:
            fecha_limite = self._a_fecha(registro.get("fecha_maxima_respuesta"))
            if fecha_limite is not None:
                resumen = self._resumen(registro, fecha_limite)
                dias_restantes = resumen["dias_restantes"]

                if 0 <= dias_restantes <= dias_umbral:
                    por_vencer.append(resumen)
                elif dias_restantes < 0:
                    vencidas.append(resumen)

        # Ordenar ambas listas de menor a mayor según 'dias_restantes'
        self._ordenar_por_dias_restantes(por_vencer)
        self._ordenar_por_dias_restantes(vencidas)

        return por_vencer, vencidas

    @staticmethod
    def _ordenar_por_dias_restantes(lista_resumenes: list):
        """Ordena una lista de diccionarios resumen por 'dias_restantes' de menor a mayor."""
        cantidad = len(lista_resumenes)
        for i in range(cantidad):
            for j in range(0, cantidad - i - 1):
                if lista_resumenes[j]["dias_restantes"] > lista_resumenes[j + 1]["dias_restantes"]:
                    temporal = lista_resumenes[j]
                    lista_resumenes[j] = lista_resumenes[j + 1]
                    lista_resumenes[j + 1] = temporal

    def pqrs_mas_antiguas(self, solo_activas: bool = True) -> list:
        """
        (Adicional 5) PQRS más antigua(s) según la fecha de radicación.
        """
        if solo_activas:
            base = self._activas()
        else:
            base = self.registros

        registros_con_fecha = []
        fecha_minima = None

        for registro in base:
            fecha_rad = self._a_fecha(registro.get("fecha_radicacion"))
            if fecha_rad is not None:
                registros_con_fecha.append((registro, fecha_rad))
                if fecha_minima is None or fecha_rad < fecha_minima:
                    fecha_minima = fecha_rad

        if fecha_minima is None:
            return []

        antiguas = []
        for registro, fecha_rad in registros_con_fecha:
            if fecha_rad == fecha_minima:
                fecha_limite = self._a_fecha(registro.get("fecha_maxima_respuesta"))
                resumen = self._resumen(registro, fecha_limite, fecha_rad)
                antiguas.append(resumen)

        return antiguas

    def _resumen(self, registro: dict, fecha_limite, fecha_radicacion=None) -> dict:
        """Construye un resumen uniforme de un registro."""
        if fecha_radicacion is not None:
            radicacion = fecha_radicacion
        else:
            radicacion = self._a_fecha(registro.get("fecha_radicacion"))

        dias_antiguedad = (self.hoy - radicacion).days if radicacion is not None else None
        dias_restantes = (fecha_limite - self.hoy).days if fecha_limite is not None else None

        return {
            "id": registro.get("id"),
            "tipo": registro.get("tipo_solicitud", ""),
            "asunto": registro.get("asunto_titulo", ""),
            "estado": registro.get("estado_peticion", ""),
            "fecha_radicacion": radicacion,
            "fecha_maxima": fecha_limite,
            "dias_antiguedad": dias_antiguedad,
            "dias_restantes": dias_restantes,
        }

    # ------------------------------------------------------------------
    # PRESENTACIÓN DEL REPORTE (consola y archivo plano)
    # ------------------------------------------------------------------
    def generar_reporte_texto(self, dias_umbral: int = 5) -> str:
        """Arma el reporte completo como texto plano."""
        linea = "=" * 70
        promedio = self.promedio_dias_respuesta()
        por_tipo = self.cantidad_por_tipo()
        mascotas = self.cantidad_perros_gatos()
        campus, n_campus = self.campus_con_mas_solicitudes()
        por_vencer, vencidas = self.pqrs_por_vencer(dias_umbral)
        antiguas = self.pqrs_mas_antiguas()

        salida = [
            linea,
            "REPORTE ESTADÍSTICO DE PQRS".center(70),
            f"Fecha de corte: {self.hoy.isoformat()}".center(70),
            linea,
            f"Total de PQRS registradas: {len(self.registros)}",
            f"PQRS activas (no solucionadas): {len(self._activas())}",
            "",
            "[Obligatoria] Promedio de días de respuesta:",
        ]

        if promedio is not None:
            salida.append(f"   {promedio} día(s)")
        else:
            salida.append("   Aún no hay PQRS solucionadas para calcularlo.")

        salida.append("")
        salida.append("[1] PQRS por tipo (archivo):")
        for tipo, cantidad in por_tipo.items():
            salida.append(f"   - {tipo}: {cantidad}")

        salida.append("")
        salida.append("[2] PQRS de perros vs. gatos:")
        for mascota, cantidad in mascotas.items():
            salida.append(f"   - {mascota}: {cantidad}")

        salida.append("")
        salida.append("[3] Campus con más solicitudes:")
        if len(campus) > 0:
            for nombre_campus in campus:
                salida.append(f"   - {nombre_campus} ({n_campus} solicitud(es))")
        else:
            salida.append("   Sin datos.")

        salida.append("")
        salida.append(f"[4] PQRS a punto de vencer (en {dias_umbral} días o menos):")
        if len(por_vencer) > 0:
            for item in por_vencer:
                salida.append(
                    f"   - ID {item['id']} | {item['tipo']} | {item['asunto']} | "
                    f"vence {item['fecha_maxima']} (faltan {item['dias_restantes']} día(s))"
                )
        else:
            salida.append("   Ninguna.")

        salida.append(f"   PQRS ya vencidas sin solucionar: {len(vencidas)}")
        for item in vencidas:
            dias_vencida = abs(item["dias_restantes"])
            salida.append(
                f"   - ID {item['id']} | {item['tipo']} | {item['asunto']} | "
                f"venció {item['fecha_maxima']} (hace {dias_vencida} día(s))"
            )

        salida.append("")
        salida.append("[5] PQRS activa(s) más antigua(s):")
        if len(antiguas) > 0:
            for item in antiguas:
                salida.append(
                    f"   - ID {item['id']} | {item['tipo']} | {item['asunto']} | "
                    f"radicada {item['fecha_radicacion']} ({item['dias_antiguedad']} día(s) de antigüedad)"
                )
        else:
            salida.append("   Ninguna.")

        salida.append(linea)
        return "\n".join(salida)

    def mostrar_reporte(self, dias_umbral: int = 5):
        """Imprime el reporte en consola: con rich si está instalado; si no, en texto plano."""
        if RICH_DISPONIBLE:
            self._mostrar_reporte_rich(dias_umbral)
        else:
            print(self.generar_reporte_texto(dias_umbral))

    def _mostrar_reporte_rich(self, dias_umbral: int = 5):
        """Reporte organizado con Panel y Table de rich."""
        consola = Console()
        promedio = self.promedio_dias_respuesta()
        campus, n_campus = self.campus_con_mas_solicitudes()
        por_vencer, vencidas = self.pqrs_por_vencer(dias_umbral)
        antiguas = self.pqrs_mas_antiguas()

        if promedio is not None:
            texto_promedio = f"[bold green]{promedio} día(s)[/bold green]"
        else:
            texto_promedio = "[yellow]aún no hay PQRS solucionadas[/yellow]"

        consola.print(Panel(
            f"Fecha de corte: {self.hoy.isoformat()}\n"
            f"PQRS registradas: {len(self.registros)} | PQRS activas: {len(self._activas())}\n"
            f"Promedio de días de respuesta: {texto_promedio}",
            title="[bold green]Reporte estadístico de PQRS[/bold green]",
            border_style="green"
        ))

        tabla = Table(title="Cantidad de PQRS", border_style="blue")
        tabla.add_column("Categoría", style="bold")
        tabla.add_column("Valor")
        tabla.add_column("Cantidad", justify="right")

        for tipo, cantidad in self.cantidad_por_tipo().items():
            tabla.add_row("Tipo de solicitud", tipo, str(cantidad))
        for mascota, cantidad in self.cantidad_perros_gatos().items():
            tabla.add_row("Mascota", mascota, str(cantidad))
        for nombre_campus in campus:
            tabla.add_row("Campus con más solicitudes", nombre_campus, str(n_campus))
        consola.print(tabla)

        t_venc = Table(title=f"PQRS por vencer (≤ {dias_umbral} días) y vencidas", border_style="red")
        for col in ["ID", "Tipo", "Asunto", "Fecha máxima", "Días restantes"]:
            t_venc.add_column(col)

        todas_urgentes = vencidas + por_vencer
        if len(todas_urgentes) > 0:
            for item in todas_urgentes:
                t_venc.add_row(
                    str(item["id"]),
                    item["tipo"],
                    item["asunto"],
                    str(item["fecha_maxima"]),
                    str(item["dias_restantes"])
                )
            consola.print(t_venc)
        else:
            consola.print("[green]No hay PQRS por vencer ni vencidas.[/green]")

        t_ant = Table(title="PQRS activa(s) más antigua(s)", border_style="magenta")
        for col in ["ID", "Tipo", "Asunto", "Radicada", "Días de antigüedad"]:
            t_ant.add_column(col)
        for item in antiguas:
            t_ant.add_row(
                str(item["id"]),
                item["tipo"],
                item["asunto"],
                str(item["fecha_radicacion"]),
                str(item["dias_antiguedad"])
            )
        consola.print(t_ant)

    def exportar_reporte(self, ruta: str = "data/reporte_estadisticas.txt", dias_umbral: int = 5) -> str:
        """Exporta el reporte a un archivo plano de texto (UTF-8)."""
        carpeta = os.path.dirname(ruta)
        if carpeta != "":
            os.makedirs(carpeta, exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(self.generar_reporte_texto(dias_umbral))
        return ruta