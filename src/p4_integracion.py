"""
Autores: Jose Herrera, Manuel Soto
Asignatura: Computacion numerica
Fecha: 12/12/2026

Pregunta 4 - Cuantos metros cubicos evacuo el Maule (Newton-Cotes por tramos).

Aproxima V = integral de Q(t) dt entre t = 0 y t = 12 dias (13 nodos, h = 1 dia
= 86.400 s) con cuatro formulas cerradas de Newton-Cotes aplicadas por bloques:
Trapecio, Simpson 1/3, Simpson 3/8 y Newton-Cotes n = 4 (regla de Boole).
Luego compara el exceso de volumen con la capacidad del embalse Colbun.

Uso (desde la raiz del repositorio):
    python src/p4_integracion.py

Salida: imprime el desarrollo en la consola y lo guarda en results/p4_resultados.md
"""

import csv
import sys
from pathlib import Path

import numpy as np  # solo se usa para VERIFICAR el resultado, no para calcularlo

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO_DATOS = RAIZ / "data" / "caudal_maule.csv"
ARCHIVO_SALIDA = RAIZ / "results" / "p4_resultados.md"

T_INICIO, T_FIN = 0, 12          # dias (22 de junio al 4 de julio)
H_SEGUNDOS = 86_400              # 1 dia = 86.400 s
Q_BASE = 268.15                  # caudal sin temporal [m3/s]
CAPACIDAD_COLBUN_MM3 = 1544.0    # capacidad del embalse Colbun [Mm3]

# Formulas cerradas de Newton-Cotes: integral sobre un bloque de n tramos
#   = factor * h * (w0 f0 + w1 f1 + ... + wn fn)
REGLAS = {
    "Trapecio":           {"n": 1, "factor": (1, 2),  "pesos": [1, 1],             "texto_factor": "h/2",   "error": "O(h²)"},
    "Simpson 1/3":        {"n": 2, "factor": (1, 3),  "pesos": [1, 4, 1],          "texto_factor": "h/3",   "error": "O(h⁴)"},
    "Simpson 3/8":        {"n": 3, "factor": (3, 8),  "pesos": [1, 3, 3, 1],       "texto_factor": "3h/8",  "error": "O(h⁴)"},
    "Newton-Cotes n = 4": {"n": 4, "factor": (2, 45), "pesos": [7, 32, 12, 32, 7], "texto_factor": "2h/45", "error": "O(h⁶)"},
}


# ---------------------------------------------------------------------------
# Lectura de datos
# ---------------------------------------------------------------------------
def leer_caudal(ruta=ARCHIVO_DATOS):
    """Devuelve un diccionario {t [dias]: Q(t) [m3/s]}."""
    Q = {}
    with open(ruta, encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            Q[int(fila["t_dias"])] = float(fila["Q_m3s"])
    return Q


# ---------------------------------------------------------------------------
# Metodo: Newton-Cotes cerrada aplicada por bloques (implementacion propia)
# ---------------------------------------------------------------------------
def newton_cotes_por_bloques(valores, h, regla):
    """
    Aplica la regla cerrada en bloques consecutivos de `regla["n"]` tramos.

    valores: f(t0), f(t1), ..., f(tm) en nodos equiespaciados (m divisible por n)
    h: paso entre nodos (en segundos, para obtener m3 desde m3/s)
    Devuelve (total, lista de bloques) donde cada bloque es
    (indice_inicio, indice_fin, valores_del_bloque, aporte).
    """
    n = regla["n"]
    tramos = len(valores) - 1
    if tramos % n != 0:
        raise ValueError(f"{tramos} tramos no se pueden dividir en bloques de {n}")
    num, den = regla["factor"]
    bloques = []
    for inicio in range(0, tramos, n):
        f_bloque = valores[inicio:inicio + n + 1]
        suma_ponderada = sum(w * f for w, f in zip(regla["pesos"], f_bloque))
        aporte = num * h / den * suma_ponderada
        bloques.append((inicio, inicio + n, f_bloque, aporte))
    total = sum(b[3] for b in bloques)
    return total, bloques


def trapecio(valores, h):
    return newton_cotes_por_bloques(valores, h, REGLAS["Trapecio"])


def simpson_13(valores, h):
    return newton_cotes_por_bloques(valores, h, REGLAS["Simpson 1/3"])


def simpson_38(valores, h):
    return newton_cotes_por_bloques(valores, h, REGLAS["Simpson 3/8"])


def newton_cotes_4(valores, h):
    return newton_cotes_por_bloques(valores, h, REGLAS["Newton-Cotes n = 4"])


def calcular_volumenes():
    """Volumenes [m3] con las cuatro reglas. Lo puede importar src/p5_volumenes.py."""
    Q = leer_caudal()
    valores = [Q[t] for t in range(T_INICIO, T_FIN + 1)]
    return {nombre: newton_cotes_por_bloques(valores, H_SEGUNDOS, regla)[0]
            for nombre, regla in REGLAS.items()}


# ---------------------------------------------------------------------------
# Formato de salida
# ---------------------------------------------------------------------------
def mm3(v_m3):
    """m3 -> millones de m3 (Mm3)."""
    return v_m3 / 1e6


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    lineas = []

    def out(texto=""):
        print(texto)
        lineas.append(texto)

    Q = leer_caudal()
    t_nodos = list(range(T_INICIO, T_FIN + 1))
    valores = [Q[t] for t in t_nodos]
    h = H_SEGUNDOS

    out("# Pregunta 4 - Newton-Cotes por bloques (resultados generados por src/p4_integracion.py)")
    out()
    out(f"V = ∫ Q(t) dt entre t = {T_INICIO} y t = {T_FIN} días; {len(t_nodos)} nodos; "
        f"h = 1 día = {h} s. Como Q está en m³/s y h en s, cada regla entrega m³.")
    out()
    out("| t [días] | " + " | ".join(str(t) for t in t_nodos) + " |")
    out("|---|" + "---|" * len(t_nodos))
    out("| Q(t) [m³/s] | " + " | ".join(f"{q:.2f}" for q in valores) + " |")
    out()

    # ---------------------------------------------- prueba del metodo
    out("## Prueba del método con funciones de integral conocida (h = 1, intervalo [0, 12])")
    out()
    pruebas = (("t³", lambda t: t ** 3, 12 ** 4 / 4), ("t⁵", lambda t: t ** 5, 12 ** 6 / 6))
    out("| Regla | ∫t³ (exacto = 5184) | Error | ∫t⁵ (exacto = 497664) | Error |")
    out("|---|---|---|---|---|")
    for nombre, regla in REGLAS.items():
        fila = f"| {nombre} |"
        for _, funcion, exacto in pruebas:
            aprox, _ = newton_cotes_por_bloques([funcion(t) for t in range(13)], 1, regla)
            fila += f" {aprox:.4f} | {aprox - exacto:.4f} |"
        out(fila)
    out()
    out("Simpson 1/3, Simpson 3/8 y n = 4 integran t³ sin error; solo n = 4 integra t⁵ sin error.")
    out()

    # ---------------------------------------------- 4.1 a 4.4
    volumenes = {}
    incisos = {"Trapecio": "4.1", "Simpson 1/3": "4.2", "Simpson 3/8": "4.3", "Newton-Cotes n = 4": "4.4"}
    for nombre, regla in REGLAS.items():
        n = regla["n"]
        total, bloques = newton_cotes_por_bloques(valores, h, regla)
        volumenes[nombre] = total
        pesos_txt = " + ".join(f"{w}f{k}" if w != 1 else f"f{k}" for k, w in enumerate(regla["pesos"]))
        out(f"## {incisos[nombre]} {nombre} ({len(bloques)} bloques de {n} tramo{'s' if n > 1 else ''})")
        out()
        out(f"Fórmula por bloque: ∫ ≈ {regla['texto_factor']} · [{pesos_txt}]")
        out()
        out("| Bloque | Intervalo [días] | Reemplazo de valores | Aporte [m³] | Aporte [Mm³] |")
        out("|---|---|---|---|---|")
        num, den = regla["factor"]
        for b, (i0, i1, f_bloque, aporte) in enumerate(bloques, start=1):
            terminos = " + ".join(f"{w}·{f:.2f}" if w != 1 else f"{f:.2f}"
                                  for w, f in zip(regla["pesos"], f_bloque))
            factor_txt = f"{num}·{h}/{den}" if num != 1 else f"{h}/{den}"
            out(f"| {b} | [{t_nodos[i0]}, {t_nodos[i1]}] | ({factor_txt})·[{terminos}] | "
                f"{aporte:.4f} | {mm3(aporte):.4f} |")
        out()
        out(f"**V ({nombre}) = {total:.4f} m³ = {mm3(total):.4f} Mm³**")
        out()

    # ---------------------------------------------- resumen
    out("## Resumen de volúmenes")
    out()
    referencia = volumenes["Simpson 1/3"]
    out("| Regla | Tramos por bloque | N° de bloques | Error global | V [Mm³] | Diferencia con Simpson 1/3 [Mm³] |")
    out("|---|---|---|---|---|---|")
    for nombre, regla in REGLAS.items():
        v = volumenes[nombre]
        out(f"| {nombre} | {regla['n']} | {12 // regla['n']} | {regla['error']} | "
            f"{mm3(v):.4f} | {mm3(v - referencia):.4f} |")
    out()

    # ---------------------------------------------- 4.5
    out("## 4.5 Exceso de volumen y comparación con el embalse Colbún")
    out()
    dias = T_FIN - T_INICIO
    v_base = Q_BASE * dias * h
    exceso = referencia - v_base
    porcentaje = mm3(exceso) / CAPACIDAD_COLBUN_MM3 * 100
    out(f"- Volumen sin temporal: {Q_BASE} m³/s · {dias} días · {h} s/día = {v_base:.4f} m³ = {mm3(v_base):.4f} Mm³")
    out(f"- Exceso: {mm3(referencia):.4f} - {mm3(v_base):.4f} = {mm3(exceso):.4f} Mm³")
    out(f"- Porcentaje de Colbún: {mm3(exceso):.4f} / {CAPACIDAD_COLBUN_MM3:.4f} · 100 = {porcentaje:.4f} %")
    out()
    out("| Magnitud | Valor [Mm³] |")
    out("|---|---|")
    out(f"| Volumen con Simpson 1/3 (4.2) | {mm3(referencia):.4f} |")
    out(f"| Volumen sin temporal (268,15 m³/s durante 12 días) | {mm3(v_base):.4f} |")
    out(f"| Exceso | {mm3(exceso):.4f} |")
    out(f"| Exceso como % de la capacidad de Colbún (1.544 Mm³) | {porcentaje:.4f} % |")
    out()

    # ---------------------------------------------- verificacion
    out("## Verificación")
    out()
    trapezoide = getattr(np, "trapezoid", None) or np.trapz
    v_np = trapezoide(valores, dx=h)
    out(f"- Trapecio con NumPy: {mm3(v_np):.4f} Mm³ (diferencia {abs(v_np - volumenes['Trapecio']):.2e} m³)")
    out("- Cada regla cerrada equivale a integrar exactamente el polinomio que interpola el bloque. "
        "Verificación con np.polyfit + np.polyint por bloque:")
    for nombre, regla in REGLAS.items():
        n = regla["n"]
        total_np = 0.0
        for inicio in range(0, 12, n):
            ts = np.array(t_nodos[inicio:inicio + n + 1], dtype=float) * h
            coef = np.polyfit(ts, valores[inicio:inicio + n + 1], n)
            primitiva = np.polyint(coef)
            total_np += np.polyval(primitiva, ts[-1]) - np.polyval(primitiva, ts[0])
        out(f"  - {nombre}: {mm3(total_np):.4f} Mm³ (diferencia relativa "
            f"{abs(total_np - volumenes[nombre]) / volumenes[nombre]:.2e})")
    out()

    ARCHIVO_SALIDA.parent.mkdir(exist_ok=True)
    ARCHIVO_SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"\n[Resultados guardados en {ARCHIVO_SALIDA.relative_to(RAIZ)}]")


if __name__ == "__main__":
    main()
