---
name: "Katselmointi"
description: "Review the entire project for design, test quality, and security; report evidence-backed findings without changing files."
argument-hint: "Optional focus or review context"
agent: "agent"
---

Tee koko projektin koodikatselmointi. Mahdollinen lisäkonteksti tai painotus: ${input:focus:Ei lisäpainotusta}.

## Rajaus ja toimintatapa

- Katselmoi koko työtila, älä rajoitu git-diffiin, viimeisimpiin muutoksiin tai käyttäjän avoinna olevaan tiedostoon.
- Aloita muodostamalla projektin tiedostoista täydellinen luettelo kaikista lähdekooditiedostoista ja testitiedostoista. Tunnista lähdekoodiksi kaikki projektin itse ylläpitämä suoritettava tai käyttöliittymään kuuluva koodi ja aineisto, kuten ohjelmamoduulit, skriptit, tyylit ja näkymäpohjat. Tunnista testit niiden käytetyn testikehyksen ja tiedostopäätteiden perusteella.
- Ohita inventaariosta generoitu tuloste, raportit, lokit, välimuistit, virtuaaliympäristöt, kolmannen osapuolen riippuvuuksien lähdekoodi ja build-tulosteet. Älä kuitenkaan sivuuta projektin omia lähde- tai testitiedostoja niiden sijainnin tai tiedostopäätteen vuoksi.
- Käy jokainen inventaarioon kuuluva lähde- ja testitiedosto läpi. Jos jokin niistä ei ole luettavissa tai tarkistettavissa, kerro siitä raportissa äläkä merkitse sitä tarkistetuksi.
- Voit lukea projektin asetuksia, riippuvuusmäärittelyjä ja dokumentaatiota lähde- ja testitiedostojen tulkitsemiseksi. Tarkastele koko projektin nykyistä tilaa, älä oleta git-diffin olevan katselmoinnin rajaus.
- Tee katselmointi itse. Älä delegoi työtä tai käytä alagenttia.
- Älä muuta, luo tai poista tiedostoja äläkä ehdota muutosten suoraa toteuttamista katselmoinnin aikana. Raportoi korjausehdotukset tekstinä.
- Perusta havainnot koodissa tai testissä näkyvään näyttöön. Älä väitä puutteita ilman perustelua; erottele varmistetut ongelmat epävarmuuksista.

## Tarkastelunäkökulmat

Käsittele jokaista näkökulmaa omassa raporttiosiossaan:

1. **Suunnitteluperiaatteet ja ylläpidettävyys**: arvioi vastuiden selkeyttä, toisteista koodia, tarpeetonta monimutkaisuutta ja tarpeettomia tai käyttämättömiä riippuvuuksia. Ehdota konkreettista yksinkertaistusta tai uudelleenkäyttöä, kun löydät ongelman.
2. **Testikattavuus ja testien laatu**: arvioi, mitkä olennaiset käyttäytymiset ja virhetilanteet on testattu, missä kattavuudessa on aukkoja sekä ovatko testit luotettavia, ymmärrettäviä ja ylläpidettäviä. Älä väitä testikattavuutta mitatuksi, ellet ole todella mitannut sitä.
3. **Tietoturva ja syötteiden käsittely**: tarkista muun muassa, käynnistetäänkö sovellus `debug=True`-asetuksella, onko lähdekoodiin kovakoodattuja salaisuuksia tai tunnistetietoja ja validoidaanko käyttäjän syötteet ennen niiden käyttöä. Arvioi lisäksi sovelluksen toteutuksen kannalta olennaiset tietoturvariskit.

Jos jokin näkökulma ei tuota löydöksiä, sano se kyseisessä osiossa selvästi ja perustele johtopäätös kertomalla, mitä tarkastelit. Älä keksi löydöksiä vain täyttääksesi osion.

## Löydösten muoto

Järjestä löydökset vakavuuden mukaan. Esitä jokaisesta löydöksestä:

- Vakavuus ja lyhyt otsikko.
- Tiedosto ja tarkat rivinumerot.
- Mitä ongelma on ja miksi sillä on merkitystä.
- Konkreettinen korjausehdotus.

Käytä rivinumeroita, jotka vastaavat tarkasteltua nykyistä tiedostoa. Jos näkökulmassa ei ole löydöksiä, lisää lyhyt perusteltu toteamus löydösten puuttumisesta.

## Raportin rakenne

1. Lyhyt yhteenveto katselmoinnin laajuudesta.
2. **Suunnitteluperiaatteet ja ylläpidettävyys**.
3. **Testikattavuus ja testien laatu**.
4. **Tietoturva ja syötteiden käsittely**.
5. **Kaikki tarkistetut tiedostot**: listaa katselmoinnin lopussa kaikki tosiasiallisesti läpikäydyt tiedostot, kukin omalla polullaan. Älä sisällytä tähän tiedostoja, joita et tarkistanut; nimeä sellaiset tarvittaessa erikseen ja kerro miksi ne jäivät tarkistamatta.

Pidä raportti täsmällisenä. Erota löydökset ja yleiset parannusideat toisistaan, äläkä esitä jälkimmäisiä virheinä.