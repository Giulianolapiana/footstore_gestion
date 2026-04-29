## 1. Backend foundation

- [x] 1.1 Crear estructura feature-first base con archivos `model.py`, `schemas.py`, `repository.py`, `service.py`, `router.py`.
- [x] 1.2 Configurar FastAPI con CORS, rate limiting, router `/api/v1` y handler RFC 7807.
- [x] 1.3 Configurar PostgreSQL + SQLModel + Alembic y definir migraciones iniciales.
- [x] 1.4 Implementar seed inicial (Roles, EstadoPedido, FormaPago, Admin).
- [x] 1.5 Implementar `BaseRepository[T]` y `UnitOfWork` para transacciones.

## 2. Frontend foundation

- [x] 2.1 Crear estructura FSD (`app/`, `pages/`, `widgets/`, `features/`, `entities/`, `shared/`).
- [x] 2.2 Configurar Vite + React + TypeScript estricto.
- [x] 2.3 Configurar Axios con interceptores (auth + refresh automático).
- [x] 2.4 Integrar TanStack Query y TanStack Form con configuración base.
- [x] 2.5 Crear stores Zustand base (`authStore`, `cartStore`, `paymentStore`, `uiStore`).

## 3. Convenciones y seguridad

- [x] 3.1 Documentar manejo de secrets fuera del repo y variables por entorno.
- [ ] 3.2 Validar consistencia de seeds con ERD v5 y ajustar si aplica.
