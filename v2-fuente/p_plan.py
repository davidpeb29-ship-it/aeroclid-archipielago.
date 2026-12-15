# -*- coding: utf-8 -*-
"""Plan de empresa: los doce apartados."""
from datos import (APORTACION_SOCIO, BAI, BALANCE_ACTIVO, BALANCE_PASIVO,
                   BENEFICIO, C_ALQUILERES, C_AMORTIZA, C_PERSONAL, C_SERVICIOS,
                   CAPITAL_SOCIAL, D, EBIT, FIJOS_ANUALES, FONDO_MANIOBRA,
                   GASTOS_DETALLE, GASTOS_INICIALES, IMPUESTO, INGRESOS,
                   INTERESES, INVERSIONES, INVERSIONES_DETALLE, JORNADAS_PREV,
                   MESES, NECESIDAD_TOTAL, ODS, PRECIO_JORNADA, PRESTAMO,
                   SALDO_INICIAL, SOCIOS, TIPO_INTERES, TIPO_IS,
                   VARIABLE_JORNADA, euro, num, tesoreria)
from graficos import (g_cascada, g_financiacion, g_flujo, g_necesidad,
                      g_posicionamiento, g_tesoreria, g_umbral)
from web import (acordeon, cabeza, cifras, documento, encabezado, esc, icono,
                 lista, nota, pasos, rellena, tabla, tarjeta)

APARTADOS = [
    ("ap1", "Idea de negocio"),
    ("ap2", "Promotores y organigrama"),
    ("ap3", "Nombre, logotipo y eslogan"),
    ("ap4", "Estudio de mercado"),
    ("ap5", "DAFO y CAME"),
    ("ap6", "Cultura empresarial"),
    ("ap7", "RSC y Agenda 2030"),
    ("ap8", "Marketing"),
    ("ap9", "Forma jurídica"),
    ("ap10", "Inversión y financiación"),
    ("ap11", "Análisis contable"),
    ("ap12", "Desarrollo técnico y normativa"),
]


def _indice():
    li = "".join('<li><a href="#%s">%s</a></li>' % (i, esc(t)) for i, t in APARTADOS)
    return """      <nav class="indice" aria-labelledby="indice-t">
        <h2 id="indice-t">Los 12 apartados</h2>
        <ol role="list">%s</ol>
        <p style="margin:16px 0 0"><button type="button" class="boton boton--secundario boton--pequeno boton--bloque"
           onclick="window.print()">Imprimir o guardar en PDF</button></p>
      </nav>""" % li


def _ap(id_, numero, titulo, interior):
    return """      <section class="apartado" id="{id}" aria-labelledby="{id}-t">
        <header class="apartado__cabeza">
          <p class="apartado__num" aria-hidden="true">{n}</p>
          <h2 id="{id}-t">{t}</h2>
        </header>
{cuerpo}
      </section>""".format(id=id_, n=numero, t=esc(titulo), cuerpo=interior)


# ---------------------------------------------------------------------------
def ap1():
    validacion = [
        ("Útil", "Responde a una necesidad real de prevención de incendios "
                 "forestales en Canarias."),
        ("Innovadora", "Radiometría térmica nocturna procesada en GIS, con una "
                       "hoja de ruta de I+D."),
        ("Hueco de mercado", "La franja nocturna, el terreno abrupto y los nichos "
                             "B2B desatendidos."),
        ("Rentabilidad", "Beneficio neto previsto de %s en el año 1." % euro(BENEFICIO)),
        ("Dificultad media-alta", "Trámites de AESA y contratación pública, "
                                  "mitigados por el modelo en dos fases."),
        ("Conocimientos", "Formación en emergencias y perfiles en finanzas, GIS, "
                          "operaciones y sostenibilidad."),
        ("Escasa competencia", "Muy poca competencia privada especializada en "
                               "análisis térmico forestal procesado."),
        ("Inversión reducida", "Modelo de <i lang=\"en\">renting</i>: %s de capital "
                               "y %s de necesidad total."
                               % (euro(CAPITAL_SOCIAL, 0), euro(NECESIDAD_TOTAL, 0))),
        ("Legislación compleja", "RD 517/2024, Reglamento (UE) 2019/947, Ley 9/2017, "
                                 "Ley 7/2022, RGPD y Decreto 17/2026."),
    ]
    li = "".join('<li class="paso"><p class="paso__num" aria-hidden="true">%d</p>'
                 '<h4>%s</h4><p>%s</p></li>' % (i + 1, esc(t), x)
                 for i, (t, x) in enumerate(validacion))
    return _ap("ap1", 1, "Idea de negocio", rellena("""
        <h3>Origen y evolución hacia el modelo <i lang="en">Lean Start-up</i></h3>
        <p>El planteamiento inicial del proyecto era la <strong>intervención nocturna
           con drones y cargas biodegradables</strong> para sofocar conatos en
           terrenos abruptos de difícil acceso. Al contrastar esa idea con la
           inversión necesaria y con la normativa aeronáutica, el equipo la
           reestructuró como un modelo <i lang="en">Lean Start-up</i> dividido en dos
           fases, de manera que la empresa sea viable desde el primer día.</p>
        <div class="rejilla rejilla--2">
          <div class="tarjeta tarjeta--bosque">
            <p><span class="distintivo distintivo--fase1">Fase 1 · Servicio comercial</span></p>
            <h4>Vigilancia, inspección térmica y cartografía GIS</h4>
            <p class="sin-margen">Vigilancia aérea preventiva, inspección térmica
               radiométrica de puntos calientes, cartografía GIS de masas forestales
               e infraestructuras críticas y verificación de fajas de seguridad en
               tendidos eléctricos. Viable en lo legal y en lo económico desde el
               arranque.</p>
          </div>
          <div class="tarjeta tarjeta--brasa">
            <p><span class="distintivo distintivo--fase2">Fase 2 · En investigación</span></p>
            <h4>I+D experimental de cargas biodegradables</h4>
            <p><strong>No es un servicio contratable. No existe ningún acuerdo ni
               convenio firmado</strong> con la Universidad de La Laguna, el CSIC ni
               ningún otro organismo.</p>
            <p class="sin-margen">Estudio de drones de carga pesada para aplicar
               extintores biodegradables (como hidrogeles) en conatos de difícil
               acceso.</p>
          </div>
        </div>

        <h3>Público objetivo</h3>
        <p>Las entidades citadas son <strong>público objetivo y clientes
           potenciales</strong>; no son clientes ni colaboradores.</p>
        <div class="rejilla rejilla--2">
          <div class="tarjeta">
            <p><span class="distintivo distintivo--info">B2G · 70 % estimado</span></p>
            <h4>Sector público</h4>
            [[b2g]]
          </div>
          <div class="tarjeta">
            <p><span class="distintivo distintivo--neutro">B2B · 30 % estimado</span></p>
            <h4>Sector privado</h4>
            <p class="sin-margen">Energéticas, montes privados y entidades de
               custodia del territorio, turismo en interfaz forestal, contratistas
               ambientales (modelo B2B2G) y compañías aseguradoras. El detalle por
               nichos figura en el <a href="#ap4">apartado 4</a>.</p>
          </div>
        </div>
        [[nota]]

        <h3>Competencia</h3>
        <div class="rejilla rejilla--2">
          <div class="tarjeta tarjeta--neutro">
            <h4>Flotas públicas</h4>
            <p class="sin-margen">14 drones en el Cabildo de Tenerife y 23 en el
               Gobierno de Canarias (GES y EIRIF), según el plan. No compiten por
               precio: son recursos propios de la administración.</p>
          </div>
          <div class="tarjeta tarjeta--neutro">
            <h4>Operadores privados</h4>
            <p class="sin-margen">Existen operadores privados en Canarias orientados
               sobre todo a audiovisual, topografía e inspección convencional, con
               muy poca especialización en radiometría térmica forestal procesada
               en GIS.</p>
          </div>
        </div>

        <h3>Validación de la idea: los nueve indicadores de la guía del módulo</h3>
        <ol class="pasos pasos--fila" role="list">[[val]]</ol>
""", **{
        "b2g": lista([
            "Cabildo de Tenerife: Medio Natural, operativo BRIFOR y Seguridad y "
            "Emergencias.",
            "Gobierno de Canarias: Dirección General de Emergencias, CECOES 112 y "
            "equipos EIRIF.",
            "Consorcio de Bomberos de Tenerife.",
            "Ayuntamientos con masa forestal.",
        ], "lista-flecha"),
        "nota": nota("<p>Los porcentajes del 70 % y el 30 % son "
                     "<strong>estimaciones propias del plan de empresa</strong>.</p>",
                     "neutra", "Nota académica"),
        "val": li,
    }))


def ap2():
    socios = "".join(
        '<div class="tarjeta tarjeta--acento"><h4>%s</h4><p class="sin-margen">%s</p></div>'
        % (esc(n), esc(a)) for n, a in [
            ("Lidia Luque López", "Comercial, Financiera y Alianzas."),
            ("Cristóbal Rubes Gómez", "Operaciones de Vuelo y Seguridad (UAS Ops)."),
            ("Irene Padrón Ribera", "Sostenibilidad Ambiental y Control de Insumos."),
            ("David Pérez Brito", "Tecnología y Procesamiento Geoespacial."),
        ])
    return _ap("ap2", 2, "Promotores y organigrama", rellena("""
        <p>La sociedad la integran <strong>cuatro socios fundadores con idéntica
           participación</strong>: el 25 % del capital y [[apor]] aportados por
           cada uno, [[cap]] en total.</p>
        <h3>Los cuatro socios fundadores</h3>
        <div class="rejilla rejilla--4">[[socios]]</div>
        <p>El detalle de funciones, el organigrama completo en cuatro niveles y la
           matriz de polivalencia están en la página de
           <a href="equipo.html">Equipo</a>.</p>

        <h3>Situación laboral y financiación pública prevista</h3>
        <p>Dos de los socios están en situación de desempleo e inscritos como
           demandantes de empleo. El plan contempla aprovechar esa circunstancia por
           dos vías públicas:</p>
        [[vias]]
        [[nota]]
        <p class="sin-margen"><a class="boton boton--secundario" href="equipo.html">Ver la página de Equipo</a></p>
""", **{
        "apor": euro(APORTACION_SOCIO, 0), "cap": euro(CAPITAL_SOCIAL, 0),
        "socios": socios,
        "vias": lista([
            "<strong>Capitalización de la prestación por desempleo</strong> (Pago "
            "Único del SEPE): cobro acumulado de la prestación pendiente para "
            "financiar la aportación de capital social y cubrir gastos iniciales o "
            "cuotas del RETA.",
            "<strong>Subvenciones del Servicio Canario de Empleo</strong>: ayudas "
            "autonómicas al establecimiento de trabajadores autónomos o socios "
            "trabajadores.",
        ], "lista-numerada"),
        "nota": nota("<p>Ambas vías están <strong>previstas, no concedidas</strong>. "
                     "Por privacidad, el plan no identifica a qué socios corresponde "
                     "esta situación.</p>", "aviso"),
    }))


def ap3():
    colores = [
        ("Azul noche", "#0B2545", "Operatividad nocturna y marina"),
        ("Azul océano", "#133C68", "Seguridad y confianza institucional"),
        ("Azul tecnológico", "#1769AA", "Precisión aeronáutica y normativa"),
        ("Cian", "#38BDF8", "Haz de escaneo térmico"),
        ("Verde forestal", "#1B7A43", "Corona forestal y conservación"),
        ("Verde vivo", "#7AB929", "Sostenibilidad y ODS"),
        ("Gris grafito", "#1F2937", "Sobriedad técnica"),
        ("Blanco", "#FFFFFF", "Legibilidad en informes"),
    ]
    muestras = "".join(
        '<li class="muestra"><span class="muestra__color" style="background:%s"></span>'
        '<span class="muestra__texto"><b>%s</b><code>%s</code><span>%s</span></span></li>'
        % (hx, esc(n), hx, esc(uso)) for n, hx, uso in colores)
    return _ap("ap3", 3, "Nombre, logotipo y eslogan", rellena("""
        <div class="rejilla rejilla--2">
          <div>
            <h3>Denominación y nombre comercial</h3>
            [[denom]]
            <h3>Significado del nombre</h3>
            [[signif]]
            <p>La urgencia que da sentido al nombre: los cambios en las masas de aire
               cálido de los vientos del Este desplazan al alisio, vital para la
               <strong>laurisilva</strong>, bosque de la era terciaria que sobrevive
               en la Macaronesia. El nombre simboliza <strong>unión, anticipación y
               resiliencia</strong>.</p>
          </div>
          <div class="tarjeta">
            <h3>Logotipo corporativo</h3>
            <img src="assets/img/logo-640.png" width="640" height="458" loading="lazy"
                 alt="Logotipo de Aero-CLID Archipiélago en plano cenital"
                 style="width:100%;height:auto;border-radius:var(--r-s);background:#fff">
            <p style="margin-top:16px">Dron con cámara y sensores en plano cenital,
               haz celeste sobre Tenerife con un árbol autóctono (pino canario y
               laurisilva), el resto del archipiélago, óvalo dinámico, tipografía
               robusta y ondas oceánicas. Versátil para vallas, vehículos, tarjetas,
               uniformes, documentos, web y reproducción monocroma.</p>
            <p class="sin-margen" style="font-size:.88rem;color:var(--tinta-3)">
               Creado con herramientas de inteligencia artificial para este proyecto
               académico.</p>
          </div>
        </div>

        <h3>Eslogan</h3>
        <div class="nota">
          <p class="nota__titulo">El eslogan</p>
          <p style="font-family:var(--fuente-titulo);font-size:1.35rem;font-style:italic;margin-bottom:.6em">
             «Más vale Aero-CLID volando que bosque quemando»</p>
          <p class="sin-margen">Adapta el refrán «Más vale pájaro en mano que ciento
             volando» y aprovecha la <strong>memoria colectiva</strong>.</p>
        </div>
        [[eslogan]]

        <h3>Paleta cromática corporativa</h3>
        <ul class="muestras" role="list">[[muestras]]</ul>
        [[notacolor]]
""", **{
        "denom": lista([
            "<strong>Denominación social:</strong> Aero-CLID Archipiélago S.L.",
            "<strong>Nombre comercial:</strong> Aero-CLID Archipiélago",
        ], "lista-simple"),
        "signif": lista([
            "<strong>Aero:</strong> el espacio aéreo y la perspectiva cenital, desde "
            "la cumbre hasta la orilla del mar.",
            "<strong>CLID:</strong> las iniciales de Cristóbal, Lidia, Irene y David.",
            "<strong>Archipiélago:</strong> las Islas Canarias.",
        ], "lista-simple"),
        "eslogan": lista([
            "Rima y musicalidad (volando / quemando), fácil de retener.",
            "Los gerundios expresan <strong>vigilancia continua</strong>.",
            "Contrasta una acción preventiva y económica con una consecuencia "
            "<strong>irreversible</strong>.",
            "«Quemando» activa la <strong>urgencia</strong>.",
            "Idea asociada: «el mejor incendio es aquel que no ocurre».",
        ]),
        "muestras": muestras,
        "notacolor": nota(
            "<p>Esta es la paleta <strong>corporativa</strong> definida en el plan de "
            "empresa, para rotulación, uniformes y documentos. Los colores de esta "
            "web son distintos: se han elegido para cumplir los contrastes mínimos "
            "de accesibilidad en pantalla, en tema claro y oscuro.</p>",
            "neutra", "Por qué la web no usa exactamente estos colores"),
    }))


def ap4():
    pestel = [
        ("Político", "Apoyo institucional (SODECAN, Aval Canarias SGR, Servicio "
                     "Canario de Empleo), contratación pública y subordinación al PMA."),
        ("Económico", "El alquiler y el <i lang=\"en\">renting</i> reducen el riesgo "
                      "de inversión."),
        ("Sociocultural", "Concienciación y demanda de prevención tras los grandes "
                          "incendios."),
        ("Tecnológico", "Sensores en rápida evolución; el <i lang=\"en\">renting</i> "
                        "evita la obsolescencia."),
        ("Ecológico", "Ley 7/2022, reciclaje certificado e insumos biodegradables."),
        ("Legal", "RD 517/2024, Reglamento (UE) 2019/947, Ley 9/2017 y SORA para "
                  "las cargas."),
    ]
    porter = [
        ("Competencia actual", "Media-baja en el nicho",
         "Hay operadores privados y flotas públicas, pero muy poca especialización "
         "en radiometría térmica forestal procesada en GIS."),
        ("Nuevos entrantes", "Baja-media",
         "Barreras técnicas y legales: AESA, Manual de Operaciones, seguros "
         "aeronáuticos, conocimientos e inversión."),
        ("Productos sustitutivos", "Media",
         "Helicópteros, que según el plan no operan de noche en este terreno; "
         "torres y cámaras fijas; patrullas a pie; imágenes por satélite."),
        ("Poder de los proveedores", "Media",
         "Varios fabricantes y empresas de <i lang=\"en\">renting</i>, con "
         "liderazgo tecnológico de un fabricante, lo que permite comparar "
         "condiciones."),
        ("Poder de los clientes", "Alta en B2G · media en B2B",
         "Las administraciones fijan las condiciones mediante pliegos (Ley 9/2017); "
         "en B2B hay más margen de negociación."),
    ]
    nichos = [
        ("Energéticas", "Fajas de seguridad en tendidos eléctricos."),
        ("Montes privados y custodia del territorio", "Fincas de medianías y "
         "entidades de custodia."),
        ("Turismo en interfaz forestal", "Perímetros de autoprotección de "
         "complejos y hoteles rurales."),
        ("Contratistas ambientales (B2B2G)", "Empresas que ya ejecutan contratos "
         "públicos de mantenimiento forestal."),
        ("Aseguradoras", "Peritajes posteriores al incendio y valoración de riesgo."),
    ]
    from web import rellena as _r
    return _ap("ap4", 4, "Estudio de mercado", _r("""
        <h3>Análisis del entorno general: PESTEL</h3>
        <div class="rejilla rejilla--3">[[pestel]]</div>

        <h3>Análisis del entorno específico: las cinco fuerzas de Porter</h3>
        [[porter]]

        <h3>Segmentación del mercado privado (B2B) en Tenerife</h3>
        <p>Los siguientes son <strong>nichos y clientes potenciales</strong>; las
           entidades de estos sectores no son clientes ni colaboradores.</p>
        <ol class="pasos pasos--fila" role="list">[[nichos]]</ol>
""", pestel="".join(
        '<div class="tarjeta"><h4>%s</h4><p class="sin-margen">%s</p></div>'
        % (esc(t), x) for t, x in pestel),
        porter=tabla(["Fuerza", "Nivel estimado", "Razonamiento"],
                     [(esc(a), esc(b), c) for a, b, c in porter],
                     "Microentorno del sector en Canarias",
                     "Valoración propia del equipo para el trabajo de clase.",
                     num_desde=9),
        nichos="".join(
            '<li class="paso"><p class="paso__num" aria-hidden="true">%d</p>'
            '<h4>%s</h4><p>%s</p></li>' % (i + 1, esc(t), x)
            for i, (t, x) in enumerate(nichos))))


def ap5():
    dafo = [
        ("D", "Debilidades", "alarma", [
            "Empresa de nueva creación, sin historial en licitaciones.",
            "Capital social acotado: %s." % euro(CAPITAL_SOCIAL, 0),
            "Alta exigencia regulatoria de AESA.",
            "Fase 2 sin homologación.",
        ]),
        ("A", "Amenazas", "brasa", [
            "Flotas públicas consolidadas (14 y 23 drones).",
            "Restricciones de espacio aéreo (zonas de control y parques nacionales).",
            "Viento y calima en cumbre.",
            "Burocracia en ayudas y concursos.",
        ]),
        ("F", "Fortalezas", "bosque", [
            "Modelo operativo <i lang=\"en\">Lean</i>.",
            "Equipo multidisciplinar.",
            "Análisis térmico GIS como propuesta de valor.",
            "Sostenibilidad real, no declarativa.",
        ]),
        ("O", "Oportunidades", "acento", [
            "Demanda creciente de protección forestal.",
            "Mercado B2B en Tenerife poco atendido.",
            "Pago Único del SEPE y ayudas del Servicio Canario de Empleo.",
            "Aval Canarias SGR y fondos de SODECAN.",
        ]),
    ]
    came = [
        ("C", "Corregir debilidades", "alarma", [
            "Empezar en Fase 1 para crear historial de facturación.",
            "Alquiler por servicio para proteger la liquidez.",
            "Encapsular la Fase 2 como I+D experimental.",
        ]),
        ("A", "Afrontar amenazas", "brasa", [
            "Procedimientos operativos estándar meteorológicos.",
            "Coordinación de cada vuelo con ENAIRE y el PMA.",
            "Diversificar ingresos hacia el mercado B2B.",
        ]),
        ("M", "Mantener fortalezas", "bosque", [
            "Aprovechar la capacidad comercial y financiera del equipo.",
            "Mantener la matriz de polivalencia.",
            "Veracidad ambiental, sin <i lang=\"en\">greenwashing</i>.",
        ]),
        ("E", "Explotar oportunidades", "acento", [
            "Tramitar el Pago Único del SEPE.",
            "Solicitar el aval de Aval Canarias SGR.",
            "Comercializar paquetes de auditoría de riesgo térmico para complejos "
            "turísticos.",
        ]),
    ]

    def cuadrantes(items):
        return "".join(
            # h3 y no h4: con JavaScript el rótulo del panel no es un encabezado
            # (lo hace la pestaña), así que estos cuelgan directamente del h2.
            '<div class="cuadrante cuadrante--%s"><p class="cuadrante__letra" '
            'aria-hidden="true">%s</p><h3>%s</h3>%s</div>'
            % (v, l, esc(t), lista(p, "lista-simple"))
            for l, t, v, p in items)

    from web import rellena as _r
    return _ap("ap5", 5, "DAFO y CAME", _r("""
        <p>Cambia entre el diagnóstico (DAFO) y el plan de acción (CAME). Sin
           JavaScript se muestran los dos.</p>
        <div class="conmutador" role="tablist" aria-label="Diagnóstico o plan de acción"
             data-conmutador>
          <button type="button" role="tab" id="t-dafo" aria-controls="p-dafo"
                  aria-selected="true">DAFO</button>
          <button type="button" role="tab" id="t-came" aria-controls="p-came"
                  aria-selected="false">CAME</button>
        </div>
        <div class="rejilla rejilla--2 dafo" id="p-dafo" role="tabpanel"
             aria-labelledby="t-dafo" data-panel>
          <p class="panel__titulo">DAFO · diagnóstico</p>
          [[dafo]]
        </div>
        <div class="rejilla rejilla--2 dafo" id="p-came" role="tabpanel"
             aria-labelledby="t-came" data-panel hidden>
          <p class="panel__titulo">CAME · plan de acción</p>
          [[came]]
        </div>
""", dafo=cuadrantes(dafo), came=cuadrantes(came)))


def ap6():
    valores = [
        "Seguridad operacional ante todo.",
        "Rigor científico y veracidad.",
        "Coordinación y subordinación técnica a la autoridad de emergencia.",
        "Compromiso ambiental real.",
        "Transparencia y privacidad (RGPD).",
        "Igualdad de oportunidades.",
        "Innovación responsable.",
        "Responsabilidad mercantil.",
    ]
    from web import rellena as _r
    return _ap("ap6", 6, "Cultura empresarial", _r("""
        <div class="rejilla rejilla--3">
          <div class="tarjeta tarjeta--acento">
            <h3>Misión</h3>
            <p class="sin-margen">Proporcionar servicios aéreos de observación
               técnica, radiometría térmica y análisis geoespacial para la prevención
               del riesgo forestal en Canarias, entregando datos de alta precisión al
               Puesto de Mando Avanzado e impulsando la I+D ecocompatible.</p>
          </div>
          <div class="tarjeta tarjeta--acento">
            <h3>Visión</h3>
            <p class="sin-margen">Ser la empresa canaria de referencia en servicios
               auxiliares con drones para la protección del medio natural y de las
               infraestructuras críticas, por excelencia operativa y cumplimiento de
               la normativa de AESA.</p>
          </div>
          <div class="tarjeta tarjeta--acento">
            <h3>Aportación</h3>
            <p class="sin-margen">Apoyo a la seguridad de las brigadas terrestres,
               información analítica para clientes públicos y privados y preservación
               de la biodiversidad sin contaminar el suelo volcánico.</p>
          </div>
        </div>
        <h3>Los ocho valores</h3>
        [[valores]]
""", valores=lista(valores, "lista-numerada")))


def ap7():
    insignias = "".join(
        '<li class="ods"><p class="ods__num" aria-hidden="true">%d</p>'
        '<div><b>ODS %d · %s</b><span>%s</span></div></li>'
        % (n, n, esc(t), esc(x)) for n, t, x in ODS)
    from web import rellena as _r
    return _ap("ap7", 7, "RSC y Agenda 2030", _r("""
        <div class="rejilla rejilla--3">
          <div class="tarjeta"><h3>Personas</h3>[[personas]]</div>
          <div class="tarjeta"><h3>Medio ambiente y economía circular</h3>[[ambiente]]</div>
          <div class="tarjeta"><h3>Gobernanza y entorno</h3>[[gobernanza]]</div>
        </div>
        <h3>Alineación con seis Objetivos de Desarrollo Sostenible</h3>
        <ul class="odss" role="list">[[ods]]</ul>
        [[nota]]
""", personas=lista([
        "Igualdad de género.",
        "Prevención de riesgos laborales adaptada al trabajo en monte.",
        "Formación continua.",
        "Medidas de conciliación.",
    ], "lista-simple"),
        ambiente=lista([
            "Ley 7/2022: reciclaje certificado de baterías de litio con gestores "
            "autorizados en Canarias.",
            "Insumos biodegradables en la línea de investigación.",
            "Modelo de servicio y <i lang=\"en\">renting</i> frente a acumular "
            "equipamiento.",
        ], "lista-simple"),
        gobernanza=lista([
            "Proveedores locales.",
            "Tolerancia cero a la corrupción.",
            "Veracidad comercial, sin <i lang=\"en\">greenwashing</i>.",
        ], "lista-simple"),
        ods=insignias,
        nota=nota("<p>Las insignias numeradas son un <strong>diseño propio de esta "
                  "web</strong>. No se utilizan los iconos oficiales de Naciones "
                  "Unidas ni existe vinculación alguna con dicha organización.</p>",
                  "neutra")))


def ap8():
    from web import rellena as _r
    return _ap("ap8", 8, "Marketing", _r("""
        <h3>Posicionamiento</h3>
        <p>Aero-CLID se sitúa en <strong>alta especialización técnica y precio
           competitivo-medio</strong>: el modelo <i lang="en">Lean</i> de alquiler
           evita trasladar amortizaciones elevadas al cliente.</p>
[[mapa]]

        <h3>Marketing mix</h3>
        <div class="rejilla rejilla--2">
          <div class="tarjeta tarjeta--acento">
            <h4>Producto</h4>
            <p class="sin-margen">Fase 1 comercial (vigilancia térmica, inspección de
               tendidos y cartografía GIS) y Fase 2 de I+D
               <span class="distintivo distintivo--fase2">En investigación</span>.</p>
          </div>
          <div class="tarjeta tarjeta--acento">
            <h4>Precio</h4>
            <p>Costes más valor añadido técnico, en tres modalidades:</p>
            [[precio]]
          </div>
          <div class="tarjeta tarjeta--acento">
            <h4>Distribución</h4>
            <p class="sin-margen">Canal directo y selectivo, sin intermediarios:
               licitaciones y contratos menores en B2G, y reuniones técnicas en B2B.</p>
          </div>
          <div class="tarjeta tarjeta--acento">
            <h4>Promoción</h4>
            [[promo]]
          </div>
        </div>

        <h3>Plan comercial a 60 días</h3>
        [[plan60]]
""", mapa=g_posicionamiento(),
        precio=lista([
            "Jornada de servicio de 8 horas.",
            "Cuota mensual de disponibilidad o retén.",
            "Presupuesto por hectárea o proyecto cerrado.",
        ], "lista-simple"),
        promo=lista([
            "<strong>Publicidad:</strong> web, red profesional y dosier técnico, con "
            "un presupuesto de 800 € para publicidad y web.",
            "<strong>Merchandising:</strong> rotulación, uniformes y documentos.",
            "<strong>Promoción de ventas:</strong> paquetes de auditoría y "
            "demostraciones de informes GIS.",
            "<strong>Fidelización:</strong> contratos anuales de retén y seguimiento.",
            "<strong>Relaciones públicas:</strong> simulacros, jornadas y "
            "colaboración futura con entidades ambientales.",
            "<strong>Venta directa</strong> a cargo de la dirección comercial.",
        ], "lista-simple"),
        plan60=pasos([
            ("Dosier técnico ejecutivo",
             "Documento comercial con el alcance de la Fase 1 y ejemplos de "
             "entregables."),
            ("Base de 25 contactos clave en Tenerife",
             "Identificación de interlocutores en las entidades del público objetivo."),
            ("Reuniones técnicas",
             "Presentación directa a responsables de seguridad y medio ambiente."),
            ("Ofertas marco de auditoría preventiva",
             "Propuestas cerradas para las campañas de temporada."),
        ])))


def ap9():
    from web import rellena as _r
    return _ap("ap9", 9, "Forma jurídica", _r("""
        <h3>Sociedad de Responsabilidad Limitada</h3>
        <p>Protege el patrimonio personal de los socios —<strong>responsabilidad
           limitada al capital aportado</strong>— y proyecta solvencia ante
           administraciones y empresas, que es donde está el 70 % estimado del
           mercado objetivo.</p>
        <div class="rejilla rejilla--2">
          <div class="tarjeta">
            <div class="tarjeta__icono">[[ic_euro]]</div>
            <h4>Capital social: [[cap]]</h4>
            <p class="sin-margen">Cuatro aportaciones de [[apor]] (el 25 % cada
               socio). Al superar los 3.000 € <strong>no se aplican las reglas
               especiales</strong> previstas para las sociedades constituidas con
               capital inferior a esa cifra.</p>
          </div>
          <div class="tarjeta">
            <div class="tarjeta__icono">[[ic_libro]]</div>
            <h4>Fiscalidad</h4>
            <p class="sin-margen">Impuesto sobre Sociedades al <strong>tipo reducido
               del [[is_tipo]] %</strong> para entidades de nueva creación, en el
               primer periodo impositivo con base imponible positiva y en el
               siguiente.</p>
          </div>
          <div class="tarjeta">
            <div class="tarjeta__icono">[[ic_personas]]</div>
            <h4>Órganos de gobierno</h4>
            <p class="sin-margen">Junta General de Socios como órgano supremo y
               administrador o administradora único con la representación legal.</p>
          </div>
          <div class="tarjeta">
            <div class="tarjeta__icono">[[ic_sobre]]</div>
            <h4>Tramitación de la constitución</h4>
            <p class="sin-margen">Constitución telemática mediante Documento Único
               Electrónico en la Ventanilla Única Empresarial de Tenerife, a través
               de la red CIRCE.</p>
          </div>
        </div>
""", ic_euro=icono("euro"), ic_libro=icono("libro"), ic_personas=icono("personas"),
        ic_sobre=icono("sobre"), cap=euro(CAPITAL_SOCIAL, 0),
        apor=euro(APORTACION_SOCIO, 0), is_tipo=num(TIPO_IS, 0)))


def ap10():
    inv = [(esc(c), {"material": "Material", "intangible": "Intangible"}[t],
            euro(v, 0)) for c, t, v in INVERSIONES_DETALLE]
    inv.append(("<strong>Total inversiones</strong>", "",
                "<strong>%s</strong>" % euro(INVERSIONES, 0)))
    gas = [(esc(c), euro(v, 0)) for c, v in GASTOS_DETALLE]
    gas.append(("<strong>Total gastos iniciales</strong>", "<strong>%s</strong>" % euro(GASTOS_INICIALES, 0)))
    from web import rellena as _r
    return _ap("ap10", 10, "Inversión y financiación", _r("""
        <div class="rejilla rejilla--2">
          <div>
            <h3>Inversiones iniciales (más de un año)</h3>
            [[inv]]
          </div>
          <div>
            <h3>Gastos iniciales (menos de un año)</h3>
            [[gas]]
          </div>
        </div>

        <h3>Necesidad total de capital inicial</h3>
        <p>[[inv_t]] de inversiones + [[gas_t]] de gastos iniciales +
           [[fm]] de fondo de maniobra = <strong>[[nec]]</strong>.</p>
[[g_nec]]

        <h3>Estructura de financiación</h3>
        [[fin]]
[[g_fin]]
        [[nota_fin]]

        <h3>Simulador del umbral de rentabilidad</h3>
        <p>Modifica los valores con los deslizadores o escribiéndolos directamente.
           Los datos de partida son los del plan de empresa.</p>
[[sim]]
[[g_umbral]]
""", inv=tabla(["Concepto", "Importe"], inv, "Inversiones iniciales", pie_total=True),
        gas=tabla(["Concepto", "Importe"], gas, "Gastos iniciales", pie_total=True),
        inv_t=euro(INVERSIONES, 0), gas_t=euro(GASTOS_INICIALES, 0),
        fm=euro(FONDO_MANIOBRA, 0), nec=euro(NECESIDAD_TOTAL, 0),
        g_nec=g_necesidad(), g_fin=g_financiacion(), g_umbral=g_umbral(),
        fin=lista([
            "<strong>Financiación propia: %s (22,86 %%)</strong>, aportación "
            "igualitaria de los cuatro socios." % euro(CAPITAL_SOCIAL, 0),
            "<strong>Préstamo a largo plazo: %s (77,14 %%)</strong>, tipo "
            "estimado del %s %%, con aval de Aval Canarias SGR o fondos de "
            "SODECAN." % (euro(PRESTAMO, 0), num(TIPO_INTERES, 1)),
            "<i lang=\"en\">Renting</i> para los drones, que evita endeudamiento "
            "adicional.",
            "Subvenciones del Servicio Canario de Empleo como posible refuerzo de "
            "tesorería.",
            "Sin inversores externos ni financiación colectiva al inicio, para que "
            "los promotores conserven el 100 % del capital.",
        ]),
        nota_fin=nota("<p>El aval de Aval Canarias SGR y los fondos de SODECAN están "
                      "<strong>previstos, no concedidos</strong>.</p>", "aviso"),
        sim=simulador()))


def simulador():
    controles = [
        ("precio", "Precio por jornada", 300, 1500, 10, PRECIO_JORNADA, "€ por jornada",
         "Valor ilustrativo del plan, no una tarifa ofertada."),
        ("variable", "Coste variable por jornada", 0, 600, 10, VARIABLE_JORNADA,
         "€ por jornada", "Alquiler de la plataforma, desplazamiento y consumibles."),
        ("fijos", "Costes fijos anuales", 10000, 50000, 100, FIJOS_ANUALES, "€ al año",
         "%s = %s de personal y RETA + %s de servicios y seguros + %s de "
         "amortización + %s de intereses."
         % (euro(FIJOS_ANUALES), euro(C_PERSONAL, 0), euro(C_SERVICIOS, 0),
            euro(C_AMORTIZA, 0), euro(INTERESES))),
        ("jornadas", "Jornadas previstas al año", 0, 150, 1, D(JORNADAS_PREV),
         "jornadas", "El plan prevé %d jornadas en el año 1." % JORNADAS_PREV),
    ]
    html = []
    for clave, etiqueta, mini, maxi, paso, inicial, unidad, pista in controles:
        # El atributo value de un campo numérico usa punto decimal y no lleva
        # separador de millares: con "27.108" el navegador lo daría por
        # inválido, y con "27107.5" se vería un punto decimal inglés. Por eso
        # el campo editable es de texto y muestra la cifra a la española
        # —27.107,50—, mientras el deslizador conserva su valor numérico y su
        # paso, que es lo que hace cómodo arrastrarlo y moverlo con el teclado.
        # El guion acepta las dos escrituras al teclear.
        v = ("%s" % inicial).rstrip("0").rstrip(".") if "." in str(inicial) else str(inicial)
        html.append("""<div class="control">
            <div class="control__fila">
              <label for="n-{k}" id="et-{k}">{et}</label>
              <span class="control__valor">{u}</span>
            </div>
            <div class="control__entradas">
              <input type="range" id="r-{k}" min="{mi}" max="{ma}" step="{p}"
                     value="{v}" aria-labelledby="et-{k}" aria-describedby="pista-{k}">
              <input type="text" id="n-{k}" value="{vf}" data-inicial="{v}"
                     inputmode="decimal" autocomplete="off" spellcheck="false"
                     aria-describedby="pista-{k}">
            </div>
            <div class="control__extremos"><span>{mif}</span><span>{maf}</span></div>
            <p class="control__pista" id="pista-{k}">{pista}</p>
          </div>""".format(k=clave, et=esc(etiqueta), u=esc(unidad), mi=mini, ma=maxi,
                           mif=num(mini), maf=num(maxi), vf=euro(inicial, 2 if inicial % 1 else 0, False),
                           p=paso, v=v, pista=pista))
    return rellena("""      <div class="simulador" id="simulador">
        <div class="simulador__rejilla">
          <div>
[[controles]]
            <p class="sin-margen"><button type="button" id="s-reiniciar"
               class="boton boton--secundario boton--pequeno">Restablecer los valores del plan</button></p>
          </div>
          <div class="resultado" aria-live="polite">
            <h3>Resultado</h3>
            <dl>
              <div class="resultado__linea"><dt>Ingresos</dt><dd id="s-ingresos">—</dd></div>
              <div class="resultado__linea"><dt>Costes variables</dt><dd id="s-variables">—</dd></div>
              <div class="resultado__linea"><dt>Margen de contribución</dt><dd id="s-margen">—</dd></div>
              <div class="resultado__linea"><dt>Costes fijos</dt><dd id="s-fijos">—</dd></div>
              <div class="resultado__linea"><dt>Resultado antes de impuestos</dt><dd id="s-resultado">—</dd></div>
              <div class="resultado__linea"><dt>Impuesto sobre Sociedades (15\u00a0%)</dt><dd id="s-impuesto">—</dd></div>
              <div class="resultado__linea"><dt>Beneficio neto estimado</dt><dd id="s-neto">—</dd></div>
              <div class="resultado__clave"><dt>Jornadas de equilibrio</dt><dd id="s-umbral">—</dd></div>
              <div class="resultado__clave"><dt>Facturación de equilibrio</dt><dd id="s-umbral-euros">—</dd></div>
              <div class="resultado__linea"><dt>Margen de seguridad</dt><dd id="s-seguridad">—</dd></div>
            </dl>
            <p class="resultado__veredicto" id="s-veredicto"></p>
            <p class="resultado__nota">El beneficio neto aplica el tipo reducido del
               15 % del Impuesto sobre Sociedades cuando el resultado es
               positivo.</p>
          </div>
        </div>
      </div>""", controles="".join(html))


def ap11():
    pyg = [
        ("Ingresos de explotación", euro(INGRESOS)),
        ("Alquileres de equipos y consumibles", "−" + euro(C_ALQUILERES)),
        ("Personal y RETA", "−" + euro(C_PERSONAL)),
        ("Servicios exteriores y seguros", "−" + euro(C_SERVICIOS)),
        ("Amortización", "−" + euro(C_AMORTIZA)),
        ("<strong>EBIT (resultado de explotación)</strong>", "<strong>%s</strong>" % euro(EBIT)),
        ("Intereses del préstamo (%s %% de %s)" % (num(TIPO_INTERES, 1), euro(PRESTAMO, 0)),
         "−" + euro(INTERESES)),
        ("<strong>Resultado antes de impuestos</strong>", "<strong>%s</strong>" % euro(BAI)),
        ("Impuesto sobre Sociedades (%s %%)" % num(TIPO_IS, 0), "−" + euro(IMPUESTO)),
        ("<strong>Beneficio neto</strong>", "<strong>%s</strong>" % euro(BENEFICIO)),
    ]
    # Balance a dos columnas enfrentadas
    filas_bal = []
    for i in range(max(len(BALANCE_ACTIVO), len(BALANCE_PASIVO))):
        a = BALANCE_ACTIVO[i] if i < len(BALANCE_ACTIVO) else ("", None)
        p = BALANCE_PASIVO[i] if i < len(BALANCE_PASIVO) else ("", None)
        filas_bal.append((esc(a[0]), euro(a[1], 0) if a[1] is not None else "",
                          esc(p[0]), euro(p[1], 0) if p[1] is not None else ""))
    filas_bal.append(("<strong>Total activo</strong>",
                      "<strong>%s</strong>" % euro(NECESIDAD_TOTAL, 0),
                      "<strong>Total patrimonio neto y pasivo</strong>",
                      "<strong>%s</strong>" % euro(NECESIDAD_TOTAL, 0)))

    t = tesoreria()
    filas_tes = [(x["mes"], num(D(x["jornadas"]), 0), euro(x["cobros"]),
                  euro(x["variables"]), euro(x["fijos"]), euro(x["pagos"]),
                  ("+" if x["flujo"] >= 0 else "−") + euro(abs(x["flujo"])),
                  euro(x["saldo"])) for x in t]
    tot_cobros = sum((x["cobros"] for x in t), D("0"))
    tot_var = sum((x["variables"] for x in t), D("0"))
    tot_fijos = sum((x["fijos"] for x in t), D("0"))
    tot_pagos = sum((x["pagos"] for x in t), D("0"))
    filas_tes.append(("<strong>Total año</strong>", "<strong>%d</strong>" % JORNADAS_PREV,
                      "<strong>%s</strong>" % euro(tot_cobros),
                      "<strong>%s</strong>" % euro(tot_var),
                      "<strong>%s</strong>" % euro(tot_fijos),
                      "<strong>%s</strong>" % euro(tot_pagos),
                      "<strong>+%s</strong>" % euro(tot_cobros - tot_pagos),
                      "<strong>%s</strong>" % euro(t[-1]["saldo"])))
    from web import rellena as _r
    return _ap("ap11", 11, "Análisis contable", _r("""
        <h3>Cuenta de resultados previsional del año 1</h3>
        [[pyg]]
[[cascada]]

        <h3>Balance de situación inicial previsional</h3>
        [[balance]]

        <h3>Plan de tesorería previsional</h3>
        <p>Se prevén [[si]] de saldo inicial en cuenta como colchón ante los
           retrasos de cobro de las facturas públicas, de manera que el saldo
           acumulado no llegue a ser negativo durante el primer año.</p>
        [[tesoreria]]
[[g_tes]]
[[g_flujo]]
        [[cierre]]
""", pyg=tabla(["Concepto", "Importe"], pyg,
               "Cuenta de pérdidas y ganancias previsional · Año 1",
               "Todas las cifras son previsiones académicas.", pie_total=True),
        cascada=g_cascada(),
        balance=tabla(["Activo", "Importe", "Patrimonio neto y pasivo", "Importe"],
                      filas_bal, "Balance de situación inicial previsional",
                      "El total del activo coincide con el de patrimonio neto y "
                      "pasivo: %s." % euro(NECESIDAD_TOTAL, 0),
                      num_desde=1, pie_total=True, texto_cols=(2,)),
        si=euro(SALDO_INICIAL, 0),
        tesoreria=tabla(["Mes", "Jornadas", "Cobros", "Pagos variables", "Pagos fijos",
                         "Total pagos", "Flujo neto", "Saldo acumulado"], filas_tes,
                        "Plan de tesorería previsional mensual (enero–diciembre)",
                        "Cobros y pagos efectivos, en euros. Los pagos fijos mensuales "
                        "son %s de personal y RETA, %s de servicios exteriores y "
                        "seguros y unos %s de intereses del préstamo. La amortización "
                        "de %s no figura porque no supone salida de caja: por eso los "
                        "pagos del año suman %s y no los %s de gasto de la cuenta de "
                        "resultados."
                        % (euro(D('1500')), euro(D('625')), euro(D('50.63')),
                           euro(C_AMORTIZA, 0), euro(tot_pagos),
                           euro(C_ALQUILERES + C_PERSONAL + C_SERVICIOS + C_AMORTIZA + INTERESES)),
                        pie_total=True),
        g_tes=g_tesoreria(), g_flujo=g_flujo(),
        cierre=nota(
            "<p>El saldo acumulado es <strong>positivo en los doce meses</strong>, "
            "que es lo que pide la comprobación de tesorería. El punto más bajo es "
            "marzo, con %s en cuenta: el colchón inicial de %s absorbe el primer "
            "trimestre, en el que los pagos fijos corren antes de que arranque la "
            "campaña forestal. A partir de abril el flujo mensual es positivo y el "
            "ejercicio cierra con %s.</p>"
            "<p class=\"sin-margen\">El reparto de las %d jornadas a lo largo del año "
            "es una <strong>previsión estacional</strong>: mínimo en invierno y "
            "máximo entre junio y septiembre. Los totales anuales coinciden con la "
            "cuenta de resultados.</p>"
            % (euro(t[2]["saldo"]), euro(SALDO_INICIAL, 0), euro(t[-1]["saldo"]),
               JORNADAS_PREV), "bosque", "Lectura de la tesorería")))


def ap12():
    from datos import FLOTA
    filas = [(esc(e["fase"]), esc(e["modelo"]), e["resumen"]) for e in FLOTA]
    from web import rellena as _r
    return _ap("ap12", 12, "Desarrollo técnico y normativa", _r("""
        <h3>Flujo operativo de la Fase 1</h3>
        [[f1]]

        <h3>Flujo previsto de la Fase 2</h3>
        [[aviso2]]
        [[f2]]

        <h3>Flota prevista en alquiler o <i lang="en">renting</i></h3>
        [[flota]]

        <h3>Normativa y seguridad</h3>
        [[aviso_aesa]]
        <div class="rejilla rejilla--2">
          <div class="tarjeta"><h4>Registro y categorías de operación</h4>[[reg]]</div>
          <div class="tarjeta"><h4>Protocolo de emergencias en Canarias</h4>[[prot]]</div>
          <div class="tarjeta"><h4>Privacidad y protección de datos</h4>[[priv]]</div>
          <div class="tarjeta"><h4>Mantenimiento y gestión de residuos</h4>[[mant]]</div>
        </div>
        <p style="margin-top:26px"><a class="boton boton--secundario" href="normativa.html">
           Ver el detalle de normativa y seguridad</a></p>
""", f1=pasos([
        ("Pre-vuelo y espacio aéreo", "Coordinación en ENAIRE Drones."),
        ("Patrullaje térmico", "Sensores térmicos radiométricos."),
        ("Envío de coordenadas", "Transmisión inmediata al CECOES 112 y al PMA."),
        ("Procesado GIS", "Entrega de ortomosaicos térmicos georreferenciados."),
    ]),
        aviso2=nota("<p><strong>No es un servicio contratable.</strong> No existe "
                    "ningún acuerdo ni convenio firmado con la Universidad de La "
                    "Laguna, el CSIC ni ningún otro organismo.</p>", "brasa",
                    "En investigación"),
        f2=pasos([
            ("Ensayos con carga inerte en recinto cerrado",
             "Pruebas progresivas en entorno controlado."),
            ("Ecotoxicidad sobre suelo volcánico y pino canario",
             "Análisis del impacto ambiental de los insumos biodegradables."),
            ("Autorizaciones de AESA y del PMA",
             "Tramitación y aprobación previa antes de cualquier ensayo en campo."),
        ]),
        flota=tabla(["Fase", "Plataforma", "Datos técnicos"], filas,
                    "Flota prevista en alquiler o renting",
                    "Datos técnicos según la documentación de los fabricantes. Las "
                    "marcas son propiedad de sus titulares; no existe vinculación "
                    "comercial.", num_desde=9),
        aviso_aesa=nota("<p>A fecha de este proyecto académico <strong>no se dispone "
                        "de ninguna autorización de AESA obtenida</strong>, ni de "
                        "registro de operador UAS, ni de seguros contratados.</p>",
                        "alarma", "Situación regulatoria"),
        reg=lista([
            "Registro de operador UAS: <strong>RD 517/2024</strong> y "
            "<strong>Reglamento de Ejecución (UE) 2019/947</strong>.",
            "En categoría Abierta <strong>está prohibido soltar material</strong>.",
            "Dispersar cargas exige categoría <strong>Específica</strong> y "
            "autorización de AESA.",
            "La <strong>PDRA-S01[F]</strong> admite aeronaves de hasta 3 m; el "
            "FlyCart 30 (3,085 m) la supera y requiere <strong>SORA "
            "completo</strong>.",
        ], "lista-simple"),
        prot=lista([
            "<strong>Decreto 17/2026, de 2 de marzo</strong> (BOC núm. 046, de 9 de "
            "marzo de 2026), protocolo de actuación de aeronaves pilotadas por "
            "control remoto en situaciones de Protección Civil, incorporado al "
            "<strong>PLATECA</strong>.",
            "Subordinación al <strong>Director Técnico de Extinción</strong> en el PMA.",
            "Coordinación continua con <strong>ENAIRE</strong>.",
            "<strong>Aterrizaje inmediato</strong> ante la presencia de cualquier "
            "medio aéreo tripulado.",
        ], "lista-simple"),
        priv=lista([
            "Cumplimiento del <strong>RGPD</strong> en la captación, almacenamiento "
            "y custodia de las imágenes aéreas.",
            "Control de accesos y plazos de conservación definidos.",
        ], "lista-simple"),
        mant=lista([
            "Inspecciones obligatorias <strong>pre y post vuelo</strong>.",
            "Libro de mantenimiento con registro de horas y revisiones.",
            "Control de estanqueidad de los depósitos de ensayo.",
            "Reciclaje certificado de baterías de litio con gestores autorizados en "
            "Canarias (<strong>Ley 7/2022</strong>).",
        ], "lista-simple")))


def construye():
    apartados = "\n".join([ap1(), ap2(), ap3(), ap4(), ap5(), ap6(), ap7(), ap8(),
                           ap9(), ap10(), ap11(), ap12()])
    cuerpo = "\n".join([
        encabezado("Plan de empresa",
                   "Los doce apartados del plan de empresa del módulo de Empresa e "
                   "Iniciativa Emprendedora, con las cifras, las tablas y los "
                   "gráficos del proyecto.",
                   [("index.html", "Inicio"), (None, "Plan de empresa")]),
        '  <section class="seccion seccion--plana" aria-label="Resumen de cifras">'
        '<div class="contenedor">' + cifras([
            (euro(NECESIDAD_TOTAL, 0), "Necesidad total de capital", "Apartado 10"),
            (euro(INGRESOS, 0), "Ingresos previstos", "60 jornadas · apartado 11"),
            (euro(BENEFICIO), "Beneficio neto previsto", "Después del Impuesto · apartado 11"),
            ("50", "Jornadas de equilibrio", "Umbral de rentabilidad · apartado 10"),
        ]) + "</div></section>",
        '  <div class="seccion seccion--lisa">\n    <div class="contenedor">\n'
        '      <div class="con-indice">\n'
        + _indice()
        + '\n      <div class="plan">\n' + apartados + '\n      </div>\n'
        '      </div>\n    </div>\n  </div>',
    ])
    return documento(
        "Plan de empresa · Aero-CLID Archipiélago",
        "Los doce apartados del plan de empresa: idea de negocio, mercado, DAFO y "
        "CAME, marketing, forma jurídica, inversión, análisis contable y normativa.",
        cuerpo, "plan-de-empresa.html")
