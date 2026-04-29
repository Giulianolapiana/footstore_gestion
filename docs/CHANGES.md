# Mapa de Changes — Food Store (detalle ampliado + riesgos + endpoints/UI)

Este documento propone el mapa completo de changes para construir Food Store de principio a fin.
Criterios solicitados:
- **Más detalle por change** (backend y frontend separados)
- **Sección por change**
- **Incluye RN-** relevantes y **archivos/artefactos** esperados
- **Incluye riesgos** y **lista explícita de endpoints + componentes UI**

---

## 1) `01-setup-infraestructura`

**Funcionalidad (visión general)**
- Base técnica del monorepo, tooling y convenciones compartidas.
- Infraestructura mínima para que el resto de módulos pueda existir sin fricción.

**Historias implementadas**
- US-000, US-000a, US-000b, US-000c, US-000d, US-000e, US-068, US-074.

**Backend — alcance detallado**
- Estructura feature-first (carpetas por módulo y archivos base: `model.py`, `schemas.py`, `repository.py`, `service.py`, `router.py`).
- Configuración de FastAPI con:
  - CORS
  - Rate limiting
  - Router base `/api/v1`
  - Handler de errores global (RFC 7807)
- Configuración de PostgreSQL + SQLModel + Alembic.
- Migraciones y seed inicial (Roles, EstadoPedido, FormaPago, Admin inicial).
- Implementación de `BaseRepository[T]` y `UnitOfWork`.

**Frontend — alcance detallado**
- Estructura FSD: `app/`, `pages/`, `widgets/`, `features/`, `entities/`, `shared/`.
- Setup de Vite + React + TypeScript estricto.
- Config de Axios con interceptores (auth + refresh automático).
- Configuración de TanStack Query y TanStack Form.
- Stores base con Zustand:
  - `authStore`
  - `cartStore`
  - `paymentStore`
  - `uiStore`

**Reglas de negocio RN- relevantes**
- RN-AU10 (secrets no se commitean)
- RN-DA01 / RN-DA02 / RN-DA03 (auditoría + IDs seed + idempotencia)
- RN-DA08 (RFC 7807)

**Dependencias y por qué**
- Ninguna. Es el cimiento técnico.

**Endpoints**
- N/A (base técnica).

**Componentes/UI**
- N/A (base técnica).

**Skills a usar (si aplica)**
- `find-skills`: si aparece una necesidad no cubierta por skills actuales.
- `skill-creator`: si hay que crear una skill nueva específica del proyecto.

**Riesgos principales**
- Config de CORS/middleware inconsistente entre ambientes.
- Migraciones y seed inconsistentes con ERD v5.

**Artefactos/archivos esperados (orientativo)**
- `backend/app/main.py`, `backend/app/core/config.py`, `backend/app/core/database.py`, `backend/app/core/security.py`
- `backend/app/core/errors.py` (handler RFC 7807)
- `backend/app/core/uow.py`, `backend/app/core/repository.py`
- `backend/alembic/` + `backend/app/db/seed.py`
- `frontend/src/shared/api/axios.ts`
- `frontend/src/shared/stores/*.ts`

---

## 2) `02-auth-rbac`

**Funcionalidad (visión general)**
- Autenticación JWT, refresh tokens con rotación y control de reuso.
- RBAC completo con roles ADMIN/STOCK/PEDIDOS/CLIENT.
- Seguridad de rutas (backend + frontend) y rate limiting.

**Historias implementadas**
- US-001 a US-006, US-073, US-075, US-076, US-066, US-067.

**Backend — alcance detallado**
- Endpoints auth:
  - `POST /api/v1/auth/register`
  - `POST /api/v1/auth/login`
  - `POST /api/v1/auth/refresh`
  - `POST /api/v1/auth/logout`
- Hashing bcrypt + JWT HS256 + refresh tokens persistidos.
- Rate limiting en login/registro/creación pedido.
- Dependencias `get_current_user` + `require_role`.
- Validación de tokens revocados/reutilizados.

**Frontend — alcance detallado**
- Formularios de login/registro con validaciones.
- Guards por rol (React Router) + rutas públicas/privadas.
- Interceptor de 401 con refresh y cola de requests.
- Navegación por rol (menú adaptativo).
- Mensajes de error globales (403, 404, 429, 500).

**Reglas de negocio RN- relevantes**
- RN-AU01 a RN-AU08 (hashing, JWT, refresh, rotación, rate limit, mensajes no diferenciados)
- RN-RB01 a RN-RB10 (roles, ownership, permisos, 401/403)

**Dependencias y por qué**
- `01-setup-infraestructura`: requiere BD, base de FastAPI, middleware y stores base.

**Endpoints**
- Auth: `/api/v1/auth/register`, `/api/v1/auth/login`, `/api/v1/auth/refresh`, `/api/v1/auth/logout`

**Componentes/UI**
- `LoginPage`, `RegisterPage`, `AuthGuard`, `RoleGuard`, `RoleMenu`

**Skills a usar (si aplica)**
- `frontend-design`: diseño de formularios y pantallas de auth.
- `web-design-guidelines`: revisión de UX/accesibilidad al cerrar el change.

**Riesgos principales**
- Manejo incorrecto de refresh concurrentes (race conditions).
- Exposición accidental de mensajes de login que revelan existencia de usuario.

**Artefactos/archivos esperados (orientativo)**
- `backend/app/auth/*`
- `backend/app/refreshtokens/*`
- `backend/app/usuarios/*`
- `frontend/src/features/auth/*`
- `frontend/src/shared/guards/*`
- `frontend/src/shared/stores/authStore.ts`

---

## 3) `03-categorias-ingredientes`

**Funcionalidad (visión general)**
- CRUD de categorías jerárquicas (CTE recursivas).
- CRUD de ingredientes con flag de alérgeno.

**Historias implementadas**
- US-007 a US-014.

**Backend — alcance detallado**
- Categorías:
  - `POST /api/v1/categorias`
  - `GET /api/v1/categorias` (árbol)
  - `PUT /api/v1/categorias/{id}`
  - `DELETE /api/v1/categorias/{id}` (soft delete)
- Ingredientes:
  - `POST /api/v1/ingredientes`
  - `GET /api/v1/ingredientes`
  - `PUT /api/v1/ingredientes/{id}`
  - `DELETE /api/v1/ingredientes/{id}` (soft delete)
- Validaciones: evitar ciclos en jerarquía, nombre único, soft delete.

**Frontend — alcance detallado**
- Vistas de gestión para rol STOCK/ADMIN.
- Formulario de creación/edición con selector de categoría padre.
- Listado jerárquico para categorías y listado filtrable para ingredientes.

**Reglas de negocio RN- relevantes**
- RN-CA01 a RN-CA03 (jerarquía, ciclos, eliminación)
- RN-CA09 (soft delete)

**Dependencias y por qué**
- `02-auth-rbac`: endpoints protegidos por rol STOCK/ADMIN.

**Endpoints**
- `/api/v1/categorias` (GET/POST), `/api/v1/categorias/{id}` (PUT/DELETE)
- `/api/v1/ingredientes` (GET/POST), `/api/v1/ingredientes/{id}` (PUT/DELETE)

**Componentes/UI**
- `CategoriasPage`, `CategoriaForm`, `CategoriasTree`
- `IngredientesPage`, `IngredienteForm`, `IngredientesTable`

**Skills a usar (si aplica)**
- `frontend-design`: layouts y componentes de gestión.
- `web-design-guidelines`: revisión de accesibilidad y flujos admin.

**Riesgos principales**
- CTE recursiva mal implementada → árbol incompleto o ciclos.
- Eliminación de categoría con productos activos (RN-CA03).

**Artefactos/archivos esperados (orientativo)**
- `backend/app/categorias/*`
- `backend/app/ingredientes/*`
- `frontend/src/pages/admin/categorias/*`
- `frontend/src/pages/admin/ingredientes/*`

---

## 4) `04-catalogo-productos`

**Funcionalidad (visión general)**
- CRUD de productos, stock, disponibilidad.
- Asociación a categorías e ingredientes.
- Catálogo público con filtros (categoría, búsqueda, alérgenos).

**Historias implementadas**
- US-015 a US-023.

**Backend — alcance detallado**
- Productos:
  - `POST /api/v1/productos`
  - `GET /api/v1/productos` (público)
  - `GET /api/v1/productos/{id}` (público)
  - `PUT /api/v1/productos/{id}`
  - `PATCH /api/v1/productos/{id}/stock`
  - `DELETE /api/v1/productos/{id}` (soft delete)
- Relaciones:
  - `PUT /api/v1/productos/{id}/categorias`
  - `PUT /api/v1/productos/{id}/ingredientes`
- Filtro por alérgenos (NOT EXISTS en M2M).

**Frontend — alcance detallado**
- Catálogo público (listado + detalle) con filtros y paginación.
- Panel de stock con edición rápida y flag de disponibilidad.
- UI para asociar categorías e ingredientes.

**Reglas de negocio RN- relevantes**
- RN-CA04 a RN-CA10 (precio, stock, M2M, disponibilidad, soft delete)
- RN-DA07 (paginación)

**Dependencias y por qué**
- `03-categorias-ingredientes`: productos requieren categorías e ingredientes existentes.

**Endpoints**
- `/api/v1/productos` (GET/POST)
- `/api/v1/productos/{id}` (GET/PUT/DELETE)
- `/api/v1/productos/{id}/stock` (PATCH)
- `/api/v1/productos/{id}/categorias` (PUT)
- `/api/v1/productos/{id}/ingredientes` (PUT)

**Componentes/UI**
- `CatalogoPage`, `ProductList`, `ProductCard`, `ProductDetail`
- `ProductosAdminPage`, `ProductoForm`, `StockEditor`

**Skills a usar (si aplica)**
- `frontend-design`: diseño del catálogo público y panel admin.
- `vercel-react-best-practices`: performance en listados, filtros y paginación.
- `web-design-guidelines`: revisión UX del catálogo y filtros.

**Riesgos principales**
- Stock negativo por falta de actualización atómica.
- Filtros de alérgenos mal optimizados (performance).

**Artefactos/archivos esperados (orientativo)**
- `backend/app/productos/*`
- `frontend/src/pages/catalogo/*`
- `frontend/src/entities/producto/*`

---

## 5) `05-perfil-direcciones`

**Funcionalidad (visión general)**
- Perfil del cliente (ver/editar, cambio de contraseña).
- CRUD de direcciones con dirección predeterminada.

**Historias implementadas**
- US-061, US-062, US-063, US-024 a US-028.

**Backend — alcance detallado**
- Perfil:
  - `GET /api/v1/perfil`
  - `PUT /api/v1/perfil`
  - `PUT /api/v1/perfil/password`
- Direcciones:
  - `POST /api/v1/direcciones`
  - `GET /api/v1/direcciones`
  - `PUT /api/v1/direcciones/{id}`
  - `DELETE /api/v1/direcciones/{id}`
  - `PATCH /api/v1/direcciones/{id}/predeterminada`
- Ownership validado por userId del JWT.

**Frontend — alcance detallado**
- Página de perfil con edición parcial.
- CRUD de direcciones (form + listado).
- Selector de dirección predeterminada.

**Reglas de negocio RN- relevantes**
- RN-RB05 (ownership)
- RN-DI01 a RN-DI03 (predeterminada y ownership)
- RN-AU01 (hashing contraseñas)

**Dependencias y por qué**
- `02-auth-rbac`: requiere usuario autenticado y roles.

**Endpoints**
- `/api/v1/perfil` (GET/PUT)
- `/api/v1/perfil/password` (PUT)
- `/api/v1/direcciones` (GET/POST)
- `/api/v1/direcciones/{id}` (PUT/DELETE)
- `/api/v1/direcciones/{id}/predeterminada` (PATCH)

**Componentes/UI**
- `PerfilPage`, `PerfilForm`, `PasswordChangeForm`
- `DireccionesPage`, `DireccionForm`, `DireccionesList`

**Skills a usar (si aplica)**
- `frontend-design`: formularios de perfil/direcciones.
- `web-design-guidelines`: revisión de accesibilidad en formularios.

**Riesgos principales**
- Inconsistencia de dirección predeterminada (más de una marcada).
- Cambios de contraseña sin invalidar refresh tokens.

**Artefactos/archivos esperados (orientativo)**
- `backend/app/direcciones/*`
- `backend/app/usuarios/service.py` (perfil)
- `frontend/src/pages/perfil/*`
- `frontend/src/pages/direcciones/*`

---

## 6) `06-carrito-compras`

**Funcionalidad (visión general)**
- Carrito 100% client-side con Zustand.
- Personalización de ingredientes (exclusiones).
- Validaciones pre-checkout (stock y cambios de precio).

**Historias implementadas**
- US-029 a US-034, US-069, US-070.

**Backend — alcance detallado**
- Endpoint de validación pre-checkout (opcional):
  - `POST /api/v1/pedidos/validar`
- Comparación de stock y precios actuales.

**Frontend — alcance detallado**
- Store `cartStore` (persistencia en localStorage).
- UI de carrito con exclusiones, subtotal y total.
- Validación pre-checkout y mensajes de cambios de precio/stock.

**Reglas de negocio RN- relevantes**
- RN-CR01 a RN-CR05 (carrito client-side y personalización)
- RN-PE04 (validación de stock dentro de transacción, pero pre-checkout alerta)

**Dependencias y por qué**
- `04-catalogo-productos`: se necesitan productos publicados.

**Endpoints**
- `/api/v1/pedidos/validar` (POST, opcional)

**Componentes/UI**
- `CartPage`, `CartSummary`, `CartItem`, `IngredientsExclusionSelector`

**Skills a usar (si aplica)**
- `frontend-design`: UI de carrito y exclusiones.
- `vercel-react-best-practices`: performance en render de items.

**Riesgos principales**
- Desincronización entre carrito local y stock real.
- Errores en exclusiones de ingredientes (IDs inválidos).

**Artefactos/archivos esperados (orientativo)**
- `frontend/src/shared/stores/cartStore.ts`
- `frontend/src/features/carrito/*`
- `frontend/src/pages/carrito/*`

---

## 7) `07-creacion-pedidos`

**Funcionalidad (visión general)**
- Creación de pedidos con snapshots (precio + dirección).
- Operación atómica (UoW) con validación de stock.

**Historias implementadas**
- US-035 a US-038.

**Backend — alcance detallado**
- Endpoint:
  - `POST /api/v1/pedidos`
- Lógica de servicio:
  - Validar productos disponibles + stock (SELECT FOR UPDATE)
  - Crear snapshots de precio y dirección
  - Insertar Pedido + DetallePedido + HistorialEstadoPedido (PENDIENTE)
- Cálculo de totales + costo de envío.

**Frontend — alcance detallado**
- Flujo “confirmar pedido” desde el carrito.
- Limpieza del carrito tras confirmación exitosa.

**Reglas de negocio RN- relevantes**
- RN-PE01 a RN-PE08 (atómico, snapshots, stock, total)
- RN-DA06 (inmutabilidad por snapshot)

**Dependencias y por qué**
- `06-carrito-compras`: toma los items del carrito.
- `05-perfil-direcciones`: requiere dirección válida.

**Endpoints**
- `/api/v1/pedidos` (POST)

**Componentes/UI**
- `CheckoutPage`, `OrderReview`, `OrderSubmitButton`

**Skills a usar (si aplica)**
- `frontend-design`: UI de checkout y confirmación.
- `web-design-guidelines`: revisión UX del flujo de confirmación.

**Riesgos principales**
- Deadlocks si el bloqueo de stock no está bien secuenciado.
- Cálculos de totales inconsistentes (precio snapshot vs actual).

**Artefactos/archivos esperados (orientativo)**
- `backend/app/pedidos/*`
- `frontend/src/features/checkout/*`
- `frontend/src/pages/checkout/*`

---

## 8) `08-pagos-mercadopago`

**Funcionalidad (visión general)**
- Integración MercadoPago (Orders API) + idempotencia + webhooks.
- Reintento de pago si el primer intento es rechazado.

**Historias implementadas**
- US-045 a US-048, US-072.

**Backend — alcance detallado**
- Endpoints:
  - `POST /api/v1/pagos/crear` (crear orden)
  - `POST /api/v1/pagos/webhook` (IPN)
  - `GET /api/v1/pedidos/{id}/pago`
- Lógica:
  - Tokenización en frontend (SDK MP)
  - Idempotency key persistida
  - Verificación activa del estado via API MP
  - Webhook responde 200 rápido (procesamiento async)

**Frontend — alcance detallado**
- UI de pago embebido o redirect a MercadoPago.
- Página de retorno (success/failure/pending).
- Feedback al usuario y opción de reintento.

**Reglas de negocio RN- relevantes**
- RN-PA01 a RN-PA09 (tokenización, idempotencia, webhook, estado)
- RN-AU09 (PCI SAQ-A)

**Dependencias y por qué**
- `07-creacion-pedidos`: se paga un pedido ya creado en PENDIENTE.

**Endpoints**
- `/api/v1/pagos/crear` (POST)
- `/api/v1/pagos/webhook` (POST)
- `/api/v1/pedidos/{id}/pago` (GET)

**Componentes/UI**
- `PagoPage`, `PaymentWidget`, `PagoRetornoPage`, `RetryPaymentButton`

**Skills a usar (si aplica)**
- `frontend-design`: diseño del flujo de pago y retorno.
- `web-design-guidelines`: revisión UX en estados success/failure/pending.

**Riesgos principales**
- Webhook duplicado (idempotencia mal aplicada).
- Desincronización de estado entre MP y BD local.

**Artefactos/archivos esperados (orientativo)**
- `backend/app/pagos/*`
- `frontend/src/features/pagos/*`
- `frontend/src/pages/pagos/retorno/*`

---

## 9) `09-maquina-estados-fsm`

**Funcionalidad (visión general)**
- FSM completa de pedidos (transiciones válidas + auditoría append-only).
- Cancelaciones con devolución de stock si corresponde.

**Historias implementadas**
- US-039 a US-044.

**Backend — alcance detallado**
- Endpoint de transición:
  - `PATCH /api/v1/pedidos/{id}/estado`
- Validación de transiciones contra mapa FSM.
- Registro en `HistorialEstadoPedido` (append-only).
- Lógica de decremento/restauración de stock según transición.

**Frontend — alcance detallado**
- UI de gestión de estado (solo rol PEDIDOS/ADMIN).
- Confirmaciones de acción y motivo obligatorio en cancelación.

**Reglas de negocio RN- relevantes**
- RN-FS01 a RN-FS09 (FSM, transiciones, auditoría)
- RN-RB08 (cancelación restringida)

**Dependencias y por qué**
- `08-pagos-mercadopago`: la transición PENDIENTE→CONFIRMADO se dispara desde el pago aprobado.

**Endpoints**
- `/api/v1/pedidos/{id}/estado` (PATCH)

**Componentes/UI**
- `PedidoEstadoStepper`, `PedidoCancelarModal`, `PedidoAvanzarButton`

**Skills a usar (si aplica)**
- `frontend-design`: UI de gestión de estados y modales.
- `web-design-guidelines`: revisión de claridad en confirmaciones.

**Riesgos principales**
- Transiciones inválidas no bloqueadas correctamente.
- Stock no restaurado en cancelaciones específicas.

**Artefactos/archivos esperados (orientativo)**
- `backend/app/pedidos/service.py` (FSM)
- `backend/app/pedidos/history_repository.py`
- `frontend/src/features/pedidos/acciones/*`

---

## 10) `10-visualizacion-gestion-pedidos`

**Funcionalidad (visión general)**
- Cliente: ver su historial y detalle de pedidos.
- Gestor/Admin: panel con filtros y detalle completo.
- Confirmación visual de pedido creado.

**Historias implementadas**
- US-049 a US-052, US-071.

**Backend — alcance detallado**
- Endpoints:
  - `GET /api/v1/pedidos` (cliente)
  - `GET /api/v1/pedidos/{id}` (cliente)
  - `GET /api/v1/admin/pedidos` (gestor/admin)
  - `GET /api/v1/admin/pedidos/{id}`
- Filtros por estado/fecha + paginación.

**Frontend — alcance detallado**
- Página “Mis pedidos” + detalle.
- Panel de gestión con filtros y búsqueda.
- Vista de confirmación post-creación.

**Reglas de negocio RN- relevantes**
- RN-RB05 (ownership)
- RN-DA07 (paginación)

**Dependencias y por qué**
- `09-maquina-estados-fsm`: se necesita flujo de estados y auditoría completa para mostrar.

**Endpoints**
- `/api/v1/pedidos` (GET)
- `/api/v1/pedidos/{id}` (GET)
- `/api/v1/admin/pedidos` (GET)
- `/api/v1/admin/pedidos/{id}` (GET)

**Componentes/UI**
- `MisPedidosPage`, `PedidoCard`, `PedidoDetailPage`
- `PedidosAdminPage`, `PedidosFilters`, `PedidoDetailAdmin`

**Skills a usar (si aplica)**
- `frontend-design`: diseño de listados y detalle.
- `vercel-react-best-practices`: optimización de listados/paginación.

**Riesgos principales**
- Filtros y paginación inconsistentes entre cliente y admin.
- Exposición de datos de otros usuarios (fallo de ownership).

**Artefactos/archivos esperados (orientativo)**
- `backend/app/pedidos/router.py`
- `frontend/src/pages/pedidos/*`
- `frontend/src/pages/admin/pedidos/*`

---

## 11) `11-panel-admin-metricas`

**Funcionalidad (visión general)**
- Administración completa: usuarios, catálogo y pedidos.
- Dashboard con métricas y charts.
- Configuración general del sistema.

**Historias implementadas**
- US-053 a US-060, US-064, US-065.

**Backend — alcance detallado**
- Endpoints de usuarios:
  - `GET /api/v1/admin/usuarios`
  - `PUT /api/v1/admin/usuarios/{id}`
  - `PATCH /api/v1/admin/usuarios/{id}/estado`
- Endpoints de métricas:
  - `GET /api/v1/admin/metricas/resumen`
  - `GET /api/v1/admin/metricas/ventas`
  - `GET /api/v1/admin/metricas/productos-top`
  - `GET /api/v1/admin/metricas/pedidos-por-estado`
- Endpoints de configuración:
  - `GET /api/v1/admin/configuracion`
  - `PUT /api/v1/admin/configuracion`

**Frontend — alcance detallado**
- Panel admin (usuarios, roles, activación/desactivación).
- Dashboard con Recharts (línea, barras, torta).
- Configuración general (formularios key-value).

**Reglas de negocio RN- relevantes**
- RN-RB03 / RN-RB04 (roles admin)
- RN-DA07 (paginación)

**Dependencias y por qué**
- `10-visualizacion-gestion-pedidos`: requiere datos de pedidos/usuarios para métricas.

**Endpoints**
- `/api/v1/admin/usuarios` (GET)
- `/api/v1/admin/usuarios/{id}` (PUT)
- `/api/v1/admin/usuarios/{id}/estado` (PATCH)
- `/api/v1/admin/metricas/resumen` (GET)
- `/api/v1/admin/metricas/ventas` (GET)
- `/api/v1/admin/metricas/productos-top` (GET)
- `/api/v1/admin/metricas/pedidos-por-estado` (GET)
- `/api/v1/admin/configuracion` (GET/PUT)

**Componentes/UI**
- `AdminUsuariosPage`, `AdminUserForm`, `UserStatusToggle`
- `AdminMetricasPage`, `VentasChart`, `TopProductosChart`, `PedidosEstadoChart`
- `AdminConfiguracionPage`, `ConfiguracionForm`

**Skills a usar (si aplica)**
- `frontend-design`: dashboard y formularios de admin.
- `vercel-react-best-practices`: performance en charts y tablas.
- `web-design-guidelines`: revisión UX del panel admin.

**Riesgos principales**
- Queries de métricas pesadas sin índices adecuados.
- Cambios de rol sin invalidar tokens actuales.

**Artefactos/archivos esperados (orientativo)**
- `backend/app/admin/*`
- `frontend/src/pages/admin/usuarios/*`
- `frontend/src/pages/admin/metricas/*`
- `frontend/src/pages/admin/configuracion/*`
