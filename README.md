# Lead Cleaner Pro

Une, limpia y estandariza contactos duplicados provenientes de múltiples plataformas — en segundos, no en horas.

## El problema

Los agentes inmobiliarios (y en general, cualquier negocio que capta leads por varios canales) descargan contactos de Facebook Ads, su página web y ferias/eventos. Cada plataforma exporta con columnas y formatos distintos, y muchos contactos terminan duplicados entre fuentes. Revisar esto a mano toma horas cada semana, y es fácil que se pierdan prospectos por errores de captura o formato.

## Qué hace este script

- Lee 3 archivos CSV con **columnas y formatos distintos** entre sí (Facebook, formulario web, y captura manual en feria)
- Unifica las columnas a un formato estándar (`Nombre`, `Telefono`, `Email`)
- Limpia y estandariza cada campo: nombres con formato consistente, teléfonos sin símbolos ni espacios, correos en minúsculas y sin espacios
- Elimina duplicados de forma inteligente: un contacto se considera duplicado si coincide su **teléfono o su correo** (no exige que ambos coincidan, ya que no todos los leads traen los dos datos)
- Exporta un **Excel maestro con formato profesional**: encabezados destacados, columnas con ancho ajustado, y fila de encabezado congelada para facilitar la lectura

## Antes / Después

**Antes:** 3 archivos CSV de fuentes distintas, 102 contactos en total, con teléfonos en varios formatos, nombres inconsistentes y contactos repetidos entre plataformas.

![CSV desordenado antes de limpiar](screenshots/before.png)

**Después:** 1 Excel limpio con 64 contactos únicos, formato uniforme y listo para usarse en campañas o seguimiento.

![Excel limpio con formato final](screenshots/after.png)

| Métrica | Antes | Después |e
|---|---|---|
| Archivos | 3 fuentes distintas | 1 archivo maestro |
| Contactos totales | 102 | 64 |
| Duplicados eliminados | — | 38 |
| Formato de teléfono | Múltiples formatos | 1 formato estándar |
| Tiempo del proceso | Horas (manual) | Segundos |

## Cómo se usa

```bash
# 1. Clona el repositorio
git clone https://github.com/tu-usuario/lead_cleaner_pro.git
cd lead_cleaner_pro

# 2. Instala las dependencias
pip install requirements.txt

# 3. Coloca tus archivos CSV en la misma carpeta
#    (o ajusta las rutas en el script)

# 4. Corre el script
python lead_cleaner_pro.py
```

El resultado se genera automáticamente como `Leads_Report.xlsx` en la misma carpeta, ya con formato aplicado.

## Tecnologías

- Python 3
- pandas — lectura, limpieza y unificación de datos
- openpyxl — exportación a Excel con formato profesional

## ¿Te interesa algo similar para tu negocio?

Si manejas listas de contactos, clientes o leads en Excel/CSV desde distintas fuentes y quieres automatizar la limpieza, escríbeme:

- Fiverr: [derekhernandezh]
- LinkedIn: [linkedin.com/in/derek-hernandez-8a25aa41b/]
- Email: [derekhernandezhdz@gmail.com]
