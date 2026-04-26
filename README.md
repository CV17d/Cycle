# 🕒 CYCLE: Premium Clock System
### Precision Timekeeping & Data Structures Visualizer

**CYCLE** es una aplicación de alta gama que fusiona la ingeniería de software con el diseño de relojería de lujo. Desarrollada para la asignatura de **Estructuras de Datos (UCC 2026)**, este proyecto demuestra la implementación práctica de una **Lista Circular Doblemente Enlazada (CDLL)** para gestionar el paso del tiempo con precisión absoluta y fluidez visual.

---

## 💎 Características Principales

### 1. Estética de Lujo (Premium UI)
*   **Materiales Reales:** Elige entre acabados de **Oro de 18k**, **Acero Quirúrgico**, **Plata Esterlina** o **Fibra de Carbono** (con textura dinámica).
*   **Modos de Visualización:** Soporte completo para temas **Oscuro (Deep Night)** y **Claro (Pure Slate)**.
*   **Diseño Responsivo:** Interfaz construida con SVG dinámicos que mantienen la nitidez en cualquier resolución.

### 2. Ingeniería del Movimiento
*   **Movimiento de Cuarzo:** Movimiento tradicional de "tic-tac" segundo a segundo.
*   **Barrido Automático (Smooth):** Simulación de un movimiento mecánico de alta frecuencia (10 FPS) para un segundero fluido.
*   **Zonas Horarias:** Soporte para múltiples regiones (Bogotá, New York, Londres, Tokio, etc.) mediante sincronización con `pytz`.

### 3. Interacción Realista (The Crown Experience)
*   **Extracción de Corona:** Al "extraer la corona" desde el panel lateral, el tiempo se detiene y permite el ajuste manual.
*   **Scroll Adjustment:** Una vez extraída la corona, puedes usar la **rueda del ratón (scroll)** sobre el reloj para avanzar o retroceder la hora de forma táctil.

---

## 🛠️ Herramientas y Funciones Avanzadas

### 🔍 Explorador de Nodos (CDLL)
La joya técnica del proyecto. Permite visualizar en tiempo real cómo funciona la estructura de datos interna:
*   Muestra el nodo **Anterior (Prev)**, el **Actual (Curr)** y el **Siguiente (Next)** para Horas, Minutos y Segundos.
*   Demuestra visualmente cómo el segundo 59 apunta de regreso al 00, cerrando el ciclo infinito.

### ⏱️ Cronógrafo Profesional
Incluye un sub-dial funcional a las 6 en punto que permite medir intervalos de tiempo con precisión, manteniendo la estética de un reloj de carreras.

### 🎙️ Anuncio de Voz (Nokia Style)
*   **Botón Dedicado:** Haz que el sistema anuncie la hora actual con voz natural.
*   **Acceso Rápido:** Presiona la **Barra Espaciadora** en cualquier momento para que el reloj diga la hora en voz alta (Shortcut).

---

## 🚀 Instalación y Ejecución

### Requisitos
*   **Python 3.9+**
*   Librerías necesarias: `streamlit`, `pytz`.

### Pasos
1.  **Instalar dependencias:**
    ```bash
    pip install streamlit pytz
    ```

2.  **Correr la aplicación:**
    Si tienes problemas con el comando directo de streamlit, usa la ejecución por módulo (recomendado en Windows):
    ```bash
    python -m streamlit run app.py
    ```

---

## ⌨️ Atajos de Teclado
| Acción | Comando |
| :--- | :--- |
| **Decir la hora** | `Espacio` |
| **Ajustar Hora (Corona fuera)** | `Rueda del ratón (Scroll)` |

---

## 🎓 Créditos
**Proyecto:** Implementación de Listas Circulares Dobles  
**Institución:** Universidad Cooperativa de Colombia (UCC)  
**Año:** 2026  
**Tecnologías:** Python, Streamlit, SVG, JavaScript (Bridges).

---
*Developed with precision by Antigravity AI*
