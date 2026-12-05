from abc import ABC, abstractmethod

from tuomari import Tuomari


class KPSPeli(ABC):
    def __init__(self):
        self._tuomari = Tuomari()

    def pelaa(self):
        self._tuomari = Tuomari()

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
        tokan_siirto = self._toisen_pelaajan_siirto()
        self._tulosta_toinen_siirto(tokan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            self.kirjaa_kierros(ekan_siirto, tokan_siirto)
            print(self._tuomari)

            if self.peli_ohi:
                break

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toisen_pelaajan_siirto()
            self._tulosta_toinen_siirto(tokan_siirto)
            self._siirron_jalkeen(ekan_siirto)

        print("Kiitos!")
        print(self._tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        if self.peli_ohi:
            raise ValueError("Peli on jo päättynyt.")

        if not self._onko_ok_siirto(ekan_siirto):
            raise ValueError("Virheellinen ensimmäisen pelaajan siirto.")

        if tokan_siirto is None:
            tokan_siirto = self._toisen_pelaajan_siirto()

        if not self._onko_ok_siirto(tokan_siirto):
            raise ValueError("Virheellinen toisen pelaajan siirto.")

        self.kirjaa_kierros(ekan_siirto, tokan_siirto)
        self._siirron_jalkeen(ekan_siirto)

        return {
            "ekan_siirto": ekan_siirto,
            "tokan_siirto": tokan_siirto,
            "pelitilanne": self.pelitilanne(),
        }

    def kirjaa_kierros(self, ekan_siirto, tokan_siirto):
        if self.peli_ohi:
            raise ValueError("Peli on jo päättynyt.")

        if not self._onko_ok_siirto(ekan_siirto) or not self._onko_ok_siirto(tokan_siirto):
            raise ValueError("Virheellinen siirto.")

        self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)

    def pelitilanne(self):
        return {
            "ekan_pisteet": self._tuomari.ekan_pisteet,
            "tokan_pisteet": self._tuomari.tokan_pisteet,
            "tasapelit": self._tuomari.tasapelit,
        }

    @property
    def peli_ohi(self):
        return ((self._tuomari.ekan_pisteet >= 3 and self._tuomari.ekan_pisteet - self._tuomari.tokan_pisteet >= 2)
            or (self._tuomari.tokan_pisteet >= 3 and self._tuomari.tokan_pisteet - self._tuomari.ekan_pisteet >= 2))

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
        super().__init__()
        self._tekoaly = tekoaly

    def _toisen_pelaajan_siirto(self):
        return self._tekoaly.anna_siirto()

    def _tulosta_toinen_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")

    def _siirron_jalkeen(self, ekan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)
