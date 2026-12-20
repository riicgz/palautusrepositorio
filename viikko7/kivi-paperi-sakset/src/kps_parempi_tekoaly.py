from kps_tekoaly import KPSTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSTekoaly):
    def _alusta_peli(self):
        self._tekoaly = TekoalyParannettu(10)
