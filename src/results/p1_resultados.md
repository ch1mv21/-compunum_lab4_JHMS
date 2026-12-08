# Pregunta 1 - Interpolación de Newton (generado por main.py)

## 1.1 Tabla de diferencias divididas hasta orden 4

Nodos S = [39, 42, 45, 51, 54] h (no equiespaciados).

| x | f[x] | orden 1 | orden 2 | orden 3 | orden 4 |
|---|---|---|---|---|---|
| 39 | 74.4000 | 0.9000 | -0.0778 | 0.0213 | -0.0024 |
| 42 | 77.1000 | 0.4333 | 0.1778 | -0.0145 |  |
| 45 | 78.4000 | 2.0333 | 0.0037 |  |  |
| 51 | 90.6000 | 2.0667 |  |  |  |
| 54 | 96.8000 |  |  |  |  |

Coeficientes progresivos f[x0..xk]: 74.4000, 0.9000, -0.0778, 0.0213, -0.0024
Coeficientes regresivos  f[xk..x4]: 96.8000, 2.0667, 0.0037, -0.0145, -0.0024

## 1.2 Elección de la fórmula y estimación de P(48)

- |t - x0| = |48 - 39| = 9 h;  |t - x4| = |48 - 54| = 6 h
- t = 48 está más cerca de x4 -> fórmula regresiva
- N(t) = 96.8000 + (2.0667)*(48-54) + (0.0037)*(48-54)*(48-51) + (-0.0145)*(48-54)*(48-51)*(48-45) + (-0.0024)*(48-54)*(48-51)*(48-45)*(48-42)
- **P(48) = 82.9100 mm**

| Fórmula | P(48) [mm] |
|---|---|
| Progresiva | 82.9100 |
| Regresiva | 82.9100 |
| Diferencia | 0.00e+00 |

Las dos fórmulas son el mismo polinomio de grado 4 (unicidad del interpolante); solo cambia el orden de los términos y el arrastre de redondeo.

## 1.3 Estimación del error con el nodo t = 57 h

- f[x0..x5] = 0.000171
- (t-x0)(t-x1)(t-x2)(t-x3)(t-x4) = (48-39)·(48-42)·(48-45)·(48-51)·(48-54) = 2916.0000
- **Error estimado = f[x0..x5]·(t-x0)···(t-x4) = 0.000171 · 2916.0000 = 0.5000 mm**

## 1.4 Error real con P(48) = 82,4 mm

- Error real = real - estimado = 82.4000 - 82.9100 = -0.5100 mm
- Error absoluto = 0.5100 mm
- Error relativo = 0.5100 / 82.4000 · 100 = 0.6189 %

| Error | Valor |
|---|---|
| Error estimado (1.3) | 0.5000 mm |
| Error real (con signo) | -0.5100 mm |
| Error real absoluto | 0.5100 mm |
| Error real relativo | 0.6189 % |

- Magnitudes: |estimado| = 0.5000 mm vs |real| = 0.5100 mm (diferencia 0.0100 mm)
- Signos: contrarios (estimado +0.5000 mm, real -0.5100 mm)

## Verificación

- NumPy (polyfit grado 4): P(48) = 82.9100 mm (diferencia con el método propio: 3.47e-11 mm)

