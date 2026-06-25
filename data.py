"""
Datagrunnlag for VM 1998 i fotball (herrer), Frankrike.

Dette er ÉN kilde til sannhet for nettsiden. All statistikk defineres her,
og funksjonen verifiser() sjekker at tallene er internt konsistente før
de brukes videre. Kjør fila direkte for å se verifiseringen:

    python data.py

Kilder: offisielle FIFA-tall for VM 1998. Tallene er ikke-sensitive og
offentlig publiserbare.
"""

# ---------------------------------------------------------------------------
# Oppsummering av mesterskapet
# ---------------------------------------------------------------------------
SAMMENDRAG = {
    "vertsland": "Frankrike",
    "periode": "10. juni – 12. juli 1998",
    "antall_lag": 32,            # første VM med 32 lag
    "antall_grupper": 8,         # 8 grupper à 4 lag
    "antall_kamper": 64,
    "totalt_antall_mal": 171,
    "tilskuere_totalt": 2_785_100,
}

# Sluttplassering, topp 4
TOPP_4 = [
    {"plass": 1, "lag": "Frankrike"},
    {"plass": 2, "lag": "Brasil"},
    {"plass": 3, "lag": "Kroatia"},
    {"plass": 4, "lag": "Nederland"},
]

# Finalen
FINALE = {
    "hjemmelag": "Frankrike",
    "bortelag": "Brasil",
    "mal_hjemme": 3,
    "mal_borte": 0,
    "arena": "Stade de France, Saint-Denis",
    "tilskuere": 80_000,
    "malscorere": ["Zidane 27'", "Zidane 45+1'", "Petit 90+3'"],
}

# Toppscorerliste (de fremste)
TOPPSCORERE = [
    {"navn": "Davor Šuker", "land": "Kroatia", "mal": 6},   # Gullstøvelen
    {"navn": "Gabriel Batistuta", "land": "Argentina", "mal": 5},
    {"navn": "Christian Vieri", "land": "Italia", "mal": 5},
    {"navn": "Ronaldo", "land": "Brasil", "mal": 4},
    {"navn": "Luis Hernández", "land": "Mexico", "mal": 4},
    {"navn": "Marcelo Salas", "land": "Chile", "mal": 4},
]

# Individuelle priser
PRISER = {
    "gullballen": "Ronaldo (Brasil)",
    "gullstovelen": "Davor Šuker (Kroatia)",
    "beste_unge_spiller": "Michael Owen (England)",
}

# Gruppe A – Norges gruppe (norsk vinkling)
# kolonner: kamper, seire, uavgjort, tap, mal_for, mal_mot, poeng
GRUPPE_A = [
    {"lag": "Brasil",    "k": 3, "s": 2, "u": 0, "t": 1, "mf": 6, "mm": 3, "p": 6},
    {"lag": "Norge",     "k": 3, "s": 1, "u": 2, "t": 0, "mf": 5, "mm": 4, "p": 5},
    {"lag": "Marokko",   "k": 3, "s": 1, "u": 1, "t": 1, "mf": 5, "mm": 5, "p": 4},
    {"lag": "Skottland", "k": 3, "s": 0, "u": 1, "t": 2, "mf": 2, "mm": 6, "p": 1},
]

# Norges kamper i VM 1998
NORGE_KAMPER = [
    {"motstander": "Marokko",   "norge": 2, "mot": 2, "fase": "Gruppespill"},
    {"motstander": "Skottland", "norge": 1, "mot": 1, "fase": "Gruppespill"},
    {"motstander": "Brasil",    "norge": 2, "mot": 1, "fase": "Gruppespill"},
    {"motstander": "Italia",    "norge": 0, "mot": 1, "fase": "Åttedelsfinale"},
]


def verifiser():
    """Sjekker at tallene henger sammen. Kaster AssertionError ved feil."""
    feil = []

    # 1) Kampformat: 8 grupper à 6 kamper + sluttspill skal gi 64 kamper
    gruppekamper = SAMMENDRAG["antall_grupper"] * 6          # 8 * 6 = 48
    sluttspillkamper = 8 + 4 + 2 + 1 + 1                     # 8-dels, kvart, semi, bronse, finale
    sum_kamper = gruppekamper + sluttspillkamper
    if sum_kamper != SAMMENDRAG["antall_kamper"]:
        feil.append(f"Kampsum: {sum_kamper} ≠ {SAMMENDRAG['antall_kamper']}")

    # 2) Antall lag = grupper * 4
    if SAMMENDRAG["antall_grupper"] * 4 != SAMMENDRAG["antall_lag"]:
        feil.append("Antall lag stemmer ikke med grupper * 4")

    # 3) Toppscorer skal matche gullstøvelen (6 mål, Šuker)
    topp = max(TOPPSCORERE, key=lambda s: s["mal"])
    if topp["mal"] != 6 or topp["navn"] != "Davor Šuker":
        feil.append(f"Toppscorer feil: {topp}")
    # Lista skal være sortert synkende
    if TOPPSCORERE != sorted(TOPPSCORERE, key=lambda s: s["mal"], reverse=True):
        feil.append("Toppscorerlista er ikke sortert synkende")

    # 4) Finalen: målscorere skal matche sluttresultatet
    if len(FINALE["malscorere"]) != FINALE["mal_hjemme"] + FINALE["mal_borte"]:
        feil.append("Antall målscorere i finalen matcher ikke resultatet")

    # 5) Gruppe A – intern konsistens
    sum_mf = sum(r["mf"] for r in GRUPPE_A)
    sum_mm = sum(r["mm"] for r in GRUPPE_A)
    if sum_mf != sum_mm:
        feil.append(f"Gruppe A: mål for ({sum_mf}) ≠ mål mot ({sum_mm})")

    sum_seire = sum(r["s"] for r in GRUPPE_A)
    sum_tap = sum(r["t"] for r in GRUPPE_A)
    if sum_seire != sum_tap:
        feil.append(f"Gruppe A: seire ({sum_seire}) ≠ tap ({sum_tap})")

    sum_u = sum(r["u"] for r in GRUPPE_A)
    if sum_u % 2 != 0:
        feil.append(f"Gruppe A: antall uavgjort ({sum_u}) må være et partall")

    # Hver kombinasjon av lag spiller 3 kamper; poeng = 3*seire + uavgjort
    for r in GRUPPE_A:
        if r["k"] != 3:
            feil.append(f"Gruppe A: {r['lag']} har {r['k']} kamper, forventet 3")
        if r["s"] + r["u"] + r["t"] != r["k"]:
            feil.append(f"Gruppe A: {r['lag']} – s+u+t ≠ kamper")
        if r["p"] != 3 * r["s"] + r["u"]:
            feil.append(f"Gruppe A: {r['lag']} – poeng stemmer ikke")

    # Totalt antall kamper i gruppa = sum(kamper)/2 = 6
    if sum(r["k"] for r in GRUPPE_A) // 2 != 6:
        feil.append("Gruppe A: totalt antall kamper ≠ 6")

    # 6) Norges kamper skal stemme med rad i gruppetabellen
    norge_rad = next(r for r in GRUPPE_A if r["lag"] == "Norge")
    gruppekamper_norge = [k for k in NORGE_KAMPER if k["fase"] == "Gruppespill"]
    if len(gruppekamper_norge) != 3:
        feil.append("Norge skal ha 3 gruppekamper")
    mf_norge = sum(k["norge"] for k in gruppekamper_norge)
    mm_norge = sum(k["mot"] for k in gruppekamper_norge)
    if mf_norge != norge_rad["mf"] or mm_norge != norge_rad["mm"]:
        feil.append(
            f"Norge: mål fra kamper ({mf_norge}-{mm_norge}) "
            f"≠ tabell ({norge_rad['mf']}-{norge_rad['mm']})"
        )

    if feil:
        raise AssertionError("Verifisering feilet:\n  - " + "\n  - ".join(feil))
    return True


def snitt_mal_per_kamp():
    return SAMMENDRAG["totalt_antall_mal"] / SAMMENDRAG["antall_kamper"]


def snitt_tilskuere():
    return SAMMENDRAG["tilskuere_totalt"] / SAMMENDRAG["antall_kamper"]


if __name__ == "__main__":
    # Sørg for at utskrift med norske tegn fungerer i Windows-konsollen
    import sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    verifiser()
    print("OK - Alle verifiseringer bestatt.")
    print(f"   Mal per kamp (snitt):       {snitt_mal_per_kamp():.2f}")
    print(f"   Tilskuere per kamp (snitt): {snitt_tilskuere():,.0f}".replace(",", " "))
