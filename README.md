# LABORATORIO09-DJANGO

## Descripción

Aplicación desarrollada con Django para demostrar el uso de relaciones de bases de datos, generación de archivos PDF y envío de correos electrónicos.

## Funcionalidades Implementadas

### Relación Uno a Muchos

Se implementó una relación entre las entidades:

* Departamento
* Destino

Un departamento puede tener varios destinos turísticos.

### Relación Muchos a Muchos

Se implementó una relación entre:

* Destino
* Actividad

Un destino puede tener varias actividades y una actividad puede pertenecer a varios destinos.

### Generación de PDF

Se implementó la generación de documentos PDF utilizando la librería ReportLab.

Ruta utilizada:

/pdf/

### Envío de Emails

Se implementó el envío de correos electrónicos utilizando las herramientas incluidas en Django.

Ruta utilizada:

/email/

## Tecnologías Utilizadas

* Python 3
* Django 4.2
* SQLite3
* ReportLab
* Git
* GitHub

## Autor

Karen Alexandra Alvarez Molina

## Curso

Desarrollo de Aplicaciones Web

## Laboratorio

Laboratorio 09 - Django: Relaciones de uno a muchos, muchos a muchos, impresión de PDF y envío de emails.
