# -*- coding: utf-8 -*-
"""Página del equipo promotor."""
from datos import (APORTACION_SOCIO, CAPITAL_SOCIAL, POLIVALENCIA, SOCIOS,
                   SOCIOS_DATOS, euro)
from web import (cabeza, cifras, documento, encabezado, esc, icono, lista,
                 nota, seccion, tabla, tarjeta)


def _socios():
    fichas = []
    for s in SOCIOS_DATOS:
        aviso = ('<p class="sin-margen" style="font-size:.88rem;color:var(--brasa-fuerte)">'
                 '%s</p>' % esc(s["aviso"])) if s["aviso"] else ""
        bloques = []
        for titulo, clave in (("Formación reglada", "reglada"),
                              ("Formación complementaria", "complementaria"),
                              ("Experiencia", "experiencia")):
            if s[clave]:
                bloques.append("<h4>%s</h4>%s" % (titulo, lista(s[clave], "lista-simple")))
        if bloques:
            detalle = ("""<details class="desplegable">
            <summary>Ver el perfil completo</summary>
            <div class="desplegable__cuerpo">%s</div>
          </details>""" % "".join(bloques))
        else:
            detalle = ('<p class="sin-margen" style="margin-top:auto;font-size:.88rem;'
                       'color:var(--tinta-3)">Formación y experiencia pendientes de '
                       'aportar por la persona interesada.</p>')
        fichas.append("""<article class="tarjeta socio">
          <div class="socio__cabeza">
            <p class="socio__sigla" aria-hidden="true">{sigla}</p>
            <div>
              <h3>{nombre}</h3>
              <p class="socio__area">{area}</p>
              <p class="socio__capital">{pct} % del capital · {apor}</p>
            </div>
          </div>
          <p>{resumen}</p>
          {aviso}
          {detalle}
        </article>""".format(sigla=esc(s["sigla"]), nombre=esc(s["nombre"]),
                             area=esc(s["area"]), pct=100 // SOCIOS,
                             apor=esc(euro(APORTACION_SOCIO, 0)),
                             resumen=esc(s["resumen"]), aviso=aviso, detalle=detalle))
    return seccion("socios", "lisa",
                   cabeza("socios", "Los cuatro socios",
                          "Misma participación, misma jerarquía",
                          "El acrónimo <strong>CLID</strong> reúne las iniciales de "
                          "Cristóbal, Lidia, Irene y David. Los avatares son "
                          "iniciales generadas por diseño: <strong>no publicamos "
                          "fotografías ni datos personales de contacto</strong>.")
                   + '\n      <div class="rejilla rejilla--2 equipo">%s</div>'
                   % "".join(fichas))


def _organigrama():
    niveles = [
        ("Nivel 1 · Órgano supremo de gobierno mercantil", "Junta General de Socios",
         "100 %% del capital social · 25 %% cada uno de los %d socios" % SOCIOS,
         ["La Junta decide sobre cuentas, reparto de resultados y modificaciones "
          "de los estatutos."]),
        ("Nivel 2 · Órgano de administración legal", "Administrador o administradora único",
         "Representación legal de la sociedad",
         ["Representación ante AESA, notaría, la Agencia Tributaria y los bancos."]),
        ("Nivel 3 · Dirección ejecutiva por áreas", "Cuatro direcciones funcionales",
         "Una por socio, sin jerarquía entre ellas",
         ["Dirección Comercial, Financiera y Alianzas — Lidia Luque López.",
          "Dirección de Operaciones Aéreas y Seguridad — Cristóbal Rubes Gómez.",
          "Dirección de Sostenibilidad Ambiental e I+D — Irene Padrón Ribera.",
          "Dirección de Tecnología y GIS — David Pérez Brito."]),
        ("Nivel 4 · Soporte técnico externo", "Servicios subcontratados",
         "Fuera de la estructura societaria",
         ["Gestoría laboral y fiscal.",
          "Consultoría aeronáutica especializada en AESA.",
          "Servicio de Prevención de Riesgos Laborales ajeno."]),
    ]
    li = []
    for ante, titulo, sub, puntos in niveles:
        li.append("""<li>
          <h3>{titulo}</h3>
          <p class="antetitulo" style="margin-bottom:.5em">{ante}</p>
          <p><strong>{sub}</strong></p>
          {puntos}
        </li>""".format(ante=esc(ante), titulo=esc(titulo), sub=esc(sub),
                        puntos=lista(puntos, "lista-simple")))
    return seccion("organigrama", "alterna",
                   cabeza("organigrama", "Estructura",
                          "Organigrama en cuatro niveles",
                          "Separa lo que exige la ley —junta y administración— de "
                          "la organización práctica del trabajo.")
                   + '\n      <ol class="cronologia" role="list">%s</ol>' % "".join(li))


def _polivalencia():
    filas = []
    for funcion, resp, sust, pie in POLIVALENCIA:
        extra = ('<span class="caption-nota" style="margin-top:.2em">%s</span>' % esc(pie)) if pie else ""
        filas.append((esc(funcion), esc(resp), esc(sust) + extra))
    return seccion("polivalencia", "lisa",
                   cabeza("polivalencia", "Continuidad operativa",
                          "Matriz de polivalencia",
                          "Cada función crítica tiene una persona responsable y una "
                          "sustituta directa, para garantizar la continuidad ante "
                          "cualquier baja o incidencia.")
                   + "\n      " + tabla(
                       ["Función o área crítica", "Responsable", "Sustituto o sustituta"],
                       filas, "Matriz de polivalencia y cobertura cruzada",
                       num_desde=9)
                   + "\n      " + nota(
                       "<p>La única excepción relevante es el puesto de "
                       "<strong>piloto al mando</strong>: la sustitución no basta con "
                       "la disponibilidad, exige la cualificación "
                       "correspondiente.</p>", "aviso", "Un límite importante"))


def _situacion():
    return seccion("ayudas", "alterna",
                   cabeza("ayudas", "Financiación de los socios",
                          "Dos vías públicas previstas, ninguna concedida",
                          "Dos de los socios están en situación de desempleo e "
                          "inscritos como demandantes de empleo. El plan contempla "
                          "aprovechar esa circunstancia por dos vías.")
                   + '\n      <div class="rejilla rejilla--2">'
                   + tarjeta("Capitalización de la prestación por desempleo",
                             "<p>El llamado <strong>Pago Único del SEPE</strong>: "
                             "cobro acumulado de la prestación pendiente para "
                             "financiar la aportación al capital social y cubrir "
                             "gastos iniciales o cuotas del RETA.</p>", "euro")
                   + tarjeta("Subvenciones del Servicio Canario de Empleo",
                             "<p>Ayudas autonómicas al establecimiento de "
                             "trabajadores autónomos o socios trabajadores, como "
                             "refuerzo de la tesorería del primer año.</p>", "euro")
                   + "</div>\n      "
                   + nota("<p>Ambas vías están <strong>previstas, no "
                          "concedidas</strong>. Por privacidad, el plan no identifica "
                          "a qué socios corresponde esta situación.</p>",
                          "aviso", "Importante"))


def _cierre():
    return seccion("cierre", "lisa",
                   cabeza("cierre", "Para seguir",
                          "El equipo, dentro del plan de empresa",
                          "El apartado 2 del plan desarrolla la composición "
                          "societaria, el organigrama y las vías de financiación "
                          "pública previstas para los socios.")
                   + '\n      <div class="acciones">'
                     '<a class="boton boton--primario" href="plan-de-empresa.html#ap2">'
                     'Ir al apartado 2 del plan</a>'
                     '<a class="boton boton--secundario" href="contacto.html">Contacto</a>'
                     '</div>')


def construye():
    cuerpo = "\n".join([
        encabezado("Equipo promotor",
                   "Cuatro socios fundadores con la misma participación —25 % "
                   "del capital y 1.000 € cada uno— y cuatro áreas de "
                   "responsabilidad complementarias.",
                   [("index.html", "Inicio"), (None, "Equipo")]),
        '  <section class="seccion seccion--plana" aria-label="Cifras del equipo">'
        '<div class="contenedor">' + cifras([
            ("%d socios" % SOCIOS, "Equipo promotor", "Sin empleados en el año 1"),
            ("25 %", "Participación de cada socio", "Misma jerarquía entre los cuatro"),
            (euro(CAPITAL_SOCIAL, 0), "Capital social", "4 aportaciones de 1.000 €"),
            ("4 niveles", "Organigrama", "Junta, administración, direcciones y soporte"),
        ]) + "</div></section>",
        _socios(), _organigrama(), _polivalencia(), _situacion(), _cierre()])
    return documento(
        "Equipo promotor · Aero-CLID Archipiélago",
        "Los cuatro socios fundadores, sus áreas de responsabilidad, el "
        "organigrama en cuatro niveles y la matriz de polivalencia del proyecto.",
        cuerpo, "equipo.html")
