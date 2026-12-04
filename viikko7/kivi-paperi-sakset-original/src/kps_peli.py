from abc import ABC, abstractmethod

from tuomari import Tuomari


class KPSPeli(ABC):
    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
        tokan_siirto = self._toisen_pelaajan_siirto()
        self._tulosta_toinen_siirto(tokan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toisen_pelaajan_siirto()
            self._tulosta_toinen_siirto(tokan_siirto)
            self._siirron_jalkeen(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    @abstractmethod
    def _toisen_pelaajan_siirto(self):
        pass

    def _tulosta_toinen_siirto(self, siirto):
        pass

    def _siirron_jalkeen(self, ekan_siirto):
        pass

    @staticmethod
    def _onko_ok_siirto(siirto):
        return siirto in ("k", "p", "s")


class KPSPeliTekoaly(KPSPeli):
    def __init__(self, tekoaly):
        self._tekoaly = tekoaly

    def _toisen_pelaajan_siirto(self):
        return self._tekoaly.anna_siirto()

    def _tulosta_toinen_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")

    def _siirron_jalkeen(self, ekan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)
