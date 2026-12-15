# -*- coding: utf-8 -*-
"""Genera la versión 2 del sitio en la carpeta de destino.

Uso:  python3 construir.py /ruta/de/destino
"""
from __future__ import annotations

import os
import re
import shutil
import sys
from datetime import date

import datos
import p_404
import p_casos
import p_contacto
import p_equipo
import p_inicio
import p_legal
import p_normativa
import p_plan
import p_preguntas
import p_servicios
import p_tecnologia

AQUI = os.path.dirname(os.path.abspath(__file__))
# El logotipo vive en la raíz del repositorio, un nivel por encima de esta
# carpeta; la ruta es relativa para que la compilación funcione en
# cualquier equipo.
LOGO_ORIGEN = os.path.join(os.path.dirname(AQUI), "AEROCLID_LOGO.png")

PAGINAS = [
    ("index.html", p_inicio),
    ("servicios.html", p_servicios),
    ("tecnologia.html", p_tecnologia),
    ("casos.html", p_casos),
    ("equipo.html", p_equipo),
    ("plan-de-empresa.html", p_plan),
    ("normativa.html", p_normativa),
    ("preguntas.html", p_preguntas),
    ("contacto.html", p_contacto),
    ("aviso-legal.html", p_legal),
    ("404.html", p_404),
]

# Dirección pública prevista: GitHub Pages sirve esta versión en la subcarpeta
# v2/ del repositorio. Sirve para las direcciones absolutas que exigen el
# sitemap, la etiqueta canónica y las tarjetas de Open Graph; dentro de las
# páginas todos los enlaces siguen siendo relativos y la web funciona
# igualmente abierta desde el disco.
BASE = "https://davidpeb29-ship-it.github.io/aeroclid-archipielago./v2/"

# Páginas que entran en el sitemap, con su prioridad.
PRIORIDAD = {
    "index.html": "1.0", "servicios.html": "0.9", "tecnologia.html": "0.8",
    "casos.html": "0.8", "equipo.html": "0.7", "plan-de-empresa.html": "0.9",
    "normativa.html": "0.6", "preguntas.html": "0.6", "contacto.html": "0.7",
    "aviso-legal.html": "0.3",
}


# ---------------------------------------------------------------------------
def url_de(nombre: str) -> str:
    """Dirección pública de una página. La portada no lleva «index.html»."""
    return BASE if nombre == "index.html" else BASE + nombre


def absolutiza(html: str, nombre: str) -> str:
    """Añade la etiqueta canónica y pasa a absolutas las direcciones que lo
    exigen: un buscador y una tarjeta de Open Graph no resuelven rutas
    relativas igual que el navegador."""
    url = url_de(nombre)
    # La página de error no se indexa: una etiqueta canónica apuntándose a sí
    # misma solo confundiría a los buscadores.
    canon = "" if nombre == "404.html" else '<link rel="canonical" href="%s">\n' % url
    cabecera = canon + '<meta property="og:url" content="%s">\n' % url
    marca = '<meta property="og:type" content="website">\n'
    if marca not in html:
        raise SystemExit("no encuentro dónde poner la etiqueta canónica")
    html = html.replace(marca, cabecera + marca, 1)
    return html.replace('<meta property="og:image" content="assets/img/og-aeroclid.png">',
                        '<meta property="og:image" content="%sassets/img/og-aeroclid.png">'
                        % BASE, 1)


def comprueba_temas(css: str) -> None:
    """Los dos bloques de tokens oscuros deben decir exactamente lo mismo."""
    m = re.search(r"@media \(prefers-color-scheme: dark\) \{\s*"
                  r":root:not\(\[data-tema=\"claro\"\]\) \{(.*?)\n  \}\n\}", css, re.S)
    n = re.search(r':root\[data-tema="oscuro"\] \{(.*?)\n\}', css, re.S)
    if not m or not n:
        raise SystemExit("no encuentro los dos bloques de tokens del tema oscuro")

    def normaliza(t):
        return sorted(l.strip() for l in t.split("\n") if l.strip())
    if normaliza(m.group(1)) != normaliza(n.group(1)):
        a, b = normaliza(m.group(1)), normaliza(n.group(1))
        raise SystemExit("los dos bloques del tema oscuro difieren:\n  solo en @media: %s\n"
                         "  solo en data-tema: %s"
                         % ([x for x in a if x not in b], [x for x in b if x not in a]))


def nbsp(html: str) -> str:
    """Espacio duro entre una cifra y su unidad, para que no se separen al
    final de una línea.  Se aplica solo fuera de las etiquetas."""
    def arregla(trozo):
        trozo = re.sub(r"(?<=[0-9])( )(?=(?:min|h|kg|km|m|L|ha)\b)", " ", trozo)
        trozo = re.sub(r"(?<=[0-9])( )(?=[%€](?![0-9A-Za-z]))", " ", trozo)
        return trozo
    salida, i = [], 0
    for m in re.finditer(r"<[^>]*>", html):
        salida.append(arregla(html[i:m.start()]))
        salida.append(m.group(0))
        i = m.end()
    salida.append(arregla(html[i:]))
    return "".join(salida)


def imagenes(destino: str) -> None:
    from PIL import Image
    carpeta = os.path.join(destino, "assets", "img")
    os.makedirs(carpeta, exist_ok=True)
    original = Image.open(LOGO_ORIGEN).convert("RGBA")
    # El logotipo es una imagen con degradados: reducirla a 256 colores deja
    # el resultado indistinguible a la vista y la web entera pasa de dos
    # megas a menos de setecientos kilobytes. Se guardan solo los tamaños que
    # las páginas usan de verdad.
    for ancho, nombre in ((640, "logo-640.png"), (320, "logo-320.png"),
                          (160, "logo-160.png")):
        alto = max(1, round(original.height * ancho / original.width))
        chico = original.resize((ancho, alto), Image.LANCZOS).convert("RGB")
        chico.quantize(colors=256, method=Image.MEDIANCUT,
                       dither=Image.FLOYDSTEINBERG).save(
            os.path.join(carpeta, nombre), optimize=True)
    # Favicon cuadrado sobre fondo claro, centrado.
    ico = Image.new("RGBA", (256, 256), (255, 255, 255, 255))
    peq = original.resize((236, max(1, round(original.height * 236 / original.width))),
                          Image.LANCZOS)
    ico.alpha_composite(peq, (10, (256 - peq.height) // 2))
    ico.convert("RGB").quantize(colors=128, method=Image.MEDIANCUT).save(
        os.path.join(carpeta, "favicon.png"), optimize=True)
    # Imagen para compartir: 1200 × 630 sobre el azul de la portada. Lleva el
    # aviso de empresa simulada, porque al compartir el enlace muchas veces
    # solo se ve esta tarjeta.
    og = Image.new("RGB", (1200, 630), (10, 24, 38))
    ancho_og = 530
    logo_og = original.resize(
        (ancho_og, max(1, round(original.height * ancho_og / original.width))),
        Image.LANCZOS)
    og.paste(logo_og, ((1200 - ancho_og) // 2, 54), logo_og)
    _rotula_og(og, logo_og.height + 86)
    og.quantize(colors=256, method=Image.MEDIANCUT,
                dither=Image.FLOYDSTEINBERG).save(
        os.path.join(destino, "assets", "img", "og-aeroclid.png"), optimize=True)


# Tipos de letra que suelen estar instalados; si no hay ninguno, la tarjeta se
# queda solo con el logotipo en lugar de romper la compilación.
_TIPOS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
]


def _tipo(tam):
    from PIL import ImageFont
    for ruta in _TIPOS:
        if os.path.exists(ruta):
            return ImageFont.truetype(ruta, tam)
    return None


def _rotula_og(og, y) -> None:
    from PIL import ImageDraw
    grande, pequeno = _tipo(44), _tipo(25)
    if grande is None or pequeno is None:
        return
    d = ImageDraw.Draw(og)
    for texto, fuente, color, salto in (
            ("Vigilancia térmica y cartografía GIS", grande, (233, 239, 246), 58),
            ("Proyecto académico · Empresa simulada · Canarias",
             pequeno, (143, 220, 242), 0)):
        ancho = d.textlength(texto, font=fuente)
        d.text(((1200 - ancho) / 2, y), texto, font=fuente, fill=color)
        y += salto


def escribe(ruta: str, texto: str) -> None:
    os.makedirs(os.path.dirname(ruta) or ".", exist_ok=True)
    # Sin espacios al final de línea: los deja el formateo de las plantillas.
    texto = "\n".join(l.rstrip() for l in texto.split("\n"))
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)


def main(destino: str) -> None:
    if not datos.comprobaciones():
        raise SystemExit("las comprobaciones de datos.py no pasan")

    css = open(os.path.join(AQUI, "estilos.css"), encoding="utf-8").read()
    comprueba_temas(css)
    js = open(os.path.join(AQUI, "guion.js"), encoding="utf-8").read()

    os.makedirs(destino, exist_ok=True)
    escribe(os.path.join(destino, "css", "estilos.css"), css)
    escribe(os.path.join(destino, "js", "guion.js"), js)
    imagenes(destino)

    for nombre, modulo in PAGINAS:
        escribe(os.path.join(destino, nombre), absolutiza(nbsp(modulo.construye()), nombre))
        print("  %-24s %7d bytes" % (nombre, os.path.getsize(os.path.join(destino, nombre))))

    # Archivos auxiliares
    escribe(os.path.join(destino, ".nojekyll"), "")
    escribe(os.path.join(destino, "robots.txt"),
            "User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % BASE)
    hoy = date.today().isoformat()
    urls = "".join(
        "  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n"
        % (url_de(n), hoy, p)
        for n, p in PRIORIDAD.items())
    escribe(os.path.join(destino, "sitemap.xml"),
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + urls + "</urlset>\n")
    print("Listo en", destino)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1
         else os.path.join(os.path.dirname(AQUI), "v2"))
