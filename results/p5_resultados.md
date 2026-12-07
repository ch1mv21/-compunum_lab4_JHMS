# Pregunta 5 - Volúmenes llovidos (resultados generados por src/p5_volumenes.py)

## 5.1 Volumen total llovido sobre la comuna de Talca

Fórmula: V = P(96) · 0,001 m/mm · A;   piscinas = V / 2.500 m³

- A = 232.0000 km² · 10^6 m²/km² = 232000000.0000 m²
- V = 155.8000 mm · 0.001 m/mm · 232000000.0000 m² = **36145600.0000 m³**
- Piscinas = 36145600.0000 m³ / 2500.0000 m³ = **14458.2400 piscinas olímpicas**

## 5.2 Lluvia del 23 y del 24 de junio

Fórmulas: lluvia del 23 = P(48) - P(24);  lluvia del 24 = P(72) - P(48)

- Con P(48) estimado = 82.9100 mm: 23 jun = 82.9100 - 54.6000 = 28.3100 mm; 24 jun = 114.8000 - 82.9100 = 31.8900 mm
- Con P(48) real = 82.4000 mm: 23 jun = 82.4000 - 54.6000 = 27.8000 mm; 24 jun = 114.8000 - 82.4000 = 32.4000 mm

| Día | Con P(48) estimado [mm] | Con P(48) real = 82,4 mm [mm] | Diferencia (real - estimado) [mm] |
|---|---|---|---|
| 23 de junio | 28.3100 | 27.8000 | -0.5100 |
| 24 de junio | 31.8900 | 32.4000 | 0.5100 |
| Suma 23 + 24 | 60.2000 | 60.2000 | 0.0000 |

## 5.3 P(96) - P(0) como integral de la intensidad (ilustración numérica)

Intensidad media en cada intervalo de 3 h: i_k = (P(t_k+1) - P(t_k)) / 3 h. Sumando i_k · 3 h sobre los 32 intervalos (regla de rectángulos):

- Σ i_k · Δt = 155.8000 mm
- P(96) - P(0) = 155.8000 - 0.0000 = 155.8000 mm

Ambos valores coinciden (la suma es telescópica), tal como dice el Teorema Fundamental del Cálculo.

