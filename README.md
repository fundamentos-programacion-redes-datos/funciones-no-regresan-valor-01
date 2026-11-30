# Funciones y procedimientos en Python

**Fundamentos de Programación | Redes y Analítica de Datos | Semana 09**

## 1. ¿Por qué utilizar procedimientos?

Hasta ahora hemos utilizado variables, operadores, condicionales, ciclos repetitivos y estructuras de datos para resolver problemas. El siguiente paso consiste en organizar estas instrucciones en bloques que tengan una responsabilidad definida.

Un **procedimiento** agrupa instrucciones destinadas a realizar una tarea. Podemos llamarlo por su nombre cuando necesitemos ejecutar esa tarea, sin tener que escribir nuevamente todas las instrucciones que lo componen.

Pensemos en una impresora: cuando solicitamos imprimir un documento, esperamos que realice una acción. No necesitamos conocer todos sus procesos internos ni recibir un valor numérico como resultado. De manera similar, un procedimiento puede solicitar información, presentar mensajes, generar reportes o guardar datos.

En Python no existe una palabra reservada diferente para declarar procedimientos. Se utiliza `def` tanto para funciones que producen un resultado aprovechable como para aquellas orientadas a realizar acciones. Estas últimas, si terminan sin un `return` explícito, devuelven automáticamente `None`.

## 2. Problemática: reporte de empleados

Una organización necesita registrar los nombres, apellidos y años de nacimiento de sus empleados. El usuario debe poder ingresar tantos empleados como necesite y decidir cuándo finalizar el registro. Al terminar, se presenta un reporte con los nombres, apellidos y edades calculadas a partir del año de nacimiento.

El archivo [`ejemplo.py`](ejemplo.py) resuelve esta problemática mediante un procedimiento llamado `generar_reporte()`.

| Entrada | Proceso | Salida |
| --- | --- | --- |
| Nombre, apellido y año de nacimiento de cada empleado. Opción para finalizar. | Capturar información, calcular la edad aproximada, acumular el texto y controlar el ciclo. | Reporte de todos los empleados en la terminal. |

## 3. Estructura general de la solución

El programa puede comprenderse a partir de tres componentes:

| Componente | Responsabilidad |
| --- | --- |
| `import datetime` | Proporcionar acceso a herramientas de fecha y hora. |
| `def generar_reporte():` | Definir las instrucciones necesarias para construir y presentar el reporte. |
| `if __name__ == "__main__":` | Controlar cuándo se realiza la llamada inicial al procedimiento. |

La definición de una función no ejecuta su cuerpo. Las instrucciones se ejecutan cuando se realiza la llamada correspondiente.

```mermaid
flowchart TD
    A[Inicio del archivo] --> B[Importar datetime]
    B --> C[Definir generar_reporte]
    C --> D{¿Se ejecuta como programa principal?}
    D -->|Sí| E[Llamar a generar_reporte]
    D -->|No| F[Función disponible para importar]
    E --> G[Inicializar acumulador y bandera]
    G --> H[Solicitar datos del empleado]
    H --> I[Calcular edad aproximada]
    I --> J[Acumular información]
    J --> K[Solicitar opción]
    K --> L{¿Opción igual a 1?}
    L -->|No| H
    L -->|Sí| M[Mostrar reporte final]
    M --> N[Finalizar procedimiento]
```

## 4. Entendiendo el código paso a paso

### 4.1. Importación del módulo `datetime`

```python
import datetime
```

Un módulo permite utilizar funcionalidades desarrolladas previamente. En este caso, `datetime` pertenece a la biblioteca estándar de Python, por lo que no es necesario instalar paquetes adicionales.

El programa consulta el año del sistema para evitar escribir un año fijo en el código.

### 4.2. Definición del procedimiento

```python
def generar_reporte():
```

| Elemento | Significado |
| --- | --- |
| `def` | Palabra reservada que introduce la definición. |
| `generar_reporte` | Nombre descriptivo de la tarea. |
| `()` | No se declaran parámetros en este ejemplo. |
| `:` | Marca el comienzo del bloque, que debe estar indentado. |

Los datos se solicitan dentro del procedimiento mediante `input()`. Por ese motivo, en esta solución no hace falta suministrar argumentos al llamarlo. Esto no significa que todos los procedimientos deban carecer de parámetros.

El texto entre comillas triples situado al inicio del cuerpo es una **docstring**: documenta qué hace la función. El bloque entre comillas triples del comienzo del archivo, donde aparece `obtenerMensaje`, es solo texto ilustrativo; no define una segunda función ejecutable.

### 4.3. Inicialización de variables

| Variable | Valor inicial | Función en el algoritmo |
| --- | --- | --- |
| `mensaje_final` | Cadena vacía (`""`) | Acumulador de texto que conservará el reporte. |
| `bandera` | `True` | Variable booleana que permite iniciar y controlar el ciclo. |

Estas variables son locales a `generar_reporte()`. Cada nueva llamada al procedimiento comienza con sus propios valores iniciales.

**Importante:** el acumulador no siempre tiene que ser numérico. En este ejemplo se acumulan cadenas de texto, conservando la información registrada en iteraciones anteriores.

### 4.4. El ciclo repetitivo y la entrada de datos

El ciclo `while bandera:` se ejecuta mientras la bandera sea verdadera. En cada iteración se solicitan los datos de un empleado.

| Variable | Tipo de dato después de la captura y conversión |
| --- | --- |
| `nombre` | `str` |
| `apellido` | `str` |
| `anio_nacimiento` | `int` |

La función incorporada `input()` entrega texto, incluso cuando el usuario escribe números. Por ello, se aplica `int()` al año de nacimiento y, más adelante, a la opción de salida.

### 4.5. Cálculo de la edad

El programa resta el año de nacimiento al año actual, obtenido con `datetime.datetime.now().year`.

Por ejemplo, si el año de ejecución es 2026 y una persona nació en 2000, el resultado es 26. Se trata de la edad que cumple durante ese año, no necesariamente de su edad exacta al día de la consulta, pues no se registran el mes ni el día de nacimiento.

### 4.6. Construcción del reporte: acumulador y f-strings

En cada vuelta, el programa añade a `mensaje_final` un nuevo bloque de texto que contiene los datos del empleado. Para ello utiliza **f-strings**, que permiten insertar valores de variables entre llaves.

Ejemplo independiente de la misma técnica:

```python
ciudad = "Loja"
texto = f"Ciudad: {ciudad}\n"
```

El resultado es una cadena con el nombre de la ciudad y un salto de línea (`\n`). En el programa de empleados se aplica la misma técnica a cada campo y se conserva el contenido previo del acumulador.

| Momento | Contenido del acumulador |
| --- | --- |
| Antes del ciclo | Vacío |
| Primera iteración | Datos del empleado 1 |
| Segunda iteración | Datos del empleado 1 + datos del empleado 2 |
| Tercera iteración | Datos de los empleados 1, 2 y 3 |

No se utiliza una lista de empleados: la estructura elegida en esta solución es una cadena que contiene el reporte formateado.

### 4.7. Control de salida del ciclo

El usuario introduce un número para decidir si desea finalizar. Cuando la opción es `1`, la bandera cambia a `False`. Al reevaluarse la condición del `while`, termina la repetición. Cualquier otro entero permite registrar otro empleado.

Aquí se integran tres conceptos estudiados anteriormente: una variable booleana, una estructura condicional y un ciclo repetitivo controlado mediante una bandera.

### 4.8. Presentación del reporte

La última acción del procedimiento es mostrar el acumulador con `print(mensaje_final)`. Esta instrucción se encuentra **fuera del `while`**, aunque permanece dentro de la función.

La indentación es decisiva: si la impresión estuviera dentro del ciclo, se mostraría el reporte acumulado después de cada registro. En la solución original se muestra una sola vez al finalizar la captura.

## 5. ¿Por qué se considera un procedimiento?

`generar_reporte()` solicita datos, calcula edades y muestra información. No entrega el reporte como un valor que otro bloque de código pueda almacenar o procesar directamente.

Es fundamental distinguir **mostrar** de **retornar**:

| Característica | Mostrar información (`print`) | Retornar información (`return`) |
| --- | --- | --- |
| Propósito | Presentar datos, normalmente en pantalla. | Entregar un valor a quien llamó a la función. |
| Resultado | La información se visualiza. | La información puede almacenarse o utilizarse en otra operación. |
| En este ejemplo | Se utiliza para presentar el reporte. | No se emplea un retorno explícito. |

Aunque se realizan cálculos dentro de la función, esto no la convierte necesariamente en una función que retorna un resultado significativo. Lo determinante es si ese resultado se entrega al código que hizo la llamada.

En Python, finalizar una función sin un retorno explícito produce el valor `None`.

## 6. La importancia de `if __name__ == "__main__":`

Python asigna automáticamente a cada módulo una variable especial llamada `__name__`. Su contenido depende de cómo se utilice el archivo.

| Forma de utilizar el archivo | Valor de `__name__` en `ejemplo.py` | ¿Se llama automáticamente a `generar_reporte()`? |
| --- | --- | --- |
| Ejecutar `python3 ejemplo.py` | `"__main__"` | Sí. |
| Importar con `import ejemplo` desde otro archivo | `"ejemplo"` | No. |

El bloque principal del archivo realiza la llamada únicamente cuando se cumple la condición:

```python
if __name__ == "__main__":
    generar_reporte()
```

Podemos imaginar este bloque como un interruptor: cuando el archivo se utiliza como programa principal, se activa la tarea; cuando se importa, la función queda disponible para ser llamada expresamente desde otro programa.

### Ejecución directa

```bash
python3 ejemplo.py
```

La condición es verdadera y se inicia el registro interactivo.

### Importación desde otro archivo

Como demostración adicional, se puede crear un archivo `principal.py` en el mismo directorio:

```python
from ejemplo import generar_reporte

if __name__ == "__main__":
    generar_reporte()
```

Al ejecutar `python3 principal.py`, el reporte se inicia por la llamada en `principal.py`, no por la importación. Este archivo es una propuesta didáctica adicional, no un requisito del ejemplo original.

La estructura `if __name__ == "__main__":` no impide que Python ejecute las instrucciones de nivel superior que se encuentren fuera de ese bloque durante una importación; únicamente controla las instrucciones que están dentro de él.

Esta práctica permite reutilizar código, organizar proyectos con varios archivos y preparar funciones para pruebas independientes.

## 7. Ejecución del ejemplo

Se requiere Python 3. Desde la raíz del repositorio:

```bash
python3 ejemplo.py
```

Una posible interacción, suponiendo que el año del sistema es 2026, sería:

```text
Ingrese nombre de empleado: Ana
Ingrese apellido de empleado: Torres
Ingrese año de nacimiento de empleado: 2000
Ingrese 1 si desea salir del ciclo: 0
Ingrese nombre de empleado: Luis
Ingrese apellido de empleado: Mora
Ingrese año de nacimiento de empleado: 1995
Ingrese 1 si desea salir del ciclo: 1
Nombre: Ana
Apellido: Torres
Edad: 26
----------||||--------
Nombre: Luis
Apellido: Mora
Edad: 31
----------||||--------
```

El usuario controla el número de registros. En este ejemplo ilustrativo se ingresan dos; los resultados de edad dependerán del año de ejecución.

## 8. Relación con los conceptos estudiados

| Concepto | Aplicación en la solución |
| --- | --- |
| Variables | Almacenar datos de cada empleado. |
| Tipos de datos | Cadenas, enteros y booleanos. |
| Operadores aritméticos | Calcular la diferencia entre años. |
| Acumuladores | Construir el reporte de forma progresiva. |
| Ciclos repetitivos | Registrar una cantidad variable de empleados. |
| Condicionales | Determinar cuándo finalizar la captura. |
| Funciones incorporadas | Leer datos, convertir tipos y mostrar información. |
| Módulos | Consultar la fecha del sistema. |
| Procedimientos | Agrupar una tarea completa bajo un nombre. |
| Punto de entrada | Separar la ejecución directa de la importación. |

## 9. Aplicaciones en Redes y Analítica de Datos

La misma idea de agrupar una tarea en un procedimiento se puede utilizar para presentar el estado de dispositivos de red, generar reportes de conectividad, mostrar estadísticas de tráfico o registrar resultados de un proceso de análisis de datos.

El propósito es separar responsabilidades. Por ejemplo, un procedimiento puede presentar un informe, mientras que una función con retorno puede calcular las estadísticas que ese informe necesita. Así, una misma lógica de cálculo puede utilizarse en una terminal, una aplicación web o un proceso automatizado.

## 10. Alcance de la solución

El ejemplo está enfocado en la comprensión de los procedimientos y en la integración de estructuras básicas. No valida años imposibles ni entradas no numéricas; una conversión inválida a entero puede detener la ejecución. Tampoco calcula la edad exacta a partir de una fecha completa ni almacena permanentemente el reporte.

Estas características corresponden al alcance del código original y no impiden cumplir su objetivo didáctico con entradas válidas.

## 11. Conclusión

Aprender a utilizar procedimientos significa comenzar a organizar las soluciones de programación en unidades con responsabilidades identificables. En lugar de concentrar todas las instrucciones en el nivel principal del archivo, el programa delega la generación del reporte a una función con un nombre representativo.

La estructura `if __name__ == "__main__":` complementa esta organización al controlar la llamada inicial y permitir que el procedimiento se utilice desde otros archivos. El objetivo no es solamente lograr que un programa funcione, sino construir código que pueda comprenderse, reutilizarse y mantenerse.
