"""
Autores: Jose Herrera, Manuel Soto
Asignatura: Computacion numerica
Fecha: 12/12/2026
"""


class Newton:
    """Polinomio interpolante de Newton por diferencias divididas."""

    def __init__(self, nodos_x, nodos_y):
        if len(nodos_x) != len(nodos_y):
            raise ValueError("nodos_x y nodos_y deben tener el mismo largo")
        if len(set(nodos_x)) != len(nodos_x):
            raise ValueError("los nodos x deben ser distintos")
        self.x = [float(v) for v in nodos_x]
        self.y = [float(v) for v in nodos_y]
        self.n = len(self.x)
        # tabla[i][j] = f[x_i, ..., x_{i+j}]
        self.tabla = self._construir_tabla()

    def _construir_tabla(self):
        tabla = [[None] * self.n for _ in range(self.n)]
        for i in range(self.n):
            tabla[i][0] = self.y[i]
        for j in range(1, self.n):
            for i in range(self.n - j):
                tabla[i][j] = (tabla[i + 1][j - 1] - tabla[i][j - 1]) / (
                    self.x[i + j] - self.x[i]
                )
        return tabla

    def coef_progresivos(self):
        """f[x0], f[x0,x1], ..., f[x0..xn] (fila superior de la tabla)."""
        return [self.tabla[0][j] for j in range(self.n)]

    def coef_regresivos(self):
        """f[xn], f[x_{n-1},xn], ..., f[x0..xn] (diagonal inferior de la tabla)."""
        return [self.tabla[self.n - 1 - j][j] for j in range(self.n)]

    def tabla_markdown(self, decimales=4):
        """Tabla de diferencias divididas como tabla Markdown."""
        encabezado = ["x", "f[x]"] + [f"orden {j}" for j in range(1, self.n)]
        lineas = [
            "| " + " | ".join(encabezado) + " |",
            "|" + "---|" * len(encabezado),
        ]
        for i in range(self.n):
            celdas = [f"{self.x[i]:g}"]
            for j in range(self.n):
                v = self.tabla[i][j] if i < self.n - j else None
                celdas.append("" if v is None else f"{v:.{decimales}f}")
            lineas.append("| " + " | ".join(celdas) + " |")
        return "\n".join(lineas)

    @staticmethod
    def _evaluar(coef, centros, t):
        """c0 + (t-z0)(c1 + (t-z1)(c2 + ...)) en forma anidada."""
        resultado = coef[-1]
        for k in range(len(coef) - 2, -1, -1):
            resultado = coef[k] + (t - centros[k]) * resultado
        return resultado

    def evaluar_progresiva(self, t):
        """N(t) con f[x0..xk] y factores (t-x0)...(t-x_{k-1})."""
        return self._evaluar(self.coef_progresivos(), self.x, t)

    def evaluar_regresiva(self, t):
        """N(t) con f[x_{n-k}..xn] y factores (t-xn)...(t-x_{n-k+1})."""
        centros = [self.x[self.n - 1 - k] for k in range(self.n)]
        return self._evaluar(self.coef_regresivos(), centros, t)

    def formula_recomendada(self, t):
        if abs(t - self.x[0]) <= abs(t - self.x[-1]):
            return "progresiva"
        return "regresiva"

    def evaluar(self, t, forma=None):
        """Evalua con la forma indicada; si no se indica, usa la recomendada."""
        forma = forma or self.formula_recomendada(t)
        if forma == "progresiva":
            return self.evaluar_progresiva(t)
        if forma == "regresiva":
            return self.evaluar_regresiva(t)
        raise ValueError("forma debe ser 'progresiva' o 'regresiva'")

    def reemplazo_str(self, t, forma, decimales=4):
        if forma == "progresiva":
            coef, centros = self.coef_progresivos(), self.x
        else:
            coef = self.coef_regresivos()
            centros = [self.x[self.n - 1 - k] for k in range(self.n)]
        terminos = []
        for k, c in enumerate(coef):
            if k == 0:
                terminos.append(f"{c:.{decimales}f}")
            else:
                factores = "*".join(f"({t:g}-{centros[m]:g})" for m in range(k))
                terminos.append(f"({c:.{decimales}f})*{factores}")
        return " + ".join(terminos)

    def estimar_error(self, t, x_nuevo, y_nuevo):
        """Estima f(t) - N(t) con f[x0..x_{n}] * (t-x0)...(t-x_{n-1})."""
        ampliado = Newton(self.x + [x_nuevo], self.y + [y_nuevo])
        coef = ampliado.tabla[0][self.n]
        producto = 1.0
        for xk in self.x:
            producto *= t - xk
        return coef, producto, coef * producto

    @staticmethod
    def errores(valor_real, valor_estimado):
        """Error real (real - estimado), absoluto y relativo en %."""
        error_real = valor_real - valor_estimado
        return {
            "real": error_real,
            "absoluto": abs(error_real),
            "relativo_pct": abs(error_real) / abs(valor_real) * 100.0,
        }

if __name__ == "__main__":
    from main import Laboratorio4
    Laboratorio4().pregunta_1()