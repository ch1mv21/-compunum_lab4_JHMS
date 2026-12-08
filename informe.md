# Informe — Laboratorio 4 de Computación Numérica
## Sistema frontal de junio de 2023 en el Maule

| Integrante | RUT | Sección |
|---|---|---|
| José Herrera | 21.360.734-0 | 2 |
| Manuel Soto | 21.654.142-1 | 2 |

**Repositorio:** https://github.com/ch1mv21/computacionnumerica_lab4_JHMS

> **Convenciones:** todos los resultados usan 4 decimales y llevan unidades (mm, h, m³/s, m³).
> Los valores de este informe salen de los scripts de `src/`; las tablas completas quedan en `results/`.

---

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

Script: `src/p1_newton.py` · Resultados completos: `results/p1_resultados.md`

### 1.1 Tabla de diferencias divididas hasta orden 4

**Fórmula** (los nodos no son equiespaciados, por eso se divide por la distancia real entre nodos):

$$f[x_i, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]}{x_{i+k} - x_i}$$

**Reemplazo de valores y resultado:**

- Nodos S = [39, 42, 45, 51, 54] h (no equiespaciados).

| x | f[x] | orden 1 | orden 2 | orden 3 | orden 4 |
|---|---|---|---|---|---|
| 39 | 74.4000 | 0.9000 | -0.0778 | 0.0213 | -0.0024 |
| 42 | 77.1000 | 0.4333 | 0.1778 | -0.0145 |  |
| 45 | 78.4000 | 2.0333 | 0.0037 |  |  |
| 51 | 90.6000 | 2.0667 |  |  |  |
| 54 | 96.8000 |  |  |  |  |

- Coeficientes progresivos f[x0..xk]: 74.4000, 0.9000, -0.0778, 0.0213, -0.0024
- Coeficientes regresivos  f[xk..x4]: 96.8000, 2.0667, 0.0037, -0.0145, -0.0024

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Cómo cambia el tamaño de las diferencias al subir de orden? ¿Qué dice eso de la curvatura de P(t) entre t = 39 y t = 54? -->

### 1.2 Elección de la fórmula y estimación de P(48)

**Fórmula** (regresiva, partiendo desde x₄ = 54):

$$N(t) = f[x_4] + f[x_3,x_4](t-x_4) + f[x_2,x_3,x_4](t-x_4)(t-x_3) + \dots + f[x_0,\dots,x_4](t-x_4)(t-x_3)(t-x_2)(t-x_1)$$

**Reemplazo de valores y resultado:**

- |t - x0| = |48 - 39| = 9 h;  |t - x4| = |48 - 54| = 6 h
- t = 48 está más cerca de x4 -> fórmula regresiva
- N(t) = 96.8000 + (2.0667)*(48-54) + (0.0037)*(48-54)*(48-51) + (-0.0145)*(48-54)*(48-51)*(48-45) + (-0.0024)*(48-54)*(48-51)*(48-45)*(48-42)
- **P(48) = 82.9100 mm**

| Fórmula | P(48) [mm] |
|---|---|
| Progresiva | 82.9100 |
| Regresiva | 82.9100 |
| Diferencia | 0.00e+00 |

- Las dos fórmulas son el mismo polinomio de grado 4 (unicidad del interpolante); solo cambia el orden de los términos y el arrastre de redondeo.

**¿Cambiaría el resultado con la otra fórmula?** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Por qué las dos fórmulas dan exactamente el mismo valor? Piensen en la unicidad del polinomio interpolante. -->

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Es razonable 82,9100 mm si P(45) = 78,4 mm y P(51) = 90,6 mm? -->

### 1.3 Estimación del error con el nodo t = 57 h

**Fórmula:**

$$E(48) \approx f[x_0, \dots, x_5]\,(48-x_0)(48-x_1)(48-x_2)(48-x_3)(48-x_4)$$

**Reemplazo de valores y resultado:**

- f[x0..x5] = 0.000171
- (t-x0)(t-x1)(t-x2)(t-x3)(t-x4) = (48-39)·(48-42)·(48-45)·(48-51)·(48-54) = 2916.0000
- **Error estimado = f[x0..x5]·(t-x0)···(t-x4) = 0.000171 · 2916.0000 = 0.5000 mm**

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): Según esta estimación, ¿el valor real de P(48) debería ser mayor o menor que 82,9100 mm, y por cuánto? -->

### 1.4 Error real con P(48) = 82,4 mm

**Fórmulas:**

$$e = P_{\text{real}} - P_{\text{estimado}}, \qquad |e|, \qquad e_{\text{rel}} = \frac{|e|}{P_{\text{real}}} \cdot 100$$

**Reemplazo de valores y resultado:**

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

**Comparación en magnitud y signo:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Coinciden las magnitudes? ¿Y los signos? ¿Qué significa que la estimación del error haya acertado el tamaño pero no la dirección? -->

**Hipótesis de la fórmula del error que no se cumple con datos de lluvia:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): La fórmula del error supone algo sobre la derivada de orden 5 de P(t) en el intervalo. ¿Se cumple eso con una lluvia que cae en chubascos? ¿Y con datos que vienen de un modelo (ERA5)? -->

---

## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

Script: `src/p2_vandermonde_lagrange.py` · Resultados completos: `results/p2_resultados.md`

### 2.1 Sistema AX = B con la matriz de Vandermonde

**Planteamiento:** cada fila de A es $[t^3,\ t^2,\ t,\ 1]$ evaluada en un nodo, y B contiene los caudales Q(t).

**Solución y polinomio resultante:**

- P₃(t) = a₃t³ + a₂t² + a₁t + a₀

| Fila | A (t³, t², t, 1) | B = Q(t) [m³/s] |
|---|---|---|
| t = 0 | 0, 0, 0, 1 | 1072.99 |
| t = 1 | 1, 1, 1, 1 | 3442.50 |
| t = 2 | 8, 4, 2, 1 | 5481.77 |
| t = 3 | 27, 9, 3, 1 | 5210.95 |

- a3 = -329.9750
- a2 = 824.8050
- a1 = 1874.6800
- a0 = 1072.9900
- **P₃(t) = -329.9750 t^3 + 824.8050 t^2 + 1874.6800 t + 1072.9900**
- Residuo máx |AX - B| = 9.09e-13

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Qué indica el residuo |AX − B| sobre la solución? ¿Por qué un polinomio de grado 3 necesita exactamente 4 nodos? -->

### 2.2 Forma de Lagrange y verificación en t = 2,5

**Fórmula:**

$$P_3(t) = \sum_{i=0}^{3} Q(t_i)\,L_i(t), \qquad L_i(t) = \prod_{j \neq i} \frac{t - t_j}{t_i - t_j}$$

**Reemplazo de valores y resultado:**

- P₃(t) = 1072.9900*(t-1)(t-2)(t-3)/(-6) + 3442.5000*(t-0)(t-2)(t-3)/(2) + 5481.7700*(t-0)(t-1)(t-3)/(-2) + 5210.9500*(t-0)(t-1)(t-2)/(6)

| Forma | P₃(2,5) [m³/s] |
|---|---|
| Vandermonde | 5758.8619 |
| Lagrange | 5758.8619 |
| Diferencia | 1.82e-12 |

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Por qué dos métodos distintos (Vandermonde y Lagrange) dan el mismo valor en t = 2,5? -->

### 2.3 Peak de la crecida con P₃(t)

**Derivada y condición de máximo:**

$$P_3'(t) = 3a_3t^2 + 2a_2t + a_1 = 0, \qquad P_3''(t^*) < 0$$

**Reemplazo de valores y resultado:**

- P₃′(t) = -989.9250 t^2 + 1649.6100 t + 1874.6800
- Raíces de P₃′(t) = 0 y su clasificación (P₃″ < 0 -> máximo):

| t [días] | P₃(t) [m³/s] | P₃″(t) | Tipo | ¿Dentro de [0, 3]? |
|---|---|---|---|---|
| -0.7755 | 269.1093 | 3185.0249 | minimo | no |
| 2.4419 | 5764.2986 | -3185.0249 | maximo | sí |

- Se elige la raíz que es máximo y cae dentro del intervalo de datos: **t\* = 2.4419 días**
- **Caudal máximo P₃(t\*) = 5764.2986 m³/s**
- Fecha y hora aproximada (t = 0 es el 22-jun 00:00 GMT): **24-06-2023 10:36**

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Por qué se descarta la otra raíz? ¿Qué día y a qué hora fue el peak? Recuerden que la fuente entrega la hora en GMT: ¿qué hora era en Chile (UTC−4)? -->

### 2.4 Comparación con el polinomio de grado 2 por S = {1, 2, 3}

**Fórmula:**

$$P_2(t) = at^2 + bt + c, \qquad P_2'(t) = 2at + b = 0 \;\Rightarrow\; t^* = -\frac{b}{2a}$$

**Resultado:**

- P₂(t) = -1155.0450 t^2 + 5504.4050 t - 906.8600
- P₂′(t) = -2310.0900 t + 5504.4050

| Polinomio | Nodos | t* [días] | Caudal máximo [m³/s] | Fecha y hora | ¿Interpolación o extrapolación? |
|---|---|---|---|---|---|
| Grado 3 | {0, 1, 2, 3} | 2.4419 | 5764.2986 | 24-06-2023 10:36 | interpolacion |
| Grado 2 | {1, 2, 3} | 2.3828 | 5650.9958 | 24-06-2023 09:11 | interpolacion |

- Diferencia de peaks: 0.0592 días (1.4197 h) y 113.3027 m³/s

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Cuánto cambian el momento y el caudal del peak al quitar el nodo t = 0? ¿Por qué ambos casos son interpolación? Los Q son promedios diarios: ¿el peak instantáneo real pudo ser distinto? -->

---

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

Script: `src/p3_derivacion.py` · Resultados completos: `results/p3_resultados.md`

### 3.1 Intensidad de la lluvia con la fórmula central de 3 puntos (h = 3 h)

**Fórmula:**

$$P'(t) \approx \frac{P(t+h) - P(t-h)}{2h}$$

**Reemplazo de valores y resultado:**

- Fórmula: P′(t) ≈ [P(t+h) - P(t-h)] / (2h)

- P'(6) = (P(9) - P(3)) / (2*3) = (23.6 - 1.4) / 6 = 3.7000 mm/h
- P'(18) = (P(21) - P(15)) / (2*3) = (53 - 36.7) / 6 = 2.7167 mm/h
- P'(30) = (P(33) - P(27)) / (2*3) = (70.7 - 55.8) / 6 = 2.4833 mm/h
- P'(54) = (P(57) - P(51)) / (2*3) = (102.2 - 90.6) / 6 = 1.9333 mm/h
- P'(78) = (P(81) - P(75)) / (2*3) = (149.7 - 122.7) / 6 = 4.5000 mm/h

| t [h] | 6 | 18 | 30 | 54 | 78 |
|---|---|---|---|---|---|
| P′(t) [mm/h] | 3.7000 | 2.7167 | 2.4833 | 1.9333 | 4.5000 |

- **Mayor intensidad: 4.5000 mm/h en t = 78 h** (25 de junio, 06:00)

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿En qué momento del temporal llovió con más intensidad? ¿Coincide con lo que se ve en la Tabla 1 entre t = 75 y t = 78? -->

### 3.2 P′(78) con h = 1 h

**Reemplazo de valores y resultado:**

- h = 3 h: P'(78) = (P(81) - P(75)) / (2*3) = (149.7 - 122.7) / 6 = 4.5000 mm/h
- h = 1 h: P'(78) = (P(79) - P(77)) / (2*1) = (148.7 - 141.5) / 2 = 3.6000 mm/h

| h | P′(78) [mm/h] |
|---|---|
| 3 h | 4.5000 |
| 1 h | 3.6000 |
| Diferencia | 0.9000 |

**¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio y por qué?** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): El error de la fórmula central es O(h²): ¿qué pasa con el error al pasar de h = 3 a h = 1? Con h = 3 se usa la ventana de t = 75 a t = 81: ¿qué efecto tiene promediar 6 horas en un momento en que la lluvia cambia rápido? -->

### 3.3 Conversión a metros cúbicos por hora sobre la comuna de Talca

**Fórmula:**

$$V_{\text{hora}} = P'_{\max}\,[\text{mm/h}] \cdot 0.001\ \tfrac{\text{m}}{\text{mm}} \cdot A\,[\text{m}^2]$$

**Reemplazo de valores y resultado:**

- 4.5000 mm/h · 0,001 m/mm = 0.0045 m/h
- Área = 232.0000 km² · 10^6 m²/km² = 232000000.0000 m²
- **Volumen = 0.0045 m/h · 232000000.0000 m² = 1044000.0000 m³/h**

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿A cuántas piscinas olímpicas (2.500 m³) por hora equivale ese volumen? -->

### 3.4 Tasa de variación del caudal Q′(t) (h = 1 día)

**Fórmula:**

$$Q'(t) \approx \frac{Q(t+1) - Q(t-1)}{2 \cdot 1\ \text{día}}$$

**Reemplazo de valores y resultado:**

- Q'(1) = (Q(2) - Q(0)) / (2*1) = (5481.77 - 1072.99) / 2 = 2204.3900 (m³/s)/día
- Q'(2) = (Q(3) - Q(1)) / (2*1) = (5210.95 - 3442.5) / 2 = 884.2250 (m³/s)/día
- Q'(3) = (Q(4) - Q(2)) / (2*1) = (3530.83 - 5481.77) / 2 = -975.4700 (m³/s)/día
- Q'(4) = (Q(5) - Q(3)) / (2*1) = (2414.46 - 5210.95) / 2 = -1398.2450 (m³/s)/día
- Q'(5) = (Q(6) - Q(4)) / (2*1) = (1980.53 - 3530.83) / 2 = -775.1500 (m³/s)/día
- Q'(6) = (Q(7) - Q(5)) / (2*1) = (1658.59 - 2414.46) / 2 = -377.9350 (m³/s)/día
- Q'(7) = (Q(8) - Q(6)) / (2*1) = (1457.81 - 1980.53) / 2 = -261.3600 (m³/s)/día

| t [días] | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Q′(t) [(m³/s)/día] | 2204.3900 | 884.2250 | -975.4700 | -1398.2450 | -775.1500 | -377.9350 | -261.3600 |

- **El río subió más rápido el día t = 1** (2204.3900 (m³/s)/día)
- **El río bajó más rápido el día t = 4** (-1398.2450 (m³/s)/día)
- **Q′ cambia de signo (+ a -) entre t = 2 y t = 3**
- Peak de la Pregunta 2: t* = 2.4419 días, que cae entre t = 2 y t = 3

**Interpretación:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): ¿Qué significa físicamente que Q′ cambie de signo entre t = 2 y t = 3? ¿Es coherente con el t* de la Pregunta 2? ¿El río bajó más rápido de lo que subió, o al revés? -->

---

## Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Newton-Cotes por tramos)

Script: `src/p4_integracion.py` · Resultados completos: `results/p4_resultados.md`

V = ∫ Q(t) dt entre t = 0 y t = 12 días, con h = 1 día = 86.400 s. Como Q está en m³/s y h en segundos, cada regla entrega m³; el resultado se divide por 10⁶ para expresarlo en millones de m³ (Mm³).

**Datos usados (13 nodos, 22 de junio al 4 de julio):**

| t [días] | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Q(t) [m³/s] | 1072.99 | 3442.50 | 5481.77 | 5210.95 | 3530.83 | 2414.46 | 1980.53 | 1658.59 | 1457.81 | 1329.45 | 1376.21 | 1533.62 | 1488.36 |

### Validación de las reglas con funciones de integral conocida

Antes de aplicar las reglas a los datos, se probaron con ∫t³ y ∫t⁵ entre 0 y 12 (h = 1), cuyas integrales exactas se conocen:

| Regla | ∫t³ (exacto = 5184) | Error | ∫t⁵ (exacto = 497664) | Error |
|---|---|---|---|---|
| Trapecio | 5220.0000 | 36.0000 | 506292.0000 | 8628.0000 |
| Simpson 1/3 | 5184.0000 | 0.0000 | 497712.0000 | 48.0000 |
| Simpson 3/8 | 5184.0000 | 0.0000 | 497772.0000 | 108.0000 |
| Newton-Cotes n = 4 | 5184.0000 | 0.0000 | 497664.0000 | 0.0000 |

**Interpretación:** Se emplean Simpson 1/3, Simpson 3/8 y n = 4 integran t^3 sin error, y solo n = 4 integra t^5 sin error. Esto coincide con el orden del error que hay en cada regla --> O(h^2), O(h^4), O(h^4) y O(h^6).


### 4.1 Regla del Trapecio (12 tramos)

**Fórmula (por tramo, sumada en los 12 tramos):**

$$\int_{t_i}^{t_{i+1}} Q(t)\,dt \approx \frac{h}{2}\left[Q_i + Q_{i+1}\right]$$

**Reemplazo de valores** (aporte de cada bloque, con h = 86.400 s):

| Bloque | Intervalo [días] | Reemplazo de valores | Aporte [m³] | Aporte [Mm³] |
|---|---|---|---|---|
| 1 | [0, 1] | (86400/2)·[1072.99 + 3442.50] | 195069168.0000 | 195.0692 |
| 2 | [1, 2] | (86400/2)·[3442.50 + 5481.77] | 385528464.0000 | 385.5285 |
| 3 | [2, 3] | (86400/2)·[5481.77 + 5210.95] | 461925504.0000 | 461.9255 |
| 4 | [3, 4] | (86400/2)·[5210.95 + 3530.83] | 377644896.0000 | 377.6449 |
| 5 | [4, 5] | (86400/2)·[3530.83 + 2414.46] | 256836528.0000 | 256.8365 |
| 6 | [5, 6] | (86400/2)·[2414.46 + 1980.53] | 189863568.0000 | 189.8636 |
| 7 | [6, 7] | (86400/2)·[1980.53 + 1658.59] | 157209984.0000 | 157.2100 |
| 8 | [7, 8] | (86400/2)·[1658.59 + 1457.81] | 134628480.0000 | 134.6285 |
| 9 | [8, 9] | (86400/2)·[1457.81 + 1329.45] | 120409632.0000 | 120.4096 |
| 10 | [9, 10] | (86400/2)·[1329.45 + 1376.21] | 116884512.0000 | 116.8845 |
| 11 | [10, 11] | (86400/2)·[1376.21 + 1533.62] | 125704656.0000 | 125.7047 |
| 12 | [11, 12] | (86400/2)·[1533.62 + 1488.36] | 130549536.0000 | 130.5495 |

**Resultado:** **V (Trapecio) = 2652254928.0000 m³ = 2652.2549 Mm³**

**Interpretación:** el trapecio une los nodos con rectas. Los 3 días del peak (bloques 2 a 4), estos aportan cerca del 46% del volumen total.

### 4.2 Regla de Simpson 1/3 (6 bloques de 2 tramos)

**Fórmula (por bloque de 2 tramos):**

$$\int_{t_{2k}}^{t_{2k+2}} Q(t)\,dt \approx \frac{h}{3}\left[Q_{2k} + 4Q_{2k+1} + Q_{2k+2}\right]$$

**Reemplazo de valores** (aporte de cada bloque, con h = 86.400 s):

| Bloque | Intervalo [días] | Reemplazo de valores | Aporte [m³] | Aporte [Mm³] |
|---|---|---|---|---|
| 1 | [0, 2] | (86400/3)·[1072.99 + 4·3442.50 + 5481.77] | 585353088.0000 | 585.3531 |
| 2 | [2, 4] | (86400/3)·[5481.77 + 4·5210.95 + 3530.83] | 859864320.0000 | 859.8643 |
| 3 | [4, 6] | (86400/3)·[3530.83 + 4·2414.46 + 1980.53] | 436872960.0000 | 436.8730 |
| 4 | [6, 8] | (86400/3)·[1980.53 + 4·1658.59 + 1457.81] | 290093760.0000 | 290.0938 |
| 5 | [8, 10] | (86400/3)·[1457.81 + 4·1329.45 + 1376.21] | 234772416.0000 | 234.7724 |
| 6 | [10, 12] | (86400/3)·[1376.21 + 4·1533.62 + 1488.36] | 259172640.0000 | 259.1726 |

**Resultado:** **V (Simpson 1/3) = 2666129184.0000 m³ = 2666.1292 Mm³**

**Interpretación:** Acá Simpson usa párabolas y da 13,87 Mm^3 más que el trapecio (+0,52%). Cerca del peak de la curva es cóncava y las rectas del trapecio quedan por debajo. 

### 4.3 Regla de Simpson 3/8 (4 bloques de 3 tramos)

**Fórmula (por bloque de 3 tramos):**

$$\int_{t_{3k}}^{t_{3k+3}} Q(t)\,dt \approx \frac{3h}{8}\left[Q_{3k} + 3Q_{3k+1} + 3Q_{3k+2} + Q_{3k+3}\right]$$

**Reemplazo de valores** (aporte de cada bloque, con h = 86.400 s):

| Bloque | Intervalo [días] | Reemplazo de valores | Aporte [m³] | Aporte [Mm³] |
|---|---|---|---|---|
| 1 | [0, 3] | (3·86400/8)·[1072.99 + 3·3442.50 + 3·5481.77 + 5210.95] | 1071038700.0000 | 1071.0387 |
| 2 | [3, 6] | (3·86400/8)·[5210.95 + 3·3530.83 + 3·2414.46 + 1980.53] | 810886140.0000 | 810.8861 |
| 3 | [6, 9] | (3·86400/8)·[1980.53 + 3·1658.59 + 3·1457.81 + 1329.45] | 410157432.0000 | 410.1574 |
| 4 | [9, 12] | (3·86400/8)·[1329.45 + 3·1376.21 + 3·1533.62 + 1488.36] | 374132520.0000 | 374.1325 |

**Resultado:** **V (Simpson 3/8) = 2666214792.0000 m³ = 2666.2148 Mm³**

**Interpretación:** Difiere de Simpson 1/3 en solo 0,0856 Mm^3. Ambas son orden O(h^4)


### 4.4 Newton-Cotes cerrada n = 4 (3 bloques de 4 tramos)

**Fórmula (por bloque de 4 tramos):**

$$\int_{t_{4k}}^{t_{4k+4}} Q(t)\,dt \approx \frac{2h}{45}\left[7Q_{4k} + 32Q_{4k+1} + 12Q_{4k+2} + 32Q_{4k+3} + 7Q_{4k+4}\right]$$

**Reemplazo de valores** (aporte de cada bloque, con h = 86.400 s):

| Bloque | Intervalo [días] | Reemplazo de valores | Aporte [m³] | Aporte [Mm³] |
|---|---|---|---|---|
| 1 | [0, 4] | (2·86400/45)·[7·1072.99 + 32·3442.50 + 12·5481.77 + 32·5210.95 + 7·3530.83] | 1439686579.2000 | 1439.6866 |
| 2 | [4, 8] | (2·86400/45)·[7·3530.83 + 32·2414.46 + 12·1980.53 + 32·1658.59 + 7·1457.81] | 725853849.6000 | 725.8538 |
| 3 | [8, 12] | (2·86400/45)·[7·1457.81 + 32·1329.45 + 12·1376.21 + 32·1533.62 + 7·1488.36] | 494422848.0000 | 494.4228 |

**Resultado:** **V (Newton-Cotes n = 4) = 2659963276.8000 m³ = 2659.9633 Mm³**

**Interpretación:** Aunque es de mayor orden O(h^6), da 6,17 Mm^3 menos que Simpson. El bloque [0,4] tiene la subida brusca y el peak, y un polinomio de grado 4 sobre datos así puede oscilar. 


### Resumen de volúmenes

| Regla | Tramos por bloque | N° de bloques | Error global | V [Mm³] | Diferencia con Simpson 1/3 [Mm³] |
|---|---|---|---|---|---|
| Trapecio | 1 | 12 | O(h²) | 2652.2549 | -13.8743 |
| Simpson 1/3 | 2 | 6 | O(h⁴) | 2666.1292 | 0.0000 |
| Simpson 3/8 | 3 | 4 | O(h⁴) | 2666.2148 | 0.0856 |
| Newton-Cotes n = 4 | 4 | 3 | O(h⁶) | 2659.9633 | -6.1659 |

**Interpretación:** los cuatro valores quedan entre 2652 y 2666 Mm^3, con una diferencia de cerca de 0,5%. **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): esta frase quedó incompleta. ¿Qué observan al comparar las reglas O(h²), O(h⁴) y O(h⁶)? ¿El resultado cambia mucho o poco al subir de orden? -->

### 4.5 Exceso de volumen y comparación con el embalse Colbún

**Fórmulas:**

$$V_{\text{base}} = 268.15\ \tfrac{\text{m}^3}{\text{s}} \cdot 12\ \text{días} \cdot 86\,400\ \tfrac{\text{s}}{\text{día}}, \qquad \text{Exceso} = V_{\text{Simpson 1/3}} - V_{\text{base}}, \qquad \% = \frac{\text{Exceso}}{1544\ \text{Mm}^3} \cdot 100$$

**Reemplazo de valores:**

- Volumen sin temporal: 268.15 m³/s · 12 días · 86400 s/día = 278017920.0000 m³ = 278.0179 Mm³
- Exceso: 2666.1292 - 278.0179 = 2388.1113 Mm³
- Porcentaje de Colbún: 2388.1113 / 1544.0000 · 100 = 154.6704 %

**Resultado:**

| Magnitud | Valor [Mm³] |
|---|---|
| Volumen con Simpson 1/3 (4.2) | 2666.1292 |
| Volumen sin temporal (268,15 m³/s durante 12 días) | 278.0179 |
| Exceso | 2388.1113 |
| Exceso como % de la capacidad de Colbún (1.544 Mm³) | 154.6704 % |

**Interpretación:** el exceso equivale a más de una vez y media la capacidad de Colbún (154,67%). El caudal sin temporal es solo cerca del 10% del volumen total. 

---

## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

Script: `src/p5_volumenes.py` · Resultados completos: `results/p5_resultados.md`

### 5.1 Volumen total llovido sobre la comuna de Talca

**Fórmulas:**

$$V = P(96)\,[\text{mm}] \cdot 0.001\ \tfrac{\text{m}}{\text{mm}} \cdot A\,[\text{m}^2], \qquad N_{\text{piscinas}} = \frac{V}{2500\ \text{m}^3}$$

**Reemplazo de valores y resultado:**

- A = 232.0000 km² · 10^6 m²/km² = 232000000.0000 m²
- V = 155.8000 mm · 0.001 m/mm · 232000000.0000 m² = **36145600.0000 m³**
- Piscinas = 36145600.0000 m³ / 2500.0000 m³ = **14458.2400 piscinas olímpicas**

**Interpretación:** en 4 días cayeron 36,1 millones de m^3 sobre la comuna. Comparando con la pregunta 4, que dice que el río evacuó unas 74 veces más agua (2666 Mm^3), porque recoge la lluvia de toda la cuenca y no solo la de Talca. 

### 5.2 Lluvia del 23 y del 24 de junio

**Fórmulas:**

$$\text{Lluvia del 23} = P(48) - P(24), \qquad \text{Lluvia del 24} = P(72) - P(48)$$

**Reemplazo de valores:**

- Con P(48) estimado = 82.9100 mm: 23 jun = 82.9100 - 54.6000 = 28.3100 mm; 24 jun = 114.8000 - 82.9100 = 31.8900 mm
- Con P(48) real = 82.4000 mm: 23 jun = 82.4000 - 54.6000 = 27.8000 mm; 24 jun = 114.8000 - 82.4000 = 32.4000 mm

**Resultado:**

| Día | Con P(48) estimado [mm] | Con P(48) real = 82,4 mm [mm] | Diferencia (real - estimado) [mm] |
|---|---|---|---|
| 23 de junio | 28.3100 | 27.8000 | -0.5100 |
| 24 de junio | 31.8900 | 32.4000 | 0.5100 |
| Suma 23 + 24 | 60.2000 | 60.2000 | 0.0000 |

**Interpretación:** el error de P(48) le quita 0,51 mm al 23 de junio y se los suma al 24. La suma de los dos días no cambia (60,2 mm): el error solo traslada lluvia de un día para el otro. Con ambos valores, el 24 llovió más que el 23. 

### 5.3 P(96) − P(0) como integral de la intensidad

**Explicación:** la intensidad es la derivada de la lluvia acumulada, i(t) = P'(t). Entonces P es una primitiva de i, y por el Teorema Fundamental del Cálculo de la integral de i entre 0 y 96 h es P(96) - P(0).


$$\int_0^{96} i(t)\,dt = \int_0^{96} P'(t)\,dt = P(96) - P(0)$$

**Comprobación numérica** (intensidad media de cada intervalo de 3 h multiplicada por 3 h, sumada en los 32 intervalos):

- Σ i_k · Δt = 155.8000 mm
- P(96) - P(0) = 155.8000 - 0.0000 = 155.8000 mm

**Relación con la Pregunta 3 y la Pregunta 4:** en la P3 se deriva (de la lluvia acumulada a la tasa) y en la P4 se integra (del caudal, que es una tasa en m^3/s, al volumen en m^3). Son operaciones inversas. 

### 5.4 ¿Qué volumen de la Pregunta 4 es más confiable? (máximo 6 líneas)

**Respuesta:** se consideran 2 cosas.
1) El orden del error: Trapecio O(h^2), Simpson 1/3 y 3/8 O(h^4), n = 4 O(h^6). Esas cotas suponen que Q es suave y que se conoce exactamente en cada nodo.
2) La naturaleza de los datos: cada Q es el PROMEDIO de un día, no una medición instantánea, y cerca del peak la curva cambia bruscamente (por eso n = 4 se aleja de los Simpson). 
Comparando la diferencia entre las reglas (cerca de 14 Mm^3. 0,5%) con la incertidumbre que introduce usar promedio diarios.

**Conclusión:** **[ESCRIBIR]**
<!-- PREGUNTA GUÍA (borrar al terminar): la pregunta es qué volumen consideran MÁS CONFIABLE. Escriban una frase: 'Por eso consideramos más confiable el volumen de ___, porque ___.' Cuiden no pasar de 6 líneas en total. -->

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | General: lectura del enunciado (se adjuntó el PDF) | Claude (Claude Opus 5.5) | "Ayudame con un trabajo sobre el ramo de computacion numerica, necesito que analices el archivo pdf que te deje adjunto, me des las indicaciones sobre lo que tenemos que hacer en el proyecto, además el profesor indico que se puede en parejas, los integrantes son: José Herrera y Manuel Soto." | Resumen de lo que pide cada pregunta y de los criterios de la rúbrica. | Revisamos cada punto del resumen contra el PDF del enunciado y la rúbrica. |
| 2 | General: planificación del trabajo | Claude (Claude Opus 5.5) | "Quiero que tomes todo en cuenta y hagas una planificación certera sobre este laboratorio. Indicame paso a paso sobre como debo seguir." | Orden de trabajo por fases y plan de commits. | Ajustamos el calendario a nuestra fecha de entrega y al reparto real entre los dos. |
| 3 | Entrega: revisión del repositorio | Claude (Claude Opus 5.5) | "https://github.com/ch1mv21/-compunum_lab4_JHMS este es el enlace del repositorio que hicimos para este trabajo, analizalo y dime que es lo que podemos hacer para poder avanzar." | Diagnóstico de que la plantilla estaba en la rama manv sin historia común con main, y los comandos para unirlas. | Comprobamos en GitHub que main solo tenía el README y que los archivos estaban en manv. |
| 4 | Entrega: README e informe | Claude (Claude Opus 5.5) | "El profesor nos indico que no importaba mucho el nombre del repositorio, pero lo que importaba era que se los integrantes del grupo se detallaran en alguna parte, se podrá en lo que es el informe.md?? Si es así continuemos con los avances que tenemos que hacer, dame los paso a paso." | README.md con los 5 elementos y la plantilla de informe.md con las secciones y los integrantes. | Revisamos que el README tuviera los 5 elementos de la rúbrica y completamos RUT, sección y versión de Python. |
| 5 | Entorno: activar el entorno virtual (se adjuntó captura del error) | Claude (Claude Opus 5.5) | "estoy en el paso 4, y altirar el comando que me diste, la terminal me lanza esto." | Comando Set-ExecutionPolicy para permitir la activación del entorno virtual en PowerShell. | Al ejecutarlo, la terminal mostró (.venv) y pudimos seguir. |
| 6 | Entorno: instalar dependencias | Claude (Claude Opus 5.5) | (Se envió solo la captura del error de pip: "Could not open requirements file", sin texto.) | Diagnóstico de que faltaba unir la rama manv con main, y los comandos de merge. | Después del merge, dir mostró requirements.txt, data y src, y pip install funcionó. |
| 7 | Preguntas 1 y 2 | Claude (Claude Opus 5.5) | "ahora hize lo que me pediste, que es lo que sigue? prefiero avanzar bastante con el trabajo hoy ya que tengo otras cosas que hacer durante el día." | La IA generó versiones de p1_newton.py y p2_vandermonde_lagrange.py, pero no se subieron: la P1 y la P2 finales son las clases programadas por Manuel. | No aplica (no se usaron en la entrega). |
| 8 | Preguntas 4 y 5 | Claude (Claude Opus 5.5) | "ahora estamos reorganizándonos con mi compañero, resulta que vamos a tener 2 ramas pero con contenido distinto, en la imagen te indico los archivos que va a tener manu en su rama que va a crear ahora. Tomando eso en cuenta, quiero que me indiques los cambios o las cosas con las que tengo que seguir, acuerdate de darme los paso a paso." (se adjuntó captura de la carpeta src) | Scripts completos p4_integracion.py y p5_volumenes.py generados por la IA: lectura del CSV, reglas de Newton-Cotes por bloques, prueba con t³ y t⁵, y salida de resultados en consola y en results/. | Ejecutamos ambos scripts, revisamos la prueba con t³ y t⁵, y calculamos a mano el aporte del bloque 1 del trapecio: (86400/2)·(1072.99 + 3442.50) = 195069168 m³, igual al script. |
| 9 | Pregunta 5 y organización del repositorio | Claude (Claude Opus 5.5) | "quiero que ahora analices el repositorio y me indiques que es lo que falta, lo otro es que te quiero preguntar si es que es necesario que yo tenga mi rama? lo pregunto por que entro a github en el repo que estamos usando y no veo mi rama. veamos como seguimos este trabajo." | Nueva versión de p5_volumenes.py que usa la clase Newton de Manuel, y el diagnóstico de que las clases de P1 a P3 aún no imprimían ni guardaban resultados. | Ejecutamos p5_volumenes.py después de unir la rama de Manuel y calculamos a mano 155.8 · 0.001 · 232000000 = 36145600 m³, igual al script. |
| 10 | Informe: preguntas 4 y 5 | Claude (Claude Opus 5.5) | "no entendí bien lo que tengo que hacer en el paso 5, dame indicaciones sobre como hacer eso de forma clara. despues de eso indicame con lo que tenemos que seguir." | Secciones 4 y 5 del informe con fórmulas, tablas y resultados copiados desde results/, y pistas para cada interpretación, que usamos como base para redactarlas. | Comparamos las tablas del informe con results/p4_resultados.md y results/p5_resultados.md. |
| 11 | Informe: prompts utilizados y límites de la IA | Claude (Claude Opus 5.5) | "por ahora ya e hecho cambios en lo que es informe.md, necesito que me ayudes con la parte de los prompts utilizados y verificacion y limites de la ia. Solo generame lineas de texto que pueda usar. Para lo que son los prompts utilizados, necesito que estos sean prompts para la organización y planificación de los archivos python, estos no son como que la IA haya hecho todo sino que son ayuda en funciones especificas  (toma en cuenta los archivos py que hay en el repo),  como lo es en el apartado de la salida de los resultados, que yo creo que es lo que más me costo entender en la sintaxis del código. Para lo que son los de verificacion y limites de la ia, quiero que indiques errores que puedas haber tenido como que intentaste usar bibliotecas como panda por ejemplo. desarrollame esto y veamos como queda." | Texto de esta tabla y de la sección "Verificación y límites de la IA". | Contrastamos cada punto con lo que ocurrió durante el trabajo y con el historial de commits. |
| 12 | Entrega: subir cambios al repositorio | Claude (Claude Opus 5.5) | "ya hice los cambios en informe.md, dame las indicaciones sobre como tener todo actualizado en el repositorio." | Comandos para revisar el estado (git status) y subir los cambios (git add, commit y push). | En GitHub vimos que los cambios todavía no aparecían, lo que llevó a las consultas siguientes. |
| 13 | Entrega: revisión del repositorio | Claude (Claude Opus 5.5) | "puedes revisar el repo y decirme si es que falta algo?" | Diagnóstico de que el informe no estaba subido y estado del repositorio según cada criterio de la rúbrica. | Confirmamos en GitHub que main no tenía commits nuevos desde las 16:58. |
| 14 | Preguntas 1 a 3: revisión de main.py | Claude (Claude Opus 5.5) | "puedes revisar el repo de nuevo y decirme si es que falta algo??" | Corrección de la ruta de resultados en main.py (línea 10), bloques para ejecutar cada pregunta por separado y README actualizado con main.py. | Ejecutamos python src/main.py y comprobamos que los resultados quedan en results/. |
| 15 | Entrega: subir el informe | Claude (Claude Opus 5.5) | "creo que aun no e subido el informe.md, como lo hago, despues de eso indicame lo que sigue." | Pasos para guardar, revisar y subir solo informe.md. | git status y git log mostraron que había 2 commits sin subir. |
| 16 | Entrega: subir el informe (se adjuntó captura de VS Code) | Claude (Claude Opus 5.5) | "al momento de ejecutar el git checkout main, me aparece esto." | Diagnóstico: 2 commits sin push y archivos sin guardar en VS Code; comando para revisar qué se subiría antes del push. | Revisamos la lista de archivos con git log --stat antes de hacer push. |
| 17 | Entrega: revisión del informe subido (se adjuntó captura de VS Code) | Claude (Claude Opus 5.5) | "ejecute todo lo que me diste y, el vscode se ve así, estará bien o falta algo??" | Revisión del informe en GitHub: tabla de prompts incompleta, interpretaciones por completar y archivos sin guardar. | Corregimos el informe y revisamos en GitHub que la tabla tuviera todas las filas. |
| 18 | Entrega: archivo guardado por error | Claude (Claude Opus 5.5) | "como lo hago, le puse save sin querer a p2_vandermonde_lagrange.py" | Comando git checkout -- para descartar el cambio guardado por error en un archivo de Manuel. | git status dejó de mostrar el archivo como modificado. |
| 19 | Entrega: correcciones del informe (se adjuntó captura de VS Code) | Claude (Claude Opus 5.5) | "ahora solo queda informe.md como modificado." | Lista de correcciones pendientes del informe y comandos para subirlo. | Revisamos los cambios con git diff antes del commit. |
| 20 | Entrega: tareas de Manuel | Claude (Claude Opus 5.5) | "indicame que es lo que tiene que hacer manuel ahora." | Pasos para Manuel: actualizar su rama, agregar los bloques de ejecución en P2 y P3, completar las secciones 1 a 3 y unir con main. | Revisamos las dos ramas en GitHub. |
| 21 | Entrega: revisión según la rúbrica | Claude (Claude Opus 5.5) | "Manuel hizo avances en el repo en la mañana, quiero que me indiques que es lo que hizo, además de indicarme que es lo que falta según la rubrica." | Resumen de los commits de Manuel de la mañana y estado del repositorio según cada criterio de la rúbrica. | Revisamos el historial de commits en GitHub. |
| 22 | Entrega: traer los cambios de Manuel (se adjuntó captura de VS Code) | Claude (Claude Opus 5.5) | "aun no hago los pasos que me indicaste en la respuesta anterior, solo reemplace el readme. dame indicaciones." | Orden de pasos para traer los commits de Manuel sin conflictos y actualizar la URL del repositorio renombrado. | El pull se completó sin conflictos. |
| 23 | Entrega: mensaje de Git al hacer commit (se adjuntó captura de VS Code) | Claude (Claude Opus 5.5) | "estoy intentando subir los cambios que hice en el informe.md y, la consola me lanza esto, como lo resuelvo?" | Explicación de que informe.md no tenía cambios locales y de que la marca ↓M indicaba cambios pendientes de descargar. | git diff informe.md no mostró cambios. |
| 24 | Entrega: rama de Manuel | Claude (Claude Opus 5.5) | "será necesarios borrar la rama de manuel? si es así dime el por que y dame las indicaciones para seguir." | Explicación de por qué conviene o no borrar la rama manv y cómo comprobar si ya está unida a main. | Revisamos en GitHub que manv todavía no estaba unida a main. |
| 25 | Entrega: rama de Manuel como registro | Claude (Claude Opus 5.5) | "la idea es que la rama de manuel quede como un registro de los avances junto a los commits que se hicieron en esa rama. Dame los paso a paso sobre como continuar tomando esto en cuenta." | Pasos para unir manv a main sin borrar la rama. | Decidimos conservar manv como registro. |
| 26 | Entrega: rama de Manuel como registro | Claude (Claude Opus 5.5) | "no hay opcion de dejar la rama de manuel como esta? o si o si tenemos que unirla con main? explicame." | Explicación de que un merge no modifica manv, y alternativa de aplicar la corrección directamente en main. | Comprobamos en GitHub que manv sigue existiendo con todos sus commits y que main.py corre desde main. |
| 27 | Informe: preguntas 1 a 3 y correcciones | Claude (Claude Opus 5.5) | "veamos lo del informe, indicame claramente lo que debería de hacer." | Secciones 1 a 3 del informe con fórmulas, tablas y resultados copiados desde results/, preguntas guía para las interpretaciones y la tabla de prompts actualizada. Las interpretaciones las redactamos nosotros. | Comparamos las tablas del informe con results/p1_resultados.md, results/p2_resultados.md y results/p3_resultados.md. |

### Verificación y límites de la IA

- **Nombre del repositorio:** la IA marcó el nombre `-compunum_lab4_JHMS` como un incumplimiento grave del criterio T1 porque aplicó la rúbrica escrita al pie de la letra. El profesor nos indicó que el nombre no era lo importante, sino que los integrantes quedaran registrados. La IA no puede conocer indicaciones dadas en clase, así que en esos casos seguimos al profesor.
- **Activación del entorno virtual:** el comando que entregó la IA (`.venv\Scripts\Activate.ps1`) falló en Windows porque PowerShell bloquea los scripts por defecto, y la IA no advirtió ese caso hasta que le mostramos el error. Lo resolvimos con `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`.
- **Dependencia entre scripts:** la primera versión de `p5_volumenes.py` importaba la función `estimar_P48` desde una versión de `p1_newton.py` que finalmente no usamos, porque la P1 quedó con la clase `Newton` de Manuel. Si la hubiéramos subido así, la P5 habría fallado con un `ImportError`. Hubo que adaptarla, y la verificamos ejecutándola después de unir la rama de Manuel.
- **Cifras para las interpretaciones:** la IA propuso comparaciones como que el río evacuó unas 74 veces el agua que cayó sobre Talca. Las comprobamos con calculadora antes de usarlas: 2666.1292 / 36.1456 ≈ 73.76.
