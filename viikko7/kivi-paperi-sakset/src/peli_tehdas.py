from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_peli import KPSPeli


def luo_peli(valinta: str) -> KPSPeli | None:
    if valinta.endswith("a"):
        return KPSPelaajaVsPelaaja()
    if valinta.endswith("b"):
        return KPSTekoaly()
    if valinta.endswith("c"):
        return KPSParempiTekoaly()
    return None
