"""
Autores: Jose Herrera, Manuel Soto
Asignatura: Computacion numerica
Fecha: 12/12/2026
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))      

import numpy as np                          # solo para VERIFICAR, no para calcular

from p1_newton import Newton
from p2_vandermonde_lagrange import VandermondeLagrange
from p3_derivacion import Derivacion
import p4_integracion
import p5_volumenes


class Reporte:
    """Imprime en consola y acumula las lineas para guardarlas en results/."""

    def __init__(self, nombre_archivo):
        self.ruta = RAIZ / "results" / nombre_archivo
        self.lineas = []

    def out(self, texto=""):
        print(texto)
        self.lineas.append(texto)

    def guardar(self):
        self.ruta.parent.mkdir(exist_ok=True)
        self.ruta.write_text("\n".join(self.lineas) + "\n", encoding="utf-8")
        print(f"\n[Resultados guardados en {self.ruta.relative_to(RAIZ)}]\n")


class Laboratorio4:
    """Resuelve cada pregunta de la pauta usando las clases ya desarrolladas."""

    # Datos fijos de la pauta
    NODOS_P1 = [39, 42, 45, 51, 54]       # [h]
    NODO_EXTRA_P1 = 57                    # [h]
    T_PERDIDO = 48                        # [h]
    P48_REAL = 82.4                       # [mm]
    SUPERFICIE_TALCA_KM2 = 232.0          # [km2]

    def __init__(self):
        self.lluvia = p5_volumenes.leer_lluvia()     # {t [h]: P [mm]}
        self.caudal = p4_integracion.leer_caudal()   # {t [dias]: Q [m3/s]}
        self.t_peak = None                           # lo calcula la pregunta 2

    # ------------------------------------------------------------------
    # Pregunta 1 - Interpolacion de Newton
    # ------------------------------------------------------------------
    def pregunta_1(self):
        r = Reporte("p1_resultados.md")
        out = r.out
        P, t = self.lluvia, self.T_PERDIDO

        out("# Pregunta 1 - Interpolación de Newton (generado por main.py)")
        out()

        # 1.1 tabla de diferencias divididas
        y = [P[x] for x in self.NODOS_P1]
        newton = Newton(self.NODOS_P1, y)
        out("## 1.1 Tabla de diferencias divididas hasta orden 4")
        out()
        out(f"Nodos S = {self.NODOS_P1} h (no equiespaciados).")
        out()
        out(newton.tabla_markdown())
        out()
        out("Coeficientes progresivos f[x0..xk]: "
            + ", ".join(f"{c:.4f}" for c in newton.coef_progresivos()))
        out("Coeficientes regresivos  f[xk..x4]: "
            + ", ".join(f"{c:.4f}" for c in newton.coef_regresivos()))
        out()

        # 1.2 eleccion de formula y P(48)
        forma = newton.formula_recomendada(t)
        d0 = abs(t - newton.x[0])
        dn = abs(t - newton.x[-1])
        p_prog = newton.evaluar_progresiva(t)
        p_regr = newton.evaluar_regresiva(t)
        estimado = newton.evaluar(t, forma)
        out("## 1.2 Elección de la fórmula y estimación de P(48)")
        out()
        out(f"- |t - x0| = |{t} - {newton.x[0]:g}| = {d0:g} h;  |t - x4| = |{t} - {newton.x[-1]:g}| = {dn:g} h")
        out(f"- t = {t} está más cerca de {'x0' if forma == 'progresiva' else 'x4'} "
            f"-> fórmula {forma}")
        out(f"- N(t) = {newton.reemplazo_str(t, forma)}")
        out(f"- **P(48) = {estimado:.4f} mm**")
        out()
        out("| Fórmula | P(48) [mm] |")
        out("|---|---|")
        out(f"| Progresiva | {p_prog:.4f} |")
        out(f"| Regresiva | {p_regr:.4f} |")
        out(f"| Diferencia | {abs(p_prog - p_regr):.2e} |")
        out()
        out("Las dos fórmulas son el mismo polinomio de grado 4 (unicidad del interpolante); "
            "solo cambia el orden de los términos y el arrastre de redondeo.")
        out()

        # 1.3 estimacion del error con el nodo t = 57
        x_nuevo = self.NODO_EXTRA_P1
        f5, producto, error_est = newton.estimar_error(t, x_nuevo, P[x_nuevo])
        out("## 1.3 Estimación del error con el nodo t = 57 h")
        out()
        out(f"- f[x0..x5] = {f5:.6f}")
        out("- (t-x0)(t-x1)(t-x2)(t-x3)(t-x4) = "
            + "·".join(f"({t}-{xk:g})" for xk in newton.x) + f" = {producto:.4f}")
        out(f"- **Error estimado = f[x0..x5]·(t-x0)···(t-x4) = {f5:.6f} · {producto:.4f} = {error_est:.4f} mm**")
        out()

        # 1.4 error real
        e = Newton.errores(self.P48_REAL, estimado)
        out("## 1.4 Error real con P(48) = 82,4 mm")
        out()
        out(f"- Error real = real - estimado = {self.P48_REAL:.4f} - {estimado:.4f} = {e['real']:.4f} mm")
        out(f"- Error absoluto = {e['absoluto']:.4f} mm")
        out(f"- Error relativo = {e['absoluto']:.4f} / {self.P48_REAL:.4f} · 100 = {e['relativo_pct']:.4f} %")
        out()
        out("| Error | Valor |")
        out("|---|---|")
        out(f"| Error estimado (1.3) | {error_est:.4f} mm |")
        out(f"| Error real (con signo) | {e['real']:.4f} mm |")
        out(f"| Error real absoluto | {e['absoluto']:.4f} mm |")
        out(f"| Error real relativo | {e['relativo_pct']:.4f} % |")
        out()
        mismo_signo = (error_est > 0) == (e["real"] > 0)
        out(f"- Magnitudes: |estimado| = {abs(error_est):.4f} mm vs |real| = {e['absoluto']:.4f} mm "
            f"(diferencia {abs(abs(error_est) - e['absoluto']):.4f} mm)")
        out(f"- Signos: {'iguales' if mismo_signo else 'contrarios'} "
            f"(estimado {error_est:+.4f} mm, real {e['real']:+.4f} mm)")
        out()

        # verificacion con NumPy
        coef = np.polyfit(self.NODOS_P1, y, 4)
        p_np = np.polyval(coef, t)
        out("## Verificación")
        out()
        out(f"- NumPy (polyfit grado 4): P(48) = {p_np:.4f} mm "
            f"(diferencia con el método propio: {abs(p_np - estimado):.2e} mm)")
        out()
        r.guardar()

    # ------------------------------------------------------------------
    # Pregunta 2 - Vandermonde y Lagrange
    # ------------------------------------------------------------------
    def pregunta_2(self):
        r = Reporte("p2_resultados.md")
        out = r.out
        Q = self.caudal

        out("# Pregunta 2 - Vandermonde y Lagrange (generado por main.py)")
        out()

        # 2.1 sistema de Vandermonde
        nodos = [0, 1, 2, 3]
        p3 = VandermondeLagrange(nodos, [Q[t] for t in nodos])
        out("## 2.1 Sistema AX = B con la matriz de Vandermonde")
        out()
        out("P₃(t) = a₃t³ + a₂t² + a₁t + a₀")
        out()
        out("| Fila | A (t³, t², t, 1) | B = Q(t) [m³/s] |")
        out("|---|---|---|")
        for xi, fila, bi in zip(p3.x, p3.A, p3.B):
            out(f"| t = {xi:g} | {', '.join(f'{v:g}' for v in fila)} | {bi:.2f} |")
        out()
        nombres = ["a3", "a2", "a1", "a0"]
        for nombre, c in zip(nombres, p3.coef):
            out(f"- {nombre} = {c:.4f}")
        out(f"- **P₃(t) = {p3.polinomio_str(p3.coef)}**")
        out(f"- Residuo máx |AX - B| = {p3.residuo():.2e}")
        out()

        # 2.2 Lagrange y verificacion en t = 2,5
        t = 2.5
        v_vand = p3.evaluar(t)
        v_lag = p3.evaluar_lagrange(t)
        out("## 2.2 Forma de Lagrange y verificación en t = 2,5")
        out()
        out(f"P₃(t) = {p3.lagrange_str()}")
        out()
        out("| Forma | P₃(2,5) [m³/s] |")
        out("|---|---|")
        out(f"| Vandermonde | {v_vand:.4f} |")
        out(f"| Lagrange | {v_lag:.4f} |")
        out(f"| Diferencia | {abs(v_vand - v_lag):.2e} |")
        out()

        # 2.3 peak con grado 3
        d1 = p3.derivar(p3.coef)
        out("## 2.3 Peak de la crecida con P₃(t)")
        out()
        out(f"- P₃′(t) = {p3.polinomio_str(d1)}")
        out("- Raíces de P₃′(t) = 0 y su clasificación (P₃″ < 0 -> máximo):")
        out()
        out("| t [días] | P₃(t) [m³/s] | P₃″(t) | Tipo | ¿Dentro de [0, 3]? |")
        out("|---|---|---|---|---|")
        for c in p3.puntos_criticos():
            out(f"| {c['t']:.4f} | {c['P']:.4f} | {c['P_segunda']:.4f} | {c['tipo']} | "
                f"{'sí' if c['dentro'] else 'no'} |")
        out()
        t_star, q_star = p3.pico()
        fecha = p3.a_fecha_hora(t_star)
        self.t_peak = t_star
        out(f"- Se elige la raíz que es máximo y cae dentro del intervalo de datos: **t\\* = {t_star:.4f} días**")
        out(f"- **Caudal máximo P₃(t\\*) = {q_star:.4f} m³/s**")
        out(f"- Fecha y hora aproximada (t = 0 es el 22-jun 00:00 GMT): **{fecha:%d-%m-%Y %H:%M}**")
        out()

        # 2.4 grado 2 con S = {1, 2, 3}
        nodos2 = [1, 2, 3]
        p2 = VandermondeLagrange(nodos2, [Q[t_] for t_ in nodos2])
        t2, q2 = p2.pico()
        fecha2 = p2.a_fecha_hora(t2)
        out("## 2.4 Comparación con el polinomio de grado 2 por S = {1, 2, 3}")
        out()
        out(f"- P₂(t) = {p2.polinomio_str(p2.coef)}")
        out(f"- P₂′(t) = {p2.polinomio_str(p2.derivar(p2.coef))}")
        out()
        out("| Polinomio | Nodos | t* [días] | Caudal máximo [m³/s] | Fecha y hora | ¿Interpolación o extrapolación? |")
        out("|---|---|---|---|---|---|")
        out(f"| Grado 3 | {{0, 1, 2, 3}} | {t_star:.4f} | {q_star:.4f} | {fecha:%d-%m-%Y %H:%M} | {p3.clasificar(t_star)} |")
        out(f"| Grado 2 | {{1, 2, 3}} | {t2:.4f} | {q2:.4f} | {fecha2:%d-%m-%Y %H:%M} | {p2.clasificar(t2)} |")
        out()
        out(f"- Diferencia de peaks: {abs(t_star - t2):.4f} días ({abs(t_star - t2) * 24:.4f} h) y "
            f"{abs(q_star - q2):.4f} m³/s")
        out()

        # verificacion con NumPy
        c_np = np.polyfit(nodos, [Q[t_] for t_ in nodos], 3)
        out("## Verificación")
        out()
        out("- NumPy (polyfit grado 3): " + ", ".join(f"{c:.4f}" for c in c_np))
        out("- Propio (Vandermonde):    " + ", ".join(f"{c:.4f}" for c in p3.coef))
        out(f"- Diferencia máxima entre coeficientes: {max(abs(a - b) for a, b in zip(c_np, p3.coef)):.2e}")
        out()
        r.guardar()

    # ------------------------------------------------------------------
    # Pregunta 3 - Diferenciacion numerica
    # ------------------------------------------------------------------
    def pregunta_3(self):
        r = Reporte("p3_resultados.md")
        out = r.out

        out("# Pregunta 3 - Tasas de variación (generado por main.py)")
        out()

        # 3.1 P'(t) con h = 3 h
        der_lluvia = Derivacion(self.lluvia)
        puntos = [6, 18, 30, 54, 78]
        tabla_p = der_lluvia.tabla_central(puntos, 3)
        t_max, i_max = Derivacion.mayor(tabla_p)
        out("## 3.1 Intensidad de la lluvia con la fórmula central de 3 puntos (h = 3 h)")
        out()
        out("Fórmula: P′(t) ≈ [P(t+h) - P(t-h)] / (2h)")
        out()
        for tp in puntos:
            out(f"- {der_lluvia.detalle_central(tp, 3, 'P')} mm/h")
        out()
        out(Derivacion.tabla_markdown(tabla_p, "t [h]", "P′(t) [mm/h]"))
        out()
        out(f"- **Mayor intensidad: {i_max:.4f} mm/h en t = {t_max:g} h** "
            f"({self._hora(t_max)})")
        out()

        # 3.2 P'(78) con h = 1 h
        d_h3 = der_lluvia.central(78, 3)
        d_h1 = der_lluvia.central(78, 1)
        out("## 3.2 P′(78) con h = 1 h")
        out()
        out(f"- h = 3 h: {der_lluvia.detalle_central(78, 3, 'P')} mm/h")
        out(f"- h = 1 h: {der_lluvia.detalle_central(78, 1, 'P')} mm/h")
        out()
        out("| h | P′(78) [mm/h] |")
        out("|---|---|")
        out(f"| 3 h | {d_h3:.4f} |")
        out(f"| 1 h | {d_h1:.4f} |")
        out(f"| Diferencia | {abs(d_h3 - d_h1):.4f} |")
        out()

        # 3.3 conversion a m3/h
        area = self.SUPERFICIE_TALCA_KM2
        v_h = Derivacion.a_m3_por_hora(i_max, area)
        out("## 3.3 Conversión a metros cúbicos por hora sobre la comuna de Talca")
        out()
        out(f"- {i_max:.4f} mm/h · 0,001 m/mm = {i_max * 0.001:.4f} m/h")
        out(f"- Área = {area:.4f} km² · 10^6 m²/km² = {area * 1e6:.4f} m²")
        out(f"- **Volumen = {i_max * 0.001:.4f} m/h · {area * 1e6:.4f} m² = {v_h:.4f} m³/h**")
        out()

        # 3.4 Q'(t) con h = 1 dia
        der_caudal = Derivacion(self.caudal)
        dias = [1, 2, 3, 4, 5, 6, 7]
        tabla_q = der_caudal.tabla_central(dias, 1)
        t_sube, v_sube = Derivacion.mayor(tabla_q)
        t_baja, v_baja = Derivacion.menor(tabla_q)
        cambios = Derivacion.cambios_de_signo(tabla_q)
        out("## 3.4 Tasa de variación del caudal Q′(t) (h = 1 día)")
        out()
        for td in dias:
            out(f"- {der_caudal.detalle_central(td, 1, 'Q')} (m³/s)/día")
        out()
        out(Derivacion.tabla_markdown(tabla_q, "t [días]", "Q′(t) [(m³/s)/día]"))
        out()
        out(f"- **El río subió más rápido el día t = {t_sube:g}** ({v_sube:.4f} (m³/s)/día)")
        out(f"- **El río bajó más rápido el día t = {t_baja:g}** ({v_baja:.4f} (m³/s)/día)")
        for a, b in cambios:
            out(f"- **Q′ cambia de signo (+ a -) entre t = {a:g} y t = {b:g}**")
        if self.t_peak is None:       # si se corre solo la pregunta 3
            nodos = [0, 1, 2, 3]
            self.t_peak = VandermondeLagrange(nodos, [self.caudal[t] for t in nodos]).pico()[0]
        out(f"- Peak de la Pregunta 2: t* = {self.t_peak:.4f} días"
            + (f", que cae entre t = {cambios[0][0]:g} y t = {cambios[0][1]:g}" if cambios
               and cambios[0][0] <= self.t_peak <= cambios[0][1] else ""))
        out()
        r.guardar()

    @staticmethod
    def _hora(t_horas):
        """t [h desde el 22-jun 00:00] -> texto 'dd-mm HH:00'."""
        dia = 22 + int(t_horas // 24)
        return f"{dia} de junio, {int(t_horas % 24):02d}:00"

    # ------------------------------------------------------------------
    # Pregunta 4 y 5 - usan la logica ya desarrollada en sus modulos
    # ------------------------------------------------------------------
    def pregunta_4(self):
        p4_integracion.main()

    def pregunta_5(self):
        p5_volumenes.main()

    # ------------------------------------------------------------------
    def ejecutar(self, preguntas=(1, 2, 3, 4, 5)):
        for n in preguntas:
            print("=" * 78)
            print(f"PREGUNTA {n}")
            print("=" * 78)
            getattr(self, f"pregunta_{n}")()


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    preguntas = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5]
    Laboratorio4().ejecutar(preguntas)


if __name__ == "__main__":
    main()