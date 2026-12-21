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

## Unidad 02 · Normalizar sin inventar

La tarea 81 sigue apuntando a T03. Busca el segundo registro de `fuentes/turno.csv`. ¿Por qué puedes convertir sus cupos en 8 y necesitas conservar el cero del código y de la versión 02?

### Continúa con tu proyecto

Si trabajas desde el repositorio, termina los cuatro bloques de `centro/fuentes.py` de la unidad 01. Si usas la descarga de la unidad 02, extrae `procesamiento-02.zip` en otra carpeta y copia allí únicamente tu `centro/fuentes.py` anterior o utiliza el lector de referencia incluido. Deja guardada tu entrega anterior. No copies `.curso`.

Detén el servidor anterior con Ctrl+C y ejecuta desde la carpeta que contiene este archivo

    python3 comprobar.py 1
    python3 explorar.py rastrear 81
    python3 visualizer/server.py --unidad 02 --origen http://127.0.0.1:5402

Ajusta el origen a la dirección de tu guía local. Para la guía publicada omite la opción --origen y su dirección. Abre el enlace privado generado por el servidor y deja esa terminal abierta.

### Tres retos y una misión

En una segunda terminal usa la misma carpeta. Edita los cuatro bloques de `centro/normalizacion.py` y conserva los marcadores TODO. Guarda y ejecuta cada ensayo antes de comprobarlo.

1. **Nombres y etiquetas**. En `texto` une las palabras con un espacio. Pasa solo las etiquetas a minúsculas. Conserva siglas, tildes y signos de los nombres.
2. **El código del taller**. En `codigo_taller` recorta los extremos y pasa a mayúsculas. Exige T y dos dígitos ASCII en toda la cadena. Si falla, lanza ValueError. No completes códigos.
3. **Cantidades sin suposiciones**. En `cantidad` recorta los extremos, devuelve None ante un vacío y convierte a entero únicamente los textos que cumplen `-?[0-9]+`. Para cualquier otro formato lanza ValueError con el nombre del campo. Mantén los negativos.
4. **Dos versiones de una ficha**. En `normalizar` devuelve archivo y registro de la entrada y dos copias independientes de sus celdas. Conserva `original` intacta. En `datos` transforma id, nombre, las etiquetas modalidad y nivel y las cantidades precio_mxn y cupos. Respeta la nota y cualquier otra columna. Deja pasar los errores de formato.

    python3 limpiar.py texto
    python3 comprobar.py 2.1
    python3 limpiar.py codigo
    python3 comprobar.py 2.2
    python3 limpiar.py cantidad
    python3 comprobar.py 2.3
    python3 limpiar.py turno
    python3 limpiar.py catalogo
    python3 comprobar.py 2

Completa `prueba_normalizacion.py` y ejecuta `python3 prueba_normalizacion.py`. Esta explicación se revisa aparte. Para practicar con otro caso resuelve `labs/02.1.py` y ejecuta `python3 comprobar.py lab 02.1`. Hay ocho laboratorios y un desafío extra02.

Guarda tus archivos y las fuentes intactas. En la unidad 03 vas a decidir qué hacer con el cupo negativo de T05 y el nombre vacío de T06.

## Unidad 03 · Validar por lotes

En la unidad anterior dejaste el cupo negativo de T05 y el nombre vacío de T06 a la vista. Ahora decide qué fichas llegan al catálogo y explica cada rechazo sin modificar el CSV.

### Recupera tu proyecto

Si usas el repositorio, conserva los módulos que completaste en las unidades 01 y 02. Si usas la descarga de la unidad 03, extrae procesamiento-03.zip en una carpeta nueva. Copia solo centro/fuentes.py y centro/normalizacion.py de tu entrega anterior o usa los módulos de referencia incluidos en el ZIP. Deja la carpeta .curso en la entrega anterior.

Detén el servidor anterior con Ctrl+C. Desde la carpeta nueva comprueba la base y abre el enlace privado generado por el último comando. Ajusta el origen si tu guía local usa otro puerto. Para la guía publicada omite --origen y su dirección.

    python3 comprobar.py 1
    python3 comprobar.py 2
    python3 limpiar.py catalogo
    python3 visualizer/server.py --unidad 03 --origen http://127.0.0.1:5403

### Tres retos y una misión

Abre otra terminal en la misma carpeta y edita los cuatro bloques de centro/lotes.py. Conserva los marcadores. Python 3.11 o posterior y la biblioteca estándar son suficientes.

1. **Reglas de una ficha**. motivos(datos) recibe los datos normalizados. Devuelve una lista nueva con todos los problemas. Revisa nombre, modalidad y nivel vacíos y después precio_mxn y cupos ausentes (None) o menores que cero. En ese orden, añade «Falta nombre», «Falta modalidad», «Falta nivel», «Falta precio_mxn» o «Falta cupos» por ausencia y «Negativo en precio_mxn» o «Negativo en cupos» por signo. Un cero es válido.
2. **Una decisión con evidencia**. revisar(entrada) normaliza una sola fila. Ante ValueError llama al auxiliar rechazar con la entrada y una lista que contenga el mensaje de la excepción. Si se pudo normalizar, usa motivos y devuelve el rechazo completo si hay problemas. Si la lista está vacía devuelve el par ("aceptadas", ficha).
3. **Un generador por lote**. recorrer(entradas) usa yield para dar una decisión por fila. Reserva en un conjunto local solo los ID ya admitidos. Si otra ficha válida repite un ID normalizado, genera un rechazo con el único motivo «ID duplicado». Una corrección puede entrar si la versión anterior había fallado.
4. **Seis filas bajo control**. validar_lote(entradas) consume el generador una vez, cuenta recibidas y agrega cada ficha a su destino. Devuelve un diccionario con recibidas (entero), aceptadas y rechazadas (listas en orden de llegada). Un lote vacío también tiene informe.

    python3 validar.py reglas
    python3 comprobar.py 3.1
    python3 validar.py fila
    python3 comprobar.py 3.2
    python3 validar.py pasos
    python3 comprobar.py 3.3
    python3 validar.py catalogo
    python3 validar.py reenvio
    python3 validar.py repetir
    python3 comprobar.py 3

En talleres.csv deben quedar T01, T02, T03 y T04. Justifica los rechazos de los registros 5 y 6. En reenvio.csv hay cinco filas, dos admisiones y tres rechazos. La fila 4 tiene dos problemas. La tarea 81 todavía encuentra T03 y POL-D v02 en el catálogo.

Completa prueba_lotes.py y ejecuta `python3 prueba_lotes.py`. Esta explicación se revisa aparte. Invierte el reenvío en memoria y comprueba qué T03 prevalece. Conserva las fuentes y el proyecto para la unidad 04.

### Laboratorios opcionales

Hay ocho archivos desde labs/03.1.py hasta labs/03.8.py y un desafío en labs/extra03.py. Para probar el primero usa

    python3 labs/03.1.py
    python3 comprobar.py lab 03.1

## Unidad 04 · Preparar documentos

La tarea 81 necesita saber qué llevar al taller T03. Los cuatro talleres admitidos comparten tres pasajes de politicas.txt. Prepara una ficha de cada política que permita verificar su edición y regresar al encabezado original.

### Continúa con tu entrega

Si usas el repositorio, conserva los tres módulos que completaste en las unidades anteriores. Si descargaste procesamiento-04.zip, extrae el ZIP en una carpeta nueva. Copia centro/fuentes.py, centro/normalizacion.py y centro/lotes.py desde tu entrega de la unidad 03 o usa los módulos de referencia incluidos en el ZIP. Conserva la carpeta anterior y deja allí .curso.

Detén el servidor anterior con Ctrl+C. Desde la carpeta que contiene comprobar.py ejecuta los siguientes pasos con Python 3.11 o posterior. Ajusta el origen si tu guía local utiliza otro puerto. Para la guía publicada omite --origen y la dirección.

    python3 comprobar.py 1
    python3 comprobar.py 2
    python3 comprobar.py 3
    python3 validar.py catalogo
    python3 explorar.py rastrear 81
    python3 visualizer/server.py --unidad 04 --origen http://127.0.0.1:5404

Abre el enlace privado de la terminal y déjala abierta.

### Tres retos y una misión

Trabaja en una segunda terminal en la misma carpeta. Completa los cuatro bloques de centro/documentos.py sin borrar los marcadores. Las fuentes no se modifican.

1. **La sección exacta**. localizar(secciones, titulo) devuelve la entrada de ese encabezado, con su archivo, línea y texto intactos. Usa exigir para lanzar ValueError si falta la clave exacta o si el texto contiene únicamente blancos. Usa strip solo para la comprobación.
2. **Una ficha verificable**. preparar(entrada, secciones) toma una entrada de leer_indice. Devuelve id, version y taller_id como texto, indice con archivo y posicion del JSON, fuente con archivo, seccion y linea del encabezado del TXT, y texto con todo el contenido de la sección. Crea diccionarios independientes para las dos referencias.
3. **Cuatro documentos, tres secciones**. reunir(aceptadas, indice, secciones) devuelve una lista en el orden de las fichas aceptadas. Busca con unico una referencia por taller_id en la lista del índice. Cada par (id, version) se puede asignar una sola vez. Una sección puede compartirse. Rechaza ambigüedades con ValueError e ignora referencias ajenas al lote.
4. **La política de cada tarea**. preparar_agenda(carpeta, tarea) recibe la ruta Path a las fuentes. Lee talleres.csv, valida el lote, lee indice.json y politicas.txt y reúne las políticas de las aceptadas. Devuelve documentos con la lista completa y politica con la ficha vinculada a la tarea por taller_id. Si taller_id es None, conserva la colección y devuelve None en politica. Si el código existe en la tarea pero falta en la colección, lanza ValueError.

    python3 documentar.py seccion
    python3 comprobar.py 4.1
    python3 documentar.py ficha
    python3 comprobar.py 4.2
    python3 documentar.py coleccion
    python3 comprobar.py 4.3
    python3 documentar.py tarea 81
    python3 documentar.py tarea 72
    python3 comprobar.py 4

Completa prueba_documentos.py y ejecuta `python3 prueba_documentos.py`. Esta parte se revisa por separado. Compara las tareas 49 y 63. Ambas citan Acceso y conservan ediciones propias. La 81 recupera las dos líneas de Materiales de POL-D v02 y la 72 queda sin asignación.

### Laboratorios opcionales

Hay ocho laboratorios, desde labs/04.1.py hasta labs/04.8.py, y un desafío en labs/extra04.py. Para ensayar el primero ejecuta

    python3 labs/04.1.py
    python3 comprobar.py lab 04.1

Guarda el proyecto. En la unidad 05 podrás consultar las condiciones del taller sin duplicar su política ni su precio. La colección se construye en memoria y se exportará en la unidad 06.

## Unidad 05 · Consultar el catálogo

Ana busca un taller virtual de nivel inicial para dos personas. Tiene 500 MXN para el grupo. ¿Dónde hay lugares y qué opción puede pagar?

### Continúa tu proyecto

Usa Python 3.11 o posterior y la biblioteca estándar. Si vienes del ZIP de la unidad 04, descarga el de la 05 desde Práctica y extráelo en una carpeta nueva. Copia tus archivos `fuentes.py`, `normalizacion.py`, `lotes.py` y `documentos.py` de centro a la nueva carpeta centro, o usa los cuatro módulos de referencia incluidos en el ZIP. Conserva tu carpeta anterior y su historial por separado.

Si trabajas con el repositorio clonado, completa primero las unidades 01 a 04. En la raíz del proyecto comprueba tus cuatro entregas. Para la vista previa local ajusta el origen al de la página. En la plataforma publicada puedes omitir `--origen` y su valor.

    python3 comprobar.py 1
    python3 comprobar.py 2
    python3 comprobar.py 3
    python3 comprobar.py 4
    python3 validar.py catalogo
    python3 documentar.py coleccion
    python3 visualizer/server.py --unidad 05 --origen http://127.0.0.1:5405

Abre el enlace privado que imprime la terminal y déjala abierta. Trabaja en otra terminal en la misma carpeta.

### Tres retos y una misión

En `centro/consultas.py` la función `cargar` ya devuelve las fichas aceptadas y los documentos. Completa los cuatro bloques marcados conservando los delimitadores. Devuelve datos, deja la impresión para `consultar.py` y usa `exigir` para indicar errores con ValueError. Las consultas dejan las fuentes y los cupos intactos.

1. **El pedido de Ana**. `criterios` devuelve la tupla de modalidad, nivel y personas. Exige cadenas con contenido y límpialas con `texto` en modo etiqueta. Acepta nombres de niveles nuevos. Personas debe ser un entero positivo. Rechaza los booleanos en todas las cantidades.
2. **Talleres con cupo**. `buscar` valida los criterios antes de recorrer las aceptadas una sola vez. Devuelve una lista de fichas completas en el orden recibido. Incluye cada coincidencia de ambas etiquetas con cupos suficientes para todo el grupo. La lista puede estar vacía.
3. **Una cotización por ID**. `cotizar` recibe las aceptadas, un código de texto, personas y presupuesto entero no negativo para todo el grupo. Normaliza con `codigo_taller` y exige un único registro con `unico`. Devuelve `id`, `personas`, `precio_mxn` y `total_mxn`. Incluye los booleanos independientes `disponible` y `en_presupuesto`, incluso si faltan plazas. En ambos límites la igualdad cuenta.
4. **Dos opciones para Ana**. `consultar_catalogo` recibe las dos listas preparadas, modalidad, nivel, personas y presupuesto. Valida el límite aunque falten opciones. Usa buscar y cotizar. Devuelve `opciones` con los diccionarios de `cotizacion` y `politica` completas de cada taller con cupo y `recomendadas` con los ID que también cumplen el presupuesto. Ambas listas respetan el orden del catálogo. Exige una única política por `taller_id` para cada opción.

    python3 consultar.py criterios VIRTUAL Inicial 2
    python3 comprobar.py 5.1
    python3 consultar.py buscar virtual inicial 2
    python3 comprobar.py 5.2
    python3 consultar.py cotizar t02 2 500
    python3 consultar.py cotizar T04 2 500
    python3 comprobar.py 5.3
    python3 consultar.py consulta virtual inicial 2 500
    python3 consultar.py consulta presencial inicial 2 200
    python3 comprobar.py 5

T01 cuesta 360 MXN para dos y T02 cuesta 600 MXN. Ambos tienen plazas. Con 500 MXN solo T01 entra en el presupuesto. La segunda consulta recupera T03 y la política de Materiales de la tarea 81.

Completa `prueba_consultas.py` y ejecútala con `python3 prueba_consultas.py`. Compara 599 con 600 MXN y explica qué pasó con T02. Esta prueba se revisa por separado.

### Laboratorios opcionales

Practica con `labs/05.1.py` a `labs/05.8.py` y el desafío `labs/extra05.py`. Para comprobar el primero ejecuta

    python3 labs/05.1.py
    python3 comprobar.py lab 05.1

Guarda la entrega. En la unidad 06 exportarás el catálogo y sus documentos y revisarás el balance del lote.

## Unidad 06 · Exportar y auditar

Cierra Data Explorer entregando a otra persona un catálogo que pueda verificar. Usa Python 3.11 o posterior y los datos públicos de práctica.

### Recupera tu entrega

Si trabajaste con los ZIP de cada unidad, extrae `procesamiento-06.zip` aparte. Copia los archivos de centro que completaste en la unidad 05 sobre los equivalentes de la carpeta nueva. Son `fuentes.py`, `normalizacion.py`, `lotes.py`, `documentos.py` y `consultas.py`. También puedes utilizar las cinco referencias resueltas del ZIP. Si trabajas con el repositorio clonado, completa antes las cinco unidades.

    python3 comprobar.py 1
    python3 comprobar.py 2
    python3 comprobar.py 3
    python3 comprobar.py 4
    python3 comprobar.py 5
    python3 consultar.py consulta virtual inicial 2 500
    python3 visualizer/server.py --unidad 06 --origen http://127.0.0.1:5406

Ajusta el origen a la dirección de la guía local. En la plataforma publicada puedes omitir `--origen` y su valor. Abre el enlace privado y conserva esa terminal abierta.

### Tres retos y la entrega final

En otra terminal, junto a comprobar.py, trabaja en los cuatro bloques de `centro/entrega.py`. Conserva los marcadores. Usa exigir para señalar inconsistencias con ValueError. Las funciones devuelven datos y el programa exportar.py los presenta.

1. **El balance de las seis filas**. `conciliar(lote)` comprueba que aceptadas y rechazadas sumen recibidas y que aparezcan todos los registros del 1 al total exactamente una vez. Devuelve los conteos enteros `recibidas`, `aceptadas`, `rechazadas` y la lista `rechazos` con archivo, registro y todos los motivos por rechazada. Exige al menos una causa por rechazo.
2. **Un paquete para dos lectores**. `preparar(lote, documentos)` devuelve `catalogo` con archivo, registro y datos de las aceptadas proyectados sobre CAMPOS, `documentos` con las políticas completas en el mismo orden y `auditoria` con el balance de conciliar. Comprueba que los ID de taller sean únicos y que cada taller tenga exactamente una política por taller_id. Rechaza vínculos ajenos. Conserva las entradas.
3. **Guardar y repetir**. `exportar(destino, tareas, paquete)` recibe una ruta Path. Codifica los tres textos de SALIDAS con codificar. Guarda agenda.json con guardar_agenda usando las tareas y los datos interiores de los talleres. Publica cada texto con reemplazar en su archivo JSON. Cada ejecución sustituye la versión de cada archivo. Audita el conjunto después de guardar.
4. **Data Explorer**. `auditar(destino, tareas, paquete)` reabre la agenda con recuperar y las otras tres salidas con abrir_json. Usa comprobar_igual con el contenido esperado y el nombre sin extensión. Devuelve la consulta de consultar_catalogo sobre las fichas y políticas recuperadas para dos personas en modalidad virtual inicial con un presupuesto de 500 MXN. Si detectas una diferencia, informa del fallo y conserva los archivos.

    python3 exportar.py balance
    python3 comprobar.py 6.1
    python3 exportar.py preparar
    python3 comprobar.py 6.2
    python3 exportar.py guardar
    python3 exportar.py guardar
    python3 comprobar.py 6.3
    python3 exportar.py auditar
    python3 comprobar.py 6

Completa `prueba_entrega.py` y ejecuta `python3 prueba_entrega.py`. Explica por qué alterar un precio en una copia temporal puede dejar intacto el balance. Este ensayo se revisa por separado.

### Tu ZIP final

El comprobador trabaja en una copia temporal. Para preparar la entrega real con las salidas de tu carpeta ejecuta

    python3 exportar.py entregar

Busca `data-explorer.zip` junto a comprobar.py. Si el nombre está ocupado, se añade un número. Incluye los módulos necesarios, las fuentes públicas, la agenda de ejemplo, los cuatro JSON verificados y la guía `ENTREGA.md`. Revisa las muestras antes de compartirlas. Extrae el ZIP en una carpeta nueva, sigue esa guía y conserva la entrega para reutilizar las consultas y los documentos.

### Laboratorios opcionales

Hay ocho prácticas en `labs/06.1.py` a `labs/06.8.py` y un desafío en `labs/extra06.py`. Para ensayar el primero ejecuta

    python3 labs/06.1.py
    python3 comprobar.py lab 06.1
