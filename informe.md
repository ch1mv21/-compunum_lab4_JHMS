# Informe — Laboratorio 4 de Computación Numérica
## Sistema frontal de junio de 2023 en el Maule

| Integrante | RUT | Sección |
|---|---|---|
| José Herrera | 21.360.734-0 | 2 |
| Manuel Soto | 21.654.142-1 | 2 |

**Repositorio:** https://github.com/ch1mv21/-compunum_lab4_JHMS

> **Convenciones:** todos los resultados usan 4 decimales y llevan unidades (mm, h, m³/s, m³).
> Los valores de este informe salen de los scripts de `src/`; las tablas completas quedan en `results/`.

---

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

Script: `src/p1_newton.py`

### 1.1 Tabla de diferencias divididas hasta orden 4

Nodos S = {39, 42, 45, 51, 54} h (no equiespaciados: falta t = 48 h).

**Fórmula:**

**Tabla de diferencias divididas:**

| i | xᵢ [h] | f[xᵢ] [mm] | Orden 1 | Orden 2 | Orden 3 | Orden 4 |
|---|---|---|---|---|---|---|
| 0 | 39 | 74.4 | | | | |
| 1 | 42 | 77.1 | | | | |
| 2 | 45 | 78.4 | | | | |
| 3 | 51 | 90.6 | | | | |
| 4 | 54 | 96.8 | | | | |

**Interpretación:**

### 1.2 Elección de la fórmula y estimación de P(48)

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

**¿Cambiaría el resultado con la otra fórmula?**

**Interpretación:**

### 1.3 Estimación del error con el nodo t = 57 h

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

**Interpretación:**

### 1.4 Error real con P(48) = 82,4 mm

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

| Error | Valor |
|---|---|
| Error estimado (1.3) | |
| Error real absoluto | |
| Error real relativo | |

**Comparación en magnitud y signo:**

**Hipótesis de la fórmula del error que no se cumple con datos de lluvia:**

---

## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

Script: `src/p2_vandermonde_lagrange.py`

### 2.1 Sistema AX = B con la matriz de Vandermonde

**Planteamiento del sistema:**

**Solución (coeficientes de P₃):**

**Polinomio resultante:**

**Interpretación:**

### 2.2 Forma de Lagrange y verificación en t = 2,5

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

| Forma | P₃(2,5) [m³/s] |
|---|---|
| Vandermonde | |
| Lagrange | |
| Diferencia | |

**Interpretación:**

### 2.3 Peak de la crecida con P₃(t)

**Derivada y ecuación P₃′(t) = 0:**

**Raíces y elección de la raíz física:**

**Resultado:**

| Magnitud | Valor |
|---|---|
| t* [días] | |
| Caudal máximo P₃(t*) [m³/s] | |
| Fecha y hora aproximada | |

**Interpretación:**

### 2.4 Comparación con el polinomio de grado 2 por S = {1, 2, 3}

**Fórmula:**

**Resultado:**

| Polinomio | Nodos | t* [días] | Caudal máximo [m³/s] | Fecha y hora | ¿Interpolación o extrapolación? |
|---|---|---|---|---|---|
| Grado 3 | {0, 1, 2, 3} | | | | |
| Grado 2 | {1, 2, 3} | | | | |

**Interpretación:**

---

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

Script: `src/p3_derivacion.py`

### 3.1 Intensidad de la lluvia con la fórmula central de 3 puntos (h = 3 h)

**Fórmula:**

**Tabla:**

| t [h] | 6 | 18 | 30 | 54 | 78 |
|---|---|---|---|---|---|
| P′(t) [mm/h] | | | | | |

**Momento de mayor intensidad:**

**Interpretación:**

### 3.2 P′(78) con h = 1 h

**Reemplazo de valores:**

**Resultado y comparación con h = 3 h:**

**¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio y por qué?**

### 3.3 Conversión a metros cúbicos por hora sobre la comuna de Talca

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

**Interpretación:**

### 3.4 Tasa de variación del caudal Q′(t) (h = 1 día)

**Fórmula:**

**Tabla:**

| t [días] | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Q′(t) [(m³/s)/día] | | | | | | | |

**Día en que el río subió más rápido:**

**Día en que el río bajó más rápido:**

**Cambio de signo de Q′ y relación con el peak de la Pregunta 2:**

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

**Interpretación:** los cuatro valores quedan entre 2652 y 2666 Mm^3, con una diferencia de cerca de 0,5%. Comparando cuánto cambia el resultado entre las distintas reglas de orden. 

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

**Interpretación:** en 4 días cayeron 36, 1 millon de m^3 sobre la comuna. Comparando con la pregunta 4, que dice que el río evacuó unas 74 veces más agua (2666 Mm^3), porque recoge la lluvia de toda la cuenca y no solo la de Talca. 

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

---

## Prompts utilizados
| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | Pregunta 5 y organización del repositorio | Claude (Claude Opus 5.5) | "quiero que ahora analices el repositorio y me indiques que es lo que falta, lo otro es que te quiero preguntar si es que es necesario que yo tenga mi rama? lo pregunto por que entro a github en el repo que estamos usando y no veo mi rama. veamos como seguimos este trabajo." | Diagnóstico de que las clases de P1 a P3 aún no imprimían ni guardaban resultados. | Ejecutamos p5_volumenes.py después de unir la rama de Manuel y calculamos a mano 155.8 · 0.001 · 232000000 = 36145600 m³, igual al script. |


### Verificación y límites de la IA

- **Dependencia entre scripts:** la primera versión de `p5_volumenes.py` importaba la función `estimar_P48` desde una versión de `p1_newton.py` que finalmente no usamos, porque la P1 quedó con la clase `Newton` de Manuel. Si la hubiéramos subido así, la P5 habría fallado con un `ImportError`. Hubo que adaptarla, y la verificamos ejecutándola después de unir la rama de Manuel.
- **Cifras para las interpretaciones:** la IA propuso comparaciones como que el río evacuó unas 74 veces el agua que cayó sobre Talca. Las comprobamos con calculadora antes de usarlas: 2666.1292 / 36.1456 ≈ 73.76.
- **Corrección de errores de sintaxis:** usamos la IA para verificar si los códigos que teniamos desarrollado en python estaban bien o contaban con errores. Esta corrigio el orden de llamada de funciones y, al momento de ejecutar los códigos, estos funcionaban. 


