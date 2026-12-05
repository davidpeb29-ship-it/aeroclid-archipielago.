# -*- coding: utf-8 -*-
"""Página de error 404."""
from web import NAV, documento, esc, icono

# Las páginas de la navegación más las que solo se alcanzan desde el pie: el
# índice de esta página lista el sitio entero, no solo el menú.
EXTRA = [
    ("normativa.html", "Normativa y seguridad"),
    ("preguntas.html", "Preguntas frecuentes"),
    ("aviso-legal.html", "Aviso legal"),
]


def construye():
    paginas = [(h, largo) for h, _corto, largo in NAV] + EXTRA
    enlaces = "".join(
        '<li><a class="tarjeta tarjeta--enlazada" href="%s"><h2>%s</h2></a></li>'
        % (h, esc(largo)) for h, largo in paginas)
    cuerpo = """  <div class="encabezado">
    <div class="contenedor">
      <p><span class="distintivo distintivo--neutro">Error 404</span></p>
      <h1>Esta página no existe</h1>
      <p class="encabezado__texto">Puede que el enlace esté mal escrito, que la
         página se haya movido al rehacer el sitio o que nunca haya existido.</p>
    </div>
  </div>
  <section class="seccion seccion--lisa" aria-labelledby="donde-t">
    <div class="contenedor">
      <div class="cabeza-seccion">
        <p class="antetitulo">Por dónde seguir</p>
        <h2 id="donde-t">Todas las páginas del sitio</h2>
      </div>
      <ul class="rejilla rejilla--3 enlaces-404" role="list">%s</ul>
      <p style="margin-top:30px" class="sin-margen">
        <a class="boton boton--primario" href="index.html">Volver al inicio %s</a>
      </p>
    </div>
  </section>""" % (enlaces, icono("flecha"))
    return documento("Página no encontrada · Aero-CLID Archipiélago",
                     "La página solicitada no existe en este sitio.",
                     cuerpo, "", robots="noindex, follow")
