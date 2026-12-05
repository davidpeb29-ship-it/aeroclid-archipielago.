# -*- coding: utf-8 -*-
"""Página de tecnología y flota."""
from datos import FLOTA
from web import (acordeon, cabeza, cifras, documento, encabezado, esc, lista,
                 nota, pasos, seccion, tabla, tarjeta)


def _porque():
    return seccion("porque", "lisa",
                   cabeza("porque", "El sensor",
                          "Radiométrico no es lo mismo que térmico",
                          "Es la distinción técnica que sostiene toda la propuesta "
                          "de valor, así que conviene explicarla sin rodeos.")
                   + '\n      <div class="rejilla rejilla--2">'
                   + tarjeta("Cámara térmica convencional",
                             "<p>Da <strong>contraste</strong>: señala qué está más "
                             "caliente que su entorno. Sirve para orientarse, pero "
                             "no permite fijar un umbral ni comparar dos vuelos de "
                             "días distintos, porque el valor depende de la escena.</p>",
                             "lupa", "neutro")
                   + tarjeta("Sensor térmico radiométrico",
                             "<p>Da <strong>temperatura medida</strong> en cada "
                             "píxel. Con eso se pueden definir avisos automáticos "
                             "por encima de un umbral, comparar la misma parcela "
                             "entre dos fechas y documentar la evolución de un "
                             "rescoldo.</p>", "termico", "acento")
                   + "</div>\n      "
                   + cifras([
                       ("1280 × 1024", "Resolución del sensor principal",
                        "DJI Matrice 5T, dato del fabricante"),
                       ("59 min", "Autonomía máxima de vuelo",
                        "Dato del fabricante, sin carga añadida"),
                       ("IP55", "Protección ambiental",
                        "Polvo y agua proyectada"),
                       ("640 × 512", "Resolución de las unidades de apoyo",
                        "DJI Matrice 4T y 30T"),
                   ]))


def _flota():
    tarjetas = []
    for eq in FLOTA:
        dist = ('<p><span class="distintivo distintivo--%s">%s</span></p>'
                % ({"fase1": "fase1", "fase2": "fase2", "neutro": "neutro"}[eq["clase"]],
                   esc(eq["fase"])))
        cuerpo = (dist + "<p><strong>%s</strong></p>" % esc(eq["papel"])
                  + lista(eq["datos"], "lista-simple"))
        tarjetas.append('<div class="tarjeta tarjeta--%s"><h3>%s</h3>%s</div>'
                        % ({"fase1": "bosque", "fase2": "brasa", "neutro": "acento"}[eq["clase"]],
                           esc(eq["modelo"]), cuerpo))
    filas = [(esc(e["fase"]), esc(e["modelo"]), e["resumen"]) for e in FLOTA]
    return seccion("flota", "alterna",
                   cabeza("flota", "Flota prevista",
                          "Plataformas en alquiler o <i lang=\"en\">renting</i>",
                          "Ninguna plataforma se adquiere en propiedad: el modelo de "
                          "alquiler por servicio reduce la inversión y evita la "
                          "obsolescencia tecnológica.", crudo=True)
                   + '\n      <div class="rejilla rejilla--2">%s</div>' % "".join(tarjetas)
                   + '\n      <div style="margin-top:34px">\n      '
                   + tabla(["Fase", "Plataforma", "Datos técnicos"], filas,
                           "Flota prevista en alquiler o renting",
                           "Datos técnicos según la documentación de los fabricantes. "
                           "Las marcas citadas son propiedad de sus titulares y "
                           "<strong>no existe vinculación comercial</strong> con ellas.",
                           num_desde=9)
                   + "\n      </div>")


def _cadena():
    return seccion("cadena", "lisa",
                   cabeza("cadena", "Del sensor al mapa",
                          "La cadena del dato, paso a paso",
                          "Lo que distingue a un servicio de análisis de un servicio "
                          "de grabación es lo que ocurre después de aterrizar.")
                   + "\n      " + pasos(nivel=3, items=[
                       ("Captura",
                        "Vuelo con rejilla planificada y solape suficiente entre "
                        "pasadas para que la fotogrametría cierre."),
                       ("Calibración",
                        "Corrección radiométrica con la temperatura ambiente y la "
                        "emisividad del material, para que los grados signifiquen algo."),
                       ("Fotogrametría",
                        "Alineación de las capturas y generación del ortomosaico "
                        "térmico georreferenciado."),
                       ("Análisis",
                        "Detección de los puntos por encima del umbral, extracción "
                        "de coordenadas y cálculo de superficies."),
                       ("Entrega",
                        "Capas listas para un sistema de información geográfica, "
                        "más un informe en PDF con las conclusiones."),
                       ("Custodia",
                        "Archivo del material original con control de accesos y "
                        "plazo de conservación definido, conforme al RGPD."),
                   ], fila=True)
                   + "\n      " + nota(
                       "<p>El paso de <strong>calibración</strong> es el que más se "
                       "olvida al comparar presupuestos: sin él, un mapa térmico es "
                       "una imagen bonita con números que no se pueden usar como "
                       "umbral.</p>", None, "Dónde está la dificultad"))


def _limitaciones():
    return seccion("limitaciones", "alterna",
                   cabeza("limitaciones", "Condiciones reales",
                          "Cuándo la tecnología no da lo que promete",
                          "Las condiciones de Canarias imponen límites concretos. "
                          "Conocerlos forma parte del servicio.")
                   + "\n      " + acordeon([
                       ("Viento en cumbre",
                        "<p>Por encima de cierto umbral de viento la plataforma "
                        "pierde estabilidad y el solape entre pasadas se rompe, así "
                        "que la fotogrametría no cierra. Es una causa habitual de "
                        "aplazamiento en las medianías altas y en la corona "
                        "forestal.</p>"),
                       ("Calima",
                        "<p>La calima reduce la visibilidad y añade partículas en "
                        "suspensión que alteran la medida radiométrica. El vuelo "
                        "puede hacerse, pero el margen de error del dato crece y hay "
                        "que declararlo en el informe.</p>"),
                       ("Vegetación muy densa",
                        "<p>Bajo una cubierta cerrada de laurisilva, parte del calor "
                        "queda oculto. La detección funciona mejor en pinar, matorral "
                        "y zonas de interfaz que bajo monteverde cerrado.</p>"),
                       ("Lluvia y humedad alta",
                        "<p>El agua enfría la superficie y aplana el contraste "
                        "térmico. Con lluvia activa, la inspección pierde casi todo "
                        "su valor y lo honesto es reprogramarla.</p>"),
                       ("Restricciones de espacio aéreo",
                        "<p>Las zonas de control de aeropuerto y los espacios "
                        "protegidos imponen condiciones o impiden el vuelo. Cada "
                        "operación se comprueba en ENAIRE Drones antes de "
                        "comprometer una fecha.</p>"),
                   ]))


def _software():
    return seccion("software", "lisa",
                   cabeza("software", "Herramientas",
                          "Qué hay en la parte de tierra",
                          "La inversión inicial en software y equipos informáticos "
                          "del plan de empresa suma 3.200 € de los 4.000 € "
                          "de inversiones iniciales.")
                   + '\n      <div class="rejilla rejilla--3">'
                   + tarjeta("Planificación de vuelo", "<p>Preparación de rutas, "
                             "comprobación de la zona en ENAIRE Drones y registro "
                             "del parte de vuelo.</p>", "brujula")
                   + tarjeta("Fotogrametría y GIS", "<p>Alineación de capturas, "
                             "ortomosaico térmico y edición de capas vectoriales "
                             "para la entrega.</p>", "capas")
                   + tarjeta("Custodia y trazabilidad", "<p>Archivo del material con "
                             "control de accesos, libro de mantenimiento de la flota "
                             "y registro de incidencias.</p>", "libro")
                   + "</div>")


def construye():
    cuerpo = "\n".join([
        encabezado("Tecnología y flota",
                   "Qué sensor se usa, por qué importa que sea radiométrico y qué "
                   "le ocurre al dato entre el vuelo y el mapa entregado.",
                   [("index.html", "Inicio"), (None, "Tecnología y flota")]),
        _porque(), _flota(), _cadena(), _limitaciones(), _software()])
    return documento(
        "Tecnología y flota · Aero-CLID Archipiélago",
        "Sensores térmicos radiométricos, flota prevista en alquiler o renting, "
        "cadena de procesado del dato y límites reales de la tecnología en Canarias.",
        cuerpo, "tecnologia.html")
