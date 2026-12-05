# -*- coding: utf-8 -*-
"""Normativa y seguridad."""
from web import (acordeon, cabeza, documento, encabezado, esc, lista, nota,
                 seccion, tabla, tarjeta)

NORMAS = [
    ("RD 517/2024", "Estatal",
     "Regula el uso civil de las aeronaves pilotadas por control remoto en España: "
     "registro de operador, requisitos de los pilotos y régimen de las operaciones.",
     "Obliga a registrarse como operador UAS antes de cualquier vuelo."),
    ("Reglamento de Ejecución (UE) 2019/947", "Europeo",
     "Establece las categorías de operación —Abierta, Específica y Certificada— y "
     "las condiciones de cada una en todo el espacio europeo.",
     "Define la frontera entre lo que se puede volar sin autorización y lo que no."),
    ("PDRA-S01[F] de AESA", "Escenario estándar",
     "Escenario estándar predefinido para la dispersión de productos agrícolas y "
     "forestales, que admite aeronaves de hasta 3 m de dimensión característica.",
     "La plataforma de referencia de la Fase 2 mide 3,085 m: la supera y "
     "exigiría un SORA completo."),
    ("Decreto 17/2026, de 2 de marzo", "Canarias",
     "Protocolo de actuación de aeronaves pilotadas por control remoto en "
     "situaciones de Protección Civil, publicado en el BOC núm. 046 de 9 de marzo "
     "de 2026 e incorporado al PLATECA.",
     "Es la norma que ordena quién manda y cómo se coordina un dron en una "
     "emergencia en Canarias."),
    ("Ley 9/2017", "Contratación pública",
     "Ley de Contratos del Sector Público: regula los pliegos, los contratos "
     "menores y las licitaciones por las que se accede al cliente público.",
     "Condiciona todo el canal B2G, que es el 70 % estimado del mercado objetivo."),
    ("Ley 7/2022", "Residuos",
     "Ley de residuos y suelos contaminados para una economía circular.",
     "Obliga al reciclaje certificado de las baterías de litio con gestores "
     "autorizados en Canarias."),
    ("RGPD", "Protección de datos",
     "Reglamento General de Protección de Datos, junto con la LOPDGDD española.",
     "Rige la captación, el almacenamiento y la custodia de las imágenes aéreas."),
]


def _situacion():
    return seccion("situacion", "lisa",
                   cabeza("situacion", "Punto de partida",
                          "Qué tiene el proyecto y qué no",
                          "Esta página describe el marco que <em>resultaría "
                          "aplicable</em> a una empresa de estas características. No "
                          "describe un cumplimiento acreditado.")
                   + "\n      " + nota(
                       "<p>A fecha de publicación de este sitio, el proyecto "
                       "<strong>no dispone de ninguna autorización de AESA "
                       "obtenida</strong>, ni de registro de operador UAS, ni de "
                       "seguros contratados, ni de certificaciones o premios de "
                       "ningún tipo.</p>", "alarma", "Situación regulatoria real")
                   + '\n      <div class="rejilla rejilla--2">'
                   + tarjeta("Lo que sí hay",
                             "<p>Un estudio del marco normativo aplicable, "
                             "identificación de los trámites necesarios y una "
                             "estimación de su coste —1.500 € de consultoría "
                             "aeronáutica y 1.200 € de seguros— dentro de los "
                             "gastos iniciales del plan.</p>", "libro", "bosque")
                   + tarjeta("Lo que no hay",
                             "<p>Ni habilitaciones, ni pólizas, ni número de "
                             "operador, ni Manual de Operaciones aprobado. Son "
                             "trámites que una empresa real tendría que completar "
                             "<strong>antes</strong> del primer vuelo.</p>",
                             "aviso", "brasa")
                   + "</div>")


def _marco():
    filas = [("<strong>%s</strong>" % esc(n), esc(amb), d) for n, amb, d, _ in NORMAS]
    fichas = []
    for n, amb, desc, porque in NORMAS:
        fichas.append(tarjeta(
            n, '<p><span class="distintivo distintivo--neutro">%s</span></p>'
               "<p>%s</p><p class=\"sin-margen\"><strong>Por qué afecta a este "
               "proyecto:</strong> %s</p>" % (esc(amb), esc(desc), esc(porque)),
            None, "acento"))
    return seccion("marco", "alterna",
                   cabeza("marco", "Marco normativo",
                          "Siete normas que condicionan el proyecto",
                          "De la categoría de operación europea al protocolo canario "
                          "de protección civil, pasando por la contratación pública "
                          "y los residuos.")
                   + '\n      <div class="rejilla rejilla--2">%s</div>' % "".join(fichas)
                   + '\n      <div style="margin-top:34px">\n      '
                   + tabla(["Norma", "Ámbito", "Qué regula"], filas,
                           "Resumen del marco normativo aplicable",
                           "Las referencias describen el marco aplicable, no un "
                           "cumplimiento acreditado.", num_desde=9)
                   + "\n      </div>")


def _cadena_mando():
    return seccion("mando", "lisa",
                   cabeza("mando", "Cadena de mando",
                          "En una emergencia, el dron no decide",
                          "La subordinación operativa no es una cortesía: es la "
                          "condición para entrar en el espacio aéreo de un incendio.")
                   + '\n      <ol class="cronologia" role="list">'
                   + "".join(
                       '<li><h3>%s</h3><p>%s</p></li>' % (esc(t), x) for t, x in [
                           ("Director Técnico de Extinción",
                            "Dirige la intervención desde el Puesto de Mando "
                            "Avanzado. Autoriza o deniega cada vuelo dentro de la "
                            "zona de la emergencia."),
                           ("Coordinación con ENAIRE",
                            "Comprobación y notificación del espacio aéreo antes de "
                            "despegar y durante toda la operación."),
                           ("Piloto al mando",
                            "Responsable del vuelo concreto y de la seguridad de la "
                            "aeronave. Puede abortar en cualquier momento sin "
                            "consultar."),
                           ("Regla de aterrizaje inmediato",
                            "Ante la presencia de cualquier medio aéreo tripulado, "
                            "la aeronave aterriza de inmediato. No se negocia, no se "
                            "espera confirmación."),
                       ])
                   + "</ol>")


def _seguridad():
    return seccion("seguridad", "alterna",
                   cabeza("seguridad", "Procedimientos",
                          "Seguridad operacional y mantenimiento",
                          "Lo que haría falta tener escrito y registrado antes de "
                          "volar por primera vez.")
                   + "\n      " + acordeon([
                       ("Inspecciones pre y post vuelo",
                        "<p>Comprobación obligatoria antes y después de cada vuelo: "
                        "estado de hélices y estructura, carga y temperatura de las "
                        "baterías, firmware, calibración del sensor y espacio "
                        "disponible en el soporte de grabación.</p>"),
                       ("Libro de mantenimiento",
                        "<p>Registro de horas de vuelo, revisiones, sustituciones de "
                        "componentes e incidencias por aeronave. Es lo que permite "
                        "demostrar la trazabilidad del mantenimiento ante una "
                        "inspección o un siniestro.</p>"),
                       ("Procedimientos meteorológicos",
                        "<p>Umbrales escritos de viento, visibilidad, lluvia y "
                        "calima por encima de los cuales no se vuela. Tener el "
                        "umbral escrito evita decidir bajo presión del cliente o de "
                        "la urgencia.</p>"),
                       ("Depósitos de ensayo de la Fase 2",
                        "<p>Control de estanqueidad de los depósitos antes de "
                        "cualquier prueba, incluso con carga inerte. Un vertido en "
                        "ensayo es un vertido.</p>"),
                       ("Baterías de litio",
                        "<p>Almacenamiento en contenedor específico, transporte "
                        "conforme a la normativa y <strong>reciclaje certificado "
                        "con gestores autorizados en Canarias</strong>, conforme a "
                        "la Ley 7/2022.</p>"),
                       ("Prevención de riesgos laborales",
                        "<p>Servicio de prevención ajeno, con evaluación adaptada al "
                        "trabajo en monte: terreno irregular, insolación, trabajo "
                        "nocturno y proximidad a operativos de extinción.</p>"),
                   ]))


def _datos():
    return seccion("datos", "lisa",
                   cabeza("datos", "Protección de datos",
                          "Qué se capta, qué se guarda y durante cuánto tiempo",
                          "Un vuelo de vigilancia sobre interfaz urbano-rural capta "
                          "viviendas y vehículos. Eso tiene consecuencias legales.")
                   + '\n      <div class="rejilla rejilla--3">'
                   + tarjeta("Minimización",
                             "<p>Se capta lo necesario para el servicio contratado: "
                             "altura y resolución suficientes para detectar calor, "
                             "no para identificar personas o matrículas.</p>", "lupa")
                   + tarjeta("Custodia",
                             "<p>Almacenamiento con control de accesos, registro de "
                             "quién consulta cada vuelo y plazos de conservación "
                             "definidos por contrato.</p>", "escudo")
                   + tarjeta("Esta web",
                             "<p>No usa cookies, ni analítica, ni recursos externos. "
                             "El único dato que guarda en el navegador es la "
                             "preferencia de tema claro u oscuro.</p>", "sobre")
                   + "</div>")


def construye():
    cuerpo = "\n".join([
        encabezado("Normativa y seguridad",
                   "El marco aeronáutico europeo y español, el protocolo canario de "
                   "protección civil y los procedimientos de seguridad que "
                   "resultarían aplicables a una empresa de estas características.",
                   [("index.html", "Inicio"), (None, "Normativa y seguridad")]),
        _situacion(), _marco(), _cadena_mando(), _seguridad(), _datos()])
    return documento(
        "Normativa y seguridad · Aero-CLID Archipiélago",
        "Marco normativo aplicable a un operador UAS en Canarias: RD 517/2024, "
        "Reglamento (UE) 2019/947, PDRA-S01[F], Decreto 17/2026, Ley 9/2017, "
        "Ley 7/2022 y RGPD.",
        cuerpo, "")
