# 🧼 Lead Cleaner Pro

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Data Cleansing](https://img.shields.io/badge/Data_Cleansing-005571?style=for-the-badge)

Merge, clean, and standardize duplicate leads from multiple sources in seconds, eliminating manual spreadsheet overhead for real estate agents and sales teams.

## 🌍 Project Overview
Real estate agents and businesses capture leads through various channels: Facebook Ads, web forms, and in-person events. Every platform exports data using entirely different schemas, columns, and text formats. This script automates the process of ingestion, unifies unstructured data into a standardized single schema, performs intelligent deduplication based on phone numbers and emails, and outputs a production-ready Excel report with custom styling.

---

## 📐 Qué hace este script (How it Works)

*   **Ingesta Multiplataforma:** Lee archivos CSV con **columnas y formatos distintos** entre sí (Facebook, formulario web, y captura manual en ferias).
*   **Normalización de Datos:** Unifica las columnas dispares a un formato estándar (`Nombre`, `Telefono`, `Email`).
*   **Limpieza Estricta:** Estandariza nombres con mayúsculas consistentes, limpia teléfonos eliminando símbolos, espacios o prefijos redundantes, y unifica correos en minúsculas puras.
*   **Deduplicación Inteligente:** Detecta duplicados cruzando coincidencias en **teléfono o correo** de forma independiente, asegurando la captura correcta incluso si el lead no proporcionó ambos datos.
*   **Reporte Ejecutivo:** Exporta un **Excel maestro con formato profesional** utilizando `openpyxl`, con encabezados destacados, ancho de columnas autoajustado y paneles congelados para facilitar la navegación del equipo de ventas.

## 📊 Antes / Después (Before vs After)

**Antes:** 3 archivos CSV de fuentes distintas, 102 contactos en total, con formatos inconsistentes y registros repetidos entre plataformas.

![CSV desordenado antes de limpiar](screenshots/before.png)

**Después:** 1 archivo Excel unificado con 64 contactos únicos, formato uniforme y listo para ser importado en cualquier CRM o campaña de email marketing.

![Excel limpio con formato final](screenshots/after.png)

| Métrica (Metrics) | Antes (Before) | Después (After) |
| :--- | :--- | :--- |
| **Archivos** | 3 fuentes distintas | 1 archivo maestro |
| **Contactos totales** | 102 | 64 |
| **Duplicados eliminados** | — | 38 |
| **Formato de teléfono** | Múltiples formatos | 1 formato estándar |
| **Tiempo del proceso** | Horas (manual) | Segundos |

## 🚀 Cómo se usa (How to Run)

```bash
# 1. Clona el repositorio
git clone [https://github.com/tu-usuario/lead_cleaner_pro.git](https://github.com/tu-usuario/lead_cleaner_pro.git)
cd lead_cleaner_pro

# 2. Instala las dependencias
pip install -r requirements.txt

# 3. Coloca tus archivos CSV en la misma carpeta

# 4. Corre el script
python lead_cleaner_pro.py
