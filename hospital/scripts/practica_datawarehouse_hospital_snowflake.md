Practica de Data Warehouse en Snowflake: Pipeline Hospitalario

1. Proposito de la practica

En esta practica construiras un pipeline de datos en Snowflake para simular un Data Warehouse hospitalario. El escenario parte de archivos CSV que representan la salida de un sistema transaccional de un hospital.

El objetivo no es solo cargar archivos, sino disenar un flujo completo de datos:

1. Ingesta en zona raw.
2. Limpieza y tipado en zona clean.
3. Construccion de un modelo dimensional.
4. Creacion de datamarts analiticos mediante dynamic tables.
5. Automatizacion con stages, pipes, streams y tasks.

Al finalizar, deberas entregar un script SQL propio que pueda ejecutarse en Snowflake y que responda preguntas de negocio usando el modelo dimensional.

2. Caso de uso

Un hospital cuenta con informacion transaccional exportada en CSV sobre pacientes, medicos, citas, consultas, procedimientos, hospitalizaciones, habitaciones, departamentos, especialidades y tipos de procedimiento.

La direccion del hospital quiere analizar:

1. Ingresos por hospitalizacion.
2. Ingresos por especialidad y departamento medico.
3. Efectividad de las citas medicas.
4. Perfil de pacientes atendidos.
5. Uso de habitaciones hospitalarias.

Tu trabajo sera construir el pipeline que permita convertir archivos operativos en informacion analitica.

3. Archivos CSV disponibles

Trabajaras con los siguientes archivos:

| Archivo | Descripcion general |
|---|---|
| `paciente.csv` | Informacion demografica de pacientes |
| `medico.csv` | Informacion de medicos, especialidad y departamento |
| `departamento.csv` | Catalogo de departamentos hospitalarios |
| `especialidad.csv` | Catalogo de especialidades medicas |
| `habitacion.csv` | Catalogo de habitaciones |
| `tipo_procedimiento.csv` | Catalogo de procedimientos |
| `cita.csv` | Citas programadas entre pacientes y medicos |
| `consulta.csv` | Consultas realizadas a partir de citas |
| `procedimiento.csv` | Procedimientos medicos realizados |
| `hospitalizacion.csv` | Hospitalizaciones de pacientes |

Antes de escribir SQL, abre cada archivo y revisa:

1. Nombre de columnas.
2. Tipo de dato aparente de cada columna.
3. Llaves primarias.
4. Llaves foraneas.
5. Relaciones entre archivos.

## 4. Herramientas necesarias

Necesitas:

1. Cuenta activa de Snowflake.
2. Rol con permisos para crear warehouse, database, schema, stage, tables, pipes, streams, tasks y dynamic tables.
3. Snowflake Worksheet para ejecutar SQL.
4. SnowSQL o SnowCLI para subir archivos locales con `PUT`.
5. Los diez archivos CSV del caso hospitalario.

Nota: si usas un internal stage de Snowflake, los archivos se suben con `PUT`. Como el stage es interno, Snowpipe no recibe eventos cloud automaticos como en S3, Azure o GCS. Para esta practica, despues de subir archivos deberas refrescar los pipes manualmente con `ALTER PIPE ... REFRESH`.

## 5. Entregables

Cada alumno o equipo debe entregar:

1. Un archivo SQL con el pipeline completo.
2. Un diagrama simple del modelo dimensional.
3. Cinco consultas o dynamic tables que respondan preguntas analiticas.
4. Evidencia de ejecucion: capturas o resultados de conteos por capa.
5. Una breve reflexion sobre decisiones de modelado.

## 6. Actividad 1: Analisis inicial de los CSV

Antes de crear objetos en Snowflake, documenta la estructura de los CSV.

Completa una tabla como esta:

| Archivo | Llave primaria | Columnas relevantes | Relaciones detectadas |
|---|---|---|---|
| `paciente.csv` | | | |
| `medico.csv` | | | |
| `cita.csv` | | | |
| `consulta.csv` | | | |
| `procedimiento.csv` | | | |
| `hospitalizacion.csv` | | | |

Preguntas guia:

1. Que tabla identifica a los pacientes?
2. Que tabla identifica a los medicos?
3. Como se relaciona una consulta con una cita?
4. Como se relaciona un procedimiento con su tipo?
5. Como se relaciona una hospitalizacion con una habitacion?

## 7. Actividad 2: Crear warehouse, database y esquemas

Crea un warehouse pequeno para la practica. Usa parametros que eviten costos innecesarios:

```sql
CREATE OR REPLACE WAREHOUSE <NOMBRE_WAREHOUSE>
  WAREHOUSE_SIZE = XSMALL
  AUTO_SUSPEND = 60
  AUTO_RESUME = TRUE
  INITIALLY_SUSPENDED = TRUE;
```

Despues crea una base de datos y cuatro esquemas:

1. `RAW`: recibira datos tal como llegan desde CSV.
2. `CLEAN`: almacenara datos limpios y tipados.
3. `DIMENSIONAL`: almacenara dimensiones y hechos.
4. `DATAMART`: almacenara dynamic tables para analisis.

Validacion esperada:

```sql
SHOW SCHEMAS IN DATABASE <NOMBRE_DATABASE>;
```

Debes observar los esquemas `RAW`, `CLEAN`, `DIMENSIONAL` y `DATAMART`.

## 8. Actividad 3: Crear file format y named internal stage

Crea un file format para leer CSV con encabezado:

```sql
CREATE OR REPLACE FILE FORMAT RAW.<NOMBRE_FILE_FORMAT>
  TYPE = CSV
  FIELD_DELIMITER = ','
  SKIP_HEADER = 1
  FIELD_OPTIONALLY_ENCLOSED_BY = '"'
  TRIM_SPACE = TRUE
  EMPTY_FIELD_AS_NULL = TRUE
  NULL_IF = ('', 'NULL', 'null')
  ENCODING = 'UTF8';
```

Crea despues un named internal stage:

```sql
CREATE OR REPLACE STAGE RAW.<NOMBRE_STAGE>
  FILE_FORMAT = (FORMAT_NAME = RAW.<NOMBRE_FILE_FORMAT>);
```

Sube los archivos desde SnowSQL o SnowCLI:

```sql
PUT file:///ruta/local/paciente.csv @RAW.<NOMBRE_STAGE> AUTO_COMPRESS=FALSE OVERWRITE=TRUE;
PUT file:///ruta/local/medico.csv @RAW.<NOMBRE_STAGE> AUTO_COMPRESS=FALSE OVERWRITE=TRUE;
```

Repite el comando para los diez archivos.

Validacion esperada:

```sql
LIST @RAW.<NOMBRE_STAGE>;
```

Debes ver los diez CSV cargados en el stage.

## 9. Actividad 4: Crear tablas raw

Crea una tabla raw por cada archivo CSV.

Regla importante: en la zona raw, almacena las columnas del CSV como `STRING`. Esto permite cargar primero y validar despues.

Ejemplo:

```sql
CREATE OR REPLACE TABLE RAW.RAW_PACIENTE (
  ID_PACIENTE STRING,
  NOMBRE STRING,
  APELLIDO STRING,
  F_NACIMIENTO STRING,
  GENERO STRING,
  CIUDAD STRING,
  SOURCE_FILE STRING,
  LOAD_TS TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);
```

Tu script debe crear tambien tablas raw para:

1. Medico.
2. Departamento.
3. Especialidad.
4. Habitacion.
5. Tipo de procedimiento.
6. Cita.
7. Consulta.
8. Procedimiento.
9. Hospitalizacion.

Validacion esperada:

```sql
SHOW TABLES IN SCHEMA RAW;
```

## 10. Actividad 5: Crear pipes de carga

Crea un pipe por cada archivo. Cada pipe debe ejecutar un `COPY INTO` desde el stage hacia su tabla raw.

Ejemplo:

```sql
CREATE OR REPLACE PIPE RAW.PIPE_PACIENTE AS
COPY INTO RAW.RAW_PACIENTE (
  ID_PACIENTE,
  NOMBRE,
  APELLIDO,
  F_NACIMIENTO,
  GENERO,
  CIUDAD,
  SOURCE_FILE
)
FROM (
  SELECT
    $1, $2, $3, $4, $5, $6,
    METADATA$FILENAME
  FROM @RAW.<NOMBRE_STAGE>
)
FILE_FORMAT = (FORMAT_NAME = RAW.<NOMBRE_FILE_FORMAT>)
PATTERN = '.*paciente[.]csv'
ON_ERROR = 'CONTINUE';
```

Despues de crear los pipes y subir los archivos, refrescalos:

```sql
ALTER PIPE RAW.PIPE_PACIENTE REFRESH;
```

Repite el refresco para cada pipe.

Validacion esperada:

```sql
SELECT COUNT(*) FROM RAW.RAW_PACIENTE;
SELECT COUNT(*) FROM RAW.RAW_CITA;
SELECT COUNT(*) FROM RAW.RAW_CONSULTA;
```

Los conteos deben ser mayores a cero.

## 11. Actividad 6: Crear streams sobre raw

Crea un stream por cada tabla raw.

Ejemplo:

```sql
CREATE OR REPLACE STREAM RAW.STREAM_RAW_PACIENTE
ON TABLE RAW.RAW_PACIENTE
APPEND_ONLY = TRUE;
```

Los streams permitiran detectar filas nuevas cargadas en raw para procesarlas hacia clean.

Validacion esperada:

```sql
SHOW STREAMS IN SCHEMA RAW;
```

Pregunta para reflexion:

Que ventaja tiene usar streams en lugar de volver a procesar toda la tabla raw en cada ejecucion?

## 12. Actividad 7: Crear tablas clean

Crea una tabla clean por cada entidad.

A diferencia de raw, en clean debes usar tipos adecuados:

| Tipo de dato del negocio | Tipo recomendado en Snowflake |
|---|---|
| Identificadores numericos | `NUMBER` |
| Fechas | `DATE` |
| Horas | `TIME` |
| Costos | `NUMBER(12,2)` |
| Texto | `STRING` |
| Fechas de carga | `TIMESTAMP_NTZ` |

Ejemplo:

```sql
CREATE OR REPLACE TABLE CLEAN.PACIENTE (
  ID_PACIENTE NUMBER PRIMARY KEY,
  NOMBRE STRING,
  APELLIDO STRING,
  F_NACIMIENTO DATE,
  GENERO STRING,
  CIUDAD STRING,
  SOURCE_FILE STRING,
  CLEAN_TS TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);
```

Recomendaciones de limpieza:

1. Usa `TRY_TO_NUMBER` para convertir identificadores.
2. Usa `TRY_TO_DATE` para fechas.
3. Usa `TRY_TO_TIME` para horas.
4. Usa `TRIM` para quitar espacios.
5. Usa `UPPER`, `LOWER` o `INITCAP` para normalizar texto.
6. Calcula campos derivados cuando aporten valor, por ejemplo `DIAS_ESTANCIA` en hospitalizacion.

## 13. Actividad 8: Crear procedimiento de limpieza

Crea un stored procedure que lea desde los streams raw y cargue las tablas clean.

El procedimiento debe:

1. Leer solo registros insertados desde cada stream.
2. Convertir tipos de datos.
3. Estandarizar texto.
4. Evitar duplicados por llave primaria.
5. Insertar o actualizar datos en clean usando `MERGE`.

Ejemplo conceptual:

```sql
MERGE INTO CLEAN.PACIENTE t
USING (
  SELECT
    TRY_TO_NUMBER(ID_PACIENTE) AS ID_PACIENTE,
    INITCAP(TRIM(NOMBRE)) AS NOMBRE,
    INITCAP(TRIM(APELLIDO)) AS APELLIDO,
    TRY_TO_DATE(F_NACIMIENTO) AS F_NACIMIENTO,
    UPPER(TRIM(GENERO)) AS GENERO,
    INITCAP(TRIM(CIUDAD)) AS CIUDAD,
    SOURCE_FILE
  FROM RAW.STREAM_RAW_PACIENTE
  WHERE METADATA$ACTION = 'INSERT'
) s
ON t.ID_PACIENTE = s.ID_PACIENTE
WHEN MATCHED THEN UPDATE SET
  NOMBRE = s.NOMBRE,
  APELLIDO = s.APELLIDO,
  F_NACIMIENTO = s.F_NACIMIENTO,
  GENERO = s.GENERO,
  CIUDAD = s.CIUDAD,
  SOURCE_FILE = s.SOURCE_FILE,
  CLEAN_TS = CURRENT_TIMESTAMP()
WHEN NOT MATCHED THEN INSERT (
  ID_PACIENTE,
  NOMBRE,
  APELLIDO,
  F_NACIMIENTO,
  GENERO,
  CIUDAD,
  SOURCE_FILE
)
VALUES (
  s.ID_PACIENTE,
  s.NOMBRE,
  s.APELLIDO,
  s.F_NACIMIENTO,
  s.GENERO,
  s.CIUDAD,
  s.SOURCE_FILE
);
```

Validacion esperada:

```sql
CALL CLEAN.<NOMBRE_PROCEDIMIENTO_LIMPIEZA>();
SELECT COUNT(*) FROM CLEAN.PACIENTE;
SELECT COUNT(*) FROM CLEAN.MEDICO;
```

## 14. Actividad 9: Crear task de limpieza

Crea una task que ejecute el procedimiento de limpieza cada cierto tiempo, pero solo cuando existan datos nuevos en los streams.

Ejemplo:

```sql
CREATE OR REPLACE TASK CLEAN.<NOMBRE_TASK>
  WAREHOUSE = <NOMBRE_WAREHOUSE>
  SCHEDULE = '5 MINUTE'
  WHEN SYSTEM$STREAM_HAS_DATA('RAW.STREAM_RAW_PACIENTE')
AS
  CALL CLEAN.<NOMBRE_PROCEDIMIENTO_LIMPIEZA>();
```

Tu version debe considerar todos los streams raw, no solo paciente.

Activa la task:

```sql
ALTER TASK CLEAN.<NOMBRE_TASK> RESUME;
```

Validacion esperada:

```sql
SHOW TASKS IN SCHEMA CLEAN;
```

## 15. Actividad 10: Disenar el modelo dimensional

Propone un modelo dimensional que permita analizar citas, consultas, procedimientos y hospitalizaciones.

Dimensiones sugeridas:

1. `DIM_PACIENTE`
2. `DIM_MEDICO`
3. `DIM_FECHA`
4. `DIM_HABITACION`
5. `DIM_TIPO_PROCEDIMIENTO`

Hechos sugeridos:

1. `FACT_CITA`
2. `FACT_CONSULTA`
3. `FACT_PROCEDIMIENTO`
4. `FACT_HOSPITALIZACION`

Preguntas guia:

1. Cual es el grano de cada tabla de hechos?
2. Que medidas tiene cada hecho?
3. Que dimensiones se conectan con cada hecho?
4. Que campos transaccionales no conviene llevar al modelo dimensional?

Ejemplo de grano:

| Tabla de hechos | Grano |
|---|---|
| `FACT_CITA` | Una fila por cita |
| `FACT_CONSULTA` | Una fila por consulta |
| `FACT_PROCEDIMIENTO` | Una fila por procedimiento |
| `FACT_HOSPITALIZACION` | Una fila por hospitalizacion |

## 16. Actividad 11: Construir dimensiones y hechos

Crea las tablas del modelo dimensional en el esquema `DIMENSIONAL`.

Para las dimensiones, puedes usar llaves sustitutas con `AUTOINCREMENT`.

Ejemplo:

```sql
CREATE OR REPLACE TABLE DIMENSIONAL.DIM_PACIENTE (
  PACIENTE_SK NUMBER AUTOINCREMENT START 1 INCREMENT 1,
  ID_PACIENTE NUMBER UNIQUE,
  NOMBRE_COMPLETO STRING,
  F_NACIMIENTO DATE,
  GENERO STRING,
  CIUDAD STRING,
  EDAD_ACTUAL NUMBER,
  UPDATED_TS TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);
```

Para los hechos, usa las llaves sustitutas de las dimensiones y conserva medidas numericas.

Ejemplo:

```sql
CREATE OR REPLACE TABLE DIMENSIONAL.FACT_CONSULTA (
  ID_CONSULTA NUMBER PRIMARY KEY,
  ID_CITA NUMBER,
  FECHA_KEY NUMBER,
  PACIENTE_SK NUMBER,
  MEDICO_SK NUMBER,
  DIAGNOSTICO STRING,
  DURACION_MINUTOS NUMBER,
  COSTO_CONSULTA NUMBER(12,2),
  CANTIDAD_CONSULTAS NUMBER DEFAULT 1,
  UPDATED_TS TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);
```

## 17. Actividad 12: Crear procedimiento dimensional

Crea un procedimiento que cargue el modelo dimensional desde clean.

El procedimiento debe:

1. Poblar `DIM_FECHA` con fechas de citas, procedimientos, ingresos y altas.
2. Poblar dimensiones con datos descriptivos.
3. Poblar hechos con medidas y llaves sustitutas.
4. Usar `MERGE` para evitar duplicados.

Validaciones esperadas:

```sql
SELECT COUNT(*) FROM DIMENSIONAL.DIM_PACIENTE;
SELECT COUNT(*) FROM DIMENSIONAL.DIM_MEDICO;
SELECT COUNT(*) FROM DIMENSIONAL.FACT_CITA;
SELECT COUNT(*) FROM DIMENSIONAL.FACT_CONSULTA;
SELECT COUNT(*) FROM DIMENSIONAL.FACT_PROCEDIMIENTO;
SELECT COUNT(*) FROM DIMENSIONAL.FACT_HOSPITALIZACION;
```

## 18. Actividad 13: Automatizar carga dimensional

Crea una task para ejecutar el procedimiento dimensional despues de la task de limpieza.

Ejemplo:

```sql
CREATE OR REPLACE TASK DIMENSIONAL.<NOMBRE_TASK_DIMENSIONAL>
  WAREHOUSE = <NOMBRE_WAREHOUSE>
  AFTER CLEAN.<NOMBRE_TASK_LIMPIEZA>
AS
  CALL DIMENSIONAL.<NOMBRE_PROCEDIMIENTO_DIMENSIONAL>();
```

Activa primero la task hija y despues la task raiz:

```sql
ALTER TASK DIMENSIONAL.<NOMBRE_TASK_DIMENSIONAL> RESUME;
ALTER TASK CLEAN.<NOMBRE_TASK_LIMPIEZA> RESUME;
```

## 19. Actividad 14: Crear datamarts con dynamic tables

Crea cinco dynamic tables en el esquema `DATAMART`. Cada una debe responder una pregunta analitica.

### Pregunta 1

Que meses concentran mayor costo e ingresos por hospitalizacion?

Medidas sugeridas:

1. Total de hospitalizaciones.
2. Total de dias de estancia.
3. Promedio de dias de estancia.
4. Ingreso total por hospitalizacion.

### Pregunta 2

Que especialidades o departamentos generan mas ingresos clinicos?

Medidas sugeridas:

1. Ingresos por consulta.
2. Ingresos por procedimiento.
3. Ingreso total.

### Pregunta 3

Que medicos presentan mayor tasa de citas canceladas o no asistidas?

Medidas sugeridas:

1. Total de citas.
2. Citas concretadas.
3. Citas canceladas.
4. Citas no asistidas.
5. Tasa de citas no efectivas.

### Pregunta 4

Cual es el perfil de pacientes atendidos por ciudad, genero y rango de edad?

Medidas sugeridas:

1. Pacientes distintos.
2. Total de consultas.
3. Total de procedimientos.
4. Total de hospitalizaciones.

### Pregunta 5

Como se comporta el uso de habitaciones por tipo?

Medidas sugeridas:

1. Total de hospitalizaciones.
2. Dias ocupados.
3. Promedio de dias por estancia.
4. Ingreso total.
5. Ingreso promedio por dia.

Ejemplo de dynamic table:

```sql
CREATE OR REPLACE DYNAMIC TABLE DATAMART.<NOMBRE_DYNAMIC_TABLE>
  TARGET_LAG = '1 hour'
  WAREHOUSE = <NOMBRE_WAREHOUSE>
AS
SELECT
  <DIMENSIONES>,
  <MEDIDAS>
FROM DIMENSIONAL.<TABLA_HECHOS> h
JOIN DIMENSIONAL.<DIMENSION> d
  ON h.<LLAVE_DIMENSION> = d.<LLAVE_DIMENSION>
GROUP BY <DIMENSIONES>;
```

Validacion esperada:

```sql
SHOW DYNAMIC TABLES IN SCHEMA DATAMART;
SELECT * FROM DATAMART.<NOMBRE_DYNAMIC_TABLE> LIMIT 10;
```

## 20. Actividad 15: Prueba integral del pipeline

Ejecuta una prueba de extremo a extremo:

1. Crea warehouse, database y esquemas.
2. Crea file format y stage.
3. Sube los CSV al stage.
4. Crea raw tables.
5. Crea pipes.
6. Refresca los pipes.
7. Valida conteos raw.
8. Crea streams.
9. Crea clean tables.
10. Ejecuta procedimiento de limpieza.
11. Valida conteos clean.
12. Crea dimensiones y hechos.
13. Ejecuta procedimiento dimensional.
14. Valida conteos dimensionales.
15. Crea dynamic tables.
16. Consulta los datamarts.

Checklist de evidencia:

| Capa | Consulta de validacion | Resultado esperado |
|---|---|---|
| Stage | `LIST @RAW.<STAGE>;` | 10 archivos |
| Raw | `SELECT COUNT(*) FROM RAW.RAW_PACIENTE;` | Mayor a cero |
| Clean | `SELECT COUNT(*) FROM CLEAN.PACIENTE;` | Mayor a cero |
| Dimensional | `SELECT COUNT(*) FROM DIMENSIONAL.FACT_CITA;` | Mayor a cero |
| Datamart | `SELECT * FROM DATAMART.<DT> LIMIT 10;` | Filas agregadas |

## 21. Preguntas de reflexion

Responde al final de la practica:

1. Por que conviene separar raw, clean, dimensional y datamart?
2. Que problemas pueden aparecer si se cargan los CSV directamente a las tablas dimensionales?
3. Que ventaja aporta un modelo dimensional frente a un modelo transaccional?
4. Por que las tablas de hechos deben tener un grano claramente definido?
5. Cuando conviene usar dynamic tables en lugar de vistas normales?
6. Que cambiarias si los archivos llegaran cada hora desde un sistema real?

## 22. Rubrica sugerida

| Criterio | Puntos |
|---|---:|
| Analisis correcto de archivos y relaciones | 10 |
| Creacion de warehouse, database, schemas, stage y file format | 10 |
| Raw tables y pipes funcionales | 15 |
| Streams, clean tables y procedimiento de limpieza | 20 |
| Modelo dimensional correcto y justificado | 20 |
| Dynamic tables alineadas a preguntas analiticas | 15 |
| Validaciones, evidencia y orden del script | 10 |
| Total | 100 |

## 23. Recomendaciones finales

1. Escribe el script por secciones y prueba cada seccion antes de continuar.
2. Usa nombres consistentes para objetos Snowflake.
3. No mezcles logica raw, clean y dimensional en una sola tabla.
4. Valida conteos despues de cada etapa.
5. Documenta tus decisiones de modelado.
6. Evita copiar codigo sin entender el grano de cada tabla de hechos.

## 24. Extension opcional

Si terminas antes, agrega una mejora:

1. Una tabla de auditoria de cargas.
2. Una tabla de errores de conversion.
3. Una sexta pregunta analitica.
4. Un dashboard simple en Snowsight.
5. Un modelo alternativo con una sola tabla de hechos consolidada.

