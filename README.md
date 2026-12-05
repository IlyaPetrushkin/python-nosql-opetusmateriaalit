# NoSQL ja MongoDB: käytännön kurssi kahdessa päivässä

Tämä repositorio sisältää kurssioppaan ja pienen Python-projektin MongoDB:n opiskeluun. Kurssi on suunnattu data-analyytikko-opiskelijoille. MongoDB/NoSQL ja Python ovat kurssin pakolliset osat: Atlasia käytetään selaimessa tietokannan hallintaan ja datan tutkimiseen, ja Pythonilla sekä PyMongo-ajurilla yhdistetään tietokantaan ja tehdään kyselyitä. Compass on vain vapaaehtoinen lisätyökalu.

Etene oppaassa järjestyksessä kurssin aikana tai käytä sitä myöhemmin itsenäiseen opiskeluun. Esimerkeissä käytetään pientä kirja-aineistoa, mutta samat analyysitavat sopivat myös esimerkiksi myynti- ja asiakasdataan.

## Kurssin jälkeen osaat

- Selittää, mitä NoSQL tarkoittaa ja miten dokumenttitietokanta eroaa relaatiotietokannasta.
- Luoda Atlas-tilin ja maksuttoman harjoitusklusterin, jos sellainen on saatavilla.
- Luoda tietokantakäyttäjän, määrittää verkkoyhteyksien sallinnan ja löytää yhteysmerkkijonon.
- Pitää yhteysasetukset poissa lähdekoodista ja yhdistää Atlasiin Pythonilla sekä PyMongo-ajurilla.
- Muuttaa analyysikysymyksen MongoDB-kyselyksi, suodattaa ja lajitella dokumentteja sekä tulkita tuloksia.
- Ryhmitellä ja laskea tietoja aggregointiputkella sekä tehdä peruslukutoimintoja Pythonilla.
- Arvioida, milloin dokumenttimalli sopii käsiteltävään ongelmaan.

## Kurssiohjelma (2 päivää, 5 tuntia päivässä)

Ajat ovat suuntaa-antavia. Pidä taukoja tarpeen mukaan.

### Päivä 1 — NoSQL-perusteet ja MongoDB Atlas (5 tuntia)

| Aika | Aihe | Mitä teet |
| --- | --- | --- |
| 9:30–9:30 | Aloitus ja analyysikysymykset | Käy läpi oppimistavoitteet ja tutustu siihen, millaisiin kysymyksiin kurssin aineistosta haetaan vastauksia. |
| 0:30–1:15 | SQL ja NoSQL | Vertaa tauluja, rivejä ja liitoksia kokoelmiin, dokumentteihin ja sisäkkäiseen dataan. Keskustele analyytikon näkökulmasta kompromisseista. |
| 1:15–1:25 | Tauko | |
| 1:25–2:10 | Dokumentit ja analyysikyselyt | Tutustu BSON-/JSON-tyylisiin dokumentteihin, kenttiin, taulukoihin ja suodattimiin. Muuta kysymys datasta hakuehdoiksi. |
| 2:10–2:55 | Atlas-tilin luominen | Rekisteröidy selaimessa, luo projekti ja maksuton klusteri, jos sellainen on tarjolla. |
| 2:55–3:05 | Tauko | |
| 3:05–3:50 | Atlaksen määritykset | Salli nykyinen IP-osoitteesi, luo tietokantakäyttäjä ja tutustu klusterin asetuksiin. |
| 3:50–4:35 | Atlasin Data Explorer | Luo tietokanta ja kokoelma, tuo esimerkkidata ja tutki sen rakennetta selaimessa. |
| 4:35–5:00 | Kyselyharjoitus selaimessa | Suodata esimerkkiaineistoa ja kirjaa ylös kysymyksiä, joihin haluat vastata Pythonilla toisena päivänä. |

### Päivä 2 — Python, kyselyt ja harjoitukset (5 tuntia)

| Aika | Aihe | Mitä teet |
| --- | --- | --- |
| 0:00–0:20 | Kertaus | Kertaa dokumentit ja varmista, että Atlas-projektisi on käytettävissä. |
| 0:20–1:00 | Python-yhteys | Määritä `.env`, suorita valmiiksi asennetut riippuvuudet ja yhdistä Atlasiin PyMongolla. |
| 1:00–1:10 | Tauko | |
| 1:10–2:00 | Kyselyt Pythonilla | Hae dokumentteja suodattimilla, valitse kenttiä, lajittele tulokset ja rajaa niiden määrää. |
| 2:00–2:45 | Aggregointi analyysissä | Ryhmittele dataa, laske yhteenvetoja ja tulkitse tuloksia analyysikysymyksen kannalta. |
| 2:45–2:55 | Tauko | |
| 2:55–3:35 | Python ja analyysitulokset | Käy läpi kyselyn tulokset Pythonissa ja harjoittele niiden esittämistä tai vientiä. |
| 3:35–4:40 | Itsenäinen analyysiharjoitus | Vastaa alla oleviin kirjakokoelman analyysikysymyksiin. |
| 4:40–5:00 | Yhteenveto ja jatko | Käy löydökset läpi, kertaa turvalliset tietokantatavat ja valitse seuraavat opiskelun aiheet. |

## 1. NoSQL ja SQL lyhyesti

**SQL** on sekä relaatiotietokantojen käsittelyyn käytettävä kieli että yleinen nimitys tälle tietokantaperheelle. Relaatiotietokannat järjestävät tiedot taulukoihin, joissa on määritellyt sarakkeet ja suhteet. **NoSQL** on kattotermi tietokantamalleille, jotka eivät perustu yksinomaan perinteiseen relaatiotaulumalliin. NoSQL-tietokantoihin kuuluvat muun muassa dokumentti-, avain-arvo-, leveä sarake- ja graafitietokannat. MongoDB on **dokumenttitietokanta**.

MongoDB tallentaa tietueet **dokumentteina** (BSON on JSON-tyyppisen tiedon binäärimuotoinen esitystapa) **kokoelmiin**. Dokumentti voi sisältää sisäkkäisiä olioita ja taulukoita:

```json
{
  "title": "Kuun hiljainen planeetta",
  "author": "A. Esimerkki",
  "genres": ["tieteiskirjallisuus", "seikkailu"],
  "available": true
}
```

| Relaatiotietokannan käsite | MongoDB-käsite |
| --- | --- |
| Tietokanta | Tietokanta |
| Taulu | Kokoelma |
| Rivi | Dokumentti |
| Sarake | Kenttä |
| Taulujen liittäminen | Tietojen sisällyttäminen dokumenttiin tai viittaus toiseen dokumenttiin |
| Skeema määritellään usein etukäteen | Dokumenttien rakenne voi joustaa; tarvittaessa voidaan käyttää validointia |

Vertailu auttaa hahmottamaan käsitteitä, mutta vastineet eivät ole täysin samoja. SQL-tietokannoissa voidaan käsitellä joustavaa dataa, ja MongoDB:ssä voidaan validoida dokumentteja sekä mallintaa suhteita. Kumpikaan lähestymistapa ei ole automaattisesti parempi.

**Tyypillisiä kompromisseja**

- Yhdessä luettavat tiedot voi tallentaa samaan dokumenttiin, mikä voi yksinkertaistaa joitakin lukutoimintoja.
- Relaatiotietokannat soveltuvat hyvin tilanteisiin, joissa on paljon suhteita, tapahtumia ja useisiin tauluihin ulottuvia rajoitteita.
- Joustava dokumenttirakenne voi helpottaa alkuvaiheen muutoksia, mutta epäyhtenäinen data voi vaikeuttaa sovelluksen ylläpitoa.
- Tietomallinnus riippuu sovelluksen luku- ja kirjoitustavoista. Kaiken sisällyttäminen yhteen dokumenttiin tai kaiken hajauttaminen erilleen eivät ole hyviä oletusratkaisuja.

## 2. Ennen kurssia: valmistele tietokone

- Tietokone, ajantasainen verkkoselain ja internetyhteys.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) asennettuna. uv hallitsee projektin Python-ympäristöä ja riippuvuuksia.
- Pääsy komentoriville: Windows PowerShell, macOS:n Terminal tai Linuxin pääte.
- Lupa luoda MongoDB Atlas -tili. Tarkista ensin organisaatiosi tai oppilaitoksesi tilikäytännöt.
- Maksutonta harjoitustasoa varten ei yleensä tarvita maksutapaa, mutta pilvipalveluntarjoajien vaihtoehdot ja Atlas-paketit voivat muuttua. Tarkista Atlasissa näkyvä paketti ja hinnoittelu ennen resurssien luomista.

Tee ennen kurssia seuraavat vaiheet, jotta asennuksiin ei kulu kurssiaikaa:

1. Asenna uv virallisen [asennusohjeen](https://docs.astral.sh/uv/getting-started/installation/) mukaan. Ohjeessa on Windows-, macOS- ja Linux-vaihtoehdot.
2. Kloonaa tai lataa tämä GitHub-projekti.
3. Avaa pääte projektin kansiossa ja suorita `uv sync`.
4. Varmista, että komennot toimivat:

   ```bash
   uv --version
   uv run python --version
   ```

5. Älä asenna MongoDB Compassin kaltaisia lisätyökaluja kurssia varten. Niitä ei tarvita harjoituksiin.

Jos et pysty asentamaan uv:tä tai suorittamaan komentoja, ilmoita siitä opettajalle ennen kurssia. MongoDB Atlas -tilin ja klusterin voit luoda yhdessä muiden kanssa kurssin ensimmäisenä päivänä.

MongoDB:n käyttöliittymä voi muuttua. Jos painike tai valikko on siirtynyt, etsi kyseinen toiminto virallisesta [Atlas-dokumentaatiosta](https://www.mongodb.com/docs/atlas/).

## 3. Luo Atlas-tili ja tietokanta

1. Avaa [MongoDB Atlas](https://www.mongodb.com/atlas) ja luo tili tai kirjaudu sisään.
2. Luo kurssia varten projekti, esimerkiksi `NoSQL-kurssi`.
3. Luo klusteri. Valitse maksuton tai jaettu vaihtoehto, jos Atlas tarjoaa sellaisen tilillesi ja alueellesi. Nimet ja saatavuus vaihtelevat. Pieneen harjoitukseen ei tarvita suurta tai maksullista klusteria.
4. Lisää nykyinen julkinen IP-osoitteesi projektin **Network Access** -osioon (verkon käyttöoikeudet; käyttöliittymässä voi näkyä myös nimi **IP Access List**). Jos IP-osoitteesi vaihtuu, päivitä sallittujen osoitteiden luettelo. Älä salli yhteyksiä kaikkialta (`0.0.0.0/0`) helpotuksen vuoksi: se altistaa tietokannan yhteysyrityksille mistä tahansa IP-osoitteesta, eikä se sovi tähän kurssiin.
5. Luo **Database Access** -osiossa tietokantakäyttäjä ja säilytä käyttäjätunnus ja salasana yksityisesti. Tämä käyttäjä on eri asia kuin Atlas-verkkosivuston kirjautumistunnus. Anna vain kurssiin tarvittavat käyttöoikeudet äläkä käytä henkilökohtaisia tai tuotantotunnuksia.
6. Odota, että klusteri on valmis.
7. Avaa klusterin **Browse Collections** -näkymä. Luo tietokanta `nosql_course` ja kokoelma `books` tai anna Python-esimerkin luoda ne ensimmäisen lisäyksen yhteydessä.
8. Voit tuoda esimerkkidatan selaimessa valitsemalla kokoelmasta **Add Data / Import JSON or CSV** (lisäys- tai tuontivalikon nimi voi vaihdella) ja valitsemalla tiedoston [`data/books.json`](data/books.json). Jos tuontityökalu ei hyväksy JSON-taulukkoa, tuo dokumentit yksi kerrallaan tai ohita selaintuonti ja anna Python-esimerkin lisätä data.
9. Avaa klusterin **Connect**-toiminto, valitse sovellus/ajuri ja kopioi Python-yhteysmerkkijono. Korvaa salasanapaikkamerkki tietokantakäyttäjän salasanalla. Älä jaa tai lisää yhteysmerkkijonoa versionhallintaan.

### Atlas-asetukset selkokielellä

- **Projekti:** ryhmittelee Atlas-resurssit ja niiden käyttäjät.
- **Klusteri:** pilvessä toimiva tietokantaympäristö. Käytä tällä kurssilla pientä maksutonta tai jaettua vaihtoehtoa, jos sellainen on tarjolla.
- **Tietokantakäyttäjä:** tunnukset, joilla sovellus käyttää tietoja; eri tunnukset kuin Atlas-verkkosivustoon kirjautumisessa.
- **Verkon käyttöoikeudet:** määrittävät, mitkä IP-osoitteet saavat muodostaa yhteyden klusteriin. Lisää vain tarvitsemasi osoite.
- **Yhteysmerkkijono:** kertoo sovellukselle klusterin osoitteen ja kirjautumistiedot. Käsittele sitä salaisuutena, koska se sisältää tunnistetietoja.
- **Tietokanta ja kokoelma:** dokumenttien loogiset säiliöt. MongoDB luo ne ensimmäisen lisäyksen yhteydessä, jos niitä ei vielä ole.

### Vapaaehtoinen lisätyökalu: MongoDB Compass

MongoDB Compass on erikseen asennettava työpöytäsovellus MongoDB-tietokantojen tarkasteluun. Se ei ole kurssin vaatimus: Atlasin selainkäyttöliittymä ja Python-harjoitukset riittävät kaikkiin pakollisiin tehtäviin. Opettaja voi näyttää Compassin käyttöä Linuxilla, ja muut osallistujat voivat asentaa sen halutessaan. Compassin asentamiseen tai vianmääritykseen ei käytetä yhteistä kurssiaikaa.

Jos haluat kokeilla Compassin käyttöä, asenna se etukäteen [viralliselta lataussivulta](https://www.mongodb.com/try/download/compass). Valitse oma käyttöjärjestelmäsi ja seuraa sivun ohjeita:

- Windows: lataa Windows-asennuspaketti.
- macOS: lataa macOS-paketti ja siirrä sovellus Ohjelmat-kansioon ohjeen mukaan.
- Linux: valitse jakeluusi sopiva paketti, esimerkiksi `.deb` Debian-/Ubuntu-pohjaiselle järjestelmälle tai `.rpm` RPM-pohjaiselle järjestelmälle. Opettaja voi asentaa Compassin omalle Linux-koneelleen ennen kurssia.

Yhdistä Compass Atlas-klusteriin Atlaksen **Connect**-toiminnolla ja valitse Compassin yhteysvaihtoehto. Yhteysmerkkijono sisältää tunnistetietoja: älä jaa sitä näytönjaossa tai lisää sitä versionhallintaan. Compassin selaus- ja kyselytoiminnot ovat lisätapa tarkastella samaa dataa, jota käytät kurssilla Atlasin ja Pythonin kautta.

## 4. Luo paikallinen yhteys Atlasiin

Kloonaa tai lataa GitHub-projekti ja avaa pääte projektin kansiossa:

```bash
git clone <repository-url>
cd python-nosql
```

Asenna projektin riippuvuudet:

```bash
uv sync
```

`uv sync` luo `.venv`-virtuaaliympäristön ja asentaa `uv.lock`-tiedostoon lukitut riippuvuusversiot. Ympäristöä ei tarvitse aktivoida erikseen: suorita projektin komennot `uv run` -komennolla.

Kopioi ensin `.env.example` uudeksi `.env`-tiedostoksi:

```bash
# macOS / Linux
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
```

Lisää sitten Atlas-yhteysmerkkijono muuttujaan `MONGODB_URI`. Säilytä lainausmerkit ja korvaa esimerkkiosoite omallasi:

```dotenv
MONGODB_URI="mongodb+srv://course_user:YOUR_PASSWORD@your-cluster.example.mongodb.net/?retryWrites=true&w=majority"
MONGODB_DATABASE="nosql_course"
```

Jos salasanassa on esimerkiksi merkkejä `@`, `:`, `/`, `?`, `#` tai `%`, koodaa salasanan erikoismerkit URL-muotoon yhteysmerkkijonossa. Käytä pohjana Atlaksen antamaa yhteysmerkkijonoa.

Git ohittaa `.env`-tiedoston. Älä koskaan lisää sitä versionhallintaan, liitä julkiseen tikettiin tai sisällytä kuvakaappaukseen. Jos tunnistetiedot paljastuvat, vaihda ne heti Atlasissa. `.env.example` sisältää vain paikkamerkkejä.

## 5. Yhdistä tietokantaan ja suorita esimerkki

Suorita yhteys- ja kyselyesimerkki:

```bash
uv run app.py
```

Skripti yhdistää Atlasiin, tarkistaa yhteyden, lisää esimerkkikirjat vain tarvittaessa ja suorittaa kyselyesimerkkejä. Sen voi suorittaa useita kertoja turvallisesti samoilla `book_id`-arvoilla. Skripti ei poista tietoja.

Suorita muut Python-skriptit samoilla riippuvuuksilla komennolla `uv run python oma_skripti.py`.

Jos yhteys ei toimi, tarkista:

1. Klusterin käyttöönotto on valmistunut ja klusteri on käynnissä.
2. Nykyinen IP-osoitteesi on sallittu Atlaksen verkkoasetuksissa.
3. Tietokantakäyttäjän tunnus ja salasana ovat oikein, ja salasanan erikoismerkit on URL-koodattu.
4. `MONGODB_URI` on määritetty `.env`-tiedostossa ja `uv sync` on suoritettu onnistuneesti.
5. Verkkosi sallii lähtevät yhteydet Atlasiin.

## 6. Suorita kyselyitä

Esimerkeissä käytetään `books`-kokoelmaa. MongoDB lisää dokumenttiin automaattisesti `_id`-kentän, jos et anna sitä itse.

Aloita oma Python-tiedosto lataamalla asetukset ja valitsemalla kokoelma:

```python
import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.environ["MONGODB_URI"])
database_name = os.getenv("MONGODB_DATABASE", "nosql_course")
books = client[database_name]["books"]
```

Suorita seuraavat kyselyesimerkit tämän alustuksen jälkeen. Sulje yhteys ohjelman lopussa komennolla `client.close()`.

### Kirjoitustoiminnot (lyhyt sivuesimerkki)

```python
books.insert_one({
    "book_id": "book-001",
    "title": "Kuun hiljainen planeetta",
    "author": "A. Esimerkki",
    "year": 2024,
    "genres": ["tieteiskirjallisuus", "seikkailu"],
    "available": True,
})
```

Lisää useita dokumentteja kerralla komennolla `insert_many([...])`. Esimerkeissä `book_id` toimii yksinkertaisena tunnisteena; MongoDB lisää dokumenttiin lisäksi `_id`-kentän. Analyytikon tavallisessa työssä lukeminen ja analysointi ovat usein keskeisiä, joten kirjoitustoiminnot ovat tällä kurssilla sivuosassa. Harjoittele päivityksiä ja poistoja vain kurssin testidatalla.

### Hae dokumentteja

```python
# Kaikki tieteiskirjallisuuden kirjat
books.find({"genres": "tieteiskirjallisuus"})

# Vuoden 2020 jälkeen julkaistut, uusimmasta vanhimpaan; näytä valitut kentät
books.find(
    {"year": {"$gt": 2020}},
    {"_id": 0, "title": 1, "year": 1},
).sort("year", -1).limit(5)
```

Yleisiä vertailuoperaattoreita ovat `$gt` (suurempi kuin), `$gte` (suurempi tai yhtä suuri kuin), `$lt` (pienempi kuin) ja `$in` (arvo löytyy listasta). Suodatin `{"genres": "tieteiskirjallisuus"}` löytää dokumentit, joiden taulukossa on kyseinen arvo.

### Päivitä ja poista dokumentteja

```python
books.update_one(
    {"book_id": "book-001"},
    {"$set": {"available": False}},
)

books.delete_one({"book_id": "book-001"})
```

Ole tarkka suodattimien kanssa: tyhjä suodatin `{}` osuu kaikkiin dokumentteihin. Käytä harjoituksissa erillistä kurssitietokantaa, tarkista suodatin ennen tietojen muuttamista tai poistamista äläkä tee laajoja päivityksiä tai poistoja itsellesi tärkeään dataan.

### Kokoa tietoja aggregoinnilla

```python
pipeline = [
    {"$unwind": "$genres"},
    {"$group": {"_id": "$genres", "book_count": {"$sum": 1}}},
    {"$sort": {"book_count": -1}},
]

books.aggregate(pipeline)
```

Aggregointiputki käsittelee dokumentteja vaiheittain. Tässä `$unwind` tekee väliaikaisen tietueen jokaiselle lajityypille, `$group` laskee niiden määrät ja `$sort` järjestää tulokset.

Aggregointiputkella voi vastata esimerkiksi kysymykseen: montako kirjaa kussakin lajityypissä on ja mikä on niiden keskimääräinen julkaisuvuosi?

```python
pipeline = [
    {"$unwind": "$genres"},
    {
        "$group": {
            "_id": "$genres",
            "book_count": {"$sum": 1},
            "average_year": {"$avg": "$year"},
        }
    },
    {"$sort": {"book_count": -1}},
]

books.aggregate(pipeline)
```

PyMongo palauttaa `find()`- ja `aggregate()`-kutsujen tulokset kursoreina. Tulosta tulokset käymällä ne läpi:

```python
for book in books.find({"available": True}, {"_id": 0, "title": 1}):
    print(book)
```

Analyysin tulokset voi käsitellä Pythonissa tai viedä CSV-tiedostoon Pythonin vakiokirjaston `csv`-moduulilla:

```python
import csv

results = list(books.aggregate(pipeline))
with open("genre_summary.csv", "w", newline="", encoding="utf-8") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=["_id", "book_count", "average_year"])
    writer.writeheader()
    writer.writerows(results)
```

## 7. Harjoitus: analysoi kirja-aineistoa

Käytä `books`-kokoelmaa ja esimerkkidataa. Ratkaise tehtävät Pythonilla ja kirjoita ensin muistiin, mihin analyysikysymykseen haluat vastauksen.

1. Kuinka monta kirjaa aineistossa on? Kuinka monta niistä on saatavilla?
2. Hae saatavilla olevat, vuoden 2020 jälkeen julkaistut kirjat. Näytä vain nimi, kirjoittaja ja vuosi sekä lajittele uusimmasta vanhimpaan.
3. Laske aggregointiputkella, montako kirjaa kuuluu kuhunkin lajityyppiin. Mikä lajityyppi on yleisin?
4. Laske jokaiselle lajityypille keskimääräinen julkaisuvuosi. Mitä tulos kertoo aineistosta?
5. Hae kaikki kirjat, joiden kirjoittaja on `M. Niemi`. Vertaa suodatettua tulosta koko aineiston yhteenvetoon.
6. Suorita aggregointi Pythonilla ja vie yhteenveto CSV-tiedostoon edellisen esimerkin avulla.

**Lisätehtäviä**

- Hae kirjoja kahdelta kirjoittajalta `$in`-operaattorilla ja vertaa tulosjoukkoa erillisiin kyselyihin.
- Etsi kirjat, joilla on useampi kuin yksi lajityyppi. Mieti, miten taulukkomuoto vaikuttaa suodatukseen.
- Lisää yhteen dokumenttiin `rating`-kenttä ja hae kirjat, joiden arvosana on vähintään 4.
- Ehdota yhtä kirjan dokumenttiin sisällytettävää kenttää ja yhtä erilliseen kokoelmaan tallennettavaa tietoa. Perustele valintasi.

Esitä jokaisen tehtävän tuloksesta lyhyt johtopäätös. Hyvässä analyysissä ei riitä, että kysely toimii: tarkista, että tulos vastaa kysymykseen, ja kerro, mitä se tarkoittaa.

## 8. Miten jatkaa

- Tutustu MongoDB:n [PyMongo-dokumentaatioon](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/) ja [kyselyohjeisiin](https://www.mongodb.com/docs/manual/tutorial/query-documents/).
- Opiskele [tietomallinnusta](https://www.mongodb.com/docs/manual/data-modeling/) ja [aggregointiputkia](https://www.mongodb.com/docs/manual/aggregation/).
- Kokeile toista kokoelmaa, esimerkiksi `authors`-kokoelmaa, ja vertaa kirjoittajan sisällyttämistä kirjadokumenttiin viittaukseen kirjoittajadokumenttiin.
- Lisää syötteiden validointi ja testit ennen kuin kehität kurssiskriptistä sovelluksen.

## Projektin tiedostot

- [`app.py`](app.py) — yhteystarkistus, esimerkkidatan turvallinen lisäys ja kyselyesimerkit.
- [`data/books.json`](data/books.json) — pieni esimerkkiaineisto Atlas-tuontia tai tarkastelua varten.
- [`.env.example`](.env.example) — paikallisten asetusten malli, jossa on paikkamerkit.
- [`pyproject.toml`](pyproject.toml) — projektin metatiedot ja riippuvuusvaatimukset.
- [`uv.lock`](uv.lock) — tarkat riippuvuusversiot toistettavia uv-asennuksia varten.

## Lisenssi

Valitse ja lisää lisenssi ennen kuin julkaiset tämän repositorion muiden käyttöön. Toistaiseksi projektilla ei ole määriteltyä lisenssiä.
