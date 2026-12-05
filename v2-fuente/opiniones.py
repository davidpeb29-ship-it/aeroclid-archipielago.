# -*- coding: utf-8 -*-
"""Opiniones simuladas.

No son reseñas reales: la empresa no existe y no ha prestado ningún servicio.
Las personas que firman son perfiles inventados para el ejercicio de clase y
no se atribuye ninguna opinión a ninguna entidad real. Cada ficha lo dice de
forma visible, y el aviso que las precede también.
"""
from web import esc, icono

# (sigla, nombre, perfil, servicio, texto)
OPINIONES = [
    ("NB", "Nayra B.", "Técnica de medio natural · perfil ficticio",
     "Vigilancia aérea preventiva",
     "Lo que cambia no es ver el monte desde arriba, que eso ya lo hacíamos. "
     "Lo que cambia es recibir a las tres de la mañana una lista de coordenadas "
     "con la temperatura de cada punto, en vez de un vídeo que alguien tiene que "
     "mirar entero al día siguiente."),
    ("HS", "Héctor S.", "Jefe de parque de bomberos · perfil ficticio",
     "Inspección térmica de puntos calientes",
     "En la fase de reactivación es donde más me serviría. Después de dar un "
     "incendio por controlado te quedan rescoldos bajo la pinocha que no ves ni "
     "con linterna. Tener el mapa térmico de la zona quemada antes de retirar el "
     "retén me quitaría muchas noches de duda."),
    ("MD", "Marta D.", "Responsable de mantenimiento de líneas eléctricas · perfil ficticio",
     "Verificación de fajas de seguridad",
     "Nosotros recorremos las fajas a pie y tardamos semanas. Un informe con el "
     "estado de la vegetación tramo a tramo, con fotos georreferenciadas, nos "
     "permitiría priorizar las cuadrillas donde de verdad hace falta."),
    ("FA", "Fernando A.", "Propietario de una finca de medianías · perfil ficticio",
     "Cartografía GIS de masas forestales",
     "Tengo monte en ladera y nunca he sabido con exactitud cuánta superficie "
     "está limpia y cuánta no. El ortomosaico me sirve para hablar con el seguro "
     "y para justificar las ayudas con un documento, no con una estimación."),
    ("CN", "Carla N.", "Dirección de un complejo turístico en interfaz forestal · perfil ficticio",
     "Perímetro de autoprotección",
     "Para nosotros el valor es el informe anual. Nos piden un plan de "
     "autoprotección y hasta ahora lo rellenábamos con descripciones. Poder "
     "adjuntar un mapa del perímetro con el estado real de la vegetación nos "
     "cambia la conversación con la administración."),
    ("IH", "Ignacio H.", "Peritaje de siniestros agrarios · perfil ficticio",
     "Peritaje posterior al incendio",
     "Lo que necesito es la superficie afectada y el límite exacto del perímetro "
     "quemado el día después, no tres semanas más tarde. Si el vuelo se hace en "
     "las primeras 48 horas, el expediente se resuelve en la mitad de tiempo."),
    ("YP", "Yurena P.", "Coordinación de voluntariado ambiental · perfil ficticio",
     "Apoyo a brigadas y voluntariado",
     "Me preocupa la seguridad de la gente que entra a pie. Saber dónde están los "
     "puntos calientes antes de mandar a nadie a desbrozar no es un lujo, es "
     "prevención de riesgos."),
    ("AM", "Alberto M.", "Servicios técnicos de un ayuntamiento forestal · perfil ficticio",
     "Interfaz urbano-rural",
     "La parte que más me interesa es la de la interfaz: las casas que tocan el "
     "monte. Un recorrido térmico en las noches de alerta por calima nos daría "
     "argumentos para mover recursos antes de que salte el aviso."),
    ("SQ", "Saray Q.", "Ingeniería de un contratista ambiental · perfil ficticio",
     "Modelo B2B2G",
     "A nosotros nos encaja como subcontrata técnica. Nos presentamos a pliegos "
     "donde se pide cartografía térmica y no tenemos ni el equipo ni la "
     "habilitación; subcontratar esa parte concreta sería lo razonable."),
]


def aviso():
    return """<div class="aviso-simulado">
        %s
        <p><strong>Todas las opiniones de esta página son simuladas.</strong>
           Aero-CLID Archipiélago es una empresa que no existe y que no ha
           prestado ningún servicio, así que no puede tener clientes ni reseñas.
           Las personas que firman son <strong>perfiles inventados</strong> para
           el ejercicio de clase y no representan a ninguna persona ni entidad
           real. Sirven para mostrar <em>qué problema resolvería</em> cada
           servicio, no para acreditar nada.</p>
      </div>""" % icono("aviso")


def tarjetas(items):
    salida = []
    for sigla, nombre, perfil, servicio, texto in items:
        salida.append("""<article class="opinion">
          <p class="opinion__etiqueta">Opinión simulada</p>
          <p class="opinion__marca" aria-hidden="true">&ldquo;</p>
          <blockquote><p>{texto}</p></blockquote>
          <div class="opinion__pie">
            <p class="opinion__sigla" aria-hidden="true">{sigla}</p>
            <p class="opinion__quien"><b>{nombre}</b><span>{perfil}</span>
               <span>Sobre: {servicio}</span></p>
          </div>
        </article>""".format(texto=esc(texto), sigla=esc(sigla), nombre=esc(nombre),
                             perfil=esc(perfil), servicio=esc(servicio)))
    return "".join(salida)
