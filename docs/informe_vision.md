# Informe de visión – HuellAtende

## 1. Introducción

HuellAtende es un software desarrollado en Python para gestionar las Peticiones, Quejas, Reclamos y Sugerencias (PQRS) relacionadas con la atención y el bienestar de los perros y gatos de la Universidad de Antioquia.

El proyecto surge como respuesta a la necesidad de organizar y facilitar el seguimiento de las solicitudes que recibe el Movimiento Estudiantil de Perritos y Gaticos (MEPEGA), permitiendo almacenar la información de manera estructurada, generar radicados independientes y consultar el estado de cada solicitud.

## 2. Descripción del problema

La recepción de solicitudes relacionadas con el bienestar animal puede realizarse por diferentes canales, como redes sociales, correo electrónico, atención presencial, llamadas telefónicas y otros medios.

Cuando la información se gestiona manualmente, pueden presentarse dificultades para organizar los registros, consultar solicitudes anteriores, controlar los tiempos de respuesta y conocer el estado de cada caso.

Por esta razón, se identifica la necesidad de contar con una herramienta que centralice el registro y la gestión de las PQRS, facilite su consulta y permita obtener información estadística para apoyar el seguimiento de las solicitudes.

## 3. Visión del producto

HuellAtende busca convertirse en una herramienta de apoyo para la gestión organizada y oportuna de las PQRS relacionadas con los perros y gatos de la Universidad de Antioquia.

El software permitirá registrar solicitudes, generar un número de radicado independiente para cada tipo de documento, consultar información almacenada, actualizar los estados de las solicitudes y obtener estadísticas sobre su gestión.

La solución está diseñada para facilitar el acceso al registro de solicitudes por parte de cualquier persona interesada de la comunidad universitaria y apoyar las actividades de seguimiento administrativo.

## 4. Objetivo general

Desarrollar un programa de consola en Python que permita registrar, almacenar, consultar y gestionar las Peticiones, Quejas, Reclamos y Sugerencias relacionadas con el bienestar de los perros y gatos de la Universidad de Antioquia, mediante archivos planos y herramientas de seguimiento y generación de estadísticas.

## 5. Objetivos específicos

- Facilitar el registro de peticiones, quejas, reclamos y sugerencias.
- Generar identificadores consecutivos e independientes para cada tipo de solicitud.
- Validar la información ingresada por los usuarios para reducir errores en los registros.
- Almacenar la información en cuatro archivos planos independientes.
- Permitir la consulta de solicitudes y la visualización de sus respectivos radicados.
- Facilitar la actualización del estado de las solicitudes siguiendo el flujo establecido.
- Calcular estadísticas que permitan analizar el comportamiento y seguimiento de las PQRS.
- Generar reportes de estadísticas en archivos de texto.

## 6. Usuarios del sistema

### 6.1. Usuario general

Cualquier persona de la comunidad universitaria interesada en registrar una PQRS relacionada con los perros y gatos de la Universidad de Antioquia.

Sus necesidades principales son:

- Registrar una solicitud.
- Proporcionar sus datos de contacto y la información relacionada con la PQRS.
- Obtener un número de radicado como comprobante.
- Consultar la información de una solicitud registrada.

### 6.2. Administrador

Persona encargada de apoyar la gestión y seguimiento de las solicitudes registradas en el sistema.

Sus actividades incluyen:

- Consultar las solicitudes almacenadas.
- Revisar el estado general de las PQRS.
- Actualizar el estado de las solicitudes.
- Consultar estadísticas de gestión.
- Exportar reportes de estadísticas.

## 7. Alcance del proyecto

HuellAtende comprende el desarrollo de una aplicación de consola que permite gestionar cuatro tipos de solicitudes: peticiones, quejas, reclamos y sugerencias.

El sistema contempla:

- Registro de información del solicitante.
- Registro de información específica de la PQRS.
- Clasificación de la solicitud según el tipo de mascota y el campus relacionado.
- Asignación de fechas de radicación y fechas máximas de respuesta.
- Generación de radicados en formato de texto.
- Almacenamiento mediante cuatro archivos planos independientes.
- Consulta y actualización de solicitudes.
- Generación y exportación de estadísticas.

El proyecto se desarrolla con Python y utiliza archivos de texto para la persistencia de la información. Su funcionamiento se realiza mediante un menú interactivo en consola.

## 8. Beneficios esperados

- **Organización:** permite mantener los registros de PQRS clasificados por tipo de solicitud.
- **Trazabilidad:** facilita identificar cada solicitud mediante un radicado independiente.
- **Seguimiento:** permite consultar y actualizar los estados de las solicitudes.
- **Control de tiempos:** facilita identificar las fechas máximas de respuesta y las solicitudes próximas a vencer.
- **Información para la gestión:** proporciona estadísticas que permiten conocer el comportamiento de las PQRS.
- **Facilidad de uso:** ofrece un menú de consola para orientar las operaciones del sistema.

## 9. Limitaciones

HuellAtende es una aplicación académica desarrollada para ejecutarse localmente mediante consola. La información se almacena en archivos planos, por lo que no corresponde a una plataforma web ni a una base de datos centralizada.

El sistema depende de la ejecución del programa en un entorno que tenga Python instalado y acceso a los archivos del proyecto.

## 10. Tecnologías utilizadas

- **Lenguaje de programación:** Python.
- **Almacenamiento:** archivos planos `.txt`.
- **Entorno de desarrollo colaborativo:** GitHub.
- **Documentación:** archivos Markdown.
- **Interfaz:** menú interactivo de consola.

## 11. Resultado esperado

Se espera obtener un software funcional que facilite el registro, organización, consulta y seguimiento de las PQRS relacionadas con el bienestar animal en la Universidad de Antioquia, proporcionando una herramienta de apoyo para mejorar la gestión de la información y el control de las solicitudes recibidas.
