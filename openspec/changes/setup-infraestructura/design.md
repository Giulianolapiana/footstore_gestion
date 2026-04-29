## Context

El proyecto necesita una base técnica coherente para backend y frontend antes de entregar funcionalidades. Se requiere un backend con FastAPI, acceso a datos con SQLModel + Alembic, manejo de errores RFC 7807 y un patrón de repositorio/UoW. En frontend, se necesita Vite + React + TS estricto con estructura FSD, cliente HTTP con interceptores, TanStack Query/Form y stores globales con Zustand. Las reglas RN de auditoría, seeds e idempotencia deben quedar contempladas desde el inicio.

## Goals / Non-Goals

**Goals:**
- Establecer estructura de carpetas y convenciones base en backend (feature-first).
- Configurar infraestructura de datos (PostgreSQL, SQLModel, Alembic) con seeds iniciales.
- Definir el núcleo técnico: configuración, errores RFC 7807, repositorio base y UoW.
- Montar el frontend base con FSD, Vite + React + TS estricto, Axios, TanStack Query/Form y stores Zustand.
- Sentar bases de seguridad y auditoría (secrets fuera del repo, seeds consistentes).

**Non-Goals:**
- Implementar funcionalidades de negocio (auth, catálogo, pedidos, etc.).
- Definir UI o flujos funcionales finales.
- Optimización avanzada o métricas; solo bootstrap técnico.

## Decisions

- **Estructura backend feature-first** para modularidad por dominio y consistencia (`model.py`, `schemas.py`, `repository.py`, `service.py`, `router.py`). Alternativa: estructura por capas globales; se descarta porque dificulta aislar cambios por módulo.
- **FastAPI + SQLModel + Alembic** como stack base. Alternativa: SQLAlchemy puro; se descarta por mayor verbosidad y menor integración con Pydantic.
- **RFC 7807 para errores** desde el inicio para estandarizar respuestas. Alternativa: mensajes ad-hoc; se descarta por inconsistencia.
- **Repositorio base + Unit of Work** para aislar persistencia y transacciones. Alternativa: acceso directo a sesión; se descarta por acoplamiento.
- **Frontend con Vite + React + TS estricto** y estructura FSD. Alternativa: CRA/estructura plana; se descarta por escalabilidad.
- **TanStack Query/Form + Zustand** como base de datos remota/local. Alternativa: Redux/React Query solo; se descarta por mayor boilerplate.

## Risks / Trade-offs

- **CORS/middleware inconsistentes entre ambientes** → Mitigación: centralizar configuración en `core/config` y documentar valores por entorno.
- **Seeds fuera de sync con ERD v5** → Mitigación: validar seeds con el diagrama y agregar checks en migraciones iniciales.
- **Sobrecarga inicial de tooling** → Mitigación: mantener scope limitado a bootstrap mínimo.
