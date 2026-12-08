"""
Autores: Jose Herrera, Manuel Soto
Asignatura: Computacion numerica
Fecha: 12/12/2026

"""
from datetime import datetime, timedelta
from math import sqrt



class VandermondeLagrange:
    """Polinomio interpolante P(t) de grado n-1 por n nodos. """
    def __init__(self, nodos_x, nodos_y):
        if len(nodos_x) != len(nodos_y):
            raise ValueError("nodos_x y nodos_y deben tener el mismo largo")
        if len(set(nodos_x)) != len(nodos_x):
            raise ValueError("los nodos x deben ser distintos")
        self.x = [float(v) for v in nodos_x]
        self.y = [float(v) for v in nodos_y]
        self.n = len(self.x)
        self.grado = self.n - 1
        self.A = self.matriz_vandermonde()  # matriz A
        self.B = list(self.y)  # vector B
        self.coef = self.resolver_gauss(self.A, self.B)  # vector X

    def matriz_vandermonde(self):
        """Fila i: [x_i^(n-1), ..., x_i^2, x_i, 1]."""
        return [[xi ** p for p in range(self.grado, -1, -1)] for xi in self.x]

    @staticmethod
    def resolver_gauss(A, b):
        """Resuelve AX = B por eliminacion gaussiana con pivoteo parcial."""
        n = len(A)
        M = [list(fila) + [b[i]] for i, fila in enumerate(A)]
        for c in range(n):
            piv = max(range(c, n), key=lambda r: abs(M[r][c]))
            if abs(M[piv][c]) < 1e-12:
                raise ValueError("matriz singular")
            M[c], M[piv] = M[piv], M[c]
            for r in range(c + 1, n):
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
        x = [0.0] * n
        for i in range(n - 1, -1, -1):
            s = sum(M[i][j] * x[j] for j in range(i + 1, n))
            x[i] = (M[i][n] - s) / M[i][i]
        return x

    def residuo(self):
        """max |A X - B|: mide que tan bien se resolvio el sistema."""
        mayor = 0.0
        for fila, bi in zip(self.A, self.B):
            r = sum(a * c for a, c in zip(fila, self.coef)) - bi
            mayor = max(mayor, abs(r))
        return mayor

    @staticmethod
    def evaluar_coef(coef, t):
        resultado = 0.0
        for c in coef:
            resultado = resultado * t + c
        return resultado

    def evaluar(self, t):
        return self.evaluar_coef(self.coef, t)

    @staticmethod
    def derivar(coef):
        """Coeficientes de la derivada (descendentes)."""
        grado = len(coef) - 1
        return [coef[k] * (grado - k) for k in range(grado)]

    @staticmethod
    def raices_reales(coef, tol=1e-12):
        coef = list(coef)
        while coef and abs(coef[0]) < tol:
            coef.pop(0)
        if len(coef) <= 1:
            return []
        if len(coef) == 2:
            return [-coef[1] / coef[0]]
        if len(coef) == 3:
            a, b, c = coef
            disc = b * b - 4 * a * c
            if disc < 0:
                return []
            raiz = sqrt(disc)
            return sorted([(-b - raiz) / (2 * a), (-b + raiz) / (2 * a)])
        raise ValueError("solo se resuelven derivadas de grado <= 2")

    @staticmethod
    def polinomio_str(coef, var="t", decimales=4):
        """Texto del polinomio, p. ej. -329.9750 t^3 + 824.8050 t^2 + ..."""
        grado = len(coef) - 1
        texto = ""
        for k, c in enumerate(coef):
            p = grado - k
            signo = "-" if c < 0 else "+"
            valor = f"{abs(c):.{decimales}f}"
            if p == 0:
                termino = valor
            elif p == 1:
                termino = f"{valor} {var}"
            else:
                termino = f"{valor} {var}^{p}"
            if k == 0:
                texto += (f"-{termino}" if c < 0 else termino)
            else:
                texto += f" {signo} {termino}"
        return texto

    def base_lagrange(self, k, t):
        """L_k(t) = prod_{j != k} (t - x_j) / (x_k - x_j)."""
        valor = 1.0
        for j in range(self.n):
            if j != k:
                valor *= (t - self.x[j]) / (self.x[k] - self.x[j])
        return valor

    def evaluar_lagrange(self, t):
        """P(t) = sum_k y_k L_k(t)."""
        return sum(self.y[k] * self.base_lagrange(k, t) for k in range(self.n))

    def lagrange_str(self, decimales=4):
        terminos = []
        for k in range(self.n):
            numerador = "".join(
                f"(t-{self.x[j]:g})" for j in range(self.n) if j != k
            )
            denominador = 1.0
            for j in range(self.n):
                if j != k:
                    denominador *= self.x[k] - self.x[j]
            terminos.append(f"{self.y[k]:.{decimales}f}*{numerador}/({denominador:g})")
        return " + ".join(terminos)

    def puntos_criticos(self):
        d1 = self.derivar(self.coef)
        d2 = self.derivar(d1)
        criticos = []
        for r in self.raices_reales(d1):
            seg = self.evaluar_coef(d2, r)
            criticos.append(
                {
                    "t": r,
                    "P": self.evaluar(r),
                    "P_segunda": seg,
                    "tipo": "maximo" if seg < 0 else "minimo",
                    "dentro": min(self.x) <= r <= max(self.x),
                }
            )
        return criticos

    def pico(self):
        maximos = [c for c in self.puntos_criticos() if c["tipo"] == "maximo"]
        if not maximos:
            raise ValueError("P'(t) no tiene un maximo local")
        dentro = [c for c in maximos if c["dentro"]]
        elegido = max(dentro or maximos, key=lambda c: c["P"])
        return elegido["t"], elegido["P"]

    def clasificar(self, t):
        if min(self.x) <= t <= max(self.x):
            return "interpolacion"
        return "extrapolacion"

    @staticmethod
    def a_fecha_hora(t_dias, origen=datetime(2023, 6, 22, 0, 0)):
        fecha = origen + timedelta(days=t_dias)
        fecha = fecha + timedelta(seconds=30)
        return fecha.replace(second=0, microsecond=0)

if __name__ == "__main__":
    from main import Laboratorio4
    Laboratorio4().pregunta_2()