# Análisis de abandono de clientes - proyecto de universidad

## Descripción

Este proyecto tiene como objetivo analizar el abandono de clientes (*Customer Churn*), utilizando un conjunto de datos que contiene información sobre los servicios contratados, la antigüedad, los cargos mensuales y el comportamiento de los clientes.

A través del procesamiento y análisis de los datos, se busca identificar patrones y características relacionadas con el abandono de clientes, con la finalidad de obtener información que pueda ayudar a comprender este problema y apoyar la toma de decisiones.

## Tecnologías utilizadas

- **Python:** lenguaje utilizado para desarrollar los procesos de análisis y procesamiento de datos.
- **Pandas:** permite manipular, organizar y limpiar los datos.
- **NumPy:** facilita las operaciones numéricas y estadísticas.
- **Matplotlib:** permite representar los resultados mediante gráficos.
- **PostgreSQL:** sistema de gestión de bases de datos utilizado para almacenar la información procesada.
- **SQLAlchemy:** facilita la conexión entre Python y PostgreSQL.

## Procesamiento de datos (ETL)

El proyecto utiliza un proceso ETL compuesto por tres etapas:

- **Extracción (Extract):** lectura de los datos desde archivos CSV.
- **Transformación (Transform):** limpieza, organización y procesamiento de los datos para corregir inconsistencias y facilitar su análisis.
- **Carga (Load):** almacenamiento de los datos procesados en una base de datos PostgreSQL.

## Análisis de datos

Se realizan diferentes análisis para comprender el comportamiento de los clientes, considerando aspectos como:

- Distribución de clientes que abandonaron o permanecieron en la empresa.
- Relación entre el tipo de contrato y el abandono de clientes.
- Análisis de antigüedad de los clientes.
- Comportamiento de los cargos mensuales y totales.
- Identificación de patrones relacionados con el abandono del servicio.

Los resultados se representan mediante gráficos y estadísticas que facilitan la interpretación de la información.

## Base de datos

Se utiliza PostgreSQL para almacenar los datos procesados y facilitar su consulta y análisis.

La información se integra mediante una conexión desde Python utilizando SQLAlchemy y el controlador psycopg2.

## Instalación de dependencias

Las principales librerías utilizadas en el proyecto son:

```bash
python -m pip install pandas numpy matplotlib sqlalchemy psycopg2-binary
```

## Objetivo del proyecto

Analizar los datos de clientes de Telefónica para identificar posibles factores relacionados con el abandono del servicio, aplicando técnicas de procesamiento, análisis estadístico y almacenamiento de datos que permitan obtener información útil para la toma de decisiones y el desarrollo de estrategias de retención de clientes.
