# 🛒 FootStore — Gestión Integral

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg?style=for-the-badge)
![Tech Stack](https://img.shields.io/badge/stack-FastAPI%20%7C%20React%20%7C%20PostgreSQL-green.svg?style=for-the-badge)
![Architecture](https://img.shields.io/badge/architecture-Hexagonal%20%2F%20Layered-orange.svg?style=for-the-badge)

Sistema de e-commerce de productos alimenticios desarrollado bajo los más altos estándares de ingeniería, utilizando **Spec-Driven Development (SDD)** y una arquitectura robusta.

---

## 🏛️ Gentleman Architecture & Philosophy

Este proyecto no es solo código; es **ingeniería**. Se aplicaron principios de:
- **Clean Architecture**: Separación clara de responsabilidades.
- **SOLID & Design Patterns**: Código mantenible, testeable y escalable.
- **Spec-Driven Development**: El diseño y la especificación preceden a la implementación (Fuente de verdad en `docs/` y `openspec/`).

---

## 📄 Documentación del Sistema

Antes de tocar una sola línea de código, es obligatorio entender el dominio. La "Biblia" del proyecto vive en `docs/`:

| Archivo | Propósito |
| :--- | :--- |
| [📜 Descripción](docs/Descripcion.txt) | Visión, actores y stack. |
| [🏗️ Integrador](docs/Integrador.txt) | Capas, ERD, API y Patrones. |
| [📝 Historias de Usuario](docs/Historias_de_usuario.txt) | De US-000 a US-076 (Reglas de Negocio). |

---

## 🛠️ Stack Tecnológico

### 🚀 Backend
- **Framework**: FastAPI (Python 3.11+)
- **ORM / DB**: SQLModel (SQLAlchemy + Pydantic) / PostgreSQL
- **Migraciones**: Alembic
- **Seguridad**: JWT, bcrypt, RBAC
- **Pagos**: MercadoPago SDK

### 🎨 Frontend
- **Framework**: React + Vite (TypeScript)
- **State Management**: Zustand
- **Data Fetching**: TanStack Query (React Query)
- **Styling**: Tailwind CSS
- **Forms**: TanStack Form

---

## ⚙️ Setup del Entorno

### 1. Requisitos Previos
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+

### 2. Clonar el repositorio
```bash
git clone https://github.com/Giulianolapiana/footstore_gestion.git
cd footstore_gestion
```

### 3. Backend (Configuración)
```bash
cd backend
cp .env.example .env
# Configura tu DATABASE_URL y SECRET_KEY en .env

python -m venv .venv
source .venv/bin/activate  # O .venv\Scripts\activate en Windows

pip install -r requirements.txt
alembic upgrade head
python -m app.db.seed
uvicorn app.main:app --reload
```

### 4. Frontend (Configuración)
```bash
cd frontend
cp .env.example .env
# VITE_API_URL=http://localhost:8000

npm install
npm run dev
```

---

## 🔄 Flujo de Desarrollo (SDD)

Utilizamos un flujo de trabajo basado en especificaciones:
1. `explore`: Análisis de impacto.
2. `propose`: Diseño técnico y desglose de tareas.
3. `apply`: Implementación atómica.
4. `archive`: Cierre y actualización de la base de conocimiento.

---

## 🤝 Convenciones de Commits

Seguimos **Conventional Commits**:
- `feat(scope)`: Nueva funcionalidad.
- `fix(scope)`: Corrección de error.
- `docs(scope)`: Cambios en documentación.
- `refactor(scope)`: Mejora de código sin cambiar funcionalidad.

---

> "Code is like humor. When you have to explain it, it’s bad." — *Keep it clean, keep it professional.*
