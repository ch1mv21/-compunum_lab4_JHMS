"""
Autores: Jose Herrera, Manuel Soto
Asignatura: Computacion numerica
Fecha: 12/12/2026

Pregunta 5 - Metros cubicos llovidos sobre Talca y analisis critico.

Calcula el volumen de agua que cayo sobre la comuna de Talca en los 4 dias,
la lluvia del 23 y del 24 de junio con el P(48) estimado (Pregunta 1) y con el
real, e ilustra numericamente que P(96) - P(0) es la integral de la intensidad.

Depende de src/p1_newton.py: usa la clase Newton de la Pregunta 1 para
estimar P(48) con los mismos nodos S = {39, 42, 45, 51, 54}.

Uso (desde la raiz del repositorio):
    python src/p5_volumenes.py

Salida: imprime el desarrollo en la consola y lo guarda en results/p5_resultados.md
"""

import csv
import sys
from pathlib import Path

from p1_newton import Newton   # clase de la Pregunta 1 (diferencias divididas)

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO_DATOS = RAIZ / "data" / "lluvia_talca.csv"
ARCHIVO_SALIDA = RAIZ / "results" / "p5_resultados.md"

NODOS_P1 = [39, 42, 45, 51, 54]  # nodos usados en la Pregunta 1 [h]
P48_REAL = 82.4                  # dato recuperado desde el respaldo [mm]

SUPERFICIE_KM2 = 232.0          # superficie de la comuna de Talca [km2]
M2_POR_KM2 = 1_000_000          # 1 km2 = 10^6 m2
M_POR_MM = 0.001                # 1 mm de lluvia = 0,001 m3 por m2
PISCINA_M3 = 2500.0             # piscina olimpica [m3]


def leer_lluvia(ruta=ARCHIVO_DATOS):
    """Devuelve un diccionario {t [h]: P(t) [mm]} sin la fila vacia de t = 48."""
    P = {}
    with open(ruta, encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            if fila["P_mm"].strip():
                P[int(fila["t_h"])] = float(fila["P_mm"])
    return P


def estimar_P48(P):
    """P(48) [mm] con el polinomio de Newton de la Pregunta 1 (formula recomendada)."""
    polinomio = Newton(NODOS_P1, [P[t] for t in NODOS_P1])
    return polinomio.evaluar(48)


def volumen_llovido(lluvia_mm, superficie_km2=SUPERFICIE_KM2):
    """V [m3] = lluvia [mm] * 0,001 [m/mm] * superficie [m2]."""
    return lluvia_mm * M_POR_MM * superficie_km2 * M2_POR_KM2


def lluvia_por_dia(P, P48):
    """Lluvia del 23 (t = 24 a 48 h) y del 24 de junio (t = 48 a 72 h) [mm]."""
    return P48 - P[24], P[72] - P48


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    lineas = []

    def out(texto=""):
        print(texto)
        lineas.append(texto)

    P = leer_lluvia()
    P48_est = estimar_P48(P)

    out("# Pregunta 5 - Volúmenes llovidos (resultados generados por src/p5_volumenes.py)")
    out()

    # ------------------------------------------------------------- 5.1
    out("## 5.1 Volumen total llovido sobre la comuna de Talca")
    out()
    superficie_m2 = SUPERFICIE_KM2 * M2_POR_KM2
    V = volumen_llovido(P[96])
    piscinas = V / PISCINA_M3
    out("Fórmula: V = P(96) · 0,001 m/mm · A;   piscinas = V / 2.500 m³")
    out()
    out(f"- A = {SUPERFICIE_KM2:.4f} km² · 10^6 m²/km² = {superficie_m2:.4f} m²")
    out(f"- V = {P[96]:.4f} mm · 0.001 m/mm · {superficie_m2:.4f} m² = **{V:.4f} m³**")
    out(f"- Piscinas = {V:.4f} m³ / {PISCINA_M3:.4f} m³ = **{piscinas:.4f} piscinas olímpicas**")
    out()

    # ------------------------------------------------------------- 5.2
    out("## 5.2 Lluvia del 23 y del 24 de junio")
    out()
    out("Fórmulas: lluvia del 23 = P(48) - P(24);  lluvia del 24 = P(72) - P(48)")
    out()
    d23_est, d24_est = lluvia_por_dia(P, P48_est)
    d23_real, d24_real = lluvia_por_dia(P, P48_REAL)
    out(f"- Con P(48) estimado = {P48_est:.4f} mm: 23 jun = {P48_est:.4f} - {P[24]:.4f} = {d23_est:.4f} mm; "
        f"24 jun = {P[72]:.4f} - {P48_est:.4f} = {d24_est:.4f} mm")
    out(f"- Con P(48) real = {P48_REAL:.4f} mm: 23 jun = {P48_REAL:.4f} - {P[24]:.4f} = {d23_real:.4f} mm; "
        f"24 jun = {P[72]:.4f} - {P48_REAL:.4f} = {d24_real:.4f} mm")
    out()
    out("| Día | Con P(48) estimado [mm] | Con P(48) real = 82,4 mm [mm] | Diferencia (real - estimado) [mm] |")
    out("|---|---|---|---|")
    out(f"| 23 de junio | {d23_est:.4f} | {d23_real:.4f} | {d23_real - d23_est:.4f} |")
    out(f"| 24 de junio | {d24_est:.4f} | {d24_real:.4f} | {d24_real - d24_est:.4f} |")
    out(f"| Suma 23 + 24 | {d23_est + d24_est:.4f} | {d23_real + d24_real:.4f} | "
        f"{(d23_real + d24_real) - (d23_est + d24_est):.4f} |")
    out()

    # ------------------------------------------------------------- 5.3
    out("## 5.3 P(96) - P(0) como integral de la intensidad (ilustración numérica)")
    out()
    tiempos = list(range(0, 97, 3))
    serie = dict(P)
    serie[48] = P48_REAL
    out("Intensidad media en cada intervalo de 3 h: i_k = (P(t_k+1) - P(t_k)) / 3 h. "
        "Sumando i_k · 3 h sobre los 32 intervalos (regla de rectángulos):")
    out()
    integral = sum((serie[b] - serie[a]) / 3 * 3 for a, b in zip(tiempos[:-1], tiempos[1:]))
    out(f"- Σ i_k · Δt = {integral:.4f} mm")
    out(f"- P(96) - P(0) = {P[96]:.4f} - {P[0]:.4f} = {P[96] - P[0]:.4f} mm")
    out()
    out("Ambos valores coinciden (la suma es telescópica), tal como dice el Teorema Fundamental del Cálculo.")
    out()

    ARCHIVO_SALIDA.parent.mkdir(exist_ok=True)
    ARCHIVO_SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"\n[Resultados guardados en {ARCHIVO_SALIDA.relative_to(RAIZ)}]")


if __name__ == "__main__":
    main()
