<div align="center">

# 🏘️ VeciApp API

**Servicios vecinales entre vecinos: consulta, ofrece y postula.**

API RESTful construida con Django REST Framework, autenticación JWT y MariaDB.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0.7-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-3.18.3-A30000)
![JWT](https://img.shields.io/badge/Auth-JWT-000000?logo=jsonwebtokens&logoColor=white)
![MariaDB](https://img.shields.io/badge/MariaDB-003545?logo=mariadb&logoColor=white)

</div>

---

## 📖 Sobre el proyecto

**VeciApp** conecta a vecinos de una misma zona para que se ofrezcan servicios entre ellos: clases particulares, gasfitería, electricidad, cuidados, albañilería y más.

Un vecino puede:

- 🔎 **Consultar** los servicios publicados (sin necesidad de cuenta).
- ✍️ **Crear** su propio servicio, con foto, descripción, categoría y valor.
- ✏️ **Editar o eliminar** únicamente los servicios que él publicó.
- 🙋 **Postular** a los servicios de otros vecinos y revisar el estado de sus postulaciones.

Este repositorio corresponde a la **Cuarta Evaluación** de *Backend con Framework Django*: la transformación del proyecto web (templates y formularios) en una **API RESTful** que entrega las mismas funcionalidades en formato JSON.

---

## 🔄 Procesos del negocio

```
 Vecino A (oferente)                          Vecino B (postulante)
 ───────────────────                          ─────────────────────
 1. Se registra e inicia sesión
 2. Publica un servicio  ───────────────►  3. Consulta los servicios
                                           4. Postula a un servicio
 6. El administrador gestiona  ◄─────────  5. La solicitud queda "pendiente"
    el estado de la solicitud
                                           7. B revisa sus solicitudes
```

**Estados de una solicitud:** `pendiente` → `en_proceso` → `finalizado`
(el estado lo gestiona el administrador desde el panel de Django).

**Reglas de negocio**

| Regla | Respuesta de la API |
|---|---|
| Solo el dueño puede editar o eliminar su servicio | `403 Forbidden` |
| No se puede postular al propio servicio | `400 Bad Request` |
| No se puede postular dos veces al mismo servicio | `400 Bad Request` |
| Cada vecino solo ve sus propias solicitudes | Filtrado por el usuario del token |

---

## 🗂️ Modelo de datos

```
User (Django) ──1:1── Cliente ──1:N── Servicio
                         │                │
                         └──1:N── Solicitud ──N:1──┘
```

| Modelo | Descripción | Campos principales |
|---|---|---|
| **Cliente** | Perfil del vecino, ligado a un `User` | nombre, apellido, teléfono, correo, dirección, comuna |
| **Servicio** | Servicio que ofrece un vecino | título, imagen, descripción, categoría, sueldo |
| **Solicitud** | Postulación de un vecino a un servicio | cliente, servicio, fecha, estado |

**Categorías disponibles:** `profesor`, `gasfiter`, `electricista`, `cuidados`, `albañil`, `otros`

---

## 🛠️ Tecnologías

| Tecnología | Uso |
|---|---|
| Python / Django 6.0.7 | Framework base |
| Django REST Framework 3.18.3 | Serializers, vistas y respuestas JSON |
| Simple JWT 5.5.1 | Autenticación con tokens JWT |
| MariaDB + HeidiSQL + PyMySQL | Base de datos, administrada con HeidiSQL (Django la usa mediante su backend `mysql`, compatible con MariaDB) |
| Pillow | Manejo de imágenes (`ImageField`) |
| Postman y Bruno | Clientes HTTP para demostrar la API |

---

## 🚀 Instalación y ejecución

### 1. Requisitos previos

- Python 3.12 o superior
- MariaDB en ejecución y un cliente para administrarla (se usó HeidiSQL)
- Git

### 2. Clonar e instalar

```bash
git clone <URL-DEL-REPOSITORIO>
cd VeciProyecto

python -m venv venv
venv\Scripts\activate          # En Linux/Mac: source venv/bin/activate

pip install -r requirements.txt
```

### 3. Crear la base de datos

Desde **HeidiSQL** (o cualquier cliente de MariaDB), conéctate al servidor y ejecuta en la pestaña *Consulta*:

```sql
CREATE DATABASE VeciServicios CHARACTER SET utf8mb4;
```

También puedes crearla con clic derecho sobre la conexión → *Crear nuevo* → *Base de datos*, con el nombre `VeciServicios`.

### 4. Configurar credenciales

Por seguridad, las credenciales **no se incluyen en el repositorio**. Abre `proyecto/settings.py` y completa:

- `DATABASES` → `USER` y `PASSWORD` de tu MariaDB (la base se llama `VeciServicios`).
- `SECRET_KEY` → una clave propia.

### 5. Migrar y ejecutar

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

La API queda disponible en `http://127.0.0.1:8000/`.

### 6. Crear usuarios de prueba

Cada usuario que use la API necesita un **`Cliente` asociado**. Hay dos formas:

- Registrarse desde la web en `http://127.0.0.1:8000/registro/` (crea `User` y `Cliente` juntos).
- Crearlos desde el panel de administración en `/admin/`: primero el `User` y luego su `Cliente`.

---

## 🔐 Autenticación (JWT)

La API usa **JSON Web Tokens**. El flujo es:

1. El cliente envía usuario y contraseña a `/api/token/`.
2. La API responde con un `access` token y un `refresh` token.
3. En cada petición protegida se envía el header:

```
Authorization: Bearer <access_token>
```

| Token | Duración | Uso |
|---|---|---|
| `access` | 5 minutos | Autorizar las peticiones |
| `refresh` | 1 día | Obtener un nuevo `access` sin volver a pedir la contraseña |

---

## 📡 Endpoints

**Base URL:** `http://127.0.0.1:8000`

| Método | Ruta | Token | Descripción | Códigos |
|---|---|:---:|---|---|
| `POST` | `/api/token/` | ❌ | Iniciar sesión, obtiene `access` y `refresh` | 200, 401 |
| `POST` | `/api/token/refresh/` | ❌ | Renovar el `access` con el `refresh` | 200, 401 |
| `GET` | `/api/servicios/` | ❌ | Listar todos los servicios | 200 |
| `POST` | `/api/servicios/` | ✅ | Crear un servicio | 201, 400, 401 |
| `GET` | `/api/servicios/{id}/` | ❌ | Detalle de un servicio | 200, 404 |
| `PUT` | `/api/servicios/{id}/` | ✅ | Editar un servicio (solo el dueño) | 200, 400, 401, 403, 404 |
| `DELETE` | `/api/servicios/{id}/` | ✅ | Eliminar un servicio (solo el dueño) | 204, 401, 403, 404 |
| `GET` | `/api/solicitudes/` | ✅ | Listar **mis** solicitudes | 200, 401 |
| `POST` | `/api/solicitudes/` | ✅ | Postular a un servicio | 201, 400, 401 |

> 💡 Los endpoints de lectura de servicios son públicos. Cualquier operación que escriba datos o consulte información personal exige token.

---

## 📝 Ejemplos

### Iniciar sesión

`POST /api/token/` · Body → `raw` → `JSON`

```json
{
    "username": "vecino_a",
    "password": "tu_contraseña"
}
```

Respuesta `200 OK`:

```json
{
    "refresh": "eyJhbGciOi...",
    "access": "eyJhbGciOi..."
}
```

### Renovar el token

`POST /api/token/refresh/`

```json
{
    "refresh": "eyJhbGciOi..."
}
```

### Crear un servicio

`POST /api/servicios/` · Header `Authorization: Bearer <access>` · Body → **`form-data`** (por la imagen)

| Campo | Valor | Tipo |
|---|---|---|
| `titulo` | `Gasfiter de confianza` | Text |
| `descripcion` | `Reparación de cañerías y filtraciones` | Text |
| `categoria` | `gasfiter` | Text |
| `sueldo` | `15000` | Text |
| `imagen` | *(archivo)* | File (opcional) |

Respuesta `201 Created`:

```json
{
    "id": 1,
    "cliente": 3,
    "titulo": "Gasfiter de confianza",
    "imagen": "/imagenes/imagenes/foto.jpg",
    "descripcion": "Reparación de cañerías y filtraciones",
    "categoria": "gasfiter",
    "sueldo": 15000
}
```

> ℹ️ El campo `cliente` **no se envía**: la API lo asigna automáticamente a partir del token.

### Editar un servicio

`PUT /api/servicios/{id}/` · `form-data` con **todos** los campos obligatorios (`titulo`, `descripcion`, `categoria`, `sueldo`). Solo el dueño puede hacerlo.

### Postular a un servicio

`POST /api/solicitudes/` · Body → `raw` → `JSON`

```json
{
    "servicio": 1
}
```

Respuesta `201 Created`:

```json
{
    "id": 1,
    "cliente": 4,
    "servicio": 1,
    "fecha_solicitud": "2026-12-13",
    "estado": "pendiente"
}
```

---

## ⚠️ Respuestas de error

| Código | Cuándo ocurre | Ejemplo de respuesta |
|---|---|---|
| `400 Bad Request` | Datos inválidos o regla de negocio incumplida | `{"titulo": ["El titulo no puede contener numeros"]}` |
| `401 Unauthorized` | Falta el token o expiró | `{"detail": "Las credenciales de autenticación no se proveyeron."}` |
| `403 Forbidden` | Autenticado, pero el recurso es de otro vecino | *(sin cuerpo)* |
| `404 Not Found` | El recurso no existe | `{"detail": "No encontrado."}` |

### Validaciones de `Servicio`

| Campo | Regla |
|---|---|
| `titulo` | No puede contener números |
| `descripcion` | Debe tener más de 10 caracteres |
| `sueldo` | Mínimo 1000 |

---

## 🧪 Pruebas con clientes HTTP

La API fue probada con **dos clientes HTTP**, cubriendo casos exitosos y de error. La evidencia está en la carpeta [`evidencia/`](./evidencia):

```
evidencia/
├── postman/    → colección exportada (.json) y capturas
└── bruno/      → colección exportada (.zip) y capturas
```

**Casos probados**

| Recurso | Casos |
|---|---|
| Autenticación | Login correcto (200), credenciales incorrectas (401), refresh del token |
| Servicios | Listar, detalle, crear con y sin imagen (201), editar (200), eliminar (204), título con números / descripción corta / sueldo bajo (400), sin token (401), editar o eliminar el servicio de otro vecino (403), id inexistente (404) |
| Solicitudes | Postular (201), postular dos veces (400), postular al propio servicio (400), servicio inexistente (400), sin el campo `servicio` (400), sin token (401), listar solo las propias (200) |

> 📌 En las colecciones, las peticiones que suben imagen guardan la ruta del equipo donde se crearon. Al probarlas, elige una imagen propia en el campo `imagen`.

---

## 🛡️ Decisiones de diseño y seguridad

| Decisión | Razón |
|---|---|
| **JWT** en lugar de sesiones | Una API no cuenta con cookies de navegador; el token permite autenticar a cualquier cliente (Postman, Bruno, app móvil) |
| **`fields` explícito** en los serializers (no `__all__`) | Lista blanca: solo se exponen los campos decididos, aunque el modelo cambie |
| **`cliente` de solo lectura**, asignado desde el token | Evita que un vecino cree o edite servicios a nombre de otro |
| **Verificación del dueño** en `PUT` y `DELETE` | Responde `403` si el recurso pertenece a otro vecino |
| **`IsAuthenticatedOrReadOnly`** en servicios | Consultar es público; escribir exige autenticación |
| **`IsAuthenticated`** en solicitudes | Son datos personales: solo se ven con token |
| **`estado` de solo lectura** en solicitudes | Nadie puede postularse con un estado ya `finalizado`; lo gestiona el administrador |
| **Credenciales fuera del repositorio** | La contraseña de la base de datos y el `SECRET_KEY` no se versionan |
| **Códigos HTTP semánticos** | `201` al crear, `204` al eliminar, `400`/`401`/`403`/`404` según el caso |

---

## 📁 Estructura del proyecto

```
VeciProyecto/
├── proyecto/              Configuración de Django y rutas principales
│   ├── settings.py
│   └── urls.py            Rutas de la API y de JWT
├── VeciApp/
│   ├── models.py          Cliente, Servicio, Solicitud
│   ├── serializers.py     ServicioSerializer, SolicitudSerializer
│   ├── api_views.py       Vistas de la API (JSON)
│   ├── views.py           Vistas de la aplicación web (HTML)
│   └── templates/         Plantillas de la aplicación web
├── evidencia/             Colecciones y capturas de Postman y Bruno
├── manage.py
├── requirements.txt
└── README.md
```

`views.py` sirve la aplicación web (HTML) y `api_views.py` sirve la API (JSON); ambas conviven en el mismo proyecto.

---

## 👤 Adrieel Rubilar

**Tu Nombre** — Backend con Framework Django · Cuarta Evaluación, Primavera 2026
Profesor: Jorge Saavedra Rubilar
