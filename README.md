# Laboratorio 4 — Computación Numérica
## Sistema frontal de junio de 2023 en el Maule

**Integrantes:** José Herrera y Manuel Soto
**Sección:** [2]
**Repositorio:** https://github.com/ch1mv21/-compunum_lab4_JHMS

---

## 1. Descripción del problema y de los datos

Entre el 22 y el 26 de junio de 2023 un sistema frontal acompañado de un río atmosférico
descargó lluvias intensas sobre la zona centro-sur de Chile. En este laboratorio aplicamos
**interpolación** (Tema 4) y **diferenciación e integración numérica** (Tema 5) a dos registros
de ese evento para:

- reconstruir un dato de lluvia perdido por falla del sensor (interpolación de Newton),
- estimar cuándo y cuánto fue el peak de la crecida del río Maule (Vandermonde y Lagrange),
- calcular la intensidad de la lluvia y la tasa de cambio del caudal (diferencias centrales),
- estimar el volumen de agua que evacuó el río (reglas de Newton-Cotes por bloques),
- calcular el volumen de agua que cayó sobre la comuna de Talca.

| Archivo | Contenido | Columnas |
|---|---|---|
| `data/lluvia_talca.csv` | Lluvia acumulada en Talca del 22 al 25 de junio de 2023, cada 3 h (33 lecturas; falta el dato de t = 48 h por falla del sensor), más dos lecturas del registro horario (t = 77 h y t = 79 h). Fuente: reanálisis ERA5, API histórica de Open-Meteo. | `t_h` [h desde el 22-jun 00:00], `P_mm` [mm], `registro` |
| `data/caudal_maule.csv` | Caudal medio diario del río Maule cerca de Constitución, del 15 de junio al 15 de julio de 2023 (31 días). Fuente: GloFAS, API de crecidas de Open-Meteo. | `fecha`, `t_dias` [días desde el 22-jun], `Q_m3s` [m³/s] |

## 2. Estructura del repositorio

```
.
├── README.md
├── informe.md                      # respuestas a todas las preguntas
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv            # Tabla 1
│   └── caudal_maule.csv            # Tabla 2
├── src/
│   ├── p1_newton.py                # Pregunta 1: interpolación de Newton
│   ├── p2_vandermonde_lagrange.py  # Pregunta 2: Vandermonde y Lagrange
│   ├── p3_derivacion.py            # Pregunta 3: diferenciación numérica
│   ├── p4_integracion.py           # Pregunta 4: Newton-Cotes por bloques
│   └── p5_volumenes.py             # Pregunta 5: volúmenes llovidos
└── results/                        # tablas y gráficos generados por los scripts
```

## 3. Cómo ejecutar

**Requisitos:** Python [completar con la salida de `python --version`] y las librerías de `requirements.txt`.

```bash
# 1. Clonar en una carpeta llamada lab4
#    (el nombre del repositorio empieza con guion y "cd -compunum..." falla en la terminal)
git clone https://github.com/ch1mv21/-compunum_lab4_JHMS.git lab4
cd lab4

# 2. Crear y activar un entorno virtual
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows (PowerShell)
source .venv/bin/activate         # Linux / macOS

# 3. Instalar dependencias
pip install -r requirements.txt
```

Cada script se ejecuta desde la carpeta raíz del repositorio:

```bash
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
```

Cada script imprime el desarrollo en la consola (con 4 decimales) y guarda sus tablas y gráficos en `results/`.

## 4. Herramientas de IA utilizadas

- Claude (Claude Opus 5.5, Anthropic): análisis del enunciado, planificación del trabajo y revisión de la estructura del repositorio.

El detalle de cada prompt está en el apartado **Prompts utilizados** de `informe.md`.
