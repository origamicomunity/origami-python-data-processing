# Python Data Processing · Data Explorer

## Unidad 01 · Reconocer las fuentes

¿Por qué la tarea 81 necesita una computadora? Tu agenda apunta a T03. Usa el catálogo, el índice y el texto para localizar la instrucción y demostrar de dónde procede.

### Antes de empezar

Usa Python 3.11 o posterior. La unidad 01 solo necesita la biblioteca estándar. En Windows puedes sustituir python3 por py -3. Abre la [guía de la unidad 01](https://origami-agent-playground.vercel.app/#/procesamiento/01/teoria) y descarga el ZIP desde Práctica o clona el proyecto.

    git clone https://github.com/origamicomunity/origami-python-data-processing.git
    cd origami-python-data-processing

Si descargaste el ZIP, extráelo y abre la carpeta que contiene comprobar.py.

- Si vienes de Python Persistence, extrae knowledge-vault.zip aparte y copia los archivos de entrega/centro y entrega/muestras sobre los equivalentes en este proyecto. Conserva centro/fuentes.py y la carpeta fuentes. Trabaja con las muestras públicas y guarda tu ZIP original.
- Si vienes con experiencia previa, usa la base incluida. En muestras/inicio.json busca las tareas 81 y 72. ¿Por qué solo una lleva al taller T03? KNOWLEDGE-VAULT.md explica cómo probar por separado la entrega anterior.

En una primera terminal comprueba que puedes leer la agenda.

    python3 comprobar.py entorno
    python3 explorar.py agenda 81
    python3 explorar.py agenda 72

Para ver el código y el avance en la [práctica publicada](https://origami-agent-playground.vercel.app/#/procesamiento/01/practica), ejecuta

    python3 visualizer/server.py

Si usas la guía en local, indica el origen exacto que muestra tu navegador. Por ejemplo, para el puerto 5401 usa

    python3 visualizer/server.py --origen http://127.0.0.1:5401

Abre el enlace privado o pega el código completo en la guía. Deja la terminal abierta. Si el puerto está ocupado, añade --puerto 8798. No compartas el código ni la carpeta .curso. Puedes trabajar también sin servidor.

### Tres retos y una misión

Abre una segunda terminal en la misma carpeta. Cambia solo los cuatro bloques TODO de centro/fuentes.py. Guarda después de cada cambio. Los auxiliares y las importaciones ya están preparados. Los lectores reciben objetos Path. El comprobador usa otras rutas y datos en una carpeta temporal.

1. **Catálogo CSV**. Lee con csv.DictReader, encoding="utf-8-sig" y newline="". Comprueba la cabecera con revisar_columnas. Si hay una clave o valor None, lanza ValueError por el número incorrecto de celdas. Devuelve una lista de entradas con archivo (ruta.name), registro (desde 1 sin cabecera) y datos (la fila completa). Mantén los cupos como texto, las celdas vacías y las columnas adicionales. Un registro puede ocupar varias líneas.
2. **Índice JSON**. Usa json.load con object_pairs_hook=objeto_unico y pasa la raíz a revisar_indice. Devuelve una lista de entradas con archivo, posicion (desde 0) y datos (documento completo). Conserva la versión textual. Una clave repetida da ValueError.
3. **Texto**. Numera las líneas de splitlines() desde 1. Cada sección empieza por dos signos # y un espacio. Recorta solo el título. Devuelve un diccionario por título con archivo, linea del encabezado y texto del cuerpo unido por saltos sin añadir otro al final. Conserva espacios, líneas internas vacías y secciones sin cuerpo. Exige un encabezado inicial y títulos únicos con contenido. Para archivos vacíos, texto previo o títulos inválidos usa ValueError.
4. **Misión**. Devuelve None antes de leer si taller_id es None. En otro caso usa la carpeta recibida y los tres lectores. Con unico busca la entrada de talleres.csv por id y la de indice.json por taller_id. Resuelve la sección del documento en politicas.txt. Si falta una referencia o hay más de una coincidencia lanza ValueError. Devuelve un diccionario con las entradas completas en taller, documento y seccion. No modifiques la tarea ni las fuentes.

Ejecuta cada pareja de órdenes tras el reto correspondiente.

    python3 explorar.py csv
    python3 comprobar.py 1.1

    python3 explorar.py json
    python3 comprobar.py 1.2

    python3 explorar.py texto
    python3 comprobar.py 1.3

    python3 explorar.py rastrear 81
    python3 explorar.py rastrear 72
    python3 comprobar.py 1

La primera consulta debe recuperar

    #81 · Revisar diseño · T03
    talleres.csv · registro 3 · Datos
    indice.json · documentos[0] · POL-D v02
    politicas.txt · línea 3 · Materiales
    Trae tu computadora.
    El taller incluye los datos de práctica.

La 72 se detiene sin taller. Como prueba personal completa prueba_personal.py y ejecútala. Justifica por qué 49 y 63 comparten una sección aunque llevan a documentos distintos. Esta explicación se revisa aparte.

### Laboratorios opcionales

Abre labs/01.1.py, lee la consigna, guarda tus instrucciones y ejecuta

    python3 labs/01.1.py
    python3 comprobar.py lab 01.1

Hay ocho laboratorios, del 01.1 al 01.8, y un desafío extra01. La prueba contrasta la salida. Revisa también el procedimiento.

### Qué conservar

Guarda tu carpeta de trabajo para la unidad 02. Los seis registros se inspeccionan tal como llegaron, incluidos el cupo negativo y el nombre vacío. Reconocer una fuente aún no aprueba sus datos.
