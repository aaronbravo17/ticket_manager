# ✈️ Ticket Manager

**Ticket Manager** es una aplicación web para la gestión de reservas de vuelos.  
El sistema está dividido en dos partes principales:

- **Backend:** API REST desarrollada con **Django REST Framework**, usando **Celery** y **Redis** para tareas programadas.
- **Frontend:** Interfaz web en **React** con **Bootstrap**.

---

## 🧩 Tecnologías utilizadas

### Backend
- Python 3.13
- Django 5
- Django REST Framework
- Celery
- Redis
- PostgreSQL
- Knox (autenticación con tokens)

### Frontend
- React 19 (Vite)
- Bootstrap 5

---
---


## Requisitos previos

Antes de comenzar, asegúrese de tener instaladas las siguientes herramientas:

1. **Node Version Manager**
    - [Descargar Node Version Manager](https://github.com/nvm-sh/nvm)
2. **Python**: Version 3.13
    - [Descargar Python](https://www.python.org/downloads/)
3. **Git**: Para clonar el repositorio desde GitHub.
    - [Descargar Git](https://git-scm.com/)
4. **Postgres**: Version 16
    - [Descargar Postgres](https://www.postgresql.org/download/)
4. **Docker Desktop**: 
    - [Descargar Docker](https://docs.docker.com/desktop/)

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio
```bash
git clone git@github.com:aaronbravo17/ticket_manager.git
````

### 2. Configurar el backend (Django)
Abre tu proyecto backend en tu IDE de preferencia

Desde una terminal crea un entorno virtual en el nivel del proyecto del backend
```bashcd ticket-manager-back
cd ticket-manager-back
python -m venv .venv
.venv\Scripts\activate
```
Instalar dependencias

```bashcd ticket-manager-back
python -m pip install -r requirements.txt
```
En Postgres crea una base de datos denominada ticket_manager

```bashcd ticket-manager-back
CREATE DATABASE ticket_manager;
```

Configura el acceso a la base de datos y al servidor de correo en secret.json

```bashcd ticket-manager-back
{
  "SECRET_KEY": "1kXGyP7JxRtF9F3ZBz6MJDpLwKqV8aCmTYN0dHsXRf2bQgLpvt",
  "EMAIL_HOST_USER": "aaronbravoepn@gmail.com",
  "EMAIL_HOST_PASSWORD": "adxc dpsu sams oxpx",
  "LOCAL_DATABASE_NAME": "ticket_manager",
  "LOCAL_DATABASE_USER": "postgres",
  "LOCAL_DATABASE_PASSWORD": "postgres",
  "LOCAL_DATABASE_HOST": "localhost",
  "LOCAL_DATABASE_PORT": "5434"
}
```

Ejecuta migraciones y crea un superusuario

Puedes agregar mas usuarios desde el panel de administrador de Django con el superusuario creado

```bashcd ticket-manager-back
python manage.py migrate
python manage.py createsuperuser
```

Corre el servidor de pruebas

```bashcd ticket-manager-back
python manage.py runserver
```
Ejecuta Redis en un contenedor de Docker

```bashcd ticket-manager-back
docker run -d --name redis -p 6379:6379 redis
```
Ejecuta Celery (en una nueva terminal) dentro del entorno virtual:

```bashcd ticket-manager-back
celery -A base worker -l info
```
Ejecuta Celery Beat (en otra terminal) para las tareas programadas:

```bashcd ticket-manager-back
celery -A base beat -l info
```

### 3. Configurar el frontend (React)
Abre tu proyecto frontend en tu IDE de preferencia

Desde una terminal instala la version 22.15.0 de Node con nvm
```bashcd ticket-manager-back
nvm install 22.15.0
```

Asegurate que estás usando la versión indicada
```bashcd ticket-manager-back
nvm use 22.15.0
nvm list
```

Instala las dependencias en el nivel del proyecto del frontend
```bashcd ticket-manager-back
cd ticket-manager-front
npm install
```

Inicia la aplicación
```bashcd ticket-manager-back
npm run dev
```

Finalmente accede en el navegador
```bashcd ticket-manager-back
http://localhost:5173/
```