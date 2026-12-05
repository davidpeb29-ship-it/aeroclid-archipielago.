# -*- coding: utf-8 -*-
"""Página de inicio."""
from datos import (APORTACION_SOCIO, BENEFICIO, CAPITAL_SOCIAL, INGRESOS,
                   JORNADAS_PREV, NECESIDAD_TOTAL, SOCIOS, euro, num)
from graficos import g_necesidad
from web import (cabeza, cifras, documento, icono, lista, nota, pasos, seccion,
                 tarjeta)
import opiniones


def portada():
    return """  <div class="portada">
    <div class="contenedor">
      <div class="portada__rejilla">
        <div>
          <p><span class="distintivo distintivo--info">Proyecto académico · Empresa simulada</span></p>
          <h1>Vemos el calor que nadie ve, cuando nadie puede volar</h1>
          <p class="portada__lema">«Más vale Aero-CLID volando que bosque quemando»</p>
          <p class="portada__texto">Vigilancia aérea con sensores térmicos
             radiométricos y cartografía GIS para la prevención de incendios
             forestales en Canarias. No entregamos vídeo: entregamos coordenadas
             y mapas listos para decidir.</p>
          <div class="acciones" style="margin-top:28px">
            <a class="boton boton--primario" href="servicios.html">Ver los servicios%(fl)s</a>
            <a class="boton boton--secundario" href="plan-de-empresa.html">Leer el plan de empresa</a>
          </div>
        </div>
        <div class="portada__marco">
          <img src="assets/img/logo-640.png" width="640" height="458"
               alt="Logotipo de Aero-CLID Archipiélago: un dron en vuelo cenital sobre las islas Canarias con un haz de escaneo térmico"
               fetchpriority="high">
        </div>
      </div>
      <div style="margin-top:clamp(32px,4vw,56px)">
%(cifras)s
      </div>
    </div>
  </div>""" % {
        "fl": icono("flecha"),
        "cifras": cifras([
            ("2 fases", "Modelo Lean Start-up", "Fase 1 comercial · Fase 2 en investigación"),
            ("%d socios" % SOCIOS, "Equipo promotor", "25 % del capital cada uno"),
            ("59 min", "Autonomía máxima de vuelo", "DJI Matrice 5T, dato del fabricante"),
            ("6 ODS", "Agenda 2030", "ODS 8, 9, 12, 13, 15 y 17"),
        ]),
    }


def _problema():
    tarjetas = [
        tarjeta("De noche no vuelan los helicópteros",
                "<p>En la franja nocturna, los medios aéreos tripulados quedan "
                "inoperativos en terreno abrupto, según recoge el plan de empresa, "
                "y los retenes terrestres tardan en llegar. Es justo la ventana en "
                "la que un conato crece sin que nadie lo vea.</p>", "reloj"),
        tarjeta("El humo denso ciega la observación visual",
                "<p>Un sensor térmico radiométrico localiza puntos calientes "
                "(<i lang=\"en\">hotspots</i>) bajo capas densas de humo y en plena "
                "oscuridad, cuando una cámara convencional ya no aporta "
                "información útil.</p>", "termico"),
        tarjeta("Decidir exige coordenadas, no imágenes sueltas",
                "<p>El Puesto de Mando Avanzado necesita posiciones precisas y "
                "cartografía procesada para asignar recursos. Un vídeo sin "
                "georreferenciar no sirve para tomar decisiones tácticas.</p>", "brujula"),
        tarjeta("El alisio se desplaza y la laurisilva lo paga",
                "<p>Los cambios en las masas de aire cálido de los vientos del Este "
                "están desplazando al alisio, vital para la laurisilva, el bosque de "
                "la era terciaria que sobrevive en la Macaronesia. Prevenir cuesta "
                "mucho menos que extinguir.</p>", "hoja"),
    ]
    return seccion("problema", "lisa",
                   cabeza("problema", "El problema",
                          "La ventana nocturna en terreno abrupto queda al descubierto",
                          "Cuatro huecos concretos que el equipo identificó al "
                          "estudiar cómo se vigila hoy el monte canario.")
                   + '\n      <div class="rejilla rejilla--2">%s</div>'
                   % "".join(tarjetas))


def _propuesta():
    tarjetas = [
        tarjeta("Dato procesado, no material en bruto",
                "<p>Entregamos ortomosaicos térmicos georreferenciados y "
                "coordenadas precisas de cada punto caliente, no horas de "
                "grabación sin tratar.</p>", "capas", "acento"),
        tarjeta("El hueco de la noche y del terreno abrupto",
                "<p>Cubrimos la vigilancia nocturna en terrenos donde no vuelan "
                "helicópteros y donde los retenes tardan en llegar.</p>",
                "reloj", "acento"),
        tarjeta("I+D ecocompatible, con rigor",
                "<p>Impulsamos una línea de investigación de respuesta táctica "
                "ecocompatible, sin presentarla nunca como servicio "
                "contratable.</p>", "hoja", "acento"),
    ]
    return seccion("propuesta", "alterna",
                   cabeza("propuesta", "Propuesta diferencial",
                          "No vendemos vuelos de dron: entregamos análisis listo para decidir",
                          "El valor añadido es el <strong>análisis térmico "
                          "radiométrico geoespacial ya procesado</strong> —ortomosaicos "
                          "y coordenadas— para la toma de decisiones en emergencias.")
                   + '\n      <div class="rejilla rejilla--3">%s</div>'
                   % "".join(tarjetas))


def _fases():
    f1 = """<div class="tarjeta tarjeta--bosque">
          <p><span class="distintivo distintivo--fase1">Fase 1 · Servicio comercial</span></p>
          <h3>Vigilancia, inspección térmica y cartografía GIS</h3>
          <p>Viable desde el primer día en lo legal y en lo económico, con equipos
             en alquiler o <i lang="en">renting</i>.</p>
          %s
          <p class="sin-margen"><a class="boton boton--secundario" href="servicios.html#fase1">Detalle de la Fase 1</a></p>
        </div>""" % lista([
        "Vigilancia aérea preventiva de masas forestales.",
        "Inspección térmica radiométrica de puntos calientes, de noche o bajo humo denso.",
        "Cartografía GIS de masas forestales e infraestructuras críticas.",
        "Verificación de fajas de seguridad en tendidos eléctricos.",
    ])
    f2 = """<div class="tarjeta tarjeta--brasa">
          <p><span class="distintivo distintivo--fase2">Fase 2 · En investigación</span></p>
          <h3>I+D experimental de cargas biodegradables</h3>
          <p><strong>No es un servicio contratable.</strong> Es una línea de
             investigación futura. <strong>No existe ningún acuerdo ni convenio
             firmado</strong> con la Universidad de La Laguna, el CSIC ni ningún
             otro organismo.</p>
          <p>Estudio de drones de carga pesada para aplicar extintores
             biodegradables —como hidrogeles— en conatos de difícil acceso.</p>
          <p class="sin-margen"><a class="boton boton--secundario" href="servicios.html#fase2">Detalle de la Fase 2</a></p>
        </div>"""
    return seccion("fases", "lisa",
                   cabeza("fases", "Modelo en dos fases",
                          "Arranque ágil y validación progresiva",
                          "Un modelo <i lang=\"en\">Lean Start-up</i> que separa con "
                          "claridad lo que se puede contratar hoy de lo que todavía "
                          "está en investigación.")
                   + '\n      <div class="rejilla rejilla--2">%s%s</div>' % (f1, f2))


def _flujo():
    return seccion("flujo", "alterna",
                   cabeza("flujo", "Cómo trabajamos",
                          "De la coordinación del vuelo al mapa entregado",
                          "Cuatro pasos que se repiten en cada servicio de la Fase 1.")
                   + "\n      " + pasos(nivel=3, items=[
                       ("Pre-vuelo y espacio aéreo",
                        "Procedimientos previos, comprobación meteorológica y "
                        "coordinación del espacio aéreo en ENAIRE Drones."),
                       ("Patrullaje térmico",
                        "Vuelo con sensores térmicos radiométricos sobre la zona "
                        "asignada, de noche o bajo humo."),
                       ("Envío inmediato de coordenadas",
                        "Transmisión de las posiciones de los puntos calientes al "
                        "CECOES 112 y al Puesto de Mando Avanzado."),
                       ("Procesado GIS y entrega",
                        "Tratamiento fotogramétrico posterior y entrega de "
                        "ortomosaicos térmicos georreferenciados."),
                   ])
                   + '\n      <p style="margin-top:26px" class="sin-margen">'
                     '<a class="boton boton--secundario" href="tecnologia.html">'
                     'Ver la tecnología y la flota prevista</a></p>')


def _publico():
    b2g = tarjeta(
        "Sector público",
        '<p><span class="distintivo distintivo--info">B2G · 70 % estimado</span></p>'
        + lista([
            "Cabildo Insular de Tenerife: Medio Natural, operativo BRIFOR y "
            "Seguridad y Emergencias.",
            "Gobierno de Canarias: Dirección General de Emergencias, CECOES 112 "
            "y equipos EIRIF.",
            "Consorcio de Bomberos de Tenerife.",
            "Ayuntamientos con masa forestal o zonas de interfaz urbano-rural.",
        ], "lista-flecha"), "escudo")
    b2b = tarjeta(
        "Sector privado",
        '<p><span class="distintivo distintivo--neutro">B2B · 30 % estimado</span></p>'
        + lista([
            "Compañías energéticas, para las fajas de seguridad en tendidos eléctricos.",
            "Montes privados y entidades de custodia del territorio.",
            "Turismo en interfaz forestal: perímetros de autoprotección.",
            "Contratistas ambientales (modelo B2B2G) y compañías aseguradoras.",
        ], "lista-flecha"), "personas")
    return seccion("publico", "lisa",
                   cabeza("publico", "A quién nos dirigimos",
                          "Público objetivo y clientes potenciales",
                          "Las entidades que se citan a continuación son "
                          "<strong>público objetivo y clientes potenciales</strong>. "
                          "No son clientes ni colaboradores: no existe ninguna "
                          "relación comercial establecida.")
                   + '\n      <div class="rejilla rejilla--2">%s%s</div>' % (b2g, b2b)
                   + "\n      " + nota(
                       "<p>Los porcentajes del 70 % y el 30 % son "
                       "<strong>estimaciones propias del plan de empresa</strong>, "
                       "no cifras contrastadas de mercado.</p>",
                       "neutra", "Nota académica"))


def _numeros():
    return seccion("numeros", "alterna",
                   cabeza("numeros", "Previsiones del plan",
                          "Las cifras del año 1",
                          "Todas las magnitudes son <strong>previsiones "
                          "académicas</strong> del plan de empresa, no contabilidad real.")
                   + "\n      " + cifras([
                       (euro(NECESIDAD_TOTAL, 0), "Necesidad total de capital inicial",
                        "Inversiones, gastos iniciales y fondo de maniobra"),
                       (euro(CAPITAL_SOCIAL, 0), "Capital social",
                        "%d aportaciones de %s" % (SOCIOS, euro(APORTACION_SOCIO, 0))),
                       (euro(INGRESOS, 0), "Ingresos de explotación previstos",
                        "%d jornadas de servicio al año" % JORNADAS_PREV),
                       (euro(BENEFICIO), "Beneficio neto previsto",
                        "Después del Impuesto sobre Sociedades"),
                   ])
                   + '\n      <div style="margin-top:34px">\n'
                   + g_necesidad()
                   + '\n      </div>\n      <p class="sin-margen" style="margin-top:22px">'
                     '<a class="boton boton--secundario" href="plan-de-empresa.html#ap10">'
                     'Ver inversión y financiación</a></p>')


def _opiniones():
    return seccion("opiniones", "lisa",
                   cabeza("opiniones", "Opiniones simuladas",
                          "Qué dirían nuestros clientes, si existieran",
                          "Tres de las nueve opiniones del escenario de clase.")
                   + "\n      " + opiniones.aviso()
                   + '\n      <div class="opiniones">%s</div>'
                   % opiniones.tarjetas(opiniones.OPINIONES[:3])
                   + '\n      <p class="sin-margen" style="margin-top:26px">'
                     '<a class="boton boton--secundario" href="casos.html#opiniones">'
                     'Leer las nueve opiniones y los casos de uso</a></p>')


def _preguntas():
    from preguntas_datos import DESTACADAS
    return seccion("dudas", "alterna",
                   cabeza("dudas", "Dudas rápidas",
                          "Cuatro preguntas que nos hacen siempre")
                   + "\n      " + __import__("web").acordeon(DESTACADAS)
                   + '\n      <p class="sin-margen" style="margin-top:24px">'
                     '<a class="boton boton--secundario" href="preguntas.html">'
                     'Ver todas las preguntas frecuentes</a></p>')


def _cierre():
    return seccion("cierre", "noche",
                   '      <div class="cabeza-seccion" style="max-width:720px">\n'
                   '        <h2 id="cierre-t">¿Quieres conocer la propuesta en detalle?</h2>\n'
                   '        <p class="entradilla">Escríbenos a través del formulario de '
                   'demostración y te explicamos el alcance de la Fase 1, las '
                   'modalidades de presupuesto y el plan de empresa completo.</p>\n'
                   '      </div>\n'
                   '      <div class="acciones">'
                   '<a class="boton boton--primario" href="contacto.html">Ir a contacto</a>'
                   '<a class="boton boton--secundario" href="casos.html">Ver casos de uso</a>'
                   '</div>')


def construye():
    cuerpo = "\n".join([portada(), _problema(), _propuesta(), _fases(), _flujo(),
                        _publico(), _numeros(), _opiniones(), _preguntas(), _cierre()])
    return documento(
        "Aero-CLID Archipiélago · Vigilancia térmica y cartografía GIS en Canarias",
        "Proyecto académico de empresa simulada: vigilancia aérea nocturna con "
        "sensores térmicos radiométricos y cartografía GIS para la prevención de "
        "incendios forestales en Canarias.",
        cuerpo, "index.html")
