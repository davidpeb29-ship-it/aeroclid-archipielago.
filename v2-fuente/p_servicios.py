# -*- coding: utf-8 -*-
"""Página de servicios."""
from datos import PRECIO_JORNADA, euro
from web import (acordeon, cabeza, documento, encabezado, lista, nota, pasos,
                 seccion, tarjeta)

SERVICIOS = [
    ("vigilancia", "Vigilancia aérea preventiva", "dron",
     "Patrullaje programado de masas forestales y de zonas de interfaz "
     "urbano-rural para detectar anomalías térmicas antes de que se conviertan "
     "en conato.",
     ["Rutas planificadas y repetibles, para poder comparar vuelos.",
      "Ventanas horarias de madrugada, cuando el riesgo pasa desapercibido.",
      "Parte de vuelo con incidencias y anomalías localizadas."],
     "Administraciones con monte público, ayuntamientos de interfaz y "
     "complejos turísticos con perímetro forestal."),
    ("termica", "Inspección térmica radiométrica de puntos calientes", "termico",
     "Localización de <i lang=\"en\">hotspots</i> de noche o bajo capas densas "
     "de humo, con sensores térmicos radiométricos que miden temperatura, no "
     "solo contraste.",
     ["Coordenadas y temperatura de cada punto caliente detectado.",
      "Transmisión inmediata al CECOES 112 y al Puesto de Mando Avanzado.",
      "Repaso de la zona quemada antes de retirar el retén."],
     "Operativos de extinción, consorcios de bomberos y brigadas forestales."),
    ("gis", "Cartografía GIS de masas forestales e infraestructuras críticas", "capas",
     "Procesado fotogramétrico y entrega de ortomosaicos térmicos "
     "georreferenciados, listos para integrarse en los sistemas de información "
     "del cliente.",
     ["Ortomosaico térmico georreferenciado de la zona volada.",
      "Capas vectoriales de los elementos detectados.",
      "Informe con superficie, cobertura y estado de la vegetación."],
     "Servicios de medio natural, ingenierías ambientales y aseguradoras."),
    ("fajas", "Verificación de fajas de seguridad en tendidos eléctricos", "rayo",
     "Comprobación del estado de limpieza y mantenimiento de las fajas de "
     "seguridad bajo las líneas eléctricas, un requisito recurrente del sector "
     "energético.",
     ["Recorrido tramo a tramo con fotografía georreferenciada.",
      "Clasificación por prioridad de intervención.",
      "Informe trazable para justificar el mantenimiento realizado."],
     "Compañías energéticas y contratistas de mantenimiento de líneas."),
]

MODALIDADES = [
    ("Jornada de servicio", "reloj",
     "Jornada operativa de 8 horas, para actuaciones puntuales o campañas "
     "concretas. Es la unidad con la que el plan de empresa calcula el umbral de "
     "rentabilidad.",
     "El plan trabaja con %s por jornada como <strong>valor ilustrativo</strong> "
     "para los cálculos; no es una tarifa ofertada." % euro(PRECIO_JORNADA, 0)),
    ("Cuota mensual de disponibilidad", "escudo",
     "Retén de disponibilidad para administraciones públicas y compañías "
     "energéticas, con un número de salidas comprometidas al mes.",
     "Da previsibilidad de ingresos a la empresa y tiempo de respuesta "
     "garantizado al cliente."),
    ("Por hectárea o proyecto cerrado", "mapa",
     "Presupuesto por superficie o por proyecto para fincas, complejos "
     "turísticos y aseguradoras, cuando el alcance se puede delimitar de "
     "antemano.",
     "Encaja con trabajos de temporada y con los informes anuales de "
     "autoprotección."),
]


def _fase1():
    tarjetas = []
    for id_, titulo, ic, texto, entrega, para in SERVICIOS:
        cuerpo = ("<p>%s</p><h4>Qué se entrega</h4>%s"
                  "<p class=\"sin-margen\"><strong>Para quién:</strong> %s</p>"
                  % (texto, lista(entrega), para))
        tarjetas.append('<div id="%s">%s</div>'
                        % (id_, tarjeta(titulo, cuerpo, ic, "acento")))
    return seccion("fase1", "lisa",
                   cabeza("fase1", "Fase 1 · Servicio comercial inmediato",
                          "Vigilancia, inspección térmica y cartografía GIS",
                          "Servicios previstos de arranque, viables desde el primer "
                          "día en lo legal y en lo económico gracias al modelo de "
                          "alquiler y <i lang=\"en\">renting</i> de plataformas.")
                   + '\n      <div class="rejilla rejilla--2">%s</div>'
                   % "".join(tarjetas))


def _flujo():
    return seccion("flujo", "alterna",
                   cabeza("flujo", "Cómo trabajamos",
                          "Flujo operativo de la Fase 1",
                          "El mismo recorrido en los cuatro servicios, con el "
                          "espacio aéreo coordinado antes de despegar.")
                   + "\n      " + pasos(nivel=3, items=[
                       ("Pre-vuelo y espacio aéreo",
                        "Procedimientos previos, comprobación meteorológica y "
                        "coordinación del espacio aéreo en ENAIRE Drones."),
                       ("Patrullaje térmico",
                        "Vuelo con sensores térmicos radiométricos sobre la zona "
                        "asignada, con la ruta planificada de antemano."),
                       ("Envío inmediato de coordenadas",
                        "Transmisión de las posiciones de los puntos calientes al "
                        "CECOES 112 y al Puesto de Mando Avanzado."),
                       ("Procesado GIS y entrega",
                        "Tratamiento fotogramétrico posterior y entrega de los "
                        "ortomosaicos térmicos y del informe."),
                   ])
                   + "\n      " + nota(
                       "<p>El vuelo se interrumpe y la aeronave <strong>aterriza de "
                       "inmediato</strong> ante la presencia de cualquier medio aéreo "
                       "tripulado. La operación está siempre subordinada al Director "
                       "Técnico de Extinción.</p>", "aviso", "Regla que no se negocia"))


def _modalidades():
    tarjetas = []
    for titulo, ic, texto, extra in MODALIDADES:
        tarjetas.append(tarjeta(
            titulo, "<p>%s</p><p class=\"sin-margen\" style=\"font-size:.9rem;color:var(--tinta-3)\">%s</p>"
            % (texto, extra), ic))
    return seccion("precios", "lisa",
                   cabeza("precios", "Modalidades de precio",
                          "Tres formas de contratar la Fase 1",
                          "Las tarifas se fijarían por costes más valor añadido "
                          "técnico y se estudiarían caso a caso. "
                          "<strong>No publicamos precios al público.</strong>")
                   + '\n      <div class="rejilla rejilla--3">%s</div>'
                   % "".join(tarjetas)
                   + "\n      " + nota(
                       "<p>Al tratarse de una empresa simulada, ninguna de estas "
                       "modalidades constituye una oferta. Los importes que aparecen "
                       "en el plan de empresa sirven para calcular el umbral de "
                       "rentabilidad del ejercicio.</p>", "neutra", "Recordatorio"))


def _fase2():
    cuerpo = """      <div class="nota nota--brasa">
        <p class="nota__titulo">En investigación</p>
        <p><strong>No es un servicio contratable.</strong> La Fase 2 es una línea de
           I+D experimental futura. <strong>No existe ningún acuerdo ni convenio
           firmado</strong> con la Universidad de La Laguna, el CSIC ni ningún otro
           organismo.</p>
      </div>
      <div class="rejilla rejilla--2" style="margin-top:26px">
        <div class="tarjeta">
          <h3>En qué consiste el estudio</h3>
          <p>Estudio técnico de drones de carga pesada para la aplicación de
             productos extintores biodegradables —como hidrogeles— en conatos de
             incendio de difícil acceso, evitando el daño ambiental secundario de
             los compuestos agresivos sobre el suelo volcánico.</p>
          <p class="sin-margen">Es una línea que se <strong>podría proponer en el
             futuro</strong> a administraciones públicas y a centros de
             investigación.</p>
        </div>
        <div class="tarjeta">
          <h3>Por qué no se puede contratar</h3>
          <p>En categoría Abierta <strong>está prohibido soltar material</strong>.
             Dispersar cargas exige categoría Específica y autorización de AESA, que
             el proyecto no tiene.</p>
          <p class="sin-margen">Además, la plataforma de referencia supera los
             3 m que admite el escenario estándar PDRA-S01[F], así que
             requeriría un <strong>SORA completo</strong>.</p>
        </div>
      </div>
"""
    return seccion("fase2", "alterna",
                   cabeza("fase2", "Fase 2 · I+D experimental",
                          "Línea de investigación en cargas biodegradables")
                   + "\n" + cuerpo
                   + '      <h3 style="margin-top:34px">Pasos previstos de la investigación</h3>\n      '
                   + pasos([
                       ("Ensayos con carga inerte",
                        "Pruebas progresivas en recinto cerrado, sin producto activo."),
                       ("Ecotoxicidad",
                        "Análisis del efecto de los insumos sobre el suelo volcánico "
                        "y el pino canario."),
                       ("Autorizaciones",
                        "Autorización de AESA y aprobación previa del Puesto de "
                        "Mando Avanzado antes de cualquier ensayo en campo."),
                   ]))


def _limites():
    return seccion("limites", "lisa",
                   cabeza("limites", "Qué no hacemos",
                          "Los límites del servicio, dichos por delante",
                          "Un plan de empresa honesto también enumera lo que queda "
                          "fuera. Esto es lo que Aero-CLID no haría ni siquiera "
                          "existiendo.")
                   + "\n      " + acordeon([
                       ("No apagamos incendios",
                        "<p>La extinción es competencia de los servicios públicos. "
                        "Aero-CLID aportaría información para decidir, nunca medios "
                        "de extinción. Ni en la Fase 2, que es investigación sobre "
                        "cargas, se plantea sustituir a un medio aéreo de "
                        "extinción.</p>"),
                       ("No volamos sin coordinación",
                        "<p>Ningún vuelo se plantea al margen de ENAIRE y del Puesto "
                        "de Mando Avanzado. Si no hay coordinación, no hay vuelo: no "
                        "es una preferencia, es la condición de entrada al espacio "
                        "aéreo de una emergencia.</p>"),
                       ("No entregamos vídeo en bruto como producto",
                        "<p>Una grabación sin georreferenciar no permite decidir. El "
                        "producto es el dato procesado; el material original se "
                        "custodia, pero no es el entregable.</p>"),
                       ("No prometemos detectar el 100 % de los focos",
                        "<p>La radiometría térmica tiene límites físicos: vegetación "
                        "muy densa, lluvia, viento fuerte o calima degradan la "
                        "detección. Un servicio que prometa infalibilidad está "
                        "vendiendo algo que no existe.</p>"),
                       ("No usamos los datos para otra cosa",
                        "<p>Las imágenes aéreas se tratarían conforme al RGPD, con "
                        "control de accesos y plazos de conservación definidos. No "
                        "se cederían ni se reutilizarían con fines comerciales.</p>"),
                   ]))


def _cierre():
    return seccion("cierre", "noche",
                   '      <div class="cabeza-seccion" style="max-width:720px">\n'
                   '        <h2 id="cierre-t">¿Necesitas una propuesta para tu zona?</h2>\n'
                   '        <p class="entradilla">Cuéntanos la superficie, el tipo de '
                   'terreno y la ventana horaria y preparamos una propuesta de alcance '
                   'con la modalidad que mejor encaje.</p>\n      </div>\n'
                   '      <div class="acciones">'
                   '<a class="boton boton--primario" href="contacto.html">Consultar presupuesto</a>'
                   '<a class="boton boton--secundario" href="casos.html">Ver casos de uso</a>'
                   '</div>')


def construye():
    cuerpo = "\n".join([
        encabezado("Servicios",
                   "Una Fase 1 comercial lista para contratar y una Fase 2 que es, "
                   "estrictamente, investigación y desarrollo.",
                   [("index.html", "Inicio"), (None, "Servicios")]),
        _fase1(), _flujo(), _modalidades(), _fase2(), _limites(), _cierre()])
    return documento(
        "Servicios · Aero-CLID Archipiélago",
        "Vigilancia aérea preventiva, inspección térmica radiométrica, cartografía "
        "GIS y verificación de fajas de seguridad. Modalidades de precio y línea de "
        "I+D en investigación.",
        cuerpo, "servicios.html")
