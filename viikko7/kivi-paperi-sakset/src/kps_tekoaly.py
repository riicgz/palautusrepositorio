from kps import KPS
from tekoaly import Tekoaly


class KPSTekoaly(KPS):
    def _alusta_peli(self):
        self._tekoaly = Tekoaly()

    def _toisen_siirto(self):
        tokan_siirto = self._tekoaly.anna_siirto()

        print(f"Tietokone valitsi: {tokan_siirto}")

        return tokan_siirto

    def _aseta_siirto(self, siirto):
        self._tekoaly.aseta_siirto(siirto)