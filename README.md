# Generador de Informes por Periodo

Este script automatiza la generación de informes de calificaciones para estudiantes, a partir de bases de datos en formato Excel.  
Clasifica a los estudiantes por grado y genera un archivo Excel individual con sus asignaturas y calificaciones formateadas.

---

## 🚀 Características
- Lee datos desde archivos Excel de base de datos y nombres de estudiantes.
- Aplica correcciones a los nombres utilizando un módulo externo `corregir_nombres`.
- Convierte las calificaciones numéricas en letras (`S` o `A`) dependiendo de si superan un umbral.
- Agrupa por asignaturas según el grado escolar (1° a 11°).
- Genera informes individuales con formato y resalta celdas específicas.
- Exporta los resultados en formato Excel en la carpeta `Informes por periodo`.

---

## 📄 Notas
- El script está diseñado para integrarse con la estructura de datos del **Colegio Gimnasio Kaiporé**.

- **Impacto en tiempo de trabajo:** Antes de automatizar este proceso, lo realizaban **14 profesores** cuatro veces al año, tardando aproximadamente **1 hora cada uno** por periodo.  
  Esto representa **56 horas de trabajo anuales**, ahora reducidas a unos pocos minutos gracias a este script.
