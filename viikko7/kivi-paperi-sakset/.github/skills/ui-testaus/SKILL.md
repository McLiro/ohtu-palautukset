---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---
1. Käynnistä sovellus portissa 5000 komennolla `uv run src/web.py`.
2. Testaus tehdään selaimella Playwright MCP:n avulla.
3. Testaa sovelluksen jokainen pelimuoto yhden kerran läpi. Testaa myös, että pelin lopputulos näkyy oikein ja että pelin voi aloittaa uudelleen.
4. Raportoi tulokset listana löydetyistä virheistä ja puutteista. Jos kaikki toimii, raportoi että kaikki toimii.