# Contexto y Recursos del Proyecto (context.md)

Este archivo define la arquitectura técnica, el stack tecnológico predeterminado y los entornos de ejecución para los proyectos basados en el esqueleto **Gama Specs**.

---

## 🏗️ Stack Tecnológico Predeterminado

### Backend
- **Lenguaje:** PHP 8.4 (Versión por defecto; adaptable según requerimientos del proyecto).
- **Enfoque:** PHP Vanilla (POO / Estructurado), preparado para migración a framework propio futuro. Sin librerías de terceros a menos que se autorice explícitamente.
- **Servidor Web:** Linux (Ubuntu/Debian) con Apache (`mod_rewrite` habilitado para ruteo).

### Base de Datos
- **Motor:** MySQL (Última versión) / MariaDB (Última versión).
- **Cotejamiento:** `utf8mb4_unicode_ci`.
- **Ejecución Local:** En PC de desarrollo (sin PHP local), las pruebas/scripts MySQL por consola se ejecutan mediante **Python**.

### Frontend
- **Tecnologías Base:** HTML5, CSS3 y JavaScript Vanilla.
- **Framework CSS:** Bootstrap (Por defecto), con flexibilidad para trabajar sin framework CSS o con soluciones más compactas (preparado para integrar biblioteca CSS propia futura).

---

## 🔐 Entornos y Accesos de Desarrollo

### 1. Estación de Trabajo Local (PC de Desarrollo)
- Entorno de edición y control de versiones (VS Code / Antigravity).
- **Nota:** No posee ejecutable local de PHP. Scripts auxiliares por terminal se corren en Python.

### 2. Servidor de Desarrollo en la Nube (Linux + Apache)
- Servidor Linux con pila LAMP donde se despliegan y prueban las ramas de desarrollo.
- **Acceso Web:** Publicado bajo dominio de desarrollo en subcarpetas: `https://gamalabs.net/[nombre-proyecto]/`
- **Testing & Validación de IA:**
  - Pruebas visuales/UI: Vía subagentes de navegador web / Browser.
  - Comandos y logs del servidor: Vía acceso SSH (si está configurado en el proyecto).

### 3. Entorno de Producción
- **Servidor de Producción:** `TBD (Completar según el proyecto clonado)`
- **URL de Producción:** `TBD`

---

## 📐 Arquitectura del Sistema
*(Completar con la estructura de carpetas o capas del proyecto específico).*

```
/ (Raíz del proyecto)
├── index.php                  # Punto de entrada / Router
├── public/                    # CSS, JS, imágenes y assets
│   ├── css/
│   └── js/
├── src/                       # Clases, controladores y servicios PHP Vanilla
└── .agents/                   # Especificaciones e instrucciones de IA
```
