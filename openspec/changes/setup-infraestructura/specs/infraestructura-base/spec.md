## ADDED Requirements

### Requirement: Backend base feature-first
El backend SHALL organizarse por módulo con archivos base `model.py`, `schemas.py`, `repository.py`, `service.py`, `router.py` en cada feature.

#### Scenario: Estructura de módulo consistente
- **WHEN** se crea un nuevo módulo backend
- **THEN** se generan los archivos base definidos y se mantienen dentro del módulo correspondiente

### Requirement: Configuración FastAPI y errores RFC 7807
El backend SHALL exponer su API bajo `/api/v1` e implementar un handler de errores global que responda en formato RFC 7807.

#### Scenario: Error de validación con RFC 7807
- **WHEN** ocurre un error de validación en un endpoint
- **THEN** la respuesta incluye el payload con estructura RFC 7807

### Requirement: Infraestructura de datos y migraciones
El backend SHALL usar PostgreSQL con SQLModel y Alembic, incluyendo migraciones y seed inicial de Roles, EstadoPedido, FormaPago y un Admin inicial.

#### Scenario: Base de datos inicializada
- **WHEN** se ejecuta el setup inicial
- **THEN** existen migraciones aplicadas y datos seed base cargados

### Requirement: BaseRepository y Unit of Work
El backend SHALL proveer un `BaseRepository[T]` y un `UnitOfWork` para encapsular transacciones y acceso a datos.

#### Scenario: Operación transaccional con UoW
- **WHEN** un servicio ejecuta una operación crítica
- **THEN** utiliza UnitOfWork para confirmar o revertir cambios de forma atómica

### Requirement: Frontend base FSD y tooling
El frontend SHALL usar Vite + React + TypeScript estricto y organizarse con estructura FSD (`app/`, `pages/`, `widgets/`, `features/`, `entities/`, `shared/`).

#### Scenario: Estructura FSD inicial
- **WHEN** se inicializa el frontend
- **THEN** existen las carpetas FSD base y configuración TS estricta

### Requirement: Cliente HTTP con interceptores
El frontend SHALL configurar un cliente Axios con interceptores para auth y refresh automático de tokens.

#### Scenario: Token expirado en request
- **WHEN** una request recibe 401 por token expirado
- **THEN** el interceptor intenta refresh y reintenta la request original

### Requirement: Estado global y data fetching
El frontend SHALL incluir TanStack Query y TanStack Form, y definir stores Zustand base (`authStore`, `cartStore`, `paymentStore`, `uiStore`).

#### Scenario: Stores base disponibles
- **WHEN** se requiere estado global
- **THEN** los stores base existen y pueden ser importados por features
