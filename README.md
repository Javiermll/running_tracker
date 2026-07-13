# Running Tracker

**Proyecto:** Evaluación del Módulo 3 — Bootcamp Full Stack Python Trainee (Talento Digital / Alkemy)

## Descripción

Running Tracker es un sistema de gestión de datos por consola, desarrollado como proyecto integrador del Módulo 3 (Estructuras de control, funciones y manejo de datos) del bootcamp de Talento Digital/Alkemy. Permite registrar carreras de running con sus datos (fecha, distancia, tiempo, sensación, ruta), consultar el historial, buscar y eliminar carreras por ID, y obtener estadísticas: clasificación de ritmo por carrera, ritmo promedio general, récords personales por distancia, y racha de días consecutivos corriendo.

Todo el estado de la aplicación (historial de carreras) se mantiene en memoria durante la ejecución, ya que se trata de un proyecto exclusivamente de consola, sin persistencia en archivo ni base de datos.

## 📦 Repositorio

[Ver repositorio en GitHub](https://github.com/Javiermll/running_tracker)

## 🛠️ Stack Tecnológico

- Python 3
- Módulo `datetime` (manejo y formateo de fechas, cálculo de días con `timedelta`)
- Sin dependencias externas — solo librería estándar de Python

## 🗂️ Estructuras de datos utilizadas

- **Diccionarios (`dict`)**: cada carrera se representa como un diccionario con sus 7 campos (`id`, `fecha`, `nombre_evento`, `distancia_km`, `tiempo_min`, `sensacion`, `ruta`).
- **Listas (`list`)**: el `historial` completo de carreras es una lista de diccionarios.
- **Conjuntos (`set`)**: las fechas únicas en que se corrió, usadas para calcular la racha de días consecutivos sin contar duplicados cuando hay más de una carrera el mismo día.
- **Tuplas (`tuple`)**: los récords personales por distancia se guardan como `(distancia_km, tiempo_min)` — un par inmutable que se reemplaza completo cada vez que se supera una marca, nunca se modifica parcialmente.

## ✨ Funcionalidades

- Registro de carreras con validación de entrada (distancia y tiempo positivos, fecha con formato válido, tiempo ingresable en minutos u horas).
- Historial de carreras con vista formateada (fecha, evento, distancia, tiempo, sensación, ruta).
- Búsqueda de carrera por ID.
- Eliminación de carrera por ID, con confirmación.
- Clasificación de ritmo por carrera (rápida / moderada / trote suave).
- Cálculo de ritmo promedio general del historial.
- Récords personales por distancia (mejor tiempo registrado para cada distancia corrida).
- Racha de días consecutivos corriendo, calculada de forma recursiva.
- Manejo de errores con `try/except` en todas las entradas del usuario (conversión de texto a número, formato de fecha, formato de horas/minutos).

## 🧠 Decisiones técnicas

**Arquitectura modular en 4 archivos.** El proyecto se separó en `main.py` (menú y orquestación), `validaciones.py` (validación de datos de entrada), `carreras.py` (historial y operaciones CRUD sobre las carreras) y `analisis.py` (cálculos y estadísticas). Cada archivo tiene una única responsabilidad, de forma que un cambio en el cálculo de estadísticas nunca arriesga romper el manejo del historial, y viceversa.

**`while True` + `try/except` para validaciones.** Las funciones de `validaciones.py` (`validar_distancia`, `validar_tiempo`, `validar_fecha`) repiten la solicitud del dato hasta que sea válido, en vez de aceptar un solo intento fallido y terminar el programa.

**ID autogenerado.** El ID de cada carrera se calcula automáticamente como `len(historial) + 1`, evitando que el usuario tenga que asignar (y potencialmente repetir) un identificador manualmente.

**Ingreso de tiempo flexible (minutos u horas).** Para carreras largas (ej. una maratón), se agregó la opción de ingresar el tiempo en formato horas,minutos (ej. `3,30`), que se convierte internamente a minutos totales — una sola unidad interna, sin importar cómo lo ingresó el usuario.

**Recursión limitada al cálculo de racha.** De todas las funciones de análisis, solo `calcular_racha()` se implementó de forma recursiva, porque es el único caso donde el resultado de un día depende genuinamente del resultado del día anterior (caso base: un día sin carrera corta la cadena). Otros cálculos que también podrían forzarse a recursión (como contar carreras en un rango de fechas) se resolvieron con bucles simples, por ser la herramienta más clara para ese problema.

**Desafío: inconsistencia de tipos en fechas.** `validar_fecha()` retorna un objeto `datetime` (no un string), lo que inicialmente causó un error al intentar volver a parsear esa fecha con `datetime.strptime()` en la sección de estadísticas. Se resolvió usando `.date()` directamente sobre el objeto ya existente, sin volver a convertirlo desde texto.

**Desafío: excepciones no cubiertas en formato horas/minutos.** Al ingresar el tiempo en formato `horas,minutos`, un input incompleto (ej. `"3"` sin coma) generaba un `IndexError` no capturado por el `except ValueError` inicial. Se agregó un segundo bloque `except IndexError` con un mensaje específico para ese caso.

## ▶️ Cómo ejecutar

```bash
python main.py
```

El programa muestra un menú interactivo con las siguientes opciones:

1. Agregar carrera
2. Ver historial
3. Buscar carrera por ID
4. Eliminar carrera
5. Ver estadísticas (ritmo promedio, racha, récords)
6. Salir
