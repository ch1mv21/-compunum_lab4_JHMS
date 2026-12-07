# Informe — Laboratorio 4 de Computación Numérica
## Sistema frontal de junio de 2023 en el Maule

| Integrante | RUT | Sección |
|---|---|---|
| José Herrera | [21.360.734-0] | [2] |
| Manuel Soto | [21.654.142-1] | [2] |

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

Script: `src/p4_integracion.py`

V = ∫ Q(t) dt entre t = 0 y t = 12 días, con h = 1 día = 86.400 s.

<!-- Para cada regla, muestren el aporte de cada bloque (la rúbrica pide las reglas "por bloques"). -->

### 4.1 Regla del Trapecio (12 tramos)

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

### 4.2 Regla de Simpson 1/3 (6 bloques de 2 tramos)

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

### 4.3 Regla de Simpson 3/8 (4 bloques de 3 tramos)

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

### 4.4 Newton-Cotes cerrada n = 4 (3 bloques de 4 tramos)

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

### Resumen de volúmenes

| Regla | Tramos por bloque | N° de bloques | V [Mm³] |
|---|---|---|---|
| Trapecio | 1 | 12 | |
| Simpson 1/3 | 2 | 6 | |
| Simpson 3/8 | 3 | 4 | |
| Newton-Cotes n = 4 | 4 | 3 | |

**Interpretación:**

### 4.5 Exceso de volumen y comparación con el embalse Colbún

**Fórmula:**

**Reemplazo de valores:**

**Resultado:**

| Magnitud | Valor [Mm³] |
|---|---|
| Volumen con Simpson 1/3 (4.2) | |
| Volumen sin temporal (268,15 m³/s durante 12 días) | |
| Exceso | |
| Exceso como % de la capacidad de Colbún (1.544 Mm³) | |

**Interpretación:**

---

## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

Script: `src/p5_volumenes.py`

### 5.1 Volumen total llovido sobre la comuna de Talca

**Fórmula:**

**Reemplazo de valores:**

**Resultado (m³ y piscinas olímpicas de 2.500 m³):**

**Interpretación:**

### 5.2 Lluvia del 23 y del 24 de junio

**Fórmula:**

**Resultado:**

| Día | Con P(48) estimado [mm] | Con P(48) real = 82,4 mm [mm] | Diferencia [mm] |
|---|---|---|---|
| 23 de junio | | | |
| 24 de junio | | | |

**Interpretación:**

### 5.3 P(96) − P(0) como integral de la intensidad

**Explicación:**

**Relación con la Pregunta 3 y la Pregunta 4:**

### 5.4 ¿Qué volumen de la Pregunta 4 es más confiable? (máximo 6 líneas)

**Respuesta:**

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usó de la respuesta | Cómo lo verificó |
|---|---|---|---|---|---|
| 1 | General: lectura del enunciado (se adjuntó el PDF) | Claude (Claude Opus 5.5) | "Ayudame con un trabajo sobre el ramo de computacion numerica, necesito que analices el archivo pdf que te deje adjunto, me des las indicaciones sobre lo que tenemos que hacer en el proyecto, además el profesor indico que se puede en parejas, los integrantes son: José Herrera y Manuel Soto." | [completar] | [completar] |
| 2 | General: planificación del trabajo | Claude (Claude Opus 5.5) | "Quiero que tomes todo en cuenta y hagas una planificación certera sobre este laboratorio. Indicame paso a paso sobre como debo seguir." | [completar] | [completar] |
| 3 | Entrega: revisión del repositorio | Claude (Claude Opus 5.5) | "https://github.com/ch1mv21/-compunum_lab4_JHMS este es el enlace del repositorio que hicimos para este trabajo, analizalo y dime que es lo que podemos hacer para poder avanzar." | [completar] | [completar] |
| 4 | Entrega: README e informe | Claude (Claude Opus 5.5) | "El profesor nos indico que no importaba mucho el nombre del repositorio, pero lo que importaba era que se los integrantes del grupo se detallaran en alguna parte, se podrá en lo que es el informe.md?? Si es así continuemos con los avances que tenemos que hacer, dame los paso a paso." | [completar] | [completar] |

### Verificación y límites de la IA

<!--
Aquí deben señalar al menos un error o límite de la IA que hayan detectado ustedes mismos,
o justificar por qué confiaron en su respuesta. Tiene que ser real y verificable.
-->

[completar]
