from abc import ABC, abstractmethod
from tuomari import Tuomari


class KPS(ABC):
    def pelaa(self):
        tuomari = Tuomari()
        self._alusta_peli()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto()

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto()

            self._aseta_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _alusta_peli(self):
        pass

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _toisen_siirto(self):
        pass

    def _aseta_siirto(self, siirto):
        pass

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"