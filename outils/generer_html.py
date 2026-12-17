"""Génère la version HTML (charte graphique) de documents markdown.

    python -m outils.generer_html README.md documentation/manuel-utilisateur.md …

Chaque ``fichier.md`` produit ``fichier.html`` à côté de lui. La feuille de
style est reprise de ``documentation/glossaire.html`` (charte graphique de
Cécile Plessis) pour que toutes les pages se ressemblent ; les replis
``<details>`` sont conservés et les schémas Mermaid rendus dans le navigateur.
Sortie déterministe (aucun horodatage) : la commande est rejouable.
"""

import html
import re
import sys
from pathlib import Path

import markdown

RACINE = Path(__file__).resolve().parent.parent
MODELE_STYLE = RACINE / "documentation" / "glossaire.html"

STYLE_COMPLEMENTAIRE = """
<style>
  .wrap { width: max(85%, min(100%, 900px)); }
  pre { background: #FBFBF9; border: 1px solid #D0D3C5; border-radius: 8px; padding: .8rem 1rem; overflow-x: auto; }
  code { font-size: .92em; }
  details { background: #FBFBF9; border: 1px solid #D0D3C5; border-radius: 10px; padding: .6rem 1rem; margin: 1rem 0; }
  details summary { cursor: pointer; font-weight: 600; }
  table { border-collapse: collapse; margin: 1rem 0; }
  th, td { border: 1px solid #D0D3C5; padding: .4rem .7rem; text-align: left; vertical-align: top; }
  th { background: #E3E8E3; }
  .mermaid { background: #FBFBF9; border-radius: 10px; padding: .5rem; }
</style>
"""

SCRIPT_MERMAID = """
<script type="module">
  import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
  mermaid.initialize({ startOnLoad: true, theme: "neutral" });
</script>
"""


def _entete_style() -> str:
    """Bloc <head> de référence, jusqu'à la fin de la feuille de style."""
    texte = MODELE_STYLE.read_text(encoding="utf-8")
    debut = texte.index("<!-- Typographies")
    fin = texte.index("</style>") + len("</style>")
    return texte[debut:fin]


def _convertir(source: str) -> tuple[str, str]:
    lignes = source.splitlines()
    titre = next((l.lstrip("# ").strip() for l in lignes if l.startswith("# ")), "Clarke")
    corps = "\n".join(l for l in lignes if not l.startswith("# ")) if lignes and lignes[0].startswith("# ") else source
    corps = re.sub(
        r"```mermaid\n(.*?)```",
        lambda m: f'<div class="mermaid">\n{html.escape(m.group(1))}</div>',
        corps,
        flags=re.S,
    )
    corps = re.sub(r"\(([^)\s]+)\.md(#[^)]*)?\)", r"(\1.html\2)", corps)
    rendu = markdown.markdown(corps, extensions=["tables", "fenced_code", "md_in_html"])
    return titre, rendu


def generer(chemin: Path) -> Path:
    titre, rendu = _convertir(chemin.read_text(encoding="utf-8"))
    page = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)} — Clarke</title>
{_entete_style()}
{STYLE_COMPLEMENTAIRE}
</head>
<body>
<div class="wrap">
  <header class="hero">
    <p class="sur-titre">Clarke · Cécile Plessis Photographe</p>
    <h1>{html.escape(titre)}</h1>
  </header>
  <section>
{rendu}
  </section>
  <footer>Cécile Plessis Photographe <span class="sep">•</span> Clarke</footer>
</div>
{SCRIPT_MERMAID}
</body>
</html>
"""
    cible = chemin.with_suffix(".html")
    cible.write_text(page, encoding="utf-8")
    return cible


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    for nom in sys.argv[1:]:
        print(generer(Path(nom)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
