import math
from qgis.core import QgsPoint


class Kettenlinie():
    def __init__(self, p1: QgsPoint, p2: QgsPoint, rope_length, source_crs, segments=100):

        d = p1.distance3D(p2)
        h = p2.z() - p1.z()


        # Numerische Lösung für Parameter 'a' via Bisektion
        target = math.sqrt(rope_length**2 - h**2)
        low, high = 1e-5, d * 100.0
        for _ in range(100):
            a = (low + high) / 2.0
            val = 2.0 * a * math.sinh(d / (2.0 * a))
            if val > target:
                low = a
            else:
                high = a

        # Scheitelpunkt-Verschiebung berechnen
        x_shift = (d / 2.0) - a * math.asinh(h /
                                             (2.0 * a * math.sinh(d / (2.0 * a))))
        z_offset = p1.z() - a * math.cosh(-x_shift / a)

        # Stützpunkte geodätisch entlang der Linie interpolieren
        self.points = []
        dx = (p1.x()-p2.x())/segments
        dy = (p1.y()-p2.y())/segments
        for i in range(segments + 1):
            dist = (i / segments) * d
            # Punkt in Distanz 'dist' entlang des Azimuts im Original-CRS bestimmen
            z = z_offset + a * math.cosh((dist - x_shift) / a)
            self.points.append(QgsPoint(p1.x()-dx*i, p1.y()-dy*i, z))

    def getPoints(self):
        return self.points
