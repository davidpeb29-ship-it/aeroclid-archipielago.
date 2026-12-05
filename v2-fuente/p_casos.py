# -*- coding: utf-8 -*-
"""Casos de uso y opiniones simuladas."""
import opiniones
from graficos import g_jornadas
from web import (cabeza, documento, encabezado, esc, icono, lista, nota,
                 seccion)

CASOS = [
    {
        "id": "caso-calima", "ic": "reloj",
        "etiqueta": "Vigilancia preventiva",
        "titulo": "Noche de alerta por calima en la interfaz urbano-rural",
        "situacion": "Aviso de riesgo alto, temperatura por encima de lo normal y "
                     "viento del Este. El monte linda con un grupo de viviendas "
                     "dispersas y no hay medios aéreos tripulados operativos.",
        "vuelo": ["Dos pasadas programadas entre la una y las cuatro de la madrugada.",
                  "Ruta fija, repetible en noches sucesivas para poder comparar.",
                  "Sensor radiométrico con umbral de aviso configurado."],
        "entrega": ["Coordenadas y temperatura de cada anomalía detectada, en el momento.",
                    "Parte de vuelo con las incidencias de la noche."],
        "decide": "Si enviar o no una patrulla terrestre a un punto concreto, en "
                  "lugar de recorrer toda la zona a ciegas.",
    },
    {
        "id": "caso-reten", "ic": "termico",
        "etiqueta": "Inspección térmica",
        "titulo": "Repaso térmico antes de retirar el retén",
        "situacion": "Un incendio se da por controlado. Queda la duda de los "
                     "rescoldos bajo la pinocha, que no se ven ni con linterna y "
                     "que pueden reactivar el fuego con el primer viento.",
        "vuelo": ["Rejilla sobre el perímetro quemado y una franja exterior de margen.",
                  "Vuelo bajo y lento, con solape alto entre pasadas.",
                  "Repetición a las pocas horas si aparecen puntos activos."],
        "entrega": ["Mapa térmico del perímetro con los puntos por encima del umbral.",
                    "Lista de coordenadas ordenada por temperatura."],
        "decide": "Cuándo se puede retirar el retén y dónde hay que remover y "
                  "refrescar antes de hacerlo.",
    },
    {
        "id": "caso-faja", "ic": "rayo",
        "etiqueta": "Fajas de seguridad",
        "titulo": "Faja de seguridad de una línea de media tensión",
        "situacion": "La compañía tiene que acreditar el estado de limpieza bajo "
                     "varios kilómetros de línea que cruzan monte en ladera. A pie "
                     "son semanas de trabajo y el resultado es una estimación.",
        "vuelo": ["Recorrido lineal siguiendo el trazado del tendido.",
                  "Captura térmica y visible en la misma pasada.",
                  "Marcado de los vanos con vegetación en contacto o próxima."],
        "entrega": ["Informe tramo a tramo con fotografía georreferenciada.",
                    "Clasificación por prioridad de intervención.",
                    "Capa vectorial para cargar en el sistema de la compañía."],
        "decide": "A qué vanos se manda la cuadrilla de desbroce primero, con un "
                  "documento que justifica la decisión.",
    },
    {
        "id": "caso-resort", "ic": "escudo",
        "etiqueta": "Autoprotección",
        "titulo": "Perímetro de autoprotección de un complejo en interfaz forestal",
        "situacion": "Un establecimiento turístico rodeado de pinar debe mantener un "
                     "plan de autoprotección actualizado y necesita documentar el "
                     "estado real de su perímetro, no describirlo.",
        "vuelo": ["Vuelo perimetral con una franja de anchura acordada.",
                  "Una campaña antes de la temporada de riesgo y otra al cierre."],
        "entrega": ["Ortomosaico del perímetro con la cobertura vegetal clasificada.",
                    "Informe anual comparativo entre las dos campañas."],
        "decide": "Qué zonas del perímetro hay que desbrozar y qué se puede "
                  "presentar como evidencia ante la administración.",
    },
    {
        "id": "caso-peritaje", "ic": "lupa",
        "etiqueta": "Peritaje",
        "titulo": "Superficie quemada para un expediente de siniestro",
        "situacion": "Después de un incendio hay que delimitar con exactitud la "
                     "superficie afectada. Cada semana de retraso complica la "
                     "medición: la vegetación se mueve y el límite se difumina.",
        "vuelo": ["Vuelo en las primeras 48 horas, con autorización del PMA.",
                  "Cobertura completa del perímetro afectado."],
        "entrega": ["Ortomosaico con el perímetro quemado delimitado.",
                    "Cálculo de superficie por parcela afectada.",
                    "Informe con la metodología y el margen de error declarado."],
        "decide": "La superficie que entra en el expediente, con una medición "
                  "trazable en lugar de una estimación de campo.",
    },
    {
        "id": "caso-finca", "ic": "mapa",
        "etiqueta": "Cartografía GIS",
        "titulo": "Inventario de una finca de medianías",
        "situacion": "Un propietario de monte en ladera no sabe con exactitud cuánta "
                     "superficie tiene limpia. Lo necesita para el seguro y para "
                     "justificar una ayuda.",
        "vuelo": ["Vuelo único de cobertura completa de la finca.",
                  "Captura visible para el mapa base y térmica para el estado de la masa."],
        "entrega": ["Ortomosaico de la finca con las lindes marcadas.",
                    "Cuadro de superficies por tipo de cubierta."],
        "decide": "Qué superficie declarar y en qué orden acometer la limpieza con "
                  "el presupuesto disponible.",
    },
]


def _aviso_casos():
    return nota(
        "<p>Los seis casos que siguen son <strong>escenarios de ejemplo</strong> "
        "construidos para el trabajo de clase. Describen cómo se usaría cada "
        "servicio, no trabajos realizados: la empresa no existe y no ha hecho "
        "ningún vuelo. Ninguno se refiere a un cliente, una entidad o un incendio "
        "concreto.</p>", "aviso", "Antes de seguir leyendo")


def _casos():
    fichas = []
    for c in CASOS:
        fichas.append("""<article class="tarjeta tarjeta--acento" id="{id}">
          <div class="tarjeta__icono">{ic}</div>
          <p><span class="distintivo distintivo--info">{et}</span></p>
          <h3>{titulo}</h3>
          <h4>La situación</h4>
          <p>{sit}</p>
          <h4>Qué se vuela</h4>
          {vuelo}
          <h4>Qué se entrega</h4>
          {entrega}
          <p class="sin-margen" style="margin-top:14px"><strong>Qué se decide con
             eso:</strong> {decide}</p>
        </article>""".format(id=c["id"], ic=icono(c["ic"]), et=esc(c["etiqueta"]),
                             titulo=esc(c["titulo"]), sit=esc(c["situacion"]),
                             vuelo=lista(c["vuelo"], "lista-simple"),
                             entrega=lista(c["entrega"]), decide=esc(c["decide"])))
    return seccion("casos", "lisa",
                   cabeza("casos", "Casos de uso",
                          "Seis escenarios, de la noche de alerta al expediente",
                          "Cada caso enlaza una situación concreta con el servicio "
                          "que la resolvería y con la decisión que permite tomar.")
                   + "\n      " + _aviso_casos()
                   + '\n      <div class="rejilla rejilla--2">%s</div>' % "".join(fichas))


def _temporada():
    return seccion("temporada", "alterna",
                   cabeza("temporada", "Cuándo hace falta",
                          "La actividad no se reparte por igual durante el año",
                          "La previsión del plan concentra la mayor parte de las "
                          "jornadas en la campaña forestal, que es cuando el riesgo "
                          "es mayor en Canarias.")
                   + "\n" + g_jornadas())


def _opiniones():
    return seccion("opiniones", "lisa",
                   cabeza("opiniones", "Opiniones simuladas",
                          "Nueve voces que no existen, sobre problemas que sí",
                          "El objetivo de estas fichas no es presumir de clientes: "
                          "es poner en palabras el problema que cada servicio "
                          "resolvería, visto desde quien lo tiene.")
                   + "\n      " + opiniones.aviso()
                   + '\n      <div class="opiniones">%s</div>'
                   % opiniones.tarjetas(opiniones.OPINIONES))


def _cierre():
    return seccion("cierre", "noche",
                   '      <div class="cabeza-seccion" style="max-width:720px">\n'
                   '        <h2 id="cierre-t">¿Tu caso se parece a alguno de estos?</h2>\n'
                   '        <p class="entradilla">Cuéntanos la superficie, el tipo de '
                   'terreno y la ventana horaria y preparamos una propuesta de alcance.</p>\n'
                   '      </div>\n      <div class="acciones">'
                   '<a class="boton boton--primario" href="contacto.html">Ir a contacto</a>'
                   '<a class="boton boton--secundario" href="servicios.html">Ver los servicios</a>'
                   '</div>')


def construye():
    cuerpo = "\n".join([
        encabezado("Casos de uso y opiniones simuladas",
                   "Seis escenarios de ejemplo y nueve opiniones simuladas que "
                   "explican, desde el punto de vista de quien tiene el problema, "
                   "para qué serviría cada servicio.",
                   [("index.html", "Inicio"), (None, "Casos de uso")]),
        _casos(), _temporada(), _opiniones(), _cierre()])
    return documento(
        "Casos de uso y opiniones simuladas · Aero-CLID Archipiélago",
        "Seis escenarios de ejemplo de vigilancia térmica y cartografía GIS, y "
        "nueve opiniones simuladas de perfiles ficticios creadas para un proyecto "
        "académico.",
        cuerpo, "casos.html")
