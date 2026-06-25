"""
Bygger den statiske nettsiden index.html ut fra datagrunnlaget i data.py.

Nettsiden bygges fra ÉN kilde til sannhet (data.py), og data.py sine
verifiseringer kjøres FØR siden bygges. Slik unngår vi at tall i HTML-en
og tall i datagrunnlaget kommer ut av synk.

Alle visuelle elementer er selvstendige (inline SVG, flagg-emoji, CSS) –
ingen eksterne bilder. Da fungerer siden offline og kan flyttes uendret
til GitHub Pages eller Fabric.

    python build_site.py
"""
import sys
from pathlib import Path

import data

# Norske tegn i konsollen
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# Flagg-emoji per land (presentasjon – holdes utenfor datagrunnlaget)
FLAGG = {
    "Frankrike": "🇫🇷", "Brasil": "🇧🇷", "Kroatia": "🇭🇷", "Nederland": "🇳🇱",
    "Argentina": "🇦🇷", "Italia": "🇮🇹", "Mexico": "🇲🇽", "Chile": "🇨🇱",
    "Norge": "🇳🇴", "Marokko": "🇲🇦", "Skottland": "🏴",
}

# Ikon per nøkkeltall
IKON = {
    "Vertsland": "🌍", "Lag": "👥", "Kamper": "🏟️", "Mål totalt": "⚽",
    "Mål per kamp": "📊", "Tilskuere per kamp": "🎟️",
}

# Liten dekorativ SVG-pokal til toppen (selvstendig, ingen ekstern fil)
POKAL_SVG = """
<svg viewBox="0 0 64 64" width="84" height="84" aria-hidden="true">
  <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffe49a"/><stop offset="1" stop-color="#c9a227"/>
  </linearGradient></defs>
  <path fill="url(#g)" d="M20 8h24v10a12 12 0 0 1-24 0V8z"/>
  <path fill="url(#g)" d="M14 10h6v6a6 6 0 0 1-6-6zm30 0h6a6 6 0 0 1-6 6v-6z"/>
  <rect x="29" y="30" width="6" height="9" fill="#c9a227"/>
  <rect x="22" y="39" width="20" height="5" rx="2" fill="url(#g)"/>
  <rect x="25" y="44" width="14" height="6" rx="2" fill="#b8911f"/>
  <circle cx="32" cy="16" r="3.5" fill="#fff" opacity=".5"/>
</svg>
"""


def flagg(land):
    return FLAGG.get(land, "")


def kort(t, v):
    return (
        f'<div class="kort"><div class="kort-ikon">{IKON.get(t, "")}</div>'
        f'<div class="kort-tall">{v}</div>'
        f'<div class="kort-tekst">{t}</div></div>'
    )


def podium_blokk(rad, klasse, hoyde):
    medalje = {1: "🥇", 2: "🥈", 3: "🥉"}.get(rad["plass"], "")
    return (
        f'<div class="podium-kol">'
        f'<div class="podium-lag">{flagg(rad["lag"])} {rad["lag"]}</div>'
        f'<div class="podium-sokkel {klasse}" style="height:{hoyde}px">'
        f'<span class="podium-medalje">{medalje}</span>'
        f'<span class="podium-nr">{rad["plass"]}</span></div></div>'
    )


def rad_scorer_graf(s, maks):
    bredde = round(s["mal"] / maks * 100)
    gull = " gull" if s["mal"] == maks else ""
    return (
        f'<div class="graf-rad">'
        f'<div class="graf-navn">{flagg(s["land"])} {s["navn"]}</div>'
        f'<div class="graf-spor"><div class="graf-bar{gull}" style="width:{bredde}%">'
        f'<span>{s["mal"]}</span></div></div></div>'
    )


def rad_gruppe(r):
    uthev = ' class="norge"' if r["lag"] == "Norge" else ""
    return (
        f"<tr{uthev}><td>{flagg(r['lag'])} {r['lag']}</td>"
        f"<td class='tall'>{r['k']}</td><td class='tall'>{r['s']}</td>"
        f"<td class='tall'>{r['u']}</td><td class='tall'>{r['t']}</td>"
        f"<td class='tall'>{r['mf']}–{r['mm']}</td>"
        f"<td class='tall poeng'>{r['p']}</td></tr>"
    )


def rad_norge(k):
    seier = k["norge"] > k["mot"]
    badge = "✅" if seier else ("➖" if k["norge"] == k["mot"] else "❌")
    return (
        f"<tr><td>{k['fase']}</td>"
        f"<td>{badge} Norge {k['norge']}–{k['mot']} {flagg(k['motstander'])} {k['motstander']}</td></tr>"
    )


def bygg_html():
    s = data.SAMMENDRAG
    snitt_mal = data.snitt_mal_per_kamp()
    snitt_pub = f"{data.snitt_tilskuere():,.0f}".replace(",", " ")
    f = data.FINALE
    finale_pub = f"{f['tilskuere']:,}".replace(",", " ")

    nokkeltall = [
        ("Vertsland", s["vertsland"]),
        ("Lag", s["antall_lag"]),
        ("Kamper", s["antall_kamper"]),
        ("Mål totalt", s["totalt_antall_mal"]),
        ("Mål per kamp", f"{snitt_mal:.2f}"),
        ("Tilskuere per kamp", snitt_pub),
    ]
    kort_html = "\n".join(kort(t, v) for t, v in nokkeltall)

    # Pall: 2. plass venstre, 1. i midten (høyest), 3. til høyre
    p1, p2, p3, p4 = data.TOPP_4
    podium_html = (
        podium_blokk(p2, "solv", 80)
        + podium_blokk(p1, "gull", 120)
        + podium_blokk(p3, "bronse", 60)
    )

    maks_mal = max(x["mal"] for x in data.TOPPSCORERE)
    scorere_html = "\n".join(rad_scorer_graf(x, maks_mal) for x in data.TOPPSCORERE)

    return f"""<!doctype html>
<html lang="no">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VM 1998 – statistikk</title>
<style>
  :root {{
    --bla: #0b3d91; --bla2: #1763d6; --gull: #c9a227; --gull2: #ffd94a;
    --gra: #eef1f6; --mork: #1a1a1a; --solv: #b8bfc9; --bronse: #cd7f32;
  }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
         margin: 0; color: var(--mork); background: var(--gra); line-height: 1.5; }}

  /* Hero */
  header {{ position: relative; text-align: center; color: #fff; overflow: hidden;
           padding: 3rem 1rem 3.5rem;
           background: radial-gradient(circle at 20% 20%, var(--bla2), var(--bla) 60%); }}
  header::after {{ content: ""; position: absolute; inset: 0; opacity: .12;
           background-image: radial-gradient(#fff 1.5px, transparent 1.6px);
           background-size: 22px 22px; }}
  header > * {{ position: relative; z-index: 1; }}
  header h1 {{ margin: .4rem 0 .3rem; font-size: 2.3rem; letter-spacing: -.5px; }}
  header .undertittel {{ margin: 0; opacity: .9; font-size: 1.05rem; }}
  .vimpel {{ display: inline-block; margin-bottom: .4rem; padding: .25rem .8rem;
           background: rgba(255,255,255,.15); border: 1px solid rgba(255,255,255,.3);
           border-radius: 999px; font-size: .8rem; letter-spacing: .08em;
           text-transform: uppercase; }}

  main {{ max-width: 900px; margin: -1.5rem auto 0; padding: 0 1rem 3rem; }}
  section {{ background: #fff; border-radius: 16px; padding: 1.4rem 1.6rem;
            margin: 1.25rem 0; box-shadow: 0 4px 18px rgba(11,61,145,.08); }}
  h2 {{ color: var(--bla); display: flex; align-items: center; gap: .5rem;
       margin-top: 0; font-size: 1.3rem; }}
  h2::after {{ content: ""; flex: 1; height: 3px; border-radius: 3px;
       background: linear-gradient(90deg, var(--gull2), transparent); }}

  /* Nøkkeltall-kort */
  .kort-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
               gap: .9rem; }}
  .kort {{ background: linear-gradient(160deg, #fff, var(--gra));
          border: 1px solid #e3e8f0; border-radius: 14px; padding: 1.1rem .6rem;
          text-align: center; transition: transform .15s ease, box-shadow .15s ease; }}
  .kort:hover {{ transform: translateY(-3px); box-shadow: 0 8px 20px rgba(11,61,145,.12); }}
  .kort-ikon {{ font-size: 1.6rem; }}
  .kort-tall {{ font-size: 1.7rem; font-weight: 800; color: var(--bla); margin-top: .2rem; }}
  .kort-tekst {{ font-size: .82rem; color: #5a6473; margin-top: .15rem; }}

  /* Finale */
  .finale-kort {{ background: linear-gradient(135deg, var(--bla), var(--bla2));
                 color: #fff; border-radius: 14px; padding: 1.4rem; text-align: center; }}
  .finale-score {{ display: flex; align-items: center; justify-content: center;
                  gap: 1.2rem; font-weight: 800; }}
  .finale-lag {{ font-size: 1.15rem; }}
  .finale-flagg {{ font-size: 2.4rem; display: block; }}
  .finale-tall {{ font-size: 2.6rem; background: rgba(255,255,255,.14);
                 padding: .2rem 1rem; border-radius: 12px; }}
  .finale-meta {{ opacity: .85; font-size: .9rem; margin-top: .8rem; }}
  .finale-mal {{ font-size: .95rem; margin-top: .3rem; }}

  /* Pall */
  .podium {{ display: flex; align-items: flex-end; justify-content: center;
            gap: .8rem; padding-top: .5rem; }}
  .podium-kol {{ width: 30%; max-width: 150px; text-align: center; }}
  .podium-lag {{ font-weight: 700; margin-bottom: .4rem; font-size: .95rem; }}
  .podium-sokkel {{ position: relative; border-radius: 10px 10px 0 0;
                   display: flex; align-items: flex-start; justify-content: center; }}
  .podium-medalje {{ font-size: 1.6rem; margin-top: .4rem; }}
  .podium-nr {{ position: absolute; bottom: .3rem; left: 0; right: 0;
               color: rgba(255,255,255,.8); font-weight: 800; font-size: 1.4rem; }}
  .gull {{ background: linear-gradient(180deg, var(--gull2), var(--gull)); }}
  .solv {{ background: linear-gradient(180deg, #e3e7ec, var(--solv)); }}
  .bronse {{ background: linear-gradient(180deg, #e6a566, var(--bronse)); }}
  .fjerde {{ text-align: center; margin-top: .9rem; color: #5a6473; font-size: .9rem; }}

  /* Søylegraf toppscorere */
  .graf-rad {{ display: grid; grid-template-columns: 190px 1fr; align-items: center;
              gap: .7rem; margin: .45rem 0; }}
  .graf-navn {{ font-size: .92rem; white-space: nowrap; overflow: hidden;
               text-overflow: ellipsis; }}
  .graf-spor {{ background: var(--gra); border-radius: 8px; overflow: hidden; }}
  .graf-bar {{ background: linear-gradient(90deg, var(--bla2), var(--bla));
              color: #fff; padding: .3rem .6rem; border-radius: 8px; text-align: right;
              font-weight: 700; min-width: 1.8rem; }}
  .graf-bar.gull {{ background: linear-gradient(90deg, var(--gull2), var(--gull));
                   color: #5a4500; }}

  /* Tabell */
  table {{ width: 100%; border-collapse: collapse; margin-top: .5rem; }}
  th, td {{ text-align: left; padding: .55rem .6rem; border-bottom: 1px solid #eef1f6; }}
  th {{ font-size: .78rem; text-transform: uppercase; letter-spacing: .03em; color: #7a8595; }}
  .tall {{ text-align: right; font-variant-numeric: tabular-nums; }}
  .poeng {{ font-weight: 800; color: var(--bla); }}
  tr.norge {{ background: #eef3ff; font-weight: 700; }}

  footer {{ text-align: center; font-size: .8rem; color: #7a8595; padding: 1.5rem; }}
  @media (max-width: 520px) {{
    .graf-rad {{ grid-template-columns: 130px 1fr; }}
    .finale-tall {{ font-size: 2rem; }}
  }}
</style>
</head>
<body>
<header>
  {POKAL_SVG}
  <span class="vimpel">Verdensmesterskap i fotball</span>
  <h1>VM 1998</h1>
  <p class="undertittel">{flagg(s["vertsland"])} {s["vertsland"]} · {s["periode"]}</p>
</header>
<main>

  <section>
    <h2>📈 Nøkkeltall</h2>
    <div class="kort-grid">
      {kort_html}
    </div>
  </section>

  <section>
    <h2>🏆 Finalen</h2>
    <div class="finale-kort">
      <div class="finale-score">
        <div class="finale-lag"><span class="finale-flagg">{flagg(f["hjemmelag"])}</span>{f["hjemmelag"]}</div>
        <div class="finale-tall">{f["mal_hjemme"]}–{f["mal_borte"]}</div>
        <div class="finale-lag"><span class="finale-flagg">{flagg(f["bortelag"])}</span>{f["bortelag"]}</div>
      </div>
      <div class="finale-meta">{f["arena"]} · {finale_pub} tilskuere</div>
      <div class="finale-mal">⚽ {", ".join(f["malscorere"])}</div>
    </div>
  </section>

  <section>
    <h2>🥇 Sluttplassering</h2>
    <div class="podium">
      {podium_html}
    </div>
    <p class="fjerde">4. plass: {flagg(p4["lag"])} {p4["lag"]}</p>
  </section>

  <section>
    <h2>👟 Toppscorere</h2>
    {scorere_html}
  </section>

  <section>
    <h2>{flagg("Norge")} Gruppe A – Norges gruppe</h2>
    <table>
      <thead><tr><th>Lag</th><th class="tall">K</th><th class="tall">S</th>
        <th class="tall">U</th><th class="tall">T</th><th class="tall">Mål</th>
        <th class="tall">P</th></tr></thead>
      <tbody>
        {"".join(rad_gruppe(r) for r in data.GRUPPE_A)}
      </tbody>
    </table>
    <table style="margin-top:1rem">
      <thead><tr><th>Fase</th><th>Resultat</th></tr></thead>
      <tbody>
        {"".join(rad_norge(k) for k in data.NORGE_KAMPER)}
      </tbody>
    </table>
    <p style="font-size:.9rem;color:#5a6473">
      Høydepunktet: Norge slo regjerende mester Brasil 2–1 i siste gruppekamp
      og gikk videre til åttedelsfinalen.</p>
  </section>

</main>
<footer>
  Bygget fra data.py · Tall verifisert med data.verifiser() ·
  Kilde: offisielle FIFA-tall for VM 1998
</footer>
</body>
</html>
"""


def main():
    # Verifiser tallene FØR siden bygges
    data.verifiser()
    html = bygg_html()
    ut = Path(__file__).parent / "index.html"
    ut.write_text(html, encoding="utf-8")
    print(f"OK - index.html bygget ({len(html):,} tegn).".replace(",", " "))
    print(f"     {ut}")


if __name__ == "__main__":
    main()
