## Why

Necesitamos un cimiento técnico estable para que el resto del producto se construya sin fricción: monorepo ordenado, backend base con FastAPI + BD + migraciones, y frontend con tooling y stores iniciales. Sin esto, los cambios funcionales posteriores se ralentizan y se generan inconsistencias entre entornos.

## What Changes

- Estandarizar la estructura base del backend (feature-first) y el núcleo técnico (config, DB, errores RFC 7807, UoW, repository base).
- Inicializar la infraestructura de datos (PostgreSQL, SQLModel, Alembic, seed inicial).
- Definir la base del frontend (Vite + React + TS estricto, FSD, Axios con interceptores, TanStack Query/Form, stores Zustand).
- Incorporar convenciones mínimas de seguridad y auditoría (secrets fuera del repo, RFC 7807, seeds consistentes).

## Capabilities

### New Capabilities
- `infraestructura-base`: Base técnica para backend y frontend (estructura, configuración, DB/migraciones, manejo de errores, stores y tooling).

### Modified Capabilities
- (none)

## Impact

- Backend: estructura de proyecto, configuración de FastAPI, middleware base, error handling, acceso a datos, migraciones y seeds.
- Frontend: estructura FSD, herramientas de build, configuración de API client y stores globales.
- Infra/DevX: dependencias base, scripts y convenciones técnicas compartidas.
