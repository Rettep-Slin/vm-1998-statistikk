# CLAUDE.md – VM 1998 statistikk-nettside

Lite kursprosjekt: en enkel, statisk nettside som viser statistikk fra
fotball-VM 1998 i Frankrike.

## Hva prosjektet er

- En statisk HTML-side (`index.html`) med nøkkeltall, finale, sluttplassering,
  toppscorere og en norsk vinkling (Gruppe A med Norge).
- Datagrunnlaget ligger i `data.py` og er **én kilde til sannhet**.
- Nettsiden genereres fra dataene av `build_site.py`.

## Filer

| Fil             | Rolle                                                        |
|-----------------|--------------------------------------------------------------|
| `data.py`       | Datagrunnlag + `verifiser()` som sjekker at tallene stemmer  |
| `build_site.py` | Bygger `index.html` fra `data.py` (kjører verifiser() først) |
| `index.html`    | Den ferdige nettsiden (generert – ikke rediger for hånd)     |

## Slik kjører du

```bash
conda activate pos-stat-env

python data.py        # verifiserer tallene
python build_site.py  # bygger index.html på nytt
```

Åpne `index.html` i en nettleser for å se siden.

## Prinsipper

- **Ikke rediger `index.html` direkte** – endre `data.py` og bygg på nytt,
  så holder tallene seg konsistente.
- `verifiser()` kjøres alltid før siden bygges. Legg til nye sjekker der
  når du legger til nye tall.
- Mennesket verifiserer tallene mot kilde før publisering. Tallene her
  bygger på offisielle, offentlig publiserbare FIFA-tall – ingen
  personopplysninger eller sensitive data.
