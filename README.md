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

## Kurssiohjelma (2 päivää, klo 9.00–15.00)

Kumpanakin päivänä on viisi tuntia kurssiaikaa; lounastauko ei sisälly siihen. Kaksi 15 minuutin taukoa sisältyvät kurssiaikaan, joten varsinaista työskentelyaikaa on päivässä 4 tuntia 30 minuuttia. Lounas on klo 11.30–12.30 ja tauot klo 10.00–10.15 sekä 13.30–13.45.

### Päivä 1 — NoSQL-perusteet, Atlas ja ensimmäinen Python-yhteys

| Aika | Aihe | Mitä teet |
| --- | --- | --- |
| 9.00–9.30 | Aloitus ja analyysikysymykset | Käy läpi oppimistavoitteet ja tutustu siihen, millaisiin kysymyksiin kurssin aineistosta haetaan vastauksia. |
| 9.30–10.00 | SQL, NoSQL ja dokumentit | Vertaa tauluja, rivejä ja liitoksia kokoelmiin, dokumentteihin ja sisäkkäiseen dataan. |
| 10.00–10.15 | Tauko | |
| 10.15–11.00 | Atlas-tili, projekti ja klusteri | Luo Atlas-tili ja kurssiprojekti sekä maksuton klusteri, jos sellainen on tarjolla. |
| 11.00–11.30 | Verkkoyhteys ja tietokantakäyttäjä | Salli nykyinen IP-osoitteesi ja luo tietokantakäyttäjä. |
| 11.30–12.30 | Lounas | |
| 12.30–13.15 | Data Explorer | Luo `nosql_course`-tietokanta ja `books`-kokoelma sekä tutustu selaimen näkymään. |
| 13.15–13.30 | Python-yhteyden asetukset | Valitse Atlasissa Python ja PyMongo sekä kopioi yhteysmerkkijono turvallisesti paikalliseen `.env`-tiedostoon. |
| 13.30–13.45 | Tauko | |
| 13.45–14.30 | Yhdistä Pythonilla | Suorita uv-projekti, muodosta yhteys Atlasiin ja lisää esimerkkikirjat. |
| 14.30–15.00 | Tarkista data ja kertaa | Varmista, että kirjat näkyvät Data Explorerissa, ja kertaa päivän vaiheet. |

### Päivä 2 — Kyselyt, aggregointi ja analyysiharjoitus

| Aika | Aihe | Mitä teet |
| --- | --- | --- |
| 9.00–9.20 | Kertaus | Kertaa dokumentit ja varmista, että Atlas-projektisi ja Python-yhteytesi toimivat. |
| 9.20–10.00 | Kyselyiden suunnittelu | Muuta analyysikysymys suodattimiksi ja keskustele siitä, mitä kenttiä tarvitset vastaukseen. |
| 10.00–10.15 | Tauko | |
| 10.15–11.00 | Kyselyt Pythonilla | Hae dokumentteja, valitse kenttiä, lajittele tuloksia ja rajaa niiden määrää. |
| 11.00–11.30 | Päivitykset ja poistot | Kokeile kirjoitustoimintoja vain kurssin testidatalla ja tarkista suodattimet ennen muutoksia. |
| 11.30–12.30 | Lounas | |
| 12.30–13.30 | Aggregointi analyysissä | Ryhmittele dataa, laske yhteenvetoja ja tulkitse tuloksia analyysikysymyksen kannalta. |
| 13.30–13.45 | Tauko | |
| 13.45–14.15 | Kyselytulokset ja CSV | Käsittele tuloksia Pythonissa ja harjoittele niiden vientiä CSV-tiedostoon. |
| 14.15–14.50 | Itsenäinen analyysiharjoitus | Vastaa alla oleviin kirjakokoelman analyysikysymyksiin. |
| 14.50–15.00 | Yhteenveto ja jatko | Käy löydökset läpi, kertaa turvalliset tietokantatavat ja valitse seuraavat opiskelun aiheet. |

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
| Tietokanta (*database*) | Tietokanta (*database*) |
| Taulu (*table*) | Kokoelma (*collection*) |
| Rivi (*row*) | Dokumentti (*document*) |
| Sarake (*column*) | Kenttä (*field*) |
| Taulujen liittäminen (*join*) | Tietojen sisällyttäminen (*embedding*) tai viittaus (*reference*) toiseen dokumenttiin |
| Skeema (*schema*) määritellään usein etukäteen | Joustava skeema (*flexible schema*); validointi (*validation*) on myös mahdollista |

Vertailu auttaa hahmottamaan käsitteitä, mutta vastineet eivät ole täysin samoja. SQL-tietokannoissa voidaan käsitellä joustavaa dataa, ja MongoDB:ssä voidaan validoida dokumentteja sekä mallintaa suhteita. Kumpikaan lähestymistapa ei ole automaattisesti parempi.

**Relaatio- ja dokumenttitietokantojen erot käytännössä**

- Jos esimerkiksi kirjan nimi, kirjoittaja ja julkaisuvuosi haetaan yleensä samalla kertaa, ne voidaan tallentaa samaan dokumenttiin. Silloin sovellus voi hakea ne yhdellä kyselyllä.
- Relaatiotietokannat sopivat usein tilanteisiin, joissa tiedot liittyvät toisiinsa. Niissä voidaan esimerkiksi varmistaa, että tilaus liittyy olemassa olevaan asiakkaaseen, ja käsitellä usean taulun muutokset yhtenä kokonaisuutena.
- MongoDBssä saman kokoelman dokumenteissa voi olla eri kenttiä. Tämä joustavuus voi helpottaa tietomallin muuttamista, mutta jos dokumenttien rakenteet poikkeavat paljon toisistaan, sovelluksen kyselyitä ja koodia voi olla vaikeampi ylläpitää.
- MongoDBssä päätetään, mitkä tiedot tallennetaan samaan dokumenttiin ja mitkä erikseen. Esimerkiksi kirjan lajityypit voi tallentaa kirjan dokumenttiin. Jos useilla kirjoilla on sama kirjoittaja, kirjoittajan tiedot voi tallentaa erilliseen dokumenttiin, johon kirjat viittaavat. Valintaan vaikuttaa se, haetaanko ja päivitetäänkö tietoja yleensä yhdessä vai erikseen.

## 2. Ennen kurssia: valmistele tietokone

- Tietokone, ajantasainen verkkoselain ja internetyhteys.
- [uv](https://docs.astral.sh/uv/getting-started/installation/) asennettuna. uv hallitsee projektin Python-ympäristöä ja riippuvuuksia.
- Pääsy komentoriville: Windows PowerShell, macOS:n Terminal tai Linuxin pääte.
- Maksutonta harjoitustasoa varten ei yleensä tarvita maksutapaa, mutta pilvipalveluntarjoajien vaihtoehdot ja Atlas-paketit voivat muuttua. Tarkista Atlasissa näkyvä paketti ja hinnoittelu ennen resurssien luomista.

Tee ennen kurssia seuraavat vaiheet, jotta asennuksiin ei kulu kurssiaikaa: (TODO)

1. Asenna uv virallisen [asennusohjeen](https://docs.astral.sh/uv/getting-started/installation/) mukaan. Ohjeessa on Windows-, macOS- ja Linux-vaihtoehdot.
2. Kloonaa tai lataa tämä GitHub-projekti.
3. Avaa pääte projektin kansiossa ja suorita `uv sync`.
4. Varmista, että komennot toimivat:

   ```bash
   uv --version
   uv run python --version
   ```

5. Älä asenna MongoDB Compassin kaltaisia lisätyökaluja kurssia varten. Niitä ei tarvita harjoituksiin.

Jos et pysty asentamaan uv:tä tai suorittamaan komentoja, ilmoita siitä opettajalle ennen kurssia. MongoDB Atlas -tilin ja klusterin voit luoda yhdessä muiden kanssa kurssin ensimmäisenä päivänä. (TODO)

MongoDB:n käyttöliittymä voi muuttua. Jos painike tai valikko on siirtynyt, etsi kyseinen toiminto virallisesta [Atlas-dokumentaatiosta](https://www.mongodb.com/docs/atlas/).

## 3. Luo MongoDB Atlas -tili

1. Avaa [MongoDB-tilin rekisteröitymissivu](https://account.mongodb.com/account/register). Jos aloitat MongoDB:n etusivulta, valitse **Get Started**. Jos sivu näyttää kirjautumisnäkymän, valitse **Sign Up**.

   ![MongoDB:n etusivu, jossa Get Started vie rekisteröitymiseen](docs/images/atlas/atlas-homepage.png)

   ![Kirjautumisnäkymän Sign Up -linkki](docs/images/atlas/atlas-login-signup.png)

2. Täytä rekisteröintilomake. Käytä sähköpostiosoitetta, johon pääset myös opintojen jälkeen. Atlas-tili on eri asia kuin myöhemmin luotava tietokantakäyttäjä.

   ![MongoDB-tilin tyhjä rekisteröintilomake](docs/images/atlas/atlas-account-register.png)

3. Vahvista sähköpostiosoite, jos sitä pyydetään. Atlas voi sen jälkeen pyytää ottamaan käyttöön monivaiheisen tunnistautumisen (MFA).
4. Valitse MFA-tapa. Turva-avain tai tunnistussovellus on suositeltava vaihtoehto; sähköposti on myös mahdollinen. Sähköpostivahvistus lähetetään tämän tilin rekisteröityyn osoitteeseen.

   ![MongoDB-tilin MFA-vaihtoehdot; kuvasta on rajattu osoiterivi pois](docs/images/atlas/atlas-mfa-options.png)

   Älä jaa vahvistuskoodeja, MFA-salaisuuksia tai palautuskoodeja. Älä ota niistä kuvakaappauksia.

Tilin luomisen jälkeen jatka uuden Atlas-projektin luomiseen.

## 4. Luo projekti, klusteri ja tietokanta

### Luo projekti ja maksuton klusteri

1. Luo projekti Atlasissa, esimerkiksi nimellä `NoSQL-kurssi`. Tunnisteet (*tags*) ovat valinnaisia.

   ![Atlas-projektin luonti; tunnisteet ovat valinnaisia](docs/images/atlas/project-create.png)

2. Valitse projektissa **Build a Database** tai **Create**, jotta pääset luomaan klusterin.
3. Valitse testi- ja kehityskäyttöön **Free**. Älä valitse **M10**- tai **Flex**-tasoa, jos tavoitteena on maksuton harjoitusklusteri. Tarkista hinnasta, että siinä lukee `$0/hour`.

   ![Atlasin klusteritasot; Free on valittuna](docs/images/atlas/free-cluster.png)

4. Valitse klusterille nimi ja alue. Valitse käytettävissä oleva lähialue. Poista **Preload sample dataset** -valinta, koska kurssilla käytetään omaa aineistoa. Valinta voi olla oletuksena päällä.

   ![Free M0 -klusterin aloitusnäkymä; poista Preload sample dataset -valinta ennen jatkamista](docs/images/atlas/atlas-free-cluster-setup.png)

   Kuvassa näyteaineiston valinta on vielä päällä, jotta löydät valintaruudun. Poista valinta ennen kuin painat **Set up a free cluster for me**.
5. Jos haluat harjoitella verkkoyhteyksien ja tietokantakäyttäjän määritystä itse, poista **Automate security setup** -valinta. Odota, että klusterin tila on **ACTIVE**.

   ![Aktiivinen Free-klusteri, jossa datakoko on vielä 0 B](docs/images/atlas/cluster-active-no-data.png)

   Tämä näkymä on normaali: klusteri on valmis, mutta kurssitietokantaa ei ole vielä luotu. Jos peruit Atlaksen ehdottaman näyteaineiston tai tietokannan luomisen, se ei haittaa. Luo oma `nosql_course`-tietokanta ja `books`-kokoelma seuraavassa Data Explorer -vaiheessa. MongoDB voi luoda ne myös automaattisesti, kun sovellus lisää ensimmäisen dokumentin.

### Määritä verkkoyhteys ja tietokantakäyttäjä

1. Avaa klusterin **Connect**-toiminto ja lisää nykyinen IP-osoitteesi valitsemalla **Add Your Current IP Address**. Voit tehdä tämän myös kohdassa **Security → Database & Network Access → IP Access List**. Jos IP-osoitteesi vaihtuu, lisää uusi osoite. Älä käytä sallintaa kaikkialta (`0.0.0.0/0`).
2. Connect-ikkunan käyttäjänluontipikatoiminto voi antaa ensimmäiselle käyttäjälle `atlasAdmin`-oikeudet. Ne ovat laajat oikeudet.

   ![Atlasin yhteysasetusten näkymä: IP-osoitteen lisääminen ja tietokantakäyttäjän luonti](docs/images/atlas/security-setup.png)

   Suositeltu tapa kurssilla on sulkea Connect-ikkuna IP-osoitteen lisäämisen jälkeen ja luoda rajattu käyttäjä kohdassa **Security → Database & Network Access → Database Users → Add New Database User**. Valitse salasanatunnistautuminen ja `readWrite`-rooli `nosql_course`-tietokantaan. Jos käytät `kaggle_books.py`-tuontiskriptiä, lisää samalle käyttäjälle myös `readWrite`-rooli `kaggle_books`-tietokantaan. Käytä yksilöllistä salasanaa ja säilytä se turvallisesti. Jos käytät Connect-ikkunan `atlasAdmin`-pikatoimintoa, käytä sitä vain tässä erillisessä harjoitusprojektissa, äläkä missään oikeassa tai tuotantodatassa.

### Luo tietokanta ja kokoelma

1. Avaa klusterin vasemmasta valikosta **Data Explorer**. Jos klusteri on tyhjä, valitse **Create database**. Älä valitse **Load sample data**: kurssilla käytetään omaa kirja-aineistoa.

   ![Tyhjä Data Explorer, jossa luodaan tietokanta](docs/images/atlas/data-explorer-empty.png)

2. Täytä tietokannan nimeksi `nosql_course` ja kokoelman nimeksi `books`.

   ![Tietokannan ja books-kokoelman nimet luonti-ikkunassa](docs/images/atlas/create-database.png)

3. Jätä **Time-Series** valitsematta. Se on aikasarjoille, kuten aikaleimallisille mittauksille, eikä tavallisille kirjadokumenteille. Jätä myös **Additional preferences** oletusasetuksiin. Valitse sitten **Create Database**.
4. Luonnin jälkeen vasemmalla pitäisi näkyä klusteri, `nosql_course`-tietokanta ja sen alla `books`-kokoelma. Tyhjä kokoelma on tässä vaiheessa oikein: dokumentteja ei ole vielä lisätty.

   ![Luotu nosql_course.books-kokoelma, jossa ei vielä ole dokumentteja](docs/images/atlas/books-collection-empty.png)

5. Jätä kokoelma tyhjäksi. Tässä Data Explorer -näkymässä **ADD DATA** avaa yksittäisen dokumentin lisäyksen. Kurssin esimerkkikirjat lisätään myöhemmin paikallisella Python-ohjelmalla.

### Kopioi Python-yhteysmerkkijono

1. Avaa projektin vasemmasta valikosta **Database → Clusters**. Etsi klusterisi ja paina sen riviltä **Connect**.

   ![Connect-painike klusterin rivillä Clusters-näkymässä](docs/images/atlas/connect-from-clusters.png)

2. Valitse **Drivers and Client Libraries**. Tämä vaihtoehto on Python-sovelluksen yhteyttä varten. Älä valitse esimerkiksi **Atlas SQL**- tai **Compass**-vaihtoehtoa.

   ![Atlasin yhteystapojen valinta; Drivers and Client Libraries on ylin vaihtoehto](docs/images/atlas/connect-method.png)

3. Valitse kieleksi **Python** ja kirjastoksi **PyMongo (Synchronous)**.

   ![Python ja PyMongo valittuna Atlasin yhteysasetuksissa](docs/images/atlas/python-driver.png)

4. Vieritä Connect-ikkunaa alaspäin. **Configure connection string** -välilehdellä näkyy yhteysmerkkijono, joka alkaa yleensä `mongodb+srv://`. Kopioi se Atlasin kopiointipainikkeella. Aiempi kuvakaappaus näyttää tämän saman ikkunan yläosan; yhteysmerkkijonoa ei kuvata, koska se sisältää tunnistetietoja.
5. Kun paikallinen projektikansio ja `.env`-tiedosto ovat valmiina (ks. luku 5), liitä yhteysmerkkijono `MONGODB_URI`-arvoksi. Säilytä rivin lainausmerkit ja korvaa `<db_password>` tietokantakäyttäjän salasanalla. Jos salasanassa on erikoismerkkejä, URL-koodaa ne. Jätä `MONGODB_DATABASE="nosql_course"` ennalleen.
6. Älä ota yhteysmerkkijonosta kuvakaappausta, lähetä sitä viestissä tai lisää sitä GitHubiin. `.env` on lisätty `.gitignore`-tiedostoon, joten se jää paikalliseksi.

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

## 5. Luo paikallinen yhteys Atlasiin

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
MONGODB_DATABASE_ANALYSIS="kaggle_books"
```

Jos salasanassa on esimerkiksi merkkejä `@`, `:`, `/`, `?`, `#` tai `%`, koodaa salasanan erikoismerkit URL-muotoon yhteysmerkkijonossa. Käytä pohjana Atlaksen antamaa yhteysmerkkijonoa.

`MONGODB_DATABASE` on pienen kurssiesimerkin tietokanta. `MONGODB_DATABASE_ANALYSIS`
on ison Kaggle-aineiston erillinen tietokanta. Pidä molemmat aktiivisina
`.env`-tiedostossa, jotta eri harjoitukset eivät sekoita tietokantojaan.

Git ohittaa `.env`-tiedoston. Älä koskaan lisää sitä versionhallintaan, liitä julkiseen tikettiin tai sisällytä kuvakaappaukseen. Jos tunnistetiedot paljastuvat, vaihda ne heti Atlasissa. `.env.example` sisältää vain paikkamerkkejä.

## 6. Yhdistä tietokantaan ja suorita esimerkki

Suorita yhteys- ja kyselyesimerkki:

```bash
uv run app.py
```

Skripti yhdistää Atlasiin, tarkistaa yhteyden, lisää esimerkkikirjat vain tarvittaessa ja suorittaa kyselyesimerkkejä. Sen voi suorittaa useita kertoja turvallisesti samoilla `book_id`-arvoilla. Skripti ei poista tietoja.

Onnistuneessa ajossa tuloste kertoo, että yhteys Atlasiin muodostui ja esimerkkidata on tietokannassa. Sen jälkeen näet kyselyiden tuloksia, kuten kirjojen määrän lajityypeittäin. Tarkka tuloste voi vaihdella.

![Esimerkki onnistuneesta Atlas-yhteydestä ja kyselyiden tulosteesta](docs/images/atlas/python-run-success.png)

Voit varmistaa tuloksen myös selaimessa: avaa Atlasin **Data Explorer → nosql_course → books**. **Documents**-välilehdellä pitäisi näkyä kuusi kirjadokumenttia.

![Kuusi esimerkkikirjaa näkyvissä Atlasin Data Explorerissa](docs/images/atlas/books-data-visible.png)

Suorita muut Python-skriptit samoilla riippuvuuksilla komennolla `uv run python oma_skripti.py`.

Jos yhteys ei toimi, tarkista:

1. Klusterin käyttöönotto on valmistunut ja klusteri on käynnissä.
2. Nykyinen IP-osoitteesi on sallittu Atlaksen verkkoasetuksissa.
3. Tietokantakäyttäjän tunnus ja salasana ovat oikein, ja salasanan erikoismerkit on URL-koodattu.
4. `MONGODB_URI` on määritetty `.env`-tiedostossa ja `uv sync` on suoritettu onnistuneesti.
5. Verkkosi sallii lähtevät yhteydet Atlasiin.

## 7. Suorita kyselyitä

Esimerkeissä käytetään `books`-kokoelmaa. MongoDB lisää dokumenttiin automaattisesti `_id`-kentän, jos et anna sitä itse.

Luo projektin juureen uusi Python-tiedosto, esimerkiksi `queries.py`. Älä muuta `app.py`-tiedostoa: se on valmis yhteys- ja dataesimerkki. Lisää uuteen tiedostoon ensin yhteyden alustus:

```python
import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.environ["MONGODB_URI"])
database_name = os.getenv("MONGODB_DATABASE", "nosql_course")
books = client[database_name]["books"]

client.admin.command("ping")
print(f"Yhteys toimii. Kokoelma: {database_name}.books")

for book in books.find({}, {"_id": 0, "title": 1}).limit(5):
    print(book)

client.close()
```

`ping` varmistaa yhteyden Atlas-klusteriin. Kysely hakee enintään viisi kirjan nimeä, ja `for`-silmukka tulostaa ne terminaaliin.

![Yhteystesti onnistui ja kirjojen nimet tulostuivat terminaaliin](docs/images/atlas/queries-output.png)

Suorita tiedosto projektin juurikansiossa:

```bash
uv run python queries.py
```

Kun kokeilet alla olevia esimerkkejä, lisää ne ennen `client.close()`-riviä. Voit ajaa kyselyesimerkkejä uudelleen. Kirjoitustoiminnot (`insert_one`, `update_one` ja `delete_one`) muuttavat tietokantaa, joten seuraa niiden ohjeita ennen suorittamista.

### Kirjoitustoiminnot (lyhyt sivuesimerkki)

```python
result = books.insert_one({
    "book_id": "book-demo-001",
    "title": "Kurssin testikirja",
    "author": "A. Esimerkki",
    "year": 2025,
    "genres": ["tieteiskirjallisuus", "seikkailu"],
    "available": True,
})
print(f"Kirja lisättiin. MongoDB:n _id: {result.inserted_id}")
```

Tuloste kertoo, että lisäys onnistui, ja näyttää MongoDB:n dokumentille luoman `_id`-arvon. Käytä erillistä `book-demo-001`-testitunnusta; älä käytä `book-001`-tunnusta, joka kuuluu valmiiseen aineistoon. `insert_one` lisää uuden dokumentin joka ajolla, joten suorita esimerkki vain kerran. Kun lisäys on onnistunut, kommentoi tai poista tämä `insert_one`-lohko ennen tiedoston seuraavaa ajoa. Jos haluat kokeilla lisäystä uudelleen, poista edellinen `book-demo-001`-testidokumentti ensin tai käytä uutta tunnusta.

Lisää useita dokumentteja kerralla komennolla `insert_many([...])`. Esimerkeissä `book_id` toimii yksinkertaisena tunnisteena; MongoDB lisää dokumenttiin lisäksi `_id`-kentän. Päivitys- ja poistoesimerkit käyttävät samaa erillistä testidokumenttia: kokeile niitä vasta, kun `book-demo-001` on lisätty. Poiston jälkeen samaa dokumenttia ei enää löydy, joten `modified_count` tai `deleted_count` voi seuraavalla ajolla olla nolla. Analyytikon tavallisessa työssä lukeminen ja analysointi ovat usein keskeisiä, joten kirjoitustoiminnot ovat tällä kurssilla sivuosassa. Harjoittele päivityksiä ja poistoja vain kurssin testidatalla.

### Hae dokumentteja

```python
# Kaikki tieteiskirjallisuuden kirjat
for book in books.find({"genres": "tieteiskirjallisuus"}):
    print(book)

# Vuoden 2020 jälkeen julkaistut, uusimmasta vanhimpaan; näytä valitut kentät
for book in books.find(
    {"year": {"$gt": 2020}},
    {"_id": 0, "title": 1, "year": 1},
).sort("year", -1).limit(5):
    print(book)
```

Yleisiä vertailuoperaattoreita ovat `$gt` (suurempi kuin), `$gte` (suurempi tai yhtä suuri kuin), `$lt` (pienempi kuin) ja `$in` (arvo löytyy listasta). Suodatin `{"genres": "tieteiskirjallisuus"}` löytää dokumentit, joiden taulukossa on kyseinen arvo.

### Päivitä ja poista dokumentteja

```python
update_result = books.update_one(
    {"book_id": "book-demo-001"},
    {"$set": {"available": False}},
)
print(f"Päivitettyjä dokumentteja: {update_result.modified_count}")

delete_result = books.delete_one({"book_id": "book-demo-001"})
print(f"Poistettuja dokumentteja: {delete_result.deleted_count}")
```

Ole tarkka suodattimien kanssa: tyhjä suodatin `{}` osuu kaikkiin dokumentteihin. Käytä harjoituksissa erillistä kurssitietokantaa, tarkista suodatin ennen tietojen muuttamista tai poistamista äläkä tee laajoja päivityksiä tai poistoja itsellesi tärkeään dataan.

### Kokoa tietoja aggregoinnilla

```python
pipeline = [
    {"$unwind": "$genres"},
    {"$group": {"_id": "$genres", "book_count": {"$sum": 1}}},
    {"$sort": {"book_count": -1}},
]

for result in books.aggregate(pipeline):
    print(result)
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

for result in books.aggregate(pipeline):
    print(result)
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

## 8. Harjoitus: analysoi kirja-aineistoa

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

## 9. Valmistele Jupyter Notebookin kernel

Notebook-harjoitukset tarvitsevat projektin riippuvuudet. Avaa VS Coden
terminaali siinä projektikansiossa, jossa `pyproject.toml` sijaitsee, ja
suorita:

```bash
uv sync
```

Jos projektin ympäristö ei näy Notebookin kernel-valikossa, rekisteröi se:

```bash
uv run python -m ipykernel install --user --name python-nosql --display-name "Python NoSQL (.venv)"
```

Avaa Notebook, valitse oikeasta yläkulmasta **Select Kernel → Select Another
Kernel → Jupyter Kernel → Python NoSQL (.venv)** ja suorita ensimmäinen
koodisolu. Kurssikansion nimi voi olla `python-nosql-opetusmateriaalit`, mutta
komennot ajetaan projektin sisältä — siitä kansiosta, jossa `pyproject.toml`,
`.env` ja Notebook ovat. Kerneliksi valitaan projektin `.venv`, ei kansionimen
mukaan muuta Python-ympäristöä.

## 10. Tuo ja analysoi Kaggle-kirja-aineisto

Tässä harjoituksessa käytetään samaa Atlas-klusteria kuin
`nosql_course`-esimerkeissä, mutta luodaan sen alle **oma tietokanta**
`kaggle_books` ja kokoelma `books`. Näin iso aineisto pysyy erillään kurssin
pienestä `nosql_course.books`-esimerkkikokoelmasta.

### Luo tietokanta ja kokoelma Atlasissa

1. Avaa Atlasissa klusterin **Data Explorer**.
2. Valitse **Create database**.
3. Anna tietokannan nimeksi `kaggle_books` ja kokoelman nimeksi `books`, ja
   luo tietokanta.
4. Varmista, että Data Explorerin vasemmassa puussa näkyvät
   `kaggle_books` → `books`. Tyhjä kokoelma on ennen tuontia normaali.

### Lisää analyysin tietokanta `.env`-asetuksiin

Säilytä nykyinen `MONGODB_URI` ja tavallisen harjoituksen tietokanta-asetus.
Varmista, että `.env`-tiedostossa on myös tämä aktiivinen (ei kommentoitu)
rivi:

```dotenv
MONGODB_DATABASE="nosql_course"
MONGODB_DATABASE_ANALYSIS="kaggle_books"
```

`MONGODB_DATABASE_ANALYSIS`-asetusta käyttävät sekä tuontiohjelma että
Notebook. Atlasin tietokantakäyttäjällä pitää olla `readWrite`-oikeus
`kaggle_books`-tietokantaan. Älä kopioi `.env`-tiedoston salasanaa Notebookiin.

### Tuo JSON-aineisto MongoDB:hen

Projektissa oleva [`data/kaggle_books.json`](data/kaggle_books.json) sisältää
11 127 kirjaa. Aja projektikansion terminaalissa:

```bash
uv run kaggle_books.py
```

Ohjelma käyttää `.env`-tiedoston yhteysosoitetta ja
`MONGODB_DATABASE_ANALYSIS`-arvoa ja tuo dokumentit kokoelmaan
`kaggle_books.books`. Se päivittää dokumentit `bookID`-kentän perusteella,
joten ohjelman voi ajaa uudelleen lisäämättä samoja kirjoja moneen kertaan.
Se ei muuta `nosql_course.books`-kokoelmaa. Onnistuneen tuonnin jälkeen Atlasin
Data Explorerissa `kaggle_books.books`-kokoelmassa näkyy aineisto.

### Tee analyysiharjoitukset Notebookissa

Avaa [`kaggle_books_analysis.ipynb`](kaggle_books_analysis.ipynb) VS Codessa.
Valitse Notebookin kerneliksi edellisen kohdan projektin **Python NoSQL
(.venv)**. Suorita solut järjestyksessä ylhäältä alas. Notebook lukee
`MONGODB_URI`- ja `MONGODB_DATABASE_ANALYSIS`-asetukset `.env`-tiedostosta eikä
tulosta yhteysosoitetta. Se sisältää 20 harjoitusta, joissa tehdään
PyMongo-hakuja ja aggregointeja, analysoidaan tuloksia Pandasilla ja
visualisoidaan aineistoa. Kyselyt ovat vain lukevia eivätkä muuta tietokantaa.

Jos tietokannassa ei ole aineistoa tai yhteyttä ei saada, Notebook pysähtyy
selkeään virheeseen yhteyden alustusvaiheessa. Tarkista tällöin Atlas-yhteys ja
aja tarvittaessa ensin `uv run kaggle_books.py`.

## 11. Miten jatkaa

- Tutustu MongoDB:n [PyMongo-dokumentaatioon](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/) ja [kyselyohjeisiin](https://www.mongodb.com/docs/manual/tutorial/query-documents/).
- Opiskele [tietomallinnusta](https://www.mongodb.com/docs/manual/data-modeling/) ja [aggregointiputkia](https://www.mongodb.com/docs/manual/aggregation/).
- Kokeile toista kokoelmaa, esimerkiksi `authors`-kokoelmaa, ja vertaa kirjoittajan sisällyttämistä kirjadokumenttiin viittaukseen kirjoittajadokumenttiin.
- Lisää syötteiden validointi ja testit ennen kuin kehität kurssiskriptistä sovelluksen.

## Projektin tiedostot

- [`app.py`](app.py) — yhteystarkistus, esimerkkidatan turvallinen lisäys ja kyselyesimerkit.
- [`kaggle_books.py`](kaggle_books.py) — Kaggle-kirja-aineiston idempotentti tuonti MongoDB:hen.
- [`kaggle_books_analysis.ipynb`](kaggle_books_analysis.ipynb) — 20 MongoDB- ja data-analytiikan harjoitusta.
- [`queries.py`](queries.py) — oma PyMongo-kyselytiedosto yhteyden ja kyselyiden harjoitteluun.
- [`data/books.json`](data/books.json) — pieni esimerkkiaineisto, jonka `app.py` lisää MongoDB:hen.
- [`data/kaggle_books.json`](data/kaggle_books.json) — Kagglesta muunnettu kirja-aineisto.
- [`.env.example`](.env.example) — paikallisten asetusten malli, jossa on paikkamerkit.
- [`pyproject.toml`](pyproject.toml) — projektin metatiedot ja riippuvuusvaatimukset.
- [`uv.lock`](uv.lock) — tarkat riippuvuusversiot toistettavia uv-asennuksia varten.
- [`docs/images/atlas/`](docs/images/atlas/) — oppaan kuvakaappaukset Atlasin käyttöönotosta, tietokannasta, Python-yhteydestä ja tulosteista.

## Lisenssi

Valitse ja lisää lisenssi ennen kuin julkaiset tämän repositorion muiden käyttöön. Toistaiseksi projektilla ei ole määriteltyä lisenssiä.
