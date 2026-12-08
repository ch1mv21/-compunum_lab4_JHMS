# Pregunta 2 - Vandermonde y Lagrange (generado por main.py)

## 2.1 Sistema AX = B con la matriz de Vandermonde

P₃(t) = a₃t³ + a₂t² + a₁t + a₀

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

## 2.2 Forma de Lagrange y verificación en t = 2,5

P₃(t) = 1072.9900*(t-1)(t-2)(t-3)/(-6) + 3442.5000*(t-0)(t-2)(t-3)/(2) + 5481.7700*(t-0)(t-1)(t-3)/(-2) + 5210.9500*(t-0)(t-1)(t-2)/(6)

| Forma | P₃(2,5) [m³/s] |
|---|---|
| Vandermonde | 5758.8619 |
| Lagrange | 5758.8619 |
| Diferencia | 1.82e-12 |

## 2.3 Peak de la crecida con P₃(t)

- P₃′(t) = -989.9250 t^2 + 1649.6100 t + 1874.6800
- Raíces de P₃′(t) = 0 y su clasificación (P₃″ < 0 -> máximo):

| t [días] | P₃(t) [m³/s] | P₃″(t) | Tipo | ¿Dentro de [0, 3]? |
|---|---|---|---|---|
| -0.7755 | 269.1093 | 3185.0249 | minimo | no |
| 2.4419 | 5764.2986 | -3185.0249 | maximo | sí |

- Se elige la raíz que es máximo y cae dentro del intervalo de datos: **t\* = 2.4419 días**
- **Caudal máximo P₃(t\*) = 5764.2986 m³/s**
- Fecha y hora aproximada (t = 0 es el 22-jun 00:00 GMT): **24-06-2023 10:36**

## 2.4 Comparación con el polinomio de grado 2 por S = {1, 2, 3}

- P₂(t) = -1155.0450 t^2 + 5504.4050 t - 906.8600
- P₂′(t) = -2310.0900 t + 5504.4050

| Polinomio | Nodos | t* [días] | Caudal máximo [m³/s] | Fecha y hora | ¿Interpolación o extrapolación? |
|---|---|---|---|---|---|
| Grado 3 | {0, 1, 2, 3} | 2.4419 | 5764.2986 | 24-06-2023 10:36 | interpolacion |
| Grado 2 | {1, 2, 3} | 2.3828 | 5650.9958 | 24-06-2023 09:11 | interpolacion |

- Diferencia de peaks: 0.0592 días (1.4197 h) y 113.3027 m³/s

## Verificación

- NumPy (polyfit grado 3): -329.9750, 824.8050, 1874.6800, 1072.9900
- Propio (Vandermonde):    -329.9750, 824.8050, 1874.6800, 1072.9900
- Diferencia máxima entre coeficientes: 5.23e-12

