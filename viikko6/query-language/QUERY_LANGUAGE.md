# Kyselykieli

Kyselykielellä voi valita pelaajia joukkueen ja tilastojen perusteella. Kysely jäsennetään `parse`-funktiolla matcheriksi, jonka voi antaa `Statistics.matches`-metodille.

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
players = statistics.matches(matcher)
```

## Syntaksi

Yksittäiset ehdot:

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = JOUKKUE` | Pelaajan joukkue on täsmälleen annettu tunnus. | `team = NYR` |
| `attribuutti >= luku` | Attribuutin arvo on vähintään luku. | `goals >= 10` |
| `attribuutti < luku` | Attribuutin arvo on lukua pienempi. | `assists < 20` |

Numeeriset attribuutit ovat `goals`, `assists` ja `points`. `points` tarkoittaa pelaajan maaleja ja syöttöjä yhteensä. Luvun pitää olla ei-negatiivinen kokonaisluku. Joukkuevertailu on tarkka merkkijonovertailu.

Ehtoja voi yhdistää avainsanoilla `and` ja `or`. `and` sitoo vahvemmin kuin `or`, joten kysely

```text
team = NYR or team = BOS and goals >= 10
```

tarkoittaa seuraavaa:

```text
team = NYR or (team = BOS and goals >= 10)
```

Avainsanat `and` ja `or` eivät riipu kirjainkoosta. Välilyönnit ehtojen ja operaattorien ympärillä ovat vapaaehtoisia. Sulkeita ei tueta.

```mermaid
flowchart TD
    Query["team = NYR or team = BOS and goals >= 10"] --> Or["or"]
    Or --> NYR["team = NYR"]
    Or --> And["and"]
    And --> BOS["team = BOS"]
    And --> Goals["goals >= 10"]
```

## Jäsentimen toiminta

`parse(text)` tokenisoi kyselymerkkijonon ja jäsentää sen ensin `or`-ryhmiksi. Jokainen ryhmä jäsennetään `and`-ehdoiksi. Yksittäiset ehdot muutetaan `QueryBuilder`-kutsuiksi, joten joukkue- ja tilastoehtojen toimintaa ei toteuteta uudelleen parserissa. `and`-ryhmä rakennetaan ketjuttamalla builderin ehtoja; `or`-ryhmät yhdistetään `one_of`-metodilla. Lopuksi `build()` palauttaa matcherin.

```mermaid
flowchart TD
    Text["Kyselyteksti"] --> Parse["parse(text)"]
    Parse --> Tokens["_tokenize"]
    Tokens --> OrParser["parse_or: or-ryhmät"]
    OrParser --> AndParser["parse_and: and-ehdot"]
    AndParser --> Predicate["_append_predicate"]
    Predicate --> Builder["QueryBuilder"]
    Builder --> Existing["Olemassa olevat matcherit"]
    Existing --> Result["build() palauttaa matcherin"]
    Result --> Statistics["Statistics.matches(matcher)"]
```

Tyhjä tai virheellinen kysely, tuntematon attribuutti, tukematon operaattori tai virheellinen lukuarvo aiheuttaa `ValueError`-poikkeuksen jäsennyksen aikana.

## Esimerkki

Projektin ajettava esimerkki yhdistää useita ehtoja:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)

for player in stats.matches(matcher):
    print(player)
```

Tämä vastaa ehtoa `(team = PHI and assists >= 10 and goals < 10) or (team = EDM and points >= 50)`.