# Prácticas universitarias — Grado en Ciencia de Datos (UV)

Repositorio unificado con cuatro prácticas representativas del Grado en Ciencia de Datos de la Universitat de València.

## Índice

| Carpeta | Práctica | Stack |
|---------|----------|-------|
| `dash/` | Dashboard climático interactivo | Python, Dash, Plotly, Pandas |
| `paralela/` | Programación paralela y distribuida | Python, threading, multiprocessing, MPI |
| `imagen/` | Procesamiento de imagen — coche autónomo | Python, scikit-image, NumPy, matplotlib, easyocr |
| `redes/` | Intrusion Detection System (IDS) con Suricata | Suricata, logs de red |

## dash/ — Dashboard climático

Visualización interactiva de series climáticas históricas (1980-2019) de Valencia, Madrid y Barcelona. Incluye filtros por ciudad, variable y rango de años, con gráficos de líneas, boxplots mensuales y agregados de precipitación.

```bash
cd dash
pip install -r requirements.txt
python app.py
```

Datos públicos de NOAA.

## paralela/ — Programación paralela y distribuida

Ejercicios de concurrencia y computación distribuida organizados en tres paradigmas:

- `threading/`: barbero dormilón, lectores-escritores, pool de hilos, barrera.
- `multiprocessing/`: Pool.map, productor-consumidor con Queue, Value compartido con Lock.
- `mpi/`: Scatterv/Gatherv, Reduce/Allreduce, punto-a-punto a colectiva y simulacros completos.

```bash
cd paralela
pip install -r requirements.txt
python threading/barber.py
mpiexec -n 4 python mpi/ej_scatterv_gatherv.py
```

## imagen/ — Procesamiento de imagen

Notebook de validación de software para un vehículo autónomo: lectura de matrículas, detección de carriles, semáforos, documentos con viñeteo, conteo de peatones y mapeo del entorno con YOLO.

> Los datos de imagen originales se cargan desde un directorio `imagenes/` que no se incluye en el repositorio por tamaño. El notebook conserva todo el código y las explicaciones.

## redes/ — Sistema de detección de intrusiones (IDS)

Logs de una práctica con Suricata 7.0.3. El archivo `fast.log` contiene alertas de tráfico sospechoso y ha sido anonimizado: las direcciones IP originales se sustituyen por `XXX.XXX.XXX.XXX`.

```bash
cd redes
# fast.log y suricata.log son los artefactos principales
```

## Notas

- Cada práctica incluye su propio `requirements.txt` o dependencias indicadas.
- Los datos personales y direcciones IP han sido anonimizados donde era necesario.
- Este repositorio es de referencia académica y profesional.
