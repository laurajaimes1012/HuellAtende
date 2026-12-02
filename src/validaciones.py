# validaciones.py
# Funciones para revisar los datos que ingresa el usuario antes de guardarlos

from datetime import datetime, timedelta

# separador que acordamos para los archivos planos
SEPARADOR = "|"

# campos de cada registro en el orden del pdf
CAMPOS = ["id", "nombre_completo", "tipo_documento", "numero_documento",
          "tipo_telefono", "telefono_contacto", "correo_electronico", "direccion",
          "tipo_solicitud", "fecha_radicacion", "canal_recepcion", "asunto_titulo",
          "descripcion_detallada", "tipo_mascota", "campus_relacionado",
          "fecha_maxima_respuesta", "estado_peticion"]

# opciones permitidas
tipos_documento = ["CC", "TI", "CE", "PP", "NIT"]
nombres_documento = ["Cedula de ciudadania", "Tarjeta de identidad",
                     "Cedula de extranjeria", "Pasaporte", "NIT"]
tipos_telefono = ["Celular", "Fijo", "Corporativo", "Otro"]
tipos_solicitud = ["Petición", "Queja", "Reclamo", "Sugerencia"]
canales = ["Presencial", "Correo electrónico", "Página web", "Teléfono",
           "Redes sociales", "Otro"]
mascotas = ["Perro", "Gato"]
campus = ["Campus Medellín - Ciudad Universitaria",
          "Campus Medellín - Ciudadela Robledo",
          "Campus en el Área de la salud",
          "Campus Medellín - Sede de Posgrado",
          "Campus Medellín - Edificio San Ignacio",
          "Campus Medellín - Antigua Escuela de Derecho",
          "Campus Medellín - Edificio Antioquia",
          "Campus Medellín - Casas Patrimoniales",
          "Campus Medellín - Edificio de Extensión"]
estados = ["Registrada", "En proceso", "Solucionada"]

letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZáéíóúÁÉÍÓÚñÑüÜ"
numeros = "0123456789"


# ----- datos del solicitante -----

def validar_nombre(nombre):
    if len(nombre) < 3 or len(nombre) > 100:
        print("El nombre debe tener entre 3 y 100 caracteres")
        return False
    for c in nombre:
        if c in numeros:
            print("El nombre no puede tener numeros")
            return False
        if c not in letras and c not in " '-":
            print("El nombre tiene un caracter no permitido:", c)
            return False
    return True


def validar_numero_documento(numero):
    if len(numero) < 3 or len(numero) > 15:
        print("El documento debe tener entre 3 y 15 digitos")
        return False
    for c in numero:
        if c not in numeros:
            print("El documento solo puede tener numeros")
            return False
    return True


def validar_telefono(telefono):
    if len(telefono) != 10:
        print("El telefono debe tener 10 digitos")
        return False
    for c in telefono:
        if c not in numeros:
            print("El telefono solo puede tener numeros")
            return False
    return True


def validar_correo(correo):
    if len(correo) == 0 or len(correo) > 254:
        print("El correo es obligatorio y maximo de 254 caracteres")
        return False
    if correo.count("@") != 1:
        print("El correo debe tener un solo @")
        return False
    partes = correo.split("@")
    usuario = partes[0]
    dominio = partes[1]
    if usuario == "":
        print("Falta el usuario antes del @")
        return False
    for c in usuario:
        if c not in letras and c not in numeros and c not in "._-+":
            print("El correo tiene un caracter no permitido:", c)
            return False
    # el dominio debe tener punto, ej: correo.com
    if "." not in dominio or dominio[0] == "." or dominio[-1] == "." or ".." in dominio:
        print("El dominio del correo no es valido (ej: correo.com)")
        return False
    for c in dominio:
        if c not in letras and c not in numeros and c not in ".-":
            print("El dominio tiene un caracter no permitido:", c)
            return False
    terminacion = dominio.split(".")[-1]
    if len(terminacion) < 2:
        print("El dominio debe terminar en algo como .com o .co")
        return False
    return True


def validar_direccion(direccion):
    # es opcional, si esta vacia se acepta
    if direccion == "":
        return True
    if len(direccion) < 5 or len(direccion) > 200:
        print("La direccion debe tener entre 5 y 200 caracteres")
        return False
    for c in direccion:
        if c not in letras and c not in numeros and c not in " #-./":
            print("La direccion tiene un caracter no permitido:", c)
            return False
    return True


# ----- informacion de la pqrs -----

def validar_fecha(texto):
    # devuelve la fecha como datetime o None si esta mal
    try:
        fecha = datetime.strptime(texto, "%d/%m/%Y")
    except ValueError:
        print("Fecha mal escrita, use el formato DD/MM/AAAA")
        return None
    if fecha > datetime.now():
        print("La fecha no puede ser futura")
        return None
    return fecha


def validar_asunto(asunto):
    if len(asunto) < 5 or len(asunto) > 150:
        print("El asunto debe tener entre 5 y 150 caracteres")
        return False
    for c in asunto:
        if c not in letras and c not in numeros and c not in " .,;:¿?¡!()-\"'/#":
            print("El asunto tiene un caracter no permitido:", c)
            return False
    return True


def validar_descripcion(descripcion):
    if descripcion.strip() == "":
        print("La descripcion no puede estar vacia")
        return False
    if len(descripcion) < 20:
        print("La descripcion debe tener minimo 20 caracteres")
        return False
    if len(descripcion) > 2000:
        print("La descripcion debe tener maximo 2000 caracteres")
        return False
    if SEPARADOR in descripcion:
        print("La descripcion no puede tener el caracter", SEPARADOR)
        return False
    return True


# ----- fechas y estado -----

def calcular_fecha_maxima(fecha_registro):
    # la pqrs tiene 30 dias calendario para responderse
    return fecha_registro + timedelta(days=30)


def validar_cambio_estado(estado_actual, estado_nuevo):
    # solo se puede avanzar: Registrada -> En proceso -> Solucionada
    if estado_actual not in estados or estado_nuevo not in estados:
        print("Estado no valido")
        return False
    if estados.index(estado_nuevo) != estados.index(estado_actual) + 1:
        print("No se puede pasar de", estado_actual, "a", estado_nuevo)
        return False
    return True


# ----- funciones para pedir los datos -----

def elegir_opcion(titulo, opciones):
    # muestra las opciones con numero y repite hasta que elija una valida
    while True:
        print(titulo)
        for i in range(len(opciones)):
            print(f"  {i + 1}. {opciones[i]}")
        op = input("Opcion: ").strip()
        if op.isdigit() and 1 <= int(op) <= len(opciones):
            return opciones[int(op) - 1]
        print("Opcion no valida, intente de nuevo")


def pedir_texto(mensaje, funcion):
    # pide un dato hasta que la funcion de validacion diga que esta bien
    while True:
        dato = input(mensaje).strip()
        if funcion(dato):
            return dato


def pedir_fecha():
    while True:
        texto = input("Fecha de radicacion DD/MM/AAAA (enter = hoy): ").strip()
        if texto == "":
            return datetime.now()
        fecha = validar_fecha(texto)
        if fecha != None:
            return fecha


def pedir_datos():
    # pide todos los datos en el orden del pdf y los devuelve en un diccionario
    print("\n--- Datos del solicitante ---")
    nombre = pedir_texto("Nombre completo: ", validar_nombre)
    nombre_doc = elegir_opcion("Tipo de documento:", nombres_documento)
    tipo_doc = tipos_documento[nombres_documento.index(nombre_doc)]
    numero_doc = pedir_texto("Numero de documento: ", validar_numero_documento)
    tipo_tel = elegir_opcion("Tipo de telefono:", tipos_telefono)
    telefono = pedir_texto("Telefono (10 digitos): ", validar_telefono)
    correo = pedir_texto("Correo: ", validar_correo)
    direccion = pedir_texto("Direccion (opcional, enter para omitir): ", validar_direccion)

    print("\n--- Informacion de la PQRS ---")
    tipo_sol = elegir_opcion("Tipo de solicitud:", tipos_solicitud)
    fecha = pedir_fecha()
    canal = elegir_opcion("Canal de recepcion:", canales)
    asunto = pedir_texto("Asunto: ", validar_asunto)
    descripcion = pedir_texto("Descripcion (minimo 20 caracteres): ", validar_descripcion)

    print("\n--- Informacion relacionada ---")
    mascota = elegir_opcion("Tipo de mascota:", mascotas)
    campus_elegido = elegir_opcion("Campus:", campus)

    datos = {
        "nombre_completo": nombre,
        "tipo_documento": tipo_doc,
        "numero_documento": numero_doc,
        "tipo_telefono": tipo_tel,
        "telefono_contacto": telefono,
        "correo_electronico": correo,
        "direccion": direccion,
        "tipo_solicitud": tipo_sol,
        "fecha_radicacion": fecha,
        "canal_recepcion": canal,
        "asunto_titulo": asunto,
        "descripcion_detallada": descripcion,
        "tipo_mascota": mascota,
        "campus_relacionado": campus_elegido,
        "fecha_maxima_respuesta": calcular_fecha_maxima(fecha),
        "estado_peticion": "Registrada",
    }
    return datos


# pruebas
if __name__ == "__main__":
    print(validar_nombre("Juan David Pérez Gómez"))   # True
    print(validar_nombre("Juan123"))                  # False
    print(validar_numero_documento("1037654321"))     # True
    print(validar_numero_documento("10376A321"))      # False
    print(validar_telefono("3001234567"))             # True
    print(validar_telefono("300123ABCD"))             # False
    print(validar_correo("usuario@correo.com"))       # True
    print(validar_correo("usuariocorreo.com"))        # False
    print(validar_direccion("Avenida Siempreviva 742"))  # True
    print(validar_fecha("01/01/2999"))                # None
    print(validar_descripcion("muy corta"))           # False
    print(calcular_fecha_maxima(datetime(2026, 11, 30)))  # 2026-12-30
