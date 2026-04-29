# Manejo de secrets y variables por entorno

## Principios

- **Nunca** commitear archivos `.env` reales ni credenciales.
- Usar `.env.example` como **plantilla pública** y completar `.env` localmente.
- Mantener secrets fuera del repo (Password Manager, variables del SO, gestor de secretos del deploy).

## Backend (FastAPI)

Archivo: `backend/.env`

Variables mínimas:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/foodstore
SECRET_KEY=tu-clave-secreta-de-64-caracteres-minimo
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
MP_ACCESS_TOKEN=TEST-tu-access-token-de-mercadopago
MP_PUBLIC_KEY=TEST-tu-public-key-de-mercadopago
MP_NOTIFICATION_URL=https://dominio.com/api/v1/pagos/webhook
CORS_ORIGINS=["http://localhost:5173"]
```

Notas:
- `CORS_ORIGINS` acepta **JSON array** o lista separada por comas.
- `SECRET_KEY` debe ser ≥ 32 chars en producción.
- `MP_*` son credenciales sensibles.

## Frontend (Vite)

Archivo: `frontend/.env`

Variables mínimas:

```env
VITE_API_URL=http://localhost:8000
VITE_MP_PUBLIC_KEY=TEST-tu-public-key-de-mercadopago
```

## Entornos

- **Local**: `.env` en cada proyecto.
- **CI/Prod**: variables de entorno del proveedor (Railway/Render/Fly, etc.).
