"""
Autores: Jose Herrera, Manuel Soto
Asignatura: Computacion numerica
Fecha: 12/12/2026
"""


class Derivacion:
    """Derivadas numericas de 3 puntos sobre un diccionario {t: valor}."""

    def __init__(self, datos):
        self.datos = dict(datos)

    def _valor(self, t):
        if t not in self.datos:
            raise KeyError(f"no hay dato en t = {t:g}")
        return self.datos[t]

    def central(self, t, h):
        """f'(t) ~ [f(t+h) - f(t-h)] / (2h)   (error O(h^2))."""
        return (self._valor(t + h) - self._valor(t - h)) / (2 * h)

    def progresiva(self, t, h):
        """f'(t) ~ [-3 f(t) + 4 f(t+h) - f(t+2h)] / (2h)   (para el borde izquierdo)."""
        return (-3 * self._valor(t) + 4 * self._valor(t + h) - self._valor(t + 2 * h)) / (2 * h)

    def regresiva(self, t, h):
        """f'(t) ~ [3 f(t) - 4 f(t-h) + f(t-2h)] / (2h)   (para el borde derecho)."""
        return (3 * self._valor(t) - 4 * self._valor(t - h) + self._valor(t - 2 * h)) / (2 * h)

    def detalle_central(self, t, h, nombre="f", decimales=4):
        f_mas = self._valor(t + h)
        f_menos = self._valor(t - h)
        valor = self.central(t, h)
        return (
            f"{nombre}'({t:g}) = ({nombre}({t + h:g}) - {nombre}({t - h:g})) / (2*{h:g}) "
            f"= ({f_mas:g} - {f_menos:g}) / {2 * h:g} = {valor:.{decimales}f}"
        )

    def tabla_central(self, puntos, h):
        return [(t, self.central(t, h)) for t in puntos]

    @staticmethod
    def mayor(tabla):
        """(t, valor) con el valor mas alto."""
        return max(tabla, key=lambda par: par[1])

    @staticmethod
    def menor(tabla):
        """(t, valor) con el valor mas bajo."""
        return min(tabla, key=lambda par: par[1])

    @staticmethod
    def cambios_de_signo(tabla):
        return [
            (a[0], b[0])
            for a, b in zip(tabla, tabla[1:])
            if a[1] * b[1] < 0
        ]

    @staticmethod
    def tabla_markdown(tabla, etiqueta_t, etiqueta_valor, decimales=4):
        """Tabla Markdown horizontal (t en la primera fila)."""
        ts = " | ".join(f"{t:g}" for t, _ in tabla)
        vs = " | ".join(f"{v:.{decimales}f}" for _, v in tabla)
        return (
            f"| {etiqueta_t} | {ts} |\n"
            f"|---|{'---|' * len(tabla)}\n"
            f"| {etiqueta_valor} | {vs} |"
        )

    @staticmethod
    def a_m3_por_hora(intensidad_mm_h, area_km2):
        """mm/h sobre un area en km2 -> m3/h (1 mm = 0,001 m ; 1 km2 = 1.000.000 m2)."""
        return intensidad_mm_h * 0.001 * area_km2 * 1_000_000

if __name__ == "__main__":
    from main import Laboratorio4
    Laboratorio4().pregunta_3()