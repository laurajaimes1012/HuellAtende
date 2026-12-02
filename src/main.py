# =====================================================================
# huellAtende 🐾  -  src/main.py  
# =====================================================================
# EJECUTAR SIEMPRE DESDE LA CARPETA RAÍZ DEL PROYECTO:  python src/main.py
# (así la carpeta data/ queda en la raíz y no dentro de src/)
# =====================================================================
import os
import textwrap

import validaciones as val
from archivos import c_archivos
from reportes import c_reportes

# ---------------------------------------------------------------------
# Datos fijos del programa
# ---------------------------------------------------------------------
SISTEMA = 'huellAtende'
INSTITUCION = 'UNIVERSIDAD DE ANTIOQUIA - FACULTAD DE INGENIERÍA'

FORMATO_GUARDADO = '%Y-%m-%d %H:%M:%S'

PLURALES = {
    'Petición': 'Peticiones',
    'Queja': 'Quejas',
    'Reclamo': 'Reclamos',
    'Sugerencia': 'Sugerencias',
}

# Medidas del radicado (todas las líneas miden exactamente ANCHO)
ANCHO = 120
INTERNO = ANCHO - 2     # espacio que queda entre los dos '|'
MITAD = INTERNO // 2    # cada columna cuando una fila lleva dos datos
ETIQUETA = 27           # espacio reservado para el nombre de cada dato

# 'gestor' (el objeto c_archivos) se crea en el programa principal, al final


def formatear_id(id_registro):
    # 7 -> '000007'
    return f'{int(id_registro):06d}'


# =====================================================================
# 1. RADICADO (comprobante ASCII de 120 caracteres de ancho)
# =====================================================================
def borde():
    return '+' + '-' * INTERNO + '+'


def fila(texto):
    # ljust rellena con espacios y [:INTERNO] corta si el texto se pasa:
    # así CADA línea mide exactamente 120 caracteres
    return '|' + texto.ljust(INTERNO)[:INTERNO] + '|'


def fila_centrada(texto):
    return '|' + texto.center(INTERNO)[:INTERNO] + '|'


def fila_doble(etiqueta1, valor1, etiqueta2, valor2):
    # Dos datos cortos en la misma línea (uno en cada mitad)
    izquierda = f' {etiqueta1.ljust(ETIQUETA)}: {valor1}'
    derecha = f' {etiqueta2.ljust(ETIQUETA)}: {valor2}'
    return fila(izquierda.ljust(MITAD)[:MITAD] + derecha)


def filas_campo(etiqueta, valor):
    # Un dato en toda la línea; si el valor es largo lo parte en varias filas
    prefijo = f' {etiqueta.ljust(ETIQUETA)}: '
    # el -1 deja un espacio libre antes del borde derecho '|'
    partes = textwrap.wrap(str(valor), INTERNO - len(prefijo) - 1)
    if len(partes) == 0:
        partes = ['']
    filas = []
    for i in range(len(partes)):
        if i == 0:
            filas.append(fila(prefijo + partes[i]))
        else:
            filas.append(fila(' ' * len(prefijo) + partes[i]))
    return filas


def construir_radicado(registro):
    # Devuelve el comprobante completo como un solo texto (sin la descripción)
    direccion = str(registro['direccion']).strip()
    if direccion == '':
        direccion = 'N/A'          # campo opcional
    documento = f"{registro['tipo_documento']} {registro['numero_documento']}"
    telefono = f"{registro['telefono_contacto']} ({registro['tipo_telefono']})"

    lineas = []
    # Encabezado
    lineas.append(borde())
    lineas.append(fila_centrada(INSTITUCION))
    lineas.append(fila_centrada(f'{SISTEMA} - Sistema de Gestión de PQRS'))
    lineas.append(fila_centrada('COMPROBANTE DE RADICADO'))
    lineas.append(borde())
    # Datos del radicado
    lineas.append(fila_centrada('DATOS DEL RADICADO'))
    lineas.append(fila_doble('No. de radicado', formatear_id(registro['id']),
                             'Estado', registro['estado_peticion']))
    lineas.append(fila_doble('Fecha y hora de radicación', registro['fecha_radicacion'],
                             'Fecha máxima de respuesta', registro['fecha_maxima_respuesta']))
    lineas.append(borde())
    # Datos del solicitante
    lineas.append(fila_centrada('DATOS DEL SOLICITANTE'))
    lineas += filas_campo('Nombre completo', registro['nombre_completo'])
    lineas.append(fila_doble('Documento', documento,
                             'Teléfono de contacto', telefono))
    lineas += filas_campo('Correo electrónico', registro['correo_electronico'])
    lineas += filas_campo('Dirección', direccion)
    lineas.append(borde())
    # Clasificación
    lineas.append(fila_centrada('CLASIFICACIÓN'))
    lineas.append(fila_doble('Tipo de solicitud', registro['tipo_solicitud'],
                             'Canal de recepción', registro['canal_recepcion']))
    lineas += filas_campo('Tipo de mascota', registro['tipo_mascota'])
    lineas += filas_campo('Campus relacionado', registro['campus_relacionado'])
    lineas.append(borde())
    # Resumen (la descripción detallada NO se incluye)
    lineas.append(fila_centrada('RESUMEN'))
    lineas += filas_campo('Asunto o título', registro['asunto_titulo'])
    lineas.append(borde())
    # Pie
    lineas.append(fila_centrada('Este comprobante certifica la información registrada en el sistema de PQRS'))
    lineas.append(borde())
    return '\n'.join(lineas)


def guardar_radicado(registro):
    # Guarda el radicado en un .txt dentro de data/radicados
    carpeta = os.path.join(gestor.carpeta, 'radicados')
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
    # 'Peticion.txt' -> 'Peticion'
    nombre_tipo = os.path.splitext(gestor.archivos[registro['tipo_solicitud']])[0]
    nombre = f"Radicado_{nombre_tipo}_{formatear_id(registro['id'])}.txt"
    ruta = os.path.join(carpeta, nombre)
    with open(ruta, 'w', encoding='utf-8') as archivo:
        archivo.write(construir_radicado(registro) + '\n')
    print(f'✅ Radicado guardado en: {ruta}')


def imprimir_radicado(registro, guardar=False):
    # Muestra el radicado en pantalla y, si guardar=True, también crea el .txt
    print(construir_radicado(registro))
    if guardar:
        guardar_radicado(registro)


# =====================================================================
# 2. REGISTRAR / CONSULTAR / CAMBIAR ESTADO
# =====================================================================
def registrar_pqrs(tipo):
    # Mismo orden de preguntas de val.pedir_datos(), pero SIN preguntar el tipo
    # de solicitud (ya lo decidió el menú) y guardando las fechas como texto
    print('\n' + f'REGISTRAR {tipo.upper()}'.center(50))
    print('\n--- Datos del solicitante ---')
    nombre = val.pedir_texto('Nombre completo: ', val.validar_nombre)
    nombre_doc = val.elegir_opcion('Tipo de documento:', val.nombres_documento)
    tipo_doc = val.tipos_documento[val.nombres_documento.index(nombre_doc)]
    numero_doc = val.pedir_texto('Numero de documento: ', val.validar_numero_documento)
    tipo_tel = val.elegir_opcion('Tipo de telefono:', val.tipos_telefono)
    telefono = val.pedir_texto('Telefono (10 digitos): ', val.validar_telefono)
    correo = val.pedir_texto('Correo: ', val.validar_correo)
    direccion = val.pedir_texto('Direccion (opcional, enter para omitir): ',
                                val.validar_direccion)

    print('\n--- Informacion de la PQRS ---')
    fecha = val.pedir_fecha()
    canal = val.elegir_opcion('Canal de recepcion:', val.canales)
    asunto = val.pedir_texto('Asunto: ', val.validar_asunto)
    descripcion = val.pedir_texto('Descripcion (minimo 20 caracteres): ',
                                  val.validar_descripcion)

    print('\n--- Informacion relacionada ---')
    mascota = val.elegir_opcion('Tipo de mascota:', val.mascotas)
    campus = val.elegir_opcion('Campus:', val.campus)

    fecha_maxima = val.calcular_fecha_maxima(fecha)

    registro = {
        'nombre_completo': nombre,
        'tipo_documento': tipo_doc,
        'numero_documento': numero_doc,
        'tipo_telefono': tipo_tel,
        'telefono_contacto': telefono,
        'correo_electronico': correo,
        'direccion': direccion,
        'tipo_solicitud': tipo,
        # strftime quita los microsegundos: así reportes.py puede leer la fecha
        'fecha_radicacion': fecha.strftime(FORMATO_GUARDADO),
        'canal_recepcion': canal,
        'asunto_titulo': asunto,
        'descripcion_detallada': descripcion,
        'tipo_mascota': mascota,
        'campus_relacionado': campus,
        'fecha_maxima_respuesta': fecha_maxima.strftime(FORMATO_GUARDADO),
        'estado_peticion': val.estados[0],     # siempre inicia en 'Registrada'
    }

    if input('\n¿Guardar el registro? (s/n)-->').strip().lower() != 's':
        print('Registro cancelado, no se guardó nada')
        return

    # c_archivos asigna el ID autoincremental de ESTE tipo, lo guarda en
    # registro['id'] y además lo devuelve
    registro['id'] = gestor.guardar_registro(registro)
    print()
    imprimir_radicado(registro, guardar=True)


def listar_registros(tipo):
    # Muestra una tabla con los registros del tipo y los devuelve
    registros = gestor.leer_archivo(tipo)
    print('\n' + PLURALES[tipo].upper().center(50))
    if len(registros) == 0:
        print(f'No hay registros de {PLURALES[tipo].lower()}')
        return registros
    print(f'{"ID":<8}{"Fecha radicación":<22}{"Estado":<14}Asunto')
    print('-' * 90)
    for r in registros:
        asunto = r['asunto_titulo']
        if len(asunto) > 42:
            asunto = asunto[:39] + '...'
        print(f'{formatear_id(r["id"]):<8}{r["fecha_radicacion"]:<22}{r["estado_peticion"]:<14}{asunto}')
    return registros


def pedir_registro(tipo):
    # Pide un ID y devuelve el registro (o None si cancelan / no existe)
    texto = input('ID del registro (Enter para volver)-->').strip()
    if texto == '':
        return None
    # isdecimal() asegura que int() pueda convertir el texto sin error
    if not texto.isdecimal():
        print('❌ El ID debe ser un número entero')
        return None
    registro = gestor.buscar_registro(tipo, int(texto))
    if registro is None:
        print(f'❌ No existe el ID {texto} en {PLURALES[tipo].lower()}')
    return registro


def ver_radicado(tipo):
    registro = pedir_registro(tipo)
    if registro is None:
        return
    imprimir_radicado(registro)
    if input('¿Guardar este radicado en un archivo .txt? (s/n)-->').strip().lower() == 's':
        guardar_radicado(registro)


def consultar_pqrs(tipo):
    registros = listar_registros(tipo)
    if len(registros) > 0:
        ver_radicado(tipo)


def cambiar_estado(tipo):
    registros = listar_registros(tipo)
    if len(registros) == 0:
        return
    registro = pedir_registro(tipo)
    if registro is None:
        return
    actual = registro['estado_peticion'].strip()
    if actual not in val.estados:
        print(f'❌ El estado "{actual}" no es válido')
        return
    posicion = val.estados.index(actual)
    if posicion == len(val.estados) - 1:
        print(f'El registro ya está {actual}, no admite más cambios')
        return
    nuevo = val.estados[posicion + 1]      # solo se puede avanzar al siguiente
    print(f'Estado actual: {actual}  ->  nuevo estado: {nuevo}')
    if input('¿Confirmar el cambio? (s/n)-->').strip().lower() != 's':
        print('Cambio cancelado')
        return
    # c_archivos revisa el flujo y muestra su propio mensaje de éxito o error
    gestor.actualizar_estado(tipo, int(registro['id']), nuevo)


# =====================================================================
# 3. ADMIN (estadísticas, exportar y estado general)
# =====================================================================
def mostrar_estadisticas():
    # c_reportes recibe todos los registros y calcula/imprime las estadísticas
    reporte = c_reportes(gestor.leer_todos())
    reporte.mostrar_reporte()


def exportar_estadisticas():
    reporte = c_reportes(gestor.leer_todos())
    ruta = os.path.join(gestor.carpeta, 'reporte_estadisticas.txt')
    reporte.exportar_reporte(ruta)
    print(f'✅ Reporte exportado en: {ruta}')


def estado_general():
    # Tabla con las PQRS de los 4 tipos; luego se puede ver un radicado
    for tipo in val.tipos_solicitud:
        listar_registros(tipo)
    opciones = val.tipos_solicitud + ['Volver']
    print()
    elegido = val.elegir_opcion('¿De cuál tipo desea ver un radicado?', opciones)
    if elegido != 'Volver':
        ver_radicado(elegido)


# =====================================================================
# 4. SUBMENÚS
# =====================================================================
menu_tipo_texto = """
1. Registrar
2. Consultar y ver radicado
3. Cambiar estado
4. Volver al menú principal
"""

menu_admin_texto = """
1. Estadísticas
2. Estado general de todas las PQRS
3. Exportar estadísticas a archivo .txt
4. Volver al menú principal
"""


def menu_tipo(tipo):
    while True:
        print('-' * 50)
        print(f'Programa de {PLURALES[tipo]}'.center(50))
        print('-' * 50)
        print(menu_tipo_texto)
        opcion = input('Ingresar opcion-->').strip()
        match opcion:
            case '1':
                registrar_pqrs(tipo)
            case '2':
                consultar_pqrs(tipo)
            case '3':
                cambiar_estado(tipo)
            case '4':
                break
            case _:
                print('❌ Opción no válida, elija un número del 1 al 4')


def menu_admin():
    while True:
        print('-' * 50)
        print('Programa de Admin'.center(50))
        print('-' * 50)
        print(menu_admin_texto)
        opcion = input('Ingresar opcion-->').strip()
        match opcion:
            case '1':
                mostrar_estadisticas()
            case '2':
                estado_general()
            case '3':
                exportar_estadisticas()
            case '4':
                break
            case _:
                print('❌ Opción no válida, elija un número del 1 al 4')


# =====================================================================
# PROGRAMA PRINCIPAL  (código del profesor + llamadas a los submenús)
# =====================================================================
#Codigo para el trabajo
saludo = 'Bienvenido a huellAtende🐾'.center(50)
menu = """
1. Peticiones
2. Quejas
3. Reclamos
4. Sugerencias
5. Admin
6. Salir
"""
print('*'*50)
print(saludo)
print('*'*50)
# Gestor de archivos de la Persona 2: prepara los 4 .txt dentro de data/
gestor = c_archivos()
opcion = 0
while True:
    print(menu)
    opcion = input('Ingresar opcion-->')
    if opcion.isnumeric():
        match opcion:
            case '1':
                menu_tipo('Petición')
            case '2':
                menu_tipo('Queja')
            case '3':
                menu_tipo('Reclamo')
            case '4':
                menu_tipo('Sugerencia')
            case '5':
                menu_admin()
            case '6':
                print('Gracias, chao pescao')
                break
            case _:
                print('❌ Opción no válida, elija un número del 1 al 6')
    else:
        print('❌ Opción no válida, ingrese solo números')
    print('*'*50)
    print('*'*50)
print('Gracias por usar huellAtende🐾')
