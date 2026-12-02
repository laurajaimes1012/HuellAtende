# Manual de usuario
## HuellAtende 🐾
**Sistema de Gestión de Peticiones, Quejas, Reclamos y Sugerencias (PQRS)**

**Universidad de Antioquia – Facultad de Ingeniería**  
**Programa:** Ingeniería Industrial  
**Asignatura:** Algoritmia y Programación  
**Versión del manual:** 1.0

---

## 1. Introducción

HuellAtende es un sistema de gestión de Peticiones, Quejas, Reclamos y Sugerencias (PQRS), desarrollado en Python para facilitar el registro, consulta y seguimiento de solicitudes relacionadas con los servicios y la atención de mascotas en los diferentes campus de la Universidad de Antioquia.

El programa funciona mediante una interfaz de consola y utiliza archivos de texto para almacenar la información. Además, permite generar comprobantes de radicación y consultar estadísticas que facilitan el seguimiento de las solicitudes.

## 2. Objetivo del manual

Explicar al usuario cómo ejecutar y utilizar las funcionalidades principales de HuellAtende, desde el registro de una PQRS hasta la consulta de su estado y la generación de reportes estadísticos.

## 3. Requisitos para utilizar el programa

Antes de ejecutar HuellAtende, se deben tener en cuenta los siguientes requisitos:

- Tener instalado Python 3.10 o una versión posterior.
- Contar con los archivos del proyecto.
- Disponer de una terminal o consola de comandos.
- Tener permisos para crear y modificar archivos en la carpeta del proyecto.

**Librería opcional:** El programa puede utilizar la librería `rich` para presentar los reportes estadísticos con una visualización más organizada. Si no está instalada, el sistema muestra los reportes en texto plano.

Para instalarla, se puede ejecutar el siguiente comando:

```bash
pip install rich
```

## 4. Estructura del proyecto

El proyecto está organizado en las siguientes carpetas y archivos:

```text
HuellAtende/
│
├── src/
│   ├── main.py
│   ├── validaciones.py
│   ├── archivos.py
│   └── reportes.py
│
├── docs/
│   ├── README.md
│   ├── manual_usuario.md
│   ├── plan_versionado.md
│   ├── informe_vision.md
│   └── especificacion_requisitos.md
│
├── images/
│   └── logo_huellatende.png
│
├── data/
│   ├── Peticion.txt
│   ├── Queja.txt
│   ├── Reclamo.txt
│   └── Sugerencia.txt
│
├── README.md
├── LICENSE
├── SOFTWARE.md
└── CRONOGRAMA.md
```

**Descripción de los componentes:**

- `src/`: contiene los archivos de código fuente del programa.
- `main.py`: controla el menú principal y las opciones de interacción.
- `validaciones.py`: contiene las funciones encargadas de verificar los datos ingresados.
- `archivos.py`: administra la creación, lectura, almacenamiento y actualización de los registros.
- `reportes.py`: procesa la información y calcula las estadísticas.
- `docs/`: contiene los documentos y manuales del proyecto.
- `images/`: almacena los elementos gráficos del proyecto.
- `data/`: almacena los archivos de texto donde se guardan las PQRS. Esta carpeta y sus archivos se crean automáticamente al ejecutar el programa si todavía no existen.

## 5. Inicio del programa

Para iniciar HuellAtende, se deben seguir estos pasos:

1. Descargar o clonar el repositorio del proyecto.
2. Abrir una terminal o consola de comandos.
3. Ubicarse en la carpeta principal del proyecto, es decir, en `HuellAtende/`.
4. Ejecutar el siguiente comando:

```bash
python src/main.py
```

5. Esperar a que el programa prepare los archivos de almacenamiento y muestre el menú principal.

**Importante:** El programa debe ejecutarse desde la carpeta raíz del proyecto y no desde la carpeta `src`, para que los archivos de información se almacenen correctamente en `data/`.

## 6. Menú principal

Al iniciar el programa, aparece un mensaje de bienvenida y el siguiente menú:

```text
1. Peticiones
2. Quejas
3. Reclamos
4. Sugerencias
5. Admin
6. Salir
```

El usuario debe ingresar el número correspondiente a la opción que desea utilizar.

Las cuatro primeras opciones permiten gestionar cada tipo de solicitud de manera independiente. La opción Admin permite consultar información general y estadísticas del sistema. La opción Salir finaliza la ejecución.

## 7. Registro de una PQRS

Para registrar una solicitud, se debe seleccionar en el menú principal el tipo correspondiente:

- Petición.
- Queja.
- Reclamo.
- Sugerencia.

Después de seleccionar una opción, el sistema presenta un submenú con las siguientes alternativas:

```text
1. Registrar
2. Consultar y ver radicado
3. Cambiar estado
4. Volver al menú principal
```

Para crear una nueva solicitud, se debe seleccionar la opción **1. Registrar**.

### 7.1. Información del solicitante

El programa solicita los siguientes datos:

- Nombre completo.
- Tipo de documento.
- Número de documento.
- Tipo de teléfono.
- Teléfono de contacto.
- Correo electrónico.
- Dirección (opcional).

El usuario debe ingresar la información solicitada. Si un dato no cumple las condiciones de validación, el sistema mostrará un mensaje indicando el error y solicitará nuevamente la información.

### 7.2. Información de la PQRS

Posteriormente, se solicita:

- Fecha de radicación.
- Canal de recepción.
- Asunto o título.
- Descripción detallada de la solicitud.

La fecha debe ingresarse en formato DD/MM/AAAA. Si se presiona Enter sin escribir una fecha, el programa toma automáticamente la fecha actual.

Los canales de recepción disponibles son:

- Presencial.
- Correo electrónico.
- Página web.
- Teléfono.
- Redes sociales.
- Otro.

La descripción debe contener mínimo 20 caracteres y máximo 2.000 caracteres.

### 7.3. Información relacionada

Finalmente, el sistema solicita:

- Tipo de mascota: Perro o Gato.
- Campus relacionado con la solicitud.

El usuario debe seleccionar una de las opciones que presenta el programa.

### 7.4. Confirmación del registro

Una vez ingresada toda la información, el sistema pregunta:

```text
¿Guardar el registro? (s/n)
```

- Si se ingresa `s`, la solicitud se almacena.
- Si se ingresa `n`, el registro se cancela y no se guarda.

Cuando el registro se guarda correctamente, el sistema asigna un identificador numérico automático y muestra el comprobante de radicación.

Cada tipo de PQRS maneja su propia secuencia de identificadores, comenzando desde el número 1.

## 8. Validaciones de la información

HuellAtende incorpora diferentes validaciones para garantizar que los datos ingresados tengan un formato adecuado.

| Campo | Condición |
|---|---|
| Nombre completo | Entre 3 y 100 caracteres. No admite números. |
| Número de documento | Entre 3 y 15 dígitos numéricos. |
| Teléfono | Exactamente 10 dígitos numéricos. |
| Correo electrónico | Debe tener una estructura de correo válida. |
| Dirección | Es opcional. Si se ingresa, debe tener entre 5 y 200 caracteres. |
| Fecha de radicación | Formato DD/MM/AAAA y no puede ser futura. |
| Asunto | Entre 5 y 150 caracteres. |
| Descripción | Entre 20 y 2.000 caracteres. No admite el separador `|`. |
| Tipo de mascota | Perro o Gato. |
| Estado | Debe seguir el flujo definido por el sistema. |

Si se presenta un error, el programa informa qué condición no se cumple y permite ingresar nuevamente el dato.

## 9. Comprobante o radicado

Después de guardar una PQRS, HuellAtende genera un comprobante de radicación en formato de texto ASCII.

Este comprobante contiene:

- Nombre de la institución y del sistema.
- Número de radicado.
- Estado de la solicitud.
- Fecha y hora de radicación.
- Fecha máxima de respuesta.
- Datos del solicitante.
- Tipo de solicitud y canal de recepción.
- Tipo de mascota y campus relacionado.
- Asunto o título de la solicitud.

El comprobante tiene un ancho fijo de 120 caracteres por línea y utiliza un marco de caracteres ASCII.

La descripción detallada no se incluye en el comprobante.

Si el usuario no proporciona una dirección, el sistema muestra el valor `N/A`.

El programa guarda automáticamente el comprobante generado al registrar una nueva solicitud, dentro de la carpeta:

```text
data/radicados/
```

Los archivos se identifican con el tipo de solicitud y el número de radicado.

## 10. Consultar una PQRS

Para consultar una solicitud, el usuario debe:

1. Seleccionar el tipo de PQRS en el menú principal.
2. Elegir la opción **2. Consultar y ver radicado**.
3. Revisar la lista de registros disponibles.

El sistema muestra una tabla con la siguiente información:

- ID del registro.
- Fecha de radicación.
- Estado actual.
- Asunto de la solicitud.

Después, solicita el identificador del registro que se desea consultar.

Si el ID existe, se muestra el comprobante de radicación correspondiente.

El programa también pregunta si se desea guardar una copia del comprobante en formato `.txt`. Si se responde afirmativamente, el archivo se guarda en `data/radicados/`.

Si el identificador no existe, el sistema informa que no se encontró el registro.

## 11. Cambiar el estado de una PQRS

Para actualizar el estado de una solicitud, se deben seguir estos pasos:

1. Seleccionar el tipo de PQRS correspondiente.
2. Elegir la opción **3. Cambiar estado**.
3. Consultar la lista de registros disponibles.
4. Ingresar el ID de la solicitud que se desea actualizar.
5. Revisar el estado actual y el nuevo estado propuesto.
6. Confirmar el cambio ingresando `s`.

El sistema maneja tres estados:

| Estado | Descripción |
|---|---|
| Registrada | La solicitud acaba de ingresar al sistema. |
| En proceso | La solicitud se encuentra en proceso de atención. |
| Solucionada | La solicitud ha finalizado su proceso de atención. |

Los cambios deben realizarse siguiendo obligatoriamente este orden:

**Registrada → En proceso → Solucionada**

No es posible saltarse estados ni regresar a uno anterior. Si una solicitud ya está solucionada, no admite más cambios.

Cuando una solicitud cambia al estado Solucionada, el sistema registra automáticamente la fecha de respuesta para utilizarla posteriormente en el cálculo de las estadísticas.

## 12. Módulo de administración

Desde el menú principal se puede ingresar a la opción **5. Admin**.

Este módulo permite acceder a las siguientes funcionalidades:

```text
1. Estadísticas
2. Estado general de todas las PQRS
3. Exportar estadísticas a archivo .txt
4. Volver al menú principal
```
Nota: El menú de administración se encuentra disponible desde el menú principal del programa. Actualmente, el sistema no implementa un mecanismo de autenticación mediante usuario y contraseña, por lo que cualquier persona que ejecute el programa puede acceder a estas opciones.

### 12.1. Consultar estadísticas

Al seleccionar la opción **1. Estadísticas**, el sistema procesa los registros almacenados y presenta los siguientes indicadores:

1. **Promedio de días de respuesta:** calcula el promedio de días que tardan en solucionarse las PQRS que ya tienen fecha de respuesta registrada. El resultado se presenta como un número entero.
2. **Cantidad de PQRS por tipo:** muestra cuántas peticiones, quejas, reclamos y sugerencias se han registrado.
3. **Cantidad de solicitudes por tipo de mascota:** compara los registros relacionados con perros y gatos.
4. **Campus con mayor cantidad de solicitudes:** identifica el campus que concentra el mayor número de PQRS.
5. **Solicitudes activas próximas a vencer y vencidas:** identifica las solicitudes que todavía no están solucionadas y cuya fecha máxima de respuesta está próxima o ya se encuentra vencida (máx 5 dias).
6. **Solicitudes activas más antiguas:** identifica las PQRS pendientes que llevan más tiempo registradas.

Estas estadísticas permiten conocer el comportamiento de las solicitudes y apoyar el seguimiento de su atención.

### 12.2. Consultar el estado general

Al seleccionar la opción **2. Estado general de todas las PQRS**, el sistema presenta los registros de los cuatro tipos de solicitudes.

Después, permite seleccionar el tipo de PQRS del cual se desea consultar un radicado.

### 12.3. Exportar estadísticas

Al seleccionar la opción **3. Exportar estadísticas a archivo .txt**, el programa genera un archivo de texto con los resultados estadísticos.

El archivo se guarda en la carpeta `data/` con el nombre:

```text
reporte_estadisticas.txt
```

Este documento permite conservar y revisar los resultados generados por el sistema.

## 13. Almacenamiento de la información

HuellAtende utiliza cuatro archivos de texto independientes para almacenar las solicitudes:

| Archivo | Información almacenada |
|---|---|
| Peticion.txt | Registros de peticiones. |
| Queja.txt | Registros de quejas. |
| Reclamo.txt | Registros de reclamos. |
| Sugerencia.txt | Registros de sugerencias. |

Cada archivo almacena únicamente las solicitudes correspondientes a su categoría.

Los registros se guardan en formato de texto plano y utilizan el carácter `|` como separador entre campos.

La carpeta `data/` y los cuatro archivos se preparan automáticamente al iniciar el programa cuando no existen previamente.

**Recomendación:** No modificar manualmente el contenido de estos archivos, ya que cualquier alteración puede afectar la lectura y el funcionamiento del sistema. Se recomienda conservar copias de seguridad periódicas de la carpeta `data/`.

## 14. Finalizar el programa

Para cerrar HuellAtende, el usuario debe regresar al menú principal y seleccionar la opción:

```text
6. Salir
```

El programa mostrará un mensaje de despedida y finalizará su ejecución.

## 15. Recomendaciones generales

- Ingresar información real y correctamente diligenciada.
- Verificar los datos antes de confirmar el registro.
- Conservar el número de radicado para facilitar futuras consultas.
- No modificar manualmente los archivos de almacenamiento.
- Realizar copias de seguridad de la carpeta `data/`.
- Seguir el orden establecido para actualizar los estados de las solicitudes.
- Ejecutar siempre el programa desde la carpeta raíz del proyecto.
- No cerrar la consola mientras se esté realizando una operación de registro o actualización.

## 16. Solución de inconvenientes frecuentes

| Situación | Posible solución |
|---|---|
| El programa no inicia. | Verificar que Python esté instalado y ejecutar el comando desde la carpeta raíz del proyecto. |
| No se encuentran los módulos de Python. | Comprobar que los cuatro archivos `.py` estén dentro de `src/`. |
| El sistema rechaza un dato. | Revisar el formato y las condiciones indicadas por el mensaje de validación. |
| No aparece una solicitud al consultarla. | Verificar que el tipo de PQRS seleccionado sea correcto y que el ID exista. |
| No se muestra el reporte con formato visual. | Instalar la librería opcional `rich` o continuar utilizando la presentación en texto plano. |
| No se encuentra el archivo de estadísticas. | Ejecutar nuevamente la opción de exportación desde el módulo Admin y revisar la carpeta `data/`. |

---

**HuellAtende 🐾**  
*Sistema de Gestión de Peticiones, Quejas, Reclamos y Sugerencias.*

**Universidad de Antioquia – Facultad de Ingeniería**  
*Manual de usuario – Versión 1.0*
