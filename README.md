# -Sistema-de-Gesti-n-de-Pacientes-Hospitalarios
Proyecto final Desarrollo de una Aplicación Web Profesional
# Sistema de Gestión de Pacientes Hospitalarios y Seguimiento de Especialistas

**Proyecto Integrador – Grupo 4**

## Descripción del sistema

El proyecto consiste en el desarrollo de una aplicación web orientada al sector salud, que permitirá administrar la información de pacientes, especialistas médicos, especialidades, citas e historiales de atención.

El sistema permitirá registrar y actualizar pacientes, gestionar las citas médicas, almacenar diagnósticos y tratamientos, y dar seguimiento a la evolución de los pacientes por medio de los especialistas. También contará con diferentes roles de acceso: Administrador, Recepción y Especialista.

## Problema que busca resolver

En muchos centros médicos, la información de los pacientes, las citas y los historiales clínicos se administra mediante documentos, hojas de cálculo o registros manuales. Esto puede ocasionar pérdida de información, duplicidad de expedientes, errores en la programación de citas y dificultades para consultar los antecedentes médicos.

El sistema busca solucionar estos problemas mediante una plataforma centralizada que facilite la administración, organización y consulta de la información hospitalaria.

## Objetivo general

Desarrollar un sistema web que permita gestionar de manera organizada la información de pacientes hospitalarios, especialistas médicos, citas e historiales de atención, facilitando el seguimiento clínico y mejorando el control de los procesos administrativos y médicos.

## Tecnologías utilizadas

- **Python:** Lenguaje de programación previsto para el desarrollo del sistema.
- **Django:** Framework previsto para el desarrollo de la aplicación web.
- **PostgreSQL:** Sistema de gestión de bases de datos relacional.
- **Supabase:** Plataforma utilizada para alojar y administrar la base de datos en la nube.
- **SQL:** Lenguaje utilizado para crear tablas, establecer relaciones y realizar consultas.
- **Render:** Plataforma prevista para el despliegue de la aplicación.
- **Git:** Herramienta para el control de versiones.
- **GitHub:** Plataforma utilizada para almacenar y compartir el código fuente del proyecto.

## Estado actual del proyecto

Actualmente, el proyecto cuenta con el diseño e implementación de la base de datos en Supabase utilizando PostgreSQL.

Se han creado siete tablas principales:

1. usuarios_sistema
2. especialidades
3. especialistas
4. pacientes
5. citas
6. historial_atencion
7. seguimientos_especialista

También se han implementado las relaciones entre las tablas, claves primarias y foráneas, restricciones de integridad y registros ficticios para realizar pruebas.

Se han ejecutado consultas SQL utilizando las operaciones SELECT, INSERT, UPDATE y DELETE para comprobar el funcionamiento de la base de datos.

Además, se ha creado el repositorio público en GitHub para almacenar los avances del proyecto.

La siguiente etapa consiste en integrar la base de datos con Django y desarrollar las funcionalidades de la aplicación web.

## Integrantes

1. Allison Izaguirre
2. Jeyson Baca
3. Heizel Suazo
4. Josias Fletes

**Universidad:** Universidad José Cecilio del Valle (UJCV)

**Carrera:** Ingeniería en Infotecnología

**Asignatura:** IIT4013 – Desarrollo de Aplicaciones Web

**Grupo:** 4

## Información básica para ejecutar el proyecto

### Requisitos previos

Para continuar con el desarrollo del proyecto se necesitan los siguientes programas y herramientas:

- Python 3.
- Django.
- PostgreSQL.
- Una cuenta en Supabase.
- Visual Studio Code u otro editor de código.
- Git.

### Pasos básicos de instalación

**1. Clonar el repositorio:**

```bash
git clone URL_DEL_REPOSITORIO
```

**2. Ingresar a la carpeta del proyecto:**

```bash
cd nombre-del-proyecto
```

**3. Crear un entorno virtual:**

```bash
python -m venv venv
```

**4. Activar el entorno virtual en Windows:**

```bash
venv\Scripts\activate
```

**5. Instalar Django:**

```bash
pip install django
```

**6. Configurar la conexión a la base de datos PostgreSQL alojada en Supabase**, utilizando las credenciales correspondientes.

**7. Una vez implementada la aplicación Django, ejecutar el servidor local:**

```bash
python manage.py runserver
```

**Nota:** Estos pasos corresponden a la preparación para la futura integración con Django. Actualmente, la base de datos está implementada en Supabase y la aplicación web se encuentra en etapa de desarrollo.

---

## Repositorio

El código y los avances del proyecto se encuentran almacenados en GitHub.

- **Usuario:** Mizaguirre17
- **Repositorio:** -Sistema-de-Gestion-de-Pacientes-Hospitalarios
- **Visibilidad:** Público
- **Rama principal:** main

---

**Proyecto académico – 2026**

Universidad José Cecilio del Valle (UJCV).

Los registros de pacientes, especialistas y diagnósticos utilizados son ficticios y tienen fines exclusivamente académicos.
