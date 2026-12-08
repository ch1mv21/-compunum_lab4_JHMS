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

**Interpretación:** Se ve que a medida que aumenta el orden de las diferencias divididas, los valores se van haciendo cada vez más pequeños (pasando de orden 1 a valores cercanos a cero en orden 3 y 4). Esto indica el comportamiento de la precipitación P(t) en ese intervalo no tiene variaciones bruscas de curvatura, por lo que un polinomio de grado 4 logra suavizar la tendencia de los datos sin presenciar oscilaciones extrañas.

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

**¿Cambiaría el resultado con la otra fórmula?** No cambia en nada. Ambas fórmulas entregan exactamente el mismo resultado (82.9100 mm) debido el teorema de unicidad del polinomio interpolante: existe un único polinomio de grado a lo sumo n que pasa por n+1 puntos dados. Usar la fórmula progresiva o regresiva solo cambia el orden en que sumammos los términos, pero el polinomio resultante es exactamente el mismo.

**Interpretación:** El valor estimado de 82.9100 mm para t = 48h es completamente razonable e intuitivo, ya que se encuentra bien acotado entre los valores conocidos de los nodos adyacentes: P(45) = 78.4000 mm y P(51) = 90.6000 mm. Además, refleja la tendencia creciente que trae la acumulación de agua en ese tramo del temporal.

### 1.3 Estimación del error con el nodo t = 57 h

**Fórmula:**

$$E(48) \approx f[x_0, \dots, x_5]\,(48-x_0)(48-x_1)(48-x_2)(48-x_3)(48-x_4)$$

**Reemplazo de valores y resultado:**

- f[x0..x5] = 0.000171
- (t-x0)(t-x1)(t-x2)(t-x3)(t-x4) = (48-39)·(48-42)·(48-45)·(48-51)·(48-54) = 2916.0000
- **Error estimado = f[x0..x5]·(t-x0)···(t-x4) = 0.000171 · 2916.0000 = 0.5000 mm**

**Interpretación:** Como el error estiamdo dio +0.5000 mm, la fórmula nos indica que nuestra estimación, el valor real de P (48) debería ser aproximadamente 0.5000 mm menor que el valor calculado, es decir, alrededor de 82.4100 mm.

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

**Comparación en magnitud y signo:** En cuanto a magnitud, la estimación del error fue muy precisa, con una diferencia de apena 0.0100 mm respecto al error real (0.5000 mm estimado vs. 0.5100 mm). Esto significa que la fórmula logró predecir muy bien el tamaño de la desviación, pero falló en la dirección de la correción. 

**Hipótesis de la fórmula del error que no se cumple con datos de lluvia:** La fórmula teórica del error asume que la función analizada es suave y continuamente derivable (requiere evaluar la derivada de orden 5 en el intervalo). La lluvia real no se comporta así, ya que cae en chubascos o ráfagas discontinuas y variables. Al tratarse de datos atmosféricos o provenientes de modelos como ERA5, las variaciones reales no siguen una función polinomial perfecta, rompiendo el supuesto de suavidad del término de error.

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

**Interpretación:** El residuo obtenido es del orden de 10^-12, lo que singifica que el sistema se resolvió casi perfectamente y sin errores numéricos de consideración. Por otro lado, un polinomio de grado 3 tiene 4 coeficientes desconocidos (a_3,a_2,a_1,a_0), por lo que matemáticamente se necesitan exactamente 4 ecuaciones independientes (es decir, 4 nodos) para determinar una solución única sin sobreajustar ni dejar variables libres. 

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

**Interpretación:** Ambos métodos entregan exactamente el mismo valor en t = 2.5 días (5758.8619 m^3/s) porque la forma de Vandermonde y la de Lagrange son simplemente dos caminos distintos para sontruir el mismo y único polinomio interpolante de grado 3 que pasa por los 4 nodos dados. 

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

**Interpretación:** La primera raíz (t = -0.7755) se descarta porque es negativa (está fuera del intervalo del temporal [0,3]) y además representa un mínimo local (P''> 0). Nos quedamos con t* = 2.4419 días, que sí está dentro del rango y corresponde a un máximo local (P'' < 0). Tomando t = 0 como el 22 de junio a las 00:00 GMT, el peak ocurrió el 24 de junio a las 10:36 GMT. Restando las 4 horas correspondientes a Chilem la hora local del caudal máximo fue a las 06:36 AM del 24 de junio de 2023.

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

**Interpretación:** Al quitar el nodo t = 0, el instante del peak se adelanta aproximadamente 1.4 horas (t* = 2.3828 días) y el cuadal máximo disminuye en 113.3 m^3/s. Ambos casos son interpolaciones porque t* cae dentro de los nodos considerados en cada modelo. Cabe destacar que como los datos Q(t) corresponden a promedios diarios, el cuadal instantáneo real perfectamente pudo haber sido más alto que el estimado por estos modelos.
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

**Interpretación:** La mayor intensidad de lluvia ocurrió en t = 78h (25 de junio a las 06:00 AM) alcanzando los 4.5000 mm/h. Esto coincide completamente con la Tabla 1 del enunciadom donde se observa que entre las 75h (122.7 mm) y las 78h (136.2 mm) se registró el salto acumulado más fuerte en un tramo de 3 horas. 


### 3.2 P′(78) con h = 1 h

**Reemplazo de valores y resultado:**

- h = 3 h: P'(78) = (P(81) - P(75)) / (2*3) = (149.7 - 122.7) / 6 = 4.5000 mm/h
- h = 1 h: P'(78) = (P(79) - P(77)) / (2*1) = (148.7 - 141.5) / 2 = 3.6000 mm/h

| h | P′(78) [mm/h] |
|---|---|
| 3 h | 4.5000 |
| 1 h | 3.6000 |
| Diferencia | 0.9000 |

**¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio y por qué?** La estimación con h = 1h (3.6000 mm/h) representa mejor la intensidad instantánea a esa hora. Como el error del método central es de orden O(h^2), reducir el paso de 3 a 1 hora disminuye el error de truncamiento. Usar h = 3h suaviza la medición donde la lluvia cambiaba de intensidad muy rápido. 

### 3.3 Conversión a metros cúbicos por hora sobre la comuna de Talca

**Fórmula:**

$$V_{\text{hora}} = P'_{\max}\,[\text{mm/h}] \cdot 0.001\ \tfrac{\text{m}}{\text{mm}} \cdot A\,[\text{m}^2]$$

**Reemplazo de valores y resultado:**

- 4.5000 mm/h · 0,001 m/mm = 0.0045 m/h
- Área = 232.0000 km² · 10^6 m²/km² = 232000000.0000 m²
- **Volumen = 0.0045 m/h · 232000000.0000 m² = 1044000.0000 m³/h**

**Interpretación:** Un volumen de 1.044.000 m^3/h equivale a verter unas 417,6 piscinas olímpicas (de 2.500 m^3 cada una) por hora sobre la comuna de Talca en el momento de mayor intensidad del temporal. 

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

**Interpretación:** Que Q'(t) cambie de signo de positivo a negativo entre t = 2 y t = 3 significa físicamente que en ese intervalo el río alcanzó su nivel máximo y comenzó a descender, lo cual es totalmente coherente con el t* = 2.4419 días calculado en la Pregunta 2. Además, observando los valores absolutos, el río subió más rápido el primer día (+2204.39 m^3/s/día) de lo que bajó en su punto de mayor descenso (día 3 con -1398.2450 m^3/s/día).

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

**Conclusión:** Por eso consideramos más confiable el volumen calculado mediante Simpson 1/3 (2666.1292 Mm^3). Al ser un método de orden O(h^4), ofrece un excelente equilibrio entre precisión y estabilidad, evitando las oscilaciones o sobreajustes que sufren los polinomios de grado 4(n = 4) ante datos diarios promediados que presenrtan variaciones bruscas cerca del peak.

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | Pregunta 5 y organización del repositorio | Claude (Claude Opus 5.5) | "ahora quiero que analices el repositorio y me indiques si hay algun tipo de error" | Nueva versión de p5_volumenes.py que usa la clase Newton de Manuel, y el diagnóstico de que las clases de P1 a P3 aún no imprimían ni guardaban resultados. | Ejecutamos p5_volumenes.py después de unir la rama de Manuel y calculamos a mano 155.8 · 0.001 · 232000000 = 36145600 m³, igual al script. |

### Verificación y límites de la IA

- **Dependencia entre scripts:** la primera versión de `p5_volumenes.py` importaba la función `estimar_P48` desde una versión de `p1_newton.py` que finalmente no usamos, porque la P1 quedó con la clase `Newton` de Manuel. Si la hubiéramos subido así, la P5 habría fallado con un `ImportError`. Hubo que adaptarla, y la verificamos ejecutándola después de unir la rama de Manuel.
- **Cifras para las interpretaciones:** la IA propuso comparaciones como que el río evacuó unas 74 veces el agua que cayó sobre Talca. Las comprobamos con calculadora antes de usarlas: 2666.1292 / 36.1456 ≈ 73.76.
