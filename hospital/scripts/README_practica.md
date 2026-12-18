# Práctica Tableau + Snowflake: decisión de renta de consultorios médicos

## Caso de negocio
La administración del hospital desea decidir si conviene incrementar la renta mensual de los consultorios que usan los médicos. La decisión no se tomará solo por ingresos: también se evaluará la efectividad de citas, el volumen de consultas y el ausentismo/cancelación.

## Archivos CSV
Sube estos 10 CSV al stage S3 usado por el pipeline:
- paciente.csv
- medico.csv
- departamento.csv
- especialidad.csv
- habitacion.csv
- tipo_procedimiento.csv
- cita.csv
- consulta.csv
- procedimiento.csv
- hospitalizacion.csv

## Flujo general
1. Ejecutar el pipeline base de Snowflake.
2. Subir los CSV al bucket/prefix configurado.
3. Refrescar pipes o esperar Snowpipe.
4. Ejecutar TASK_LOAD_CLEAN_ALL y SP_BUILD_DIMENSIONAL_ALL si se desea forzar carga manual.
5. Ejecutar datamart_tableau_renta_consultorios.sql.
6. Conectar Tableau a Snowflake.
7. Usar DATAMART.DT_RENTA_CONSULTORIOS_MEDICO para construir el dashboard.

## KPIs sugeridos para Tableau
- Ingreso mensual promedio por médico.
- Total de citas.
- Consultas realizadas.
- Tasa de conversión de cita a consulta.
- Tasa no efectiva: canceladas + no asistió.
- Múltiplo ingreso/renta.
- Decisión de renta.

## Visualizaciones sugeridas
- Tarjetas KPI superiores.
- Barras: ingreso mensual promedio por médico.
- Dispersión: ingreso mensual promedio vs tasa no efectiva.
- Tabla ejecutiva: médico, especialidad, renta actual, renta sugerida, decisión.
- Filtros: especialidad, departamento, decisión de renta.
