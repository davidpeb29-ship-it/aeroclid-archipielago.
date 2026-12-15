# -*- coding: utf-8 -*-
"""Plantilla del sitio y piezas de HTML reutilizables."""
from __future__ import annotations

from datos import AMBITO as LUGAR, CORREO, EMPRESA, ESLOGAN

NAV = [
    ("index.html", "Inicio", "Inicio"),
    ("servicios.html", "Servicios", "Servicios"),
    ("tecnologia.html", "Tecnología", "Tecnología y flota"),
    ("casos.html", "Casos de uso", "Casos de uso"),
    ("equipo.html", "Equipo", "Equipo promotor"),
    ("plan-de-empresa.html", "Plan de empresa", "Plan de empresa"),
    ("contacto.html", "Contacto", "Contacto"),
]

PIE_SERVICIOS = [
    ("servicios.html#vigilancia", "Vigilancia aérea preventiva"),
    ("servicios.html#termica", "Inspección térmica radiométrica"),
    ("servicios.html#gis", "Cartografía GIS"),
    ("servicios.html#fajas", "Fajas de seguridad"),
    ("servicios.html#fase2", "I+D (en investigación)"),
]

PIE_PROYECTO = [
    ("plan-de-empresa.html", "Plan de empresa"),
    ("normativa.html", "Normativa y seguridad"),
    ("preguntas.html", "Preguntas frecuentes"),
    ("casos.html#opiniones", "Opiniones simuladas"),
    ("aviso-legal.html", "Aviso legal"),
]


def esc(t) -> str:
    return (str(t).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


# --------------------------------------------------------------------------
# iconos (SVG en línea, trazo de 1,75 px, rejilla de 24)
# --------------------------------------------------------------------------
_IC = {
    "dron": '<path d="M6 6h3l3 3 3-3h3M4 4.5h4M16 4.5h4M9 9h6v6H9z"/><circle cx="12" cy="12" r="1.6"/><path d="M6 18h12"/>',
    "termico": '<path d="M12 3.5a2.4 2.4 0 0 0-2.4 2.4v7.3a4.4 4.4 0 1 0 4.8 0V5.9A2.4 2.4 0 0 0 12 3.5z"/><path d="M12 8.5v7"/>',
    "mapa": '<path d="M9 4.5 3.8 6.6v12.9L9 17.4l6 2.1 5.2-2.1V4.6L15 6.7z"/><path d="M9 4.5v12.9M15 6.7v12.8"/>',
    "rayo": '<path d="M13.5 3 5.5 13.5H11l-.6 7.5 8.1-10.8H13z"/>',
    "lupa": '<circle cx="10.8" cy="10.8" r="6.3"/><path d="M15.4 15.4 20.5 20.5"/>',
    "escudo": '<path d="M12 3.3 5 6v6c0 4.3 2.9 7.6 7 8.7 4.1-1.1 7-4.4 7-8.7V6z"/><path d="m9 12 2.2 2.2L15.3 10"/>',
    "hoja": '<path d="M5 19c0-7.7 5.3-13 14-13 0 8.7-5.3 14-13 14-.7 0-1 0-1 0z"/><path d="M8.5 15.5 17 7"/>',
    "reloj": '<circle cx="12" cy="12" r="8.3"/><path d="M12 7.3V12l3.4 2"/>',
    "personas": '<circle cx="9" cy="8" r="3.1"/><path d="M3.6 20c0-3 2.4-5.4 5.4-5.4s5.4 2.4 5.4 5.4"/><path d="M16 5.5a3.1 3.1 0 0 1 0 5.9M17.3 14.9c2 .7 3.4 2.6 3.4 5.1"/>',
    "euro": '<circle cx="12" cy="12" r="8.3"/><path d="M15.5 8.6a4.4 4.4 0 1 0 0 6.8M8 11h5.5M8 13.4h5.5"/>',
    "libro": '<path d="M4.5 4.8h5.3c1.2 0 2.2 1 2.2 2.2v12.2c0-1-.8-1.8-1.8-1.8H4.5z"/><path d="M19.5 4.8h-5.3c-1.2 0-2.2 1-2.2 2.2v12.2c0-1 .8-1.8 1.8-1.8h5.7z"/>',
    "aviso": '<path d="M12 4.2 2.9 19.8h18.2z"/><path d="M12 9.6v4.6M12 16.8v.1"/>',
    "sobre": '<rect x="3.2" y="5.3" width="17.6" height="13.4" rx="2"/><path d="m3.8 6.5 8.2 6.3 8.2-6.3"/>',
    "antena": '<path d="M12 10.8v9.4M8.1 7.9a5.5 5.5 0 0 1 7.8 0M5.3 5.1a9.5 9.5 0 0 1 13.4 0"/><circle cx="12" cy="10.2" r="1.5"/>',
    "capas": '<path d="m12 3.4 8.4 4.3L12 12 3.6 7.7z"/><path d="m3.6 12.2 8.4 4.3 8.4-4.3M3.6 16.4l8.4 4.3 8.4-4.3"/>',
    "brujula": '<circle cx="12" cy="12" r="8.3"/><path d="m15.2 8.8-1.8 4.4-4.4 1.8 1.8-4.4z"/>',
    "flecha": '<path d="M5 12h13M13 7l5 5-5 5"/>',
}


def icono(nombre: str, extra: str = "") -> str:
    d = _IC.get(nombre, _IC["flecha"])
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false"%s>%s</svg>'
            % ((" " + extra) if extra else "", d))


# --------------------------------------------------------------------------
# cabecera, pie y documento
# --------------------------------------------------------------------------
def _nav(activo: str) -> str:
    li = []
    for href, corto, _largo in NAV:
        actual = ' aria-current="page"' if href == activo else ""
        li.append('<li><a class="nav__enlace" href="%s"%s>%s</a></li>'
                  % (href, actual, esc(corto)))
    return """<nav class="nav" aria-label="Navegación principal">
        <ul class="nav__lista" id="nav-lista" role="list">%s</ul>
        <div class="nav__acciones">
          <button type="button" class="tema" aria-pressed="false"
                  aria-label="Cambiar al tema oscuro">
            <svg class="tema__luna" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                 stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M20 14.2A8.4 8.4 0 0 1 9.8 4 8.4 8.4 0 1 0 20 14.2z"/></svg>
            <svg class="tema__sol" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                 stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.4 5.4l1.6 1.6M17 17l1.6 1.6M18.6 5.4 17 7M7 17l-1.6 1.6"/></svg>
            <span class="solo-lector">Tema oscuro</span>
          </button>
          <!-- El rótulo se oculta por CSS en pantallas estrechas, así que el nombre
               accesible va en aria-label: si no, el botón se anuncia solo como
               «botón». Dice lo mismo que el texto visible. -->
          <button type="button" class="menu-boton" aria-label="Menú"
                  aria-expanded="false" aria-controls="nav-lista">
            <span class="menu-boton__barras" aria-hidden="true"><span></span><span></span><span></span></span>
            <span class="menu-boton__texto">Menú</span>
          </button>
        </div>
      </nav>""" % "".join(li)


def cabecera(activo: str) -> str:
    return """  <a class="salto" href="#principal">Saltar al contenido principal</a>
  <header class="cabecera">
    <div class="contenedor cabecera__barra">
      <a class="marca" href="index.html">
        <img class="marca__logo" src="assets/img/logo-160.png" width="160" height="115"
             alt="Logotipo de Aero-CLID Archipiélago" fetchpriority="high">
        <span class="marca__texto">
          <span class="marca__nombre">Aero-<em>CLID</em></span>
          <span class="marca__sub">Archipiélago</span>
        </span>
      </a>
%s
    </div>
  </header>""" % _nav(activo)


def pie() -> str:
    def enlaces(items):
        return "".join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in items)

    return """  <footer class="pie">
    <div class="contenedor">
      <div class="pie__cuerpo">
        <div class="pie__marca">
          <img src="assets/img/logo-320.png" width="320" height="229" alt="" loading="lazy">
          <p><strong>«{eslogan}»</strong></p>
          <p>Vigilancia térmica nocturna y cartografía GIS para la prevención de
             incendios forestales en Canarias.</p>
          <p class="pie__simulada">{empresa} es una <strong>empresa simulada</strong>
             creada para un trabajo de clase. No está constituida y no presta
             servicios reales.</p>
        </div>
        <div>
          <h2>Navegación</h2>
          <ul role="list">{nav}</ul>
        </div>
        <div>
          <h2>Servicios previstos</h2>
          <ul role="list">{serv}</ul>
        </div>
        <div>
          <h2>El proyecto</h2>
          <ul role="list">{proy}</ul>
        </div>
        <div>
          <h2>Contacto de muestra</h2>
          <ul role="list">
            <li><a href="mailto:{correo}">{correo}</a></li>
            <li>{lugar}</li>
          </ul>
          <p class="pie__simulada">Dirección de muestra en el dominio reservado
             <code>.example</code>: no existe y no recibe correo. El formulario de
             la web no envía ni guarda nada.</p>
        </div>
      </div>
      <div class="pie__legal">
        <p>Proyecto académico · CIFP Los Gladiolos · Módulo de Empresa e Iniciativa
           Emprendedora (EMR).</p>
        <p>© 2026 {empresa} (simulada) · <a href="aviso-legal.html">Aviso legal</a></p>
      </div>
    </div>
  </footer>
  <button type="button" class="arriba" aria-label="Volver al principio de la página">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
         stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"
         focusable="false"><path d="M12 19V5M5 12l7-7 7 7"/></svg>
  </button>""".format(eslogan=esc(ESLOGAN), empresa=esc(EMPRESA), correo=esc(CORREO),
                      lugar=esc(LUGAR),
                      nav=enlaces([(h, c) for h, c, _ in NAV]),
                      serv=enlaces(PIE_SERVICIOS), proy=enlaces(PIE_PROYECTO))


def migas(ruta) -> str:
    """ruta: lista de (href|None, texto). El último elemento es la página actual."""
    li = []
    for i, (href, texto) in enumerate(ruta):
        ultimo = i == len(ruta) - 1
        if ultimo or not href:
            li.append('<li><span aria-current="page">%s</span></li>' % esc(texto))
        else:
            li.append('<li><a href="%s">%s</a></li>' % (href, esc(texto)))
    return ('<nav class="migas" aria-label="Ruta de navegación">'
            '<ol role="list">%s</ol></nav>' % "".join(li))


def encabezado(titulo, texto, ruta=None, distintivo=None) -> str:
    dist = ('<p><span class="distintivo distintivo--info">%s</span></p>' % esc(distintivo)
            if distintivo else "")
    return """  <div class="encabezado">
    <div class="contenedor">
%s%s      <h1>%s</h1>
      <p class="encabezado__texto">%s</p>
    </div>
  </div>""" % ((("      " + migas(ruta) + "\n") if ruta else ""),
               (("      " + dist + "\n") if dist else ""), esc(titulo), texto)


_DOC = """<!DOCTYPE html>
<html lang="es" class="sin-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descripcion}">
<meta name="author" content="{empresa}">
<meta name="robots" content="{robots}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#0C1722">
<link rel="icon" href="assets/img/favicon.png" sizes="any" type="image/png">
<link rel="apple-touch-icon" href="assets/img/logo-320.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="{empresa}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descripcion}">
<meta property="og:image" content="assets/img/og-aeroclid.png">
<link rel="stylesheet" href="css/estilos.css">
<script>
/* Tema elegido por la persona, antes de pintar nada: evita el parpadeo. */
try{{var t=window.localStorage.getItem("aeroclid-tema");
if(t==="claro"||t==="oscuro"){{document.documentElement.setAttribute("data-tema",t);}}}}catch(e){{}}
</script>
<script src="js/guion.js" defer></script>
</head>
<body>
{cabecera}
  <main id="principal" tabindex="-1">
{cuerpo}
  </main>
{pie}
</body>
</html>
"""


def documento(titulo, descripcion, cuerpo, activo, robots="index, follow") -> str:
    return _DOC.format(titulo=esc(titulo), descripcion=esc(descripcion),
                       empresa=esc(EMPRESA), robots=robots,
                       cabecera=cabecera(activo), cuerpo=cuerpo, pie=pie())


# --------------------------------------------------------------------------
# piezas sueltas
# --------------------------------------------------------------------------
def seccion(id_, variante, interior, estrecho=False) -> str:
    clases = "seccion" + (" seccion--" + variante if variante else "")
    cont = "contenedor" + (" contenedor--estrecho" if estrecho else "")
    return ('  <section class="%s" id="%s" aria-labelledby="%s-t">\n'
            '    <div class="%s">\n%s\n    </div>\n  </section>'
            % (clases, id_, id_, cont, interior))


def cabeza(id_, antetitulo, titulo, entradilla=None, nivel=2, crudo=False) -> str:
    """Cabecera de sección.

    El título se escapa salvo que se pida `crudo`, que es como se marcan los
    extranjerismos con <i lang="en">. La entradilla siempre admite marcado.
    """
    ent = ('\n        <p class="entradilla">%s</p>' % entradilla) if entradilla else ""
    ante = ('\n        <p class="antetitulo">%s</p>' % esc(antetitulo)) if antetitulo else ""
    tit = titulo if crudo else esc(titulo)
    return ('      <div class="cabeza-seccion">%s\n        <h%d id="%s-t">%s</h%d>%s\n      </div>'
            % (ante, nivel, id_, tit, nivel, ent))


def tarjeta(titulo, cuerpo, ic=None, variante=None, nivel=3, extra="") -> str:
    clases = "tarjeta" + (" tarjeta--" + variante if variante else "")
    ico = ('<div class="tarjeta__icono%s">%s</div>'
           % ((" tarjeta__icono--" + variante) if variante in ("bosque", "brasa", "noche") else "",
              icono(ic))) if ic else ""
    return ('<div class="%s">%s<h%d>%s</h%d>%s%s</div>'
            % (clases, ico, nivel, esc(titulo), nivel, cuerpo, extra))


def cifras(items) -> str:
    """items: lista de (valor, etiqueta, nota)."""
    li = "".join(
        '<li><div class="cifra-bloque"><p class="cifra-bloque__valor">%s</p>'
        '<p class="cifra-bloque__etiqueta">%s</p>'
        '<p class="cifra-bloque__nota">%s</p></div></li>' % (v, esc(e), esc(n))
        for v, e, n in items)
    return '<ul class="cifras" role="list">%s</ul>' % li


def nota(texto, variante=None, titulo=None) -> str:
    clases = "nota" + (" nota--" + variante if variante else "")
    tit = '<p class="nota__titulo">%s</p>' % esc(titulo) if titulo else ""
    return '<div class="%s">%s%s</div>' % (clases, tit, texto)


def pasos(items, fila=True, nivel=4) -> str:
    """items: lista de (titulo, texto)."""
    li = "".join(
        '<li class="paso"><p class="paso__num" aria-hidden="true">%d</p>'
        '<h%d>%s</h%d><p>%s</p></li>' % (i + 1, nivel, esc(t), nivel, x)
        for i, (t, x) in enumerate(items))
    return ('<ol class="pasos%s" role="list">%s</ol>'
            % (" pasos--fila" if fila else "", li))


def lista(items, clase="lista-check") -> str:
    return ('<ul class="%s" role="list">%s</ul>'
            % (clase, "".join("<li>%s</li>" % x for x in items)))


def cronologia(items, nivel=3) -> str:
    """items: lista de (titulo, texto_html)."""
    li = "".join('<li><h%d>%s</h%d><p>%s</p></li>' % (nivel, esc(t), nivel, x)
                 for t, x in items)
    return '<ol class="cronologia" role="list">%s</ol>' % li


def acordeon(items, id_=None) -> str:
    """items: lista de (pregunta, respuesta_html)."""
    det = "".join(
        '<details><summary>%s</summary><div class="acordeon__cuerpo">%s</div></details>'
        % (esc(p), r) for p, r in items)
    ident = ' id="%s"' % id_ if id_ else ""
    return '<div class="acordeon"%s>%s</div>' % (ident, det)


def tabla(encabezados, filas, cap, nota_cap=None, num_desde=1, pie_total=False,
          texto_cols=()) -> str:
    """Tabla con envoltorio desplazable.

    Las columnas desde `num_desde` se alinean a la derecha como cifras; las
    que se enumeren en `texto_cols` quedan fuera de esa regla, para balances
    a dos cuerpos donde una columna central vuelve a ser texto.
    """
    texto_cols = set(texto_cols)

    def cifra(i):
        return i >= num_desde and i not in texto_cols

    th = "".join('<th scope="col"%s>%s</th>'
                 % (' class="cifra-celda"' if cifra(i) else "", esc(h))
                 for i, h in enumerate(encabezados))
    tr = []
    for k, fila in enumerate(filas):
        total = pie_total and k == len(filas) - 1
        celdas = ['<th scope="row">%s</th>' % fila[0]]
        for i, c in enumerate(fila[1:], start=1):
            celdas.append('<td%s>%s</td>'
                          % (' class="cifra-celda"' if cifra(i) else "", c))
        tr.append('<tr%s>%s</tr>' % (' class="fila-total"' if total else "", "".join(celdas)))
    nc = '<span class="caption-nota">%s</span>' % nota_cap if nota_cap else ""
    return ('<div class="tabla-envoltorio"><table>'
            '<caption>%s%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody>'
            '</table></div>\n<p class="pista-scroll">Desliza la tabla en horizontal '
            'para ver todas las columnas.</p>'
            % (esc(cap), nc, th, "".join(tr)))


def rellena(txt: str, **kw) -> str:
    """Sustituye marcadores [[nombre]]. Evita chocar con los signos de por
    ciento y las llaves que abundan en el HTML y el CSS de estas páginas."""
    for clave, valor in kw.items():
        marca = "[[%s]]" % clave
        if marca not in txt:
            raise KeyError("marcador sin usar: " + marca)
        txt = txt.replace(marca, valor)
    sobra = [t for t in ("[[",) if t in txt]
    if sobra:
        i = txt.index("[[")
        raise KeyError("marcador sin sustituir: " + txt[i:i + 28])
    return txt
