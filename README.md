# Sistema de Gestión de Pacientes Hospitalarios y Seguimiento de Especialistas

**Proyecto Integrador – Grupo 4**

## Enlaces del Proyecto

- **Repositorio en GitHub:** https://github.com/Mizaguirre17/-Sistema-de-Gestion-de-Pacientes-Hospitalarios
- **Aplicación Web Publicada (Render):** https://sistema-de-gestion-de-pacientes.onrender.com

## Descripción del sistema

Aplicación web orientada al sector salud desarrollada en **Django 5.2**, que permite administrar de forma centralizada la información de pacientes, especialistas médicos, especialidades, citas médicas, historiales de atención y seguimientos clínicos.

El sistema gestiona el registro y actualización de pacientes, programación de citas médicas sin cruces de horario, almacenamiento de diagnósticos y tratamientos, y control de evolución de los pacientes por medio de los especialistas, contando con los roles de acceso: **Administrador (ADMIN)**, **Recepción (RECEPCION)** y **Especialista (ESPECIALISTA)**.

## Problema que busca resolver

En muchos centros médicos, la información de los pacientes, las citas y los historiales clínicos se administra mediante documentos físicos, hojas de cálculo o registros manuales, ocasionando pérdida de información, duplicidad de expedientes, errores en la programación de citas y dificultades para consultar antecedentes médicos.

El sistema soluciona estos problemas mediante una plataforma web centralizada conectada a la nube que agiliza la administración, organización y consulta segura de la información hospitalaria.

## Objetivo general

Desarrollar e implementar un sistema web en producción que permita gestionar de manera organizada la información de pacientes hospitalarios, especialistas médicos, citas e historiales de atención, facilitando el seguimiento clínico y mejorando el control de los procesos administrativos y médicos.

## Tecnologías utilizadas

- **Python 3.11:** Lenguaje de programación utilizado para el desarrollo del backend.
- **Django 5.2:** Framework web empleado bajo el patrón Modelo-Vista-Plantilla (MVT).
- **PostgreSQL:** Sistema de gestión de bases de datos relacional.
- **Supabase:** Plataforma en la nube donde se aloja y administra la base de datos PostgreSQL.
- **Bootstrap 5, HTML5 y CSS3:** Tecnologías utilizadas para el diseño responsivo de la interfaz de usuario.
- **Gunicorn y WhiteNoise:** Servidor WSGI y gestión de archivos estáticos en producción.
- **Render:** Plataforma en la nube donde se encuentra desplegada y publicada la aplicación web.
- **Git y GitHub:** Herramientas utilizadas para el control de versiones y almacenamiento del código fuente.

## Arquitectura general e información de la base de datos

El sistema opera bajo la arquitectura **MVT (Modelo-Vista-Plantilla)** de Django (`config/` para configuración global y enrutamiento; `gestion/` para modelos ORM, formularios, vistas y URLs; `templates/` y `static/` para la capa de presentación), conectado mediante `dj-database-url` y SSL a la base de datos relacional **PostgreSQL en Supabase**, compuesta por **7 tablas principales**:

1. `usuarios_sistema`
2. `especialidades`
3. `especialistas`
4. `pacientes`
5. `citas`
6. `historial_atencion`
7. `seguimientos_especialista`

## Integrantes

1. Allison Michelle Izaguirre Domínguez
2. Jeyson Baca
3. Heizel Suazo
4. Josías Fletes

- **Universidad:** Universidad José Cecilio del Valle (UJCV)
- **Carrera:** Ingeniería en Infotecnología
- **Asignatura:** IIT4013 – Desarrollo de Aplicaciones Web
- **Grupo:** 4

## Información básica para ejecutar el proyecto

### Requisitos previos

- Python 3.11 o superior.
- PostgreSQL / Acceso a la base de datos en Supabase.
- Visual Studio Code u otro editor de código.
- Git.

### Pasos básicos de instalación

**1. Clonar el repositorio:**

```bash
git clone [https://github.com/Mizaguirre17/-Sistema-de-Gestion-de-Pacientes-Hospitalarios.git](https://github.com/Mizaguirre17/-Sistema-de-Gestion-de-Pacientes-Hospitalarios.git)
