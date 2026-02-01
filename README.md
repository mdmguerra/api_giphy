# API GIPHY (Stickers)

API en FastAPI que consume la **API de GIPHY** para obtener stickers en tendencia y buscar stickers por término. La aplicación expone endpoints propios que devuelven los datos ya estructurados y simplificados (no se devuelve el JSON crudo de GIPHY).

---

## Estructura del proyecto

Se mantiene la separación de responsabilidades trabajada en clase:

| Carpeta / archivo | Rol |
|------------------|-----|
| **`appsettings.py`** | Configuración (API key, URL base, timeout). |
| **`controllers/`** | Rutas y parámetros de entrada; delega en servicios. |
| **`services/`** | Lógica de negocio; orquesta cliente y mapeo a DTOs. |
| **`clients/`** | Peticiones HTTP a la API externa (GIPHY). |
| **`DTOs/`** | Modelos de respuesta estructurada (Pydantic). |
| **`main.py`** | Punto de entrada; registro de routers. |

---

## Cómo ejecutar el proyecto

1. **Clonar o abrir el proyecto** y entrar en la carpeta de la API:
   ```bash
   cd api_giphy
   ```

2. **Crear entorno virtual** (recomendado):
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Instalar dependencias** desde la raíz del proyecto:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno**  
   Crear un archivo `.env` dentro de `api_giphy/` con:
   ```env
   GIPHY_API_KEY=tu_api_key_aqui
   GIPHY_BASE_URL=https://api.giphy.com/v1
   ```
   La API Key se obtiene en: [GIPHY Developers Dashboard](https://developers.giphy.com/dashboard/).

5. **Iniciar el servidor** (desde `api_giphy/`):
   ```bash
   uvicorn main:app --reload
   ```
   La API quedará en `http://localhost:8000`. Documentación interactiva en `/docs` y `/redoc`.

---

## Documentación del contrato de la API (interpretación)

Documentación del contrato de la **API externa consumida** (GIPHY – stickers), reinterpretada como si nosotros fuéramos quienes la ofrecemos: qué hace, qué pide y qué devuelve.

---

### Descripción general

- **¿Qué hace la API?**  
  La API de GIPHY permite obtener **stickers** (GIFs/animaciones en formato sticker):
  - **En tendencia:** los stickers más populares del momento.
  - **Búsqueda:** stickers que coinciden con un término de búsqueda.

- **¿Qué información devuelve?**  
  Para cada sticker devuelve, entre otros:
  - Identificador único, título, URL de la página en GIPHY y URL para embeber.
  - Objeto `images` con URLs en distintas calidades (preview, WebP, MP4, original).
  - Objeto `pagination` con `offset`, `count` y, cuando aplica, `total_count`.

- **¿Para qué sirve?**  
  Sirve para integrar stickers animados en aplicaciones (chats, redes sociales, páginas web, etc.) mostrando tendencias o resultados de búsqueda.

---

### Endpoints utilizados

#### 1. Stickers en tendencia

- **URL del endpoint:**  
  `https://api.giphy.com/v1/stickers/trending`

- **Método HTTP:**  
  `GET`

- **Parámetros:**

  | Parámetro  | Tipo   | Requerido | Descripción                                      |
  |-----------|--------|-----------|--------------------------------------------------|
  | `api_key` | string | Sí        | API Key de GIPHY                                 |
  | `limit`   | int    | No        | Máximo de resultados (por defecto 25)            |
  | `offset`  | int    | No        | Desplazamiento para paginación (por defecto 0)   |
  | `rating`  | string | No        | Filtro: `g`, `pg`, `pg-13`, `r`                  |

- **Ejemplo de petición:**
  ```http
  GET https://api.giphy.com/v1/stickers/trending?api_key=TU_API_KEY&limit=10&offset=0
  ```

---

#### 2. Búsqueda de stickers

- **URL del endpoint:**  
  `https://api.giphy.com/v1/stickers/search`

- **Método HTTP:**  
  `GET`

- **Parámetros:**

  | Parámetro  | Tipo   | Requerido | Descripción                                      |
  |-----------|--------|-----------|--------------------------------------------------|
  | `api_key` | string | Sí        | API Key de GIPHY                                 |
  | `q`       | string | Sí        | Término de búsqueda                              |
  | `limit`   | int    | No        | Máximo de resultados (por defecto 25)           |
  | `offset`  | int    | No        | Desplazamiento para paginación (por defecto 0)  |
  | `rating`  | string | No        | Filtro: `g`, `pg`, `pg-13`, `r`                  |
  | `lang`    | string | No        | Código de idioma ISO 639-1 (ej: `es`, `en`)      |

- **Ejemplo de petición:**
  ```http
  GET https://api.giphy.com/v1/stickers/search?api_key=TU_API_KEY&q=happy&limit=10&offset=0
  ```

---

### Respuestas

#### Ejemplo de respuesta exitosa (estructura simplificada)

La API de GIPHY devuelve un JSON con esta estructura (la aplicación la mapea a DTOs propios):

```json
{
  "data": [
    {
      "id": "abc123",
      "title": "Happy Dance",
      "url": "https://giphy.com/gifs/...",
      "embed_url": "https://giphy.com/embed/...",
      "images": {
        "fixed_height": { "url": "...", "webp": "...", "mp4": "..." },
        "downsized": { "url": "..." },
        "original": { "url": "...", "webp": "...", "mp4": "..." }
      }
    }
  ],
  "pagination": {
    "offset": 0,
    "count": 10,
    "total_count": 150
  },
  "meta": {
    "status": 200,
    "msg": "OK"
  }
}
```

#### Descripción de los campos más importantes

| Campo              | Descripción                                                                 |
|--------------------|-----------------------------------------------------------------------------|
| `data`             | Lista de objetos sticker (GIF Object). Cada uno tiene `id`, `title`, `url`, `embed_url`, `images`. |
| `data[].id`        | ID único del sticker en GIPHY.                                             |
| `data[].title`     | Título del sticker.                                                        |
| `data[].url`       | URL de la página del sticker en giphy.com.                                 |
| `data[].embed_url` | URL para embeber el sticker en una página.                                 |
| `data[].images`    | URLs en distintas calidades (preview, WebP, MP4, original). WebP suele ser la recomendada para stickers. |
| `pagination`       | Información de paginación.                                                 |
| `pagination.offset`| Posición desde la que empiezan los resultados.                             |
| `pagination.count` | Número de ítems en esta página.                                            |
| `pagination.total_count` | Total de ítems disponibles (puede no estar en todos los endpoints). |
| `meta`             | Metadatos de la respuesta (`status`, `msg`).                               |

---

### Manejo de errores

#### Códigos de error posibles

| Código HTTP | Significado típico en GIPHY                                  |
|-------------|--------------------------------------------------------------|
| **400**     | Bad Request – Parámetros inválidos o faltantes (ej. `q` vacío en search). |
| **403**     | Forbidden – API Key inválida, expirada o sin permisos.       |
| **404**     | Not Found – Recurso o endpoint no existe.                    |
| **429**     | Too Many Requests – Límite de uso de la API excedido.        |
| **500**     | Error interno del servidor de GIPHY o de nuestra aplicación (ej. `GIPHY_API_KEY` no configurada). |

#### Ejemplo de respuesta de error

Cuando GIPHY devuelve un error, la respuesta puede tener un cuerpo como:

```json
{
  "message": "Invalid API key",
  "meta": {
    "status": 403,
    "msg": "Forbidden"
  }
}
```

En esta aplicación, los errores se propagan con FastAPI y pueden verse así:

```json
{
  "detail": "Error al obtener stickers en tendencia desde la API de GIPHY"
}
```

o, si falta la API Key:

```json
{
  "detail": "GIPHY_API_KEY no está configurado. Configura esta variable en el archivo .env"
}
```

#### Explicación simple de errores frecuentes

- **403 / Invalid API key:** La clave en `.env` es incorrecta o no está activa. Revisa en el [Dashboard de GIPHY](https://developers.giphy.com/dashboard/).
- **429 / Too Many Requests:** Se superó el límite de peticiones por tiempo. Hay que esperar o revisar el plan de la API.
- **500 en nuestra API:** Comprueba que exista el archivo `.env` en `api_giphy/` y que contenga `GIPHY_API_KEY=...`.
- **400:** En búsqueda, asegúrate de enviar el parámetro `q` con al menos un carácter.

---

## Endpoints de esta aplicación

| Método | Ruta                           | Descripción                |
|--------|--------------------------------|----------------------------|
| GET    | `/`                            | Página de inicio / health  |
| GET    | `/api/giphy/stickers/trending` | Stickers en tendencia     |
| GET    | `/api/giphy/stickers/search?q=...` | Buscar stickers por término |

Documentación interactiva: **http://localhost:8000/docs**

---

## Respuesta estructurada (esta API)

Esta API **no devuelve el JSON crudo** de GIPHY. Todas las respuestas de stickers pasan por DTOs (Pydantic) con formato fijo. Ejemplo de lo que devuelve `GET /api/giphy/stickers/trending` o `GET /api/giphy/stickers/search`:

```json
{
  "data": [
    {
      "id": "abc123",
      "title": "Happy Dance",
      "url": "https://giphy.com/gifs/...",
      "embed_url": "https://giphy.com/embed/...",
      "images": {
        "preview_url": "https://...",
        "webp_url": "https://...",
        "mp4_url": "https://...",
        "original_url": "https://..."
      }
    }
  ],
  "pagination": {
    "offset": 0,
    "count": 10,
    "total_count": 150
  }
}
```

---

## Publicación en GitHub

Para cumplir con el requisito de publicación:

1. Crea un repositorio **público** en GitHub.
2. Sube el proyecto (sin incluir `.env` ni `__pycache__`; usa `.gitignore`).
3. Asegúrate de que el **README.md** esté en la raíz y sea el que se muestra por defecto.
4. En el README debe quedar claro: qué hace el proyecto, cómo ejecutarlo y la documentación del contrato de la API (esta misma que está arriba).

---

*Contrato de la API reinterpretado a partir de la [documentación de GIPHY](https://developers.giphy.com/docs/api/).*
