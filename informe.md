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

**Interpretación:** Las diferencias de orden 1 son pendientes medias en mm/h: pasan de 0.4333 mm/h entre 42 y 45 h a 2.0333 mm/h entre 45 y 51 h, es decir, la lluvia se intensificó justo en el tramo donde falta el dato. El orden 2 cambia de signo (-0.0778 a 0.1778), lo que muestra un cambio de curvatura, mientras que los órdenes 3 y 4 son pequeños (del orden de 10⁻² y 10⁻³). Por eso los términos de mayor orden del polinomio solo corrigen levemente la estimación.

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

**¿Cambiaría el resultado con la otra fórmula?** No cambia en nada. Ambas fórmulas entregan exactamente el mismo resultado (82.9100 mm) debido el teorema de unicidad del polinomio interpolante: existe un único polinomio de grado a lo sumo n que pasa por n+1 puntos dados. Usar la fórmula progresiva o regresiva solo cambia el orden en que sumamos los términos, pero el polinomio resultante es exactamente el mismo.

**Interpretación:** El valor estimado de 82.9100 mm para t = 48h es completamente razonable e intuitivo, ya que se encuentra bien acotado entre los valores conocidos de los nodos adyacentes: P(45) = 78.4000 mm y P(51) = 90.6000 mm. Además, refleja la tendencia creciente que trae la acumulación de agua en ese tramo del temporal.

### 1.3 Estimación del error con el nodo t = 57 h

**Fórmula:**

$$E(48) \approx f[x_0, \dots, x_5]\,(48-x_0)(48-x_1)(48-x_2)(48-x_3)(48-x_4)$$

**Reemplazo de valores y resultado:**

- f[x0..x5] = 0.000171
- (t-x0)(t-x1)(t-x2)(t-x3)(t-x4) = (48-39)·(48-42)·(48-45)·(48-51)·(48-54) = 2916.0000
- **Error estimado = f[x0..x5]·(t-x0)···(t-x4) = 0.000171 · 2916.0000 = 0.5000 mm**

**Interpretación:** El error estimado es positivo (+0.5000 mm). Como E(48) ≈ P(48) − N(48), la fórmula predice que el valor real debería ser unos 0.5000 mm **mayor** que el estimado, es decir, cerca de 82.9100 + 0.5000 = 83.4100 mm. Es una corrección pequeña (≈0.6 % del valor), coherente con que la diferencia dividida de orden 5 es muy pequeña (0.000171).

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

**Comparación en magnitud y signo:** En magnitud, la estimación fue muy precisa: 0.5000 mm estimado contra 0.5100 mm real, una diferencia de apenas 0.0100 mm (≈2 %). En signo falló: el término de error predecía que el valor real estaba **por encima** de N(48) (≈83.4100 mm), pero el valor real (82.4000 mm) quedó **por debajo** (error real −0.5100 mm). Es decir, la fórmula acertó el tamaño de la corrección pero no su dirección.

**Hipótesis de la fórmula del error que no se cumple con datos de lluvia:** La fórmula teórica del error asume que la función analizada es suave y continuamente derivable (requiere evaluar la derivada de orden 5 en el intervalo). La lluvia real no se comporta así, ya que cae en chubascos o ráfagas discontinuas y variables. Al tratarse de datos atmosféricos o provenientes de modelos como ERA5, las variaciones reales no siguen una función polinomial perfecta, rompiendo el supuesto de suavidad del término de error. Además, la fórmula supone que f[x₀,…,x₅] ≈ f⁽⁵⁾(ξ)/5! con una derivada casi constante en todo el intervalo; al agregar t = 57 h se incorpora información de un tramo con otro ritmo de lluvia, y los datos están redondeados a 0.1 mm, por lo que el término de error solo entrega el orden de magnitud y no el signo confiable de la corrección.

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

**Interpretación:** El residuo obtenido es del orden de 10^-12, lo que significa que el sistema se resolvió casi perfectamente y sin errores numéricos de consideración. Por otro lado, un polinomio de grado 3 tiene 4 coeficientes desconocidos (a_3,a_2,a_1,a_0), por lo que matemáticamente se necesitan exactamente 4 ecuaciones independientes (es decir, 4 nodos) para determinar una solución única sin sobreajustar ni dejar variables libres. 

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

**Interpretación:** Ambos métodos entregan exactamente el mismo valor en t = 2.5 días (5758.8619 m^3/s) porque la forma de Vandermonde y la de Lagrange son simplemente dos caminos distintos para construir el mismo y único polinomio interpolante de grado 3 que pasa por los 4 nodos dados. 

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

**Interpretación:** La primera raíz (t = -0.7755) se descarta porque es negativa (está fuera del intervalo del temporal [0,3]) y además representa un mínimo local (P''> 0). Nos quedamos con t* = 2.4419 días, que sí está dentro del rango y corresponde a un máximo local (P'' < 0). Tomando t = 0 como el 22 de junio a las 00:00 GMT, el peak ocurrió el 24 de junio a las 10:36 GMT. Restando las 4 horas correspondientes a Chile (GMT−4 en invierno), la hora local del caudal máximo fue a las 06:36 AM del 24 de junio de 2023.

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

**Interpretación:** Al quitar el nodo t = 0, el instante del peak se adelanta aproximadamente 1.4197 h (t* = 2.3828 días, 24 de junio a las 09:11 GMT) y el caudal máximo disminuye en 113.3027 m³/s (≈2 % del peak de grado 3). Ambos casos son interpolaciones porque t* cae dentro del rango de nodos de cada modelo ([0, 3] y [1, 3]). Que dos polinomios distintos ubiquen el peak con menos de 1.5 h de diferencia da confianza en que ocurrió la mañana del 24 de junio. Aun así, como los datos Q(t) son promedios diarios, el caudal instantáneo real pudo haber sido más alto que el estimado por estos modelos.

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

**Interpretación:** La mayor intensidad de lluvia ocurrió en t = 78 h (25 de junio a las 06:00), con 4.5000 mm/h. Esto coincide con la Tabla 1: entre t = 75 h (122.7 mm) y t = 78 h (148.2 mm) cayeron 25.5 mm en solo 3 horas, el mayor salto de todo el registro. La segunda intensidad más alta (3.7000 mm/h en t = 6 h) corresponde al inicio del temporal, la mañana del 22 de junio.


### 3.2 P′(78) con h = 1 h

**Reemplazo de valores y resultado:**

- h = 3 h: P'(78) = (P(81) - P(75)) / (2*3) = (149.7 - 122.7) / 6 = 4.5000 mm/h
- h = 1 h: P'(78) = (P(79) - P(77)) / (2*1) = (148.7 - 141.5) / 2 = 3.6000 mm/h

| h | P′(78) [mm/h] |
|---|---|
| 3 h | 4.5000 |
| 1 h | 3.6000 |
| Diferencia | 0.9000 |

**¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio y por qué?** La estimación con h = 1 h (3.6000 mm/h) representa mejor la intensidad a esa hora. Primero, el error de truncamiento de la fórmula central es O(h²): pasar de h = 3 h a h = 1 h lo reduce teóricamente unas 3² = 9 veces. Segundo, los datos muestran que la lluvia cambiaba muy rápido: entre 75 y 77 h cayeron 18.8 mm (≈9.4 mm/h), entre 77 y 78 h 6.7 mm y entre 78 y 79 h solo 0.5 mm, o sea, a las 06:00 el chubasco ya estaba amainando. La ventana de h = 3 h (75 a 81 h) mezcla el chubasco de las 03:00–05:00 con la calma posterior y sobreestima la intensidad a las 06:00 en 0.9000 mm/h. Como P(t) no es suave en ese tramo, incluso h = 1 h es solo una aproximación.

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

**Interpretación:** El río subió más rápido el 23 de junio (t = 1, +2204.3900 (m³/s)/día) y bajó más rápido el 26 de junio (t = 4, −1398.2450 (m³/s)/día). Q′(t) cambia de signo (de + a −) entre t = 2 (24 de junio) y t = 3 (25 de junio): en ese intervalo el río alcanzó su máximo y comenzó a descender, lo que es coherente con el peak t* = 2.4419 días (24 de junio, 10:36 GMT) de la Pregunta 2. Si se interpola linealmente el cero de Q′ entre t = 2 y t = 3, se obtiene t ≈ 2 + 884.2250 / (884.2250 + 975.4700) ≈ 2.4755 días, muy cerca del t* de la P2. Además, la subida fue más rápida que la bajada (2204.39 contra 1398.25 (m³/s)/día), típico de una crecida: el río sube bruscamente con la lluvia y luego se vacía lentamente.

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

**Interpretación:** Simpson 1/3, Simpson 3/8 y Newton-Cotes n = 4 integran t³ sin error, pero solo n = 4 integra t⁵ exactamente. Esto coincide con el grado de precisión de cada regla (exactas hasta polinomios de grado 1, 3, 3 y 5) y con su orden de error global: O(h²), O(h⁴), O(h⁴) y O(h⁶). La prueba confirma que la implementación propia de cada regla es correcta antes de aplicarla a los datos.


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

**Interpretación:** Simpson usa parábolas y da 13.8743 Mm³ más que el Trapecio (+0.52 %). Cerca del peak la curva es cóncava, por lo que las rectas del Trapecio quedan por debajo de ella y subestiman el volumen.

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

**Interpretación:** Difiere de Simpson 1/3 en solo 0.0856 Mm³ (≈0.003 %). Ambas reglas tienen error O(h⁴), así que era esperable que coincidieran; que dos agrupaciones distintas de los nodos den casi el mismo resultado aumenta la confianza en el volumen.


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

**Interpretación:** Aunque es de mayor orden (O(h⁶)), da 6.1659 Mm³ menos que Simpson 1/3. El bloque [0, 4] contiene la subida brusca y el peak, y un polinomio de grado 4 ajustado a datos así puede oscilar entre los nodos.


### Resumen de volúmenes

| Regla | Tramos por bloque | N° de bloques | Error global | V [Mm³] | Diferencia con Simpson 1/3 [Mm³] |
|---|---|---|---|---|---|
| Trapecio | 1 | 12 | O(h²) | 2652.2549 | -13.8743 |
| Simpson 1/3 | 2 | 6 | O(h⁴) | 2666.1292 | 0.0000 |
| Simpson 3/8 | 3 | 4 | O(h⁴) | 2666.2148 | 0.0856 |
| Newton-Cotes n = 4 | 4 | 3 | O(h⁶) | 2659.9633 | -6.1659 |

**Interpretación:** Los cuatro valores quedan entre 2652.2549 y 2666.2148 Mm³: la diferencia máxima es 13.9599 Mm³ (≈0.5 %). Al pasar de O(h²) (Trapecio) a O(h⁴) (Simpson) el resultado sube 13.8743 Mm³, pero entre las dos reglas O(h⁴) cambia solo 0.0856 Mm³, lo que indica que el resultado converge. La regla O(h⁶) no sigue en la misma dirección (baja 6.1659 Mm³) porque su cota de error exige una sexta derivada acotada, algo que una crecida con subida brusca no cumple con h = 1 día. En la práctica, las cuatro reglas entregan el mismo volumen con un 0.5 % de diferencia.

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

**Interpretación:** El exceso equivale a más de una vez y media la capacidad del embalse Colbún (154.6704 %): el temporal hizo pasar por el Maule, en 12 días, agua suficiente para llenar Colbún completo y la mitad de otro. El caudal que habría pasado sin temporal es solo cerca del 10 % del volumen total (278.0179 de 2666.1292 Mm³).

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

**Interpretación:** En 4 días cayeron 36.1456 millones de m³ sobre la comuna de Talca (≈14 458 piscinas olímpicas). El volumen que evacuó el Maule en 12 días (2666.1292 Mm³, Pregunta 4) es unas 74 veces mayor (2666.1292 / 36.1456 ≈ 73.76), porque el río recoge la lluvia de toda su cuenca, del orden de 20 000 km², y no solo la de los 232 km² de Talca.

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

**Explicación:** la intensidad es la derivada de la lluvia acumulada, i(t) = P'(t). Entonces P es una primitiva de i, y por el Teorema Fundamental del Cálculo, la integral de i entre 0 y 96 h es P(96) − P(0): integrar la tasa de variación devuelve el cambio total de la cantidad acumulada.


$$\int_0^{96} i(t)\,dt = \int_0^{96} P'(t)\,dt = P(96) - P(0)$$

**Comprobación numérica** (intensidad media de cada intervalo de 3 h multiplicada por 3 h, sumada en los 32 intervalos):

- Σ i_k · Δt = 155.8000 mm
- P(96) - P(0) = 155.8000 - 0.0000 = 155.8000 mm

La suma Σ i_k·Δt es telescópica: cada (P(t_{k+1}) − P(t_k)) se cancela con el siguiente y solo quedan P(96) − P(0); es la versión discreta del TFC.

**Relación con la Pregunta 3 y la Pregunta 4:** En la P3 se deriva: de la lluvia acumulada P(t) [mm] se obtiene la intensidad i(t) = P′(t) [mm/h]. En la P4 se integra: el caudal Q(t) es una tasa [m³/s] y su integral en el tiempo es el volumen evacuado [m³]. Por el TFC, derivar e integrar son operaciones inversas: la P3 va de la cantidad acumulada a su tasa, y la P4 y la P5.3 van de la tasa a la cantidad acumulada.

### 5.4 ¿Qué volumen de la Pregunta 4 es más confiable? (máximo 6 líneas)

**Respuesta:** Consideramos más confiable **Simpson 1/3 (2666.1292 Mm³)**. Por orden de error, Simpson (O(h⁴)) supera al Trapecio (O(h²)), y coincide con Simpson 3/8 (diferencia de 0.0856 Mm³), lo que indica convergencia. Newton-Cotes n = 4 tiene mejor orden (O(h⁶)), pero esa cota supone que Q es suave, y en el bloque [0, 4] la subida brusca hace que su polinomio de grado 4 se aleje 6.1659 Mm³. Además, cada Q es un promedio diario y no una medición instantánea: la incertidumbre de los datos es mayor que la diferencia entre reglas (≈0.5 %), así que subir el orden no aporta precisión real. Simpson 1/3 equilibra precisión y estabilidad.

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | Pregunta 5 y organización del repositorio | Claude (Claude Opus 5.5) | "ahora quiero que analices el repositorio y me indiques si hay algun tipo de error" | Nueva versión de p5_volumenes.py que usa la clase Newton de Manuel, y el diagnóstico de que las clases de P1 a P3 aún no imprimían ni guardaban resultados. | Ejecutamos p5_volumenes.py después de unir la rama de Manuel y calculamos a mano 155.8 · 0.001 · 232000000 = 36145600 m³, igual al script. |
| 2 | Enunciado y planificación (todas las preguntas) | Claude (Claude Opus 5.5) | «COMPLETAR: pegar aquí el prompt textual usado para analizar el enunciado y planificar el trabajo» | «COMPLETAR» | «COMPLETAR» |
| 3 | P4 y P5.1 (interpretaciones) | Claude (Claude Opus 5.5) | «COMPLETAR: pegar el prompt textual con que se pidieron comparaciones para las interpretaciones (ej. las 74 veces)» | La comparación de que el río evacuó unas 74 veces el agua caída sobre Talca. | Calculamos 2666.1292 / 36.1456 ≈ 73.76 con calculadora. |
| 4 | Revisión completa contra la rúbrica (P1 a P5, README) | Google Antigravity (Claude Opus 5.5) | "Analiza este zip con todo el contenido de mi evaluacion U4. Verifica mi proyecto junto a la rubrica de evalaucion y dime que nota me pondrias, que tengo que modificar para alcanzar la nota 7.0" | El diagnóstico de que las secciones P1 a P3 del informe estaban vacías, que el nombre del repositorio no seguía el formato y que p1, p2 y p3 no imprimían nada al ejecutarlos. | Ejecutamos `python src/p1_newton.py`, `p2` y `p3` y confirmamos que no mostraban nada; luego agregamos el bloque `if __name__ == "__main__"` y comprobamos que generan `results/p1..p3_resultados.md`. |
| 5 | P1.3, P1.4, P2.4, P3.1, P3.2, P3.4, P4 (resumen), P5.1, P5.3, P5.4 y README | Google Antigravity (Claude Opus 5.5) | "Esta era el .zip. Realiza el mismo analisis y dime que puntaje tendria por pauta. Adjuntame los archivos que tenga que modificar para obtener la nota maxima, manteniendo los patrones, diseño y arquitectura de mi sistema" | Corrección de interpretaciones: el signo del error en 1.3 (el valor real predicho es ≈83.41 mm, no 82.41 mm), P(78) = 148.2 mm (no 136.2 mm), día de mayor bajada t = 4 (no día 3), cierre del resumen de la P4 y de la P5.4, y actualización del README. | Revisamos cada corrección con nuestros datos: E(48) = P(48) − N(48) > 0 implica P real > N; leímos P(78) = 148.2 mm en la Tabla 1; recalculamos 2 + 884.225/1859.695 ≈ 2.4755; ejecutamos los 5 scripts y comparamos cada valor con el informe (±0.01). |

### Verificación y límites de la IA

- **Dependencia entre scripts:** la primera versión de `p5_volumenes.py` importaba la función `estimar_P48` desde una versión de `p1_newton.py` que finalmente no usamos, porque la P1 quedó con la clase `Newton` de Manuel. Si la hubiéramos subido así, la P5 habría fallado con un `ImportError`. Hubo que adaptarla, y la verificamos ejecutándola después de unir la rama de Manuel.
- **Cifras para las interpretaciones:** la IA propuso comparaciones como que el río evacuó unas 74 veces el agua que cayó sobre Talca. Las comprobamos con calculadora antes de usarlas: 2666.1292 / 36.1456 ≈ 73.76.
- **Error que detectó la IA en nuestro informe:** en la interpretación de 1.3 habíamos dicho que el valor real sería 0.5 mm *menor* que el estimado. Lo revisamos con la definición del error de interpolación, E(t) = f(t) − N(t): si E > 0, el valor real es *mayor* que N(48). Corregimos la interpretación y, con ello, la comparación de signos de 1.4 quedó coherente.
- **Límite de la IA:** en la revisión final, la IA no pudo ejecutar los scripts en su entorno; recalculó P1 y P4 por su cuenta y revisó el resto a mano. Por eso ejecutamos nosotros los 5 scripts y comparamos cada resultado con el informe antes de entregar.
