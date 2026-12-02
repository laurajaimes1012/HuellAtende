# Especificación de requisitos – HuellAtende

## 1. Introducción

Este documento presenta los requisitos funcionales y no funcionales del software HuellAtende, desarrollado para gestionar las Peticiones, Quejas, Reclamos y Sugerencias (PQRS) relacionadas con el bienestar de los perros y gatos de la Universidad de Antioquia.

La especificación establece las funcionalidades que debe ofrecer el sistema, las validaciones de información y las condiciones que orientan su funcionamiento.

## 2. Objetivo

Definir los requisitos que permiten establecer el comportamiento y las características de calidad de HuellAtende, proporcionando una referencia para su desarrollo, integración, pruebas y validación.

## 3. Descripción general del sistema

HuellAtende es una aplicación desarrollada en Python que funciona mediante un menú interactivo en consola. Permite registrar y gestionar cuatro tipos de solicitudes: peticiones, quejas, reclamos y sugerencias.

La información se almacena en archivos planos independientes, uno por cada tipo de PQRS. El sistema permite consultar registros, generar radicados, actualizar estados y obtener estadísticas relacionadas con la gestión de las solicitudes.

## 4. Usuarios del sistema

### 4.1. Usuario general

Persona que desea registrar una petición, queja, reclamo o sugerencia relacionada con los perros y gatos de la Universidad de Antioquia.

### 4.2. Administrador

Persona encargada de consultar, gestionar y hacer seguimiento a las solicitudes almacenadas, así como de revisar y exportar las estadísticas del sistema.

## 5. Requisitos funcionales

Los requisitos funcionales describen las acciones y operaciones que debe realizar HuellAtende.

### RF-01. Menú principal

El sistema debe presentar un menú principal en consola que permita acceder a las opciones de gestión de PQRS, administración y salida del programa.

### RF-02. Registro de PQRS

El sistema debe permitir registrar cuatro tipos de solicitudes:

- Peticiones.
- Quejas.
- Reclamos.
- Sugerencias.

### RF-03. Generación de identificadores

El sistema debe asignar un identificador entero, consecutivo y autoincremental a cada solicitud registrada.

Cada tipo de PQRS debe manejar su propia secuencia de identificadores, comenzando desde 1 y evitando la repetición de números dentro de su respectivo archivo.

### RF-04. Registro de datos del solicitante

El sistema debe permitir ingresar la siguiente información:

- Nombre completo.
- Tipo de documento.
- Número de documento.
- Tipo de teléfono.
- Teléfono de contacto.
- Correo electrónico.
- Dirección.

La dirección debe ser opcional.

### RF-05. Registro de información de la PQRS

El sistema debe solicitar:

- Tipo de solicitud.
- Fecha de radicación.
- Canal de recepción.
- Asunto o título.
- Descripción detallada.

### RF-06. Registro de información relacionada

El sistema debe permitir especificar:

- Tipo de mascota: perro o gato.
- Campus relacionado con la solicitud.

### RF-07. Gestión de fechas

El sistema debe registrar la fecha de radicación y calcular automáticamente la fecha máxima de respuesta, correspondiente a 30 días calendario después de la fecha de registro.

### RF-08. Estado de las solicitudes

El sistema debe asignar inicialmente el estado **Registrada** a cada PQRS.

También debe permitir actualizar el estado siguiendo la secuencia establecida:

1. Registrada.
2. En proceso.
3. Solucionada.

### RF-09. Almacenamiento de información

El sistema debe almacenar las solicitudes en cuatro archivos planos independientes:

| Archivo | Información almacenada |
|---|---|
| Peticion.txt | Peticiones |
| Queja.txt | Quejas |
| Reclamo.txt | Reclamos |
| Sugerencia.txt | Sugerencias |

Cada archivo debe conservar la información correspondiente a su tipo de solicitud.

### RF-10. Generación del radicado

El sistema debe generar un comprobante de radicación en formato de texto ASCII con un ancho fijo de 120 caracteres por línea.

El comprobante debe incluir:

- Nombre del sistema e identificación del comprobante.
- Número de radicado.
- Fecha de radicación.
- Estado inicial.
- Fecha máxima de respuesta.
- Datos del solicitante.
- Clasificación de la PQRS.
- Canal de recepción.
- Tipo de mascota.
- Campus relacionado.
- Asunto de la solicitud.

La descripción detallada no debe aparecer en el comprobante. Cuando la dirección no haya sido ingresada, debe mostrarse el valor N/A.

### RF-11. Consulta de solicitudes

El sistema debe permitir consultar las solicitudes registradas mediante su identificador y visualizar la información correspondiente al radicado.

### RF-12. Consulta del estado general

El sistema debe permitir visualizar el estado general de las PQRS almacenadas mediante sus respectivos radicados.

### RF-13. Generación de estadísticas

El sistema debe calcular el promedio de días de respuesta de las PQRS solucionadas, expresado en valores enteros.

Adicionalmente, debe generar cinco estadísticas relacionadas con la gestión de las solicitudes:

1. Cantidad de solicitudes registradas por tipo de PQRS.
2. Cantidad de solicitudes relacionadas con perros y gatos.
3. Campus con mayor cantidad de solicitudes.
4. Solicitudes activas próximas a vencer y solicitudes vencidas.
5. Solicitud activa más antigua.

### RF-14. Exportación de estadísticas

El sistema debe permitir exportar las estadísticas generadas a un archivo de texto para facilitar su consulta.

### RF-15. Salida del programa

El sistema debe ofrecer una opción que permita finalizar la ejecución de manera controlada.

## 6. Requisitos de validación de datos

El sistema debe validar la información ingresada antes de almacenarla.

### 6.1. Datos del solicitante

| Campo | Condición de validación |
|---|---|
| Nombre completo | Obligatorio, entre 3 y 100 caracteres. Permite letras, espacios, tildes, apóstrofes y guiones. No permite números. |
| Tipo de documento | Obligatorio. Valores: CC, TI, CE, PP y NIT. |
| Número de documento | Obligatorio, entre 3 y 15 dígitos numéricos. |
| Tipo de teléfono | Obligatorio. Valores: Celular, Fijo, Corporativo y Otro. |
| Teléfono | Obligatorio, exactamente 10 dígitos numéricos. |
| Correo electrónico | Obligatorio, máximo 254 caracteres y con estructura de correo válida. |
| Dirección | Opcional, entre 5 y 200 caracteres cuando se ingresa. |

### 6.2. Información de la PQRS

| Campo | Condición de validación |
|---|---|
| Tipo de solicitud | Obligatorio. Petición, Queja, Reclamo o Sugerencia. |
| Fecha de radicación | Obligatoria y no puede ser posterior a la fecha actual. |
| Canal de recepción | Obligatorio. Presencial, Correo electrónico, Página web, Teléfono, Redes sociales u Otro. |
| Asunto | Obligatorio, entre 5 y 150 caracteres. |
| Descripción | Obligatoria, entre 20 y 2.000 caracteres y no puede contener únicamente espacios. |

### 6.3. Información relacionada

| Campo | Condición de validación |
|---|---|
| Tipo de mascota | Obligatorio. Perro o Gato. |
| Campus | Obligatorio. Debe corresponder a una de las opciones establecidas para el proyecto. |

### 6.4. Estado y fechas

- El estado inicial debe ser Registrada.
- Los cambios deben seguir la secuencia Registrada → En proceso → Solucionada.
- La fecha máxima de respuesta debe calcularse sumando 30 días calendario a la fecha de radicación.

## 7. Requisitos no funcionales

Los requisitos no funcionales establecen las condiciones de calidad y funcionamiento del sistema.

### RNF-01. Usabilidad

El programa debe contar con un menú de consola organizado, con opciones identificables y mensajes que orienten al usuario durante el registro y la consulta de información.

### RNF-02. Validación y confiabilidad de los datos

El sistema debe validar los datos ingresados para reducir errores y evitar almacenar información que no cumpla las condiciones establecidas.

### RNF-03. Persistencia

La información registrada debe conservarse en los archivos planos correspondientes, de manera que pueda consultarse en ejecuciones posteriores del programa.

### RNF-04. Organización de la información

El sistema debe mantener separados los cuatro tipos de PQRS mediante archivos independientes y una estructura de datos uniforme.

### RNF-05. Mantenibilidad

El código debe estar organizado en módulos que separen las responsabilidades de validación, manipulación de archivos, generación de reportes y ejecución principal.

### RNF-06. Compatibilidad

El programa debe estar desarrollado en Python y poder ejecutarse desde un entorno que tenga instalada una versión compatible del lenguaje y las dependencias requeridas.

### RNF-07. Legibilidad de los comprobantes

Los radicados deben presentar la información de manera organizada y alineada, respetando el ancho establecido de 120 caracteres por línea.

### RNF-08. Disponibilidad de la información

El sistema debe permitir consultar los registros almacenados y generar estadísticas a partir de la información disponible en los archivos planos.

## 8. Restricciones del sistema

- El programa funciona mediante una interfaz de consola.
- La información se almacena en archivos de texto plano.
- Los cuatro archivos de PQRS deben permanecer independientes.
- Cada tipo de solicitud maneja una numeración consecutiva propia.
- El plazo máximo de respuesta es de 30 días calendario.
- El proyecto está desarrollado en Python.
- El sistema requiere acceso a los archivos de datos para almacenar y consultar las solicitudes.

## 9. Criterios generales de aceptación

Se considerará que el sistema cumple sus requisitos cuando se pueda comprobar que:

1. El menú principal permite acceder a las opciones disponibles.
2. Se pueden registrar los cuatro tipos de PQRS.
3. Los datos ingresados pasan por las validaciones correspondientes.
4. Los identificadores se generan de forma consecutiva e independiente.
5. Las solicitudes quedan almacenadas en el archivo correspondiente.
6. Los radicados respetan el formato y el ancho establecido.
7. Las solicitudes pueden consultarse y actualizarse según el flujo de estados.
8. Las fechas máximas de respuesta se calculan correctamente.
9. Las estadísticas se generan a partir de los registros almacenados.
10. Los reportes pueden exportarse a un archivo de texto.

## 10. Relación con el desarrollo

Esta especificación sirve como referencia para comprobar que las funcionalidades desarrolladas en los módulos `main.py`, `validaciones.py`, `archivos.py` y `reportes.py` respondan a las necesidades establecidas para HuellAtende.

Los requisitos deben contrastarse con las pruebas del programa para verificar su cumplimiento antes de la entrega final.
