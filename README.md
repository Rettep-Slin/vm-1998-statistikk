# VM 1998 – statistikk ⚽

En enkel, statisk nettside med statistikk fra fotball-VM 1998 i Frankrike.
Laget som kursoppgave (Claude Code).

![Tema](https://img.shields.io/badge/VM-1998%20Frankrike-0b3d91)

## Innhold

- Nøkkeltall (lag, kamper, mål, tilskuere)
- Finalen: Frankrike 3–0 Brasil
- Sluttplassering (topp 4)
- Toppscorere
- Gruppe A med Norge – inkludert 2–1-seieren over Brasil

## Kjør lokalt

```bash
conda activate pos-stat-env
python data.py        # verifiser tallene
python build_site.py  # bygg index.html
```

Åpne deretter `index.html` i nettleseren.

## Struktur

- `data.py` – datagrunnlag + verifisering (én kilde til sannhet)
- `build_site.py` – genererer `index.html` fra dataene
- `index.html` – ferdig nettside (generert)

Tallene bygger på offisielle FIFA-tall for VM 1998 og er verifisert for
intern konsistens av `data.verifiser()`.
