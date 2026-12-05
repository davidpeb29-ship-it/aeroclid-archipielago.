# -*- coding: utf-8 -*-
"""Preguntas frecuentes."""
from preguntas_datos import BLOQUES
from web import acordeon, cabeza, documento, encabezado, esc, seccion


def construye():
    partes = [encabezado(
        "Preguntas frecuentes",
        "Lo que nos preguntan en clase y lo que preguntaría cualquiera que llegue "
        "a esta web sin conocer el proyecto.",
        [("index.html", "Inicio"), (None, "Preguntas frecuentes")])]

    indice = "".join('<li><a href="#%s">%s</a></li>' % (i, esc(t))
                     for t, i, _ in BLOQUES)
    partes.append(seccion(
        "indice-faq", "plana seccion--tira",
        '      <h2 id="indice-faq-t" class="solo-lector">Índice de bloques</h2>\n'
        '      <ul class="fichas-indice" role="list">%s</ul>' % indice))

    total = 0
    for k, (titulo, id_, preguntas) in enumerate(BLOQUES):
        total += len(preguntas)
        partes.append(seccion(
            id_, "lisa" if k % 2 == 0 else "alterna",
            cabeza(id_, "Bloque %d de %d" % (k + 1, len(BLOQUES)), titulo)
            + "\n      " + acordeon(preguntas)))

    partes.append(seccion(
        "cierre", "noche",
        '      <div class="cabeza-seccion" style="max-width:720px">\n'
        '        <h2 id="cierre-t">¿Te queda una duda que no está aquí?</h2>\n'
        '        <p class="entradilla">Escríbenos con el formulario de demostración. '
        'Recuerda que no envía ni guarda nada: es parte del ejercicio.</p>\n'
        '      </div>\n      <div class="acciones">'
        '<a class="boton boton--primario" href="contacto.html">Ir a contacto</a>'
        '<a class="boton boton--secundario" href="aviso-legal.html">Leer el aviso legal</a>'
        '</div>'))

    return documento(
        "Preguntas frecuentes · Aero-CLID Archipiélago",
        "%d preguntas y respuestas sobre el proyecto, los servicios previstos, la "
        "normativa, el equipo y esta web." % total,
        "\n".join(partes), "")
