# Prácticas universitarias — Grado en Ciencia de Datos (UV)

Repositorio con cuatro prácticas representativas del Grado en Ciencia de Datos de la Universitat de València. Cada carpeta es un ejercicio autónomo que muestra capacidades técnicas reales: visualización interactiva, computación paralela, procesado de imagen y análisis de tráfico de red.

## Índice

| Carpeta | Práctica | Stack | Qué demuestra |
|---------|----------|-------|---------------|
| [`dash/`](dash/) | Dashboard climático interactivo | Python, Dash, Plotly, Pandas | Visualización reactiva, filtros dinámicos y manejo de series temporales. |
| [`paralela/`](paralela/) | Programación paralela y distribuida | Python, threading, multiprocessing, MPI | Concurrencia, sincronización, reparto desigual de carga y paso de mensajes. |
| [`imagen/`](imagen/) | Procesado de imagen — coche autónomo | Python, scikit-image, NumPy, matplotlib, EasyOCR | Segmentación, morfología, transformadas de Hough, watershed y detección con YOLO. |
| [`redes/`](redes/) | Intrusion Detection System (IDS) con Suricata | Suricata, logs de red | Interpretación de alertas de seguridad, anonimización de tráfico y análisis forense básico. |

## Cómo ejecutar cada práctica

### Requisitos generales

- Python 3.10 o superior.
- `pip` actualizado.
- Entorno virtual recomendado.

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# .venv\Scripts\activate   # Windows
```

### `dash/` — Dashboard climático

```bash
cd dash
pip install -r requirements.txt
python app.py
```

Abre el navegador en `http://127.0.0.1:8050`. Los datos (`VMB_weather.csv`) son públicos y provienen de NOAA.

### `paralela/` — Programación paralela

```bash
cd paralela
pip install -r requirements.txt
```

Ejemplos de threading y multiprocessing:

```bash
python threading/barber.py
python multiprocessing/pool_map.py
```

Ejemplos de MPI (requieren una implementación de MPI instalada en el sistema, como Open MPI):

```bash
mpiexec -n 4 python mpi/ej_scatterv_gatherv.py
mpiexec -n 4 python mpi/simulacro_completo_A_mpi.py
```

### `imagen/` — Procesado de imagen

```bash
cd imagen
pip install -r requirements.txt  # si existe
jupyter notebook notebook.ipynb
```

> Las imágenes originales no se incluyen en el repositorio por tamaño. El notebook conserva todo el código, las explicaciones y los resultados esperados. Para reproducirlo completamente, crea una carpeta `imagenes/` con los archivos de entrada referenciados en el notebook.

### `redes/` — IDS con Suricata

Esta práctica no requiere ejecución. Los artefactos principales son:

- `fast.log`: alertas de tráfico sospechoso con direcciones IP anonimizadas (`XXX.XXX.XXX.XXX`).
- `suricata.log`: log de ejecución de Suricata 7.0.3.
- `pr7-IDS.pdf`: guía de la práctica.

```bash
cd redes
# Inspecciona los logs directamente
cat fast.log
```

## Notas

- Cada práctica incluye su propio `requirements.txt` o indica sus dependencias en el código.
- Los datos personales y las direcciones IP han sido anonimizados donde era necesario.
- Este repositorio es de referencia académica y profesional.

## Sobre mí

Soy Sergi Albuixech, estudiante de Ciencia de Datos y diseñador de sistemas de automatización. Puedes ver mi trayectoria completa en [ssergi88.github.io](https://ssergi88.github.io).
