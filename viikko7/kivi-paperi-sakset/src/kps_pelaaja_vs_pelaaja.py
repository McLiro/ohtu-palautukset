from kps_peli import KPSPeli


class KPSPelaajaVsPelaaja(KPSPeli):
    def _toisen_pelaajan_siirto(self):
        return input("Toisen pelaajan siirto: ")
