# 🚀 ETL Challenge: Retail Data Warehouse Audit

Bienvenido al repositorio de entrenamiento para el equipo de **QA Data Engineers**. Este proyecto simula un entorno de integración de datos de una cadena de retail ("ETL-Mart"), donde el objetivo principal es validar la calidad, integridad y consistencia de los datos procesados desde fuentes externas hacia nuestro **Data Warehouse**.

## 📋 Contexto del Proyecto
La compañía ha implementado un nuevo proceso **ETL (Extract, Transform, Load)** para centralizar las ventas diarias. Sin embargo, se sospecha que el proceso actual tiene fugas de datos y errores de lógica que están afectando seriamente los reportes financieros y la toma de decisiones.

Tu misión es auditar este proceso, identificar los fallos y asegurar que el sistema sea lo suficientemente robusto para operar en producción.

## 🏗️ Arquitectura del Sistema
El ecosistema consta de:
1.  **Fuente (Source):** Un archivo `ventas_fuente.csv` con 1,000 registros de transacciones crudas.
2.  **Maestros (Dimensions):** Una base de datos SQLite (`retail.db`) que contiene la tabla maestra de clientes autorizados (`dim_clientes`).
3.  **Proceso ETL:** Un script de Python (`etl.py`) que ingesta, transforma y carga los datos.
4.  **Destino (Target):** La tabla `fact_ventas` en la base de datos centralizada.

## 🎯 Objetivos de la Práctica
Deberás ejecutar el pipeline de datos y aplicar técnicas de **Data Testing**

## Entregable esperado
Se debe entregar un Reporte de Hallazgos (Bug Report) detallando:

**ID del Error: Un identificador único.**
    
**Descripción:** Qué está fallando (Ej: "No hay decimales en los montos de ventas").

**Evidencia:** Query SQL que demuestra el error o comparación de conteos.

**Impacto Negocio:** ¿Cómo afecta esto a la empresa? (Ej: "Los reportes de ventas totales están inflados").


## 🛠️ Cómo ejecutar el proyecto
**Instala las dependencias:**
```bash
pip install -r requirements.txt
```

**Ejecuta el proceso ETL:**
```bash
python etl.py
```

**Verifica los resultados en la base de datos retail.db.**
* DBeaver o DB Browser for SQLite: Para ver las tablas finales.
* Excel/Google Sheets: Para hacer el "Source to Target Mapping" (comparar origen vs destino).