# Latex CLI

## Beskrivning

Detta är ett CLI-verktyg som zippar en lokal LaTeX-projektmapp, laddar upp den till ett kompilerings-API, sparar den genererade PDF-filen i samma mapp och öppnar den automatiskt. Verktyget är tänkt att användas tillsammans med detta [API](https://github.com/fyrahundra/latex_api).

## Innehåll

- [Installation](#installation)
- [Användning](#användning)
- [Funktioner](#funktioner)

## Installation

### Förkrav

- Python 3.10+
- `pip` tillgängligt i terminalen
- Ett körande LaTeX-kompilerings-API på `http://localhost:8080/compile`

### Steg-för-steg

1. Klona repot och gå till projektmappen:

```bash
git clone https://github.com/fyrahundra/latex_cli.git
cd latex_cli
```

2. Installera med `pip` (editable install för utveckling):

```bash
pip install -e .
```

Eller: installera direkt från GitHub:

```bash
pip install git+https://github.com/fyrahundra/latex_cli.git
```

3. Verifiera att kommandot finns:

```bash
latex-compile --help
```

4. Kontrollera att kompilerings-API:t kör lokalt:

```text
http://localhost:8080/compile
```

Om ditt API körs på en annan URL, uppdatera `API_URL` i `latex_cli/cli.py`.

## Användning

1. Kör CLI:t med sökvägen till din LaTeX-projektmapp:

```bash
latex-compile /path/to/latex-project
```

2. CLI:t kommer att:

- Skapa `/path/to/latex-project.zip`
- Ladda upp zip-filen till API:t
- Spara den kompilerade PDF-filen som `/path/to/latex-project/latex-project.pdf`
- Ta bort den temporära zip-filen
- Öppna PDF-filen i din standardvisare

Exempel:

```bash
latex-compile ./my-report
```

## Funktioner

- Zippar en hel LaTeX-projektkatalog.
- Laddar upp projektarkiv till ett kompilerings-API.
- Sparar returnerad PDF direkt i den ursprungliga projektmappen.
- Städar automatiskt bort den temporära ZIP-filen.
- Öppnar den kompilerade PDF-filen i systemets standardvisare.
