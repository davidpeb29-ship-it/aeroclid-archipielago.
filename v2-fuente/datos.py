# -*- coding: utf-8 -*-
"""Única fuente de verdad de las cifras del plan de empresa.

Todo número que aparezca en la web sale de aquí. Si una cifra cambia, cambia
en un solo sitio y el generador la propaga a textos, tablas y gráficos.
"""
from decimal import Decimal as D

# --- Identidad --------------------------------------------------------------
EMPRESA   = "Aero-CLID Archipiélago S.L."
MARCA     = "Aero-CLID Archipiélago"
ESLOGAN   = "Más vale Aero-CLID volando que bosque quemando"
CENTRO    = "CIFP Los Gladiolos"
MODULO    = "Empresa e Iniciativa Emprendedora (EMR)"
CICLO     = "CFGS en Coordinación de Emergencias y Protección Civil"
CORREO    = "contacto@aeroclid.example"
AMBITO    = "Tenerife, Islas Canarias"
ANIO      = 2026

# --- Capital e inversión ----------------------------------------------------
CAPITAL_SOCIAL   = D('4000')
SOCIOS           = 4
APORTACION_SOCIO = D('1000')
INVERSIONES      = D('4000')
GASTOS_INICIALES = D('8000')
FONDO_MANIOBRA   = D('5500')
NECESIDAD_TOTAL  = INVERSIONES + GASTOS_INICIALES + FONDO_MANIOBRA   # 17.500
PRESTAMO         = D('13500')
TIPO_INTERES     = D('4.5')
INTERESES        = D('607.50')

INVERSIONES_DETALLE = [
    ("Equipos informáticos", "material",   D('2000')),
    ("Software GIS y licencias", "intangible", D('1200')),
    ("Registro de marca", "intangible",    D('200')),
    ("Equipamiento de campo", "material",  D('600')),
]
GASTOS_DETALLE = [
    ("Constitución y notaría",               D('600')),
    ("Seguros AESA y responsabilidad civil", D('1200')),
    ("Publicidad y web",                     D('800')),
    ("Consultoría AESA",                     D('1500')),
    ("Fondo de alquiler o renting",          D('3000')),
    ("Suministros",                          D('900')),
]

# --- Cuenta de resultados año 1 --------------------------------------------
INGRESOS      = D('45000')
C_ALQUILERES  = D('12000')
C_PERSONAL    = D('18000')
C_SERVICIOS   = D('7500')
C_AMORTIZA    = D('1000')
EBIT          = INGRESOS - C_ALQUILERES - C_PERSONAL - C_SERVICIOS - C_AMORTIZA  # 6.500
BAI           = EBIT - INTERESES                                                 # 5.892,50
TIPO_IS       = D('15')
IMPUESTO      = D('883.88')
BENEFICIO     = BAI - IMPUESTO                                                   # 5.008,62

# --- Balance inicial --------------------------------------------------------
BALANCE_ACTIVO = [("Inmovilizado intangible", D('1400')),
                  ("Inmovilizado material",   D('2600')),
                  ("Gastos de constitución diferidos", D('8000')),
                  ("Banco y tesorería",       D('5500'))]
BALANCE_PASIVO = [("Capital social",      D('4000')),
                  ("Deudas a largo plazo", D('13500')),
                  ("Pasivo corriente",     D('0'))]

# --- Umbral de rentabilidad -------------------------------------------------
PRECIO_JORNADA   = D('750')
VARIABLE_JORNADA = D('200')
FIJOS_ANUALES    = C_PERSONAL + C_SERVICIOS + C_AMORTIZA + INTERESES   # 27.107,50
JORNADAS_PREV    = 60

# --- Tesorería mensual ------------------------------------------------------
MESES = ['Enero','Febrero','Marzo','Abril','Mayo','Junio',
         'Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre']
MESES_CORTOS = ['Ene','Feb','Mar','Abr','May','Jun','Jul','Ago','Sep','Oct','Nov','Dic']
JORNADAS_MES = [2, 2, 3, 4, 7, 8, 9, 9, 7, 5, 2, 2]
PERSONAL_MES  = D('1500')
SERVICIOS_MES = D('625')
INTERES_MES   = [D('50.63')] * 6 + [D('50.62')] * 6
SALDO_INICIAL = D('5500')


def tesoreria():
    """Devuelve la tabla mensual completa, calculada, nunca escrita a mano."""
    filas, saldo = [], SALDO_INICIAL
    for i, mes in enumerate(MESES):
        cobros = D(JORNADAS_MES[i]) * PRECIO_JORNADA
        variables = D(JORNADAS_MES[i]) * VARIABLE_JORNADA
        fijos = PERSONAL_MES + SERVICIOS_MES + INTERES_MES[i]
        pagos = variables + fijos
        flujo = cobros - pagos
        saldo += flujo
        filas.append(dict(mes=mes, corto=MESES_CORTOS[i], jornadas=JORNADAS_MES[i],
                          cobros=cobros, variables=variables, fijos=fijos,
                          pagos=pagos, flujo=flujo, saldo=saldo))
    return filas


def comprobaciones():
    """Cuadra el modelo. Si algo no cuadra, el generador se detiene."""
    assert NECESIDAD_TOTAL == D('17500')
    assert CAPITAL_SOCIAL == D(SOCIOS) * APORTACION_SOCIO
    assert CAPITAL_SOCIAL + PRESTAMO == NECESIDAD_TOTAL
    assert sum(v for _, _, v in INVERSIONES_DETALLE) == INVERSIONES
    assert sum(v for _, v in GASTOS_DETALLE) == GASTOS_INICIALES
    assert sum(v for _, v in BALANCE_ACTIVO) == NECESIDAD_TOTAL
    assert sum(v for _, v in BALANCE_PASIVO) == NECESIDAD_TOTAL
    assert EBIT == D('6500') and BAI == D('5892.50') and BENEFICIO == D('5008.62')
    assert round(BAI * TIPO_IS / 100, 2) == IMPUESTO
    assert FIJOS_ANUALES == D('27107.50')
    assert sum(INTERES_MES) == INTERESES
    t = tesoreria()
    assert sum(f['jornadas'] for f in t) == JORNADAS_PREV
    assert sum(f['cobros'] for f in t) == INGRESOS
    assert sum(f['variables'] for f in t) == C_ALQUILERES
    assert sum(f['pagos'] for f in t) == D('38107.50')
    assert all(f['saldo'] > 0 for f in t), 'algún mes con tesorería negativa'
    margen = PRECIO_JORNADA - VARIABLE_JORNADA
    import math
    assert math.ceil(FIJOS_ANUALES / margen) == 50
    return True


def euro(x, dec=2, simbolo=True):
    s = ('{:,.%df}' % dec).format(x).replace(',', '@').replace('.', ',').replace('@', '.')
    return s + ' €' if simbolo else s


def num(x, dec=0):
    return ('{:,.%df}' % dec).format(x).replace(',', '@').replace('.', ',').replace('@', '.')


# ---------------------------------------------------------------------------
# Equipo promotor.  No se publican teléfonos, correos personales, fotografías
# ni currículums: solo el nombre, el área de responsabilidad y las funciones.
# ---------------------------------------------------------------------------
SOCIOS_DATOS = [
    {
        "sigla": "LL",
        "nombre": "Lidia Luque López",
        "area": "Comercial, Financiera y Alianzas",
        "resumen": "Tesorería, licitaciones (Ley 9/2017), gestoría, captación "
                   "B2G y B2B, patrocinadores, financiación, alianzas, entidades "
                   "formadoras y subvenciones.",
        "aviso": "La coordinación de cursos no implica impartir formación ni "
                 "operar drones sin la cualificación correspondiente.",
        "reglada": [
            "CFGS en Coordinación de Emergencias y Protección Civil — en curso, "
            "finalización prevista en junio de 2027.",
            "Técnico en Atención a Personas en Situación de Dependencia "
            "(CIFP Los Gladiolos, 2025).",
            "Certificado de Profesionalidad en Gestión Comercial de Ventas, "
            "nivel 3 (2013).",
            "Técnico Superior en Administración y Finanzas (IES César Manrique, 2013).",
            "Técnico Superior en Agencias de Viajes (IES Virgen de la Candelaria, 2007).",
        ],
        "complementaria": [
            "Cambio climático y salud (Fundación General de la Universidad de "
            "La Laguna, 40 h, nota 10, 2026).",
            "Tres cursos de 25 h sobre competencias blandas, gestión de "
            "equipos y gestión del tiempo (2026).",
            "Transformación digital (SEPE, 60 h, 2025).",
            "Vigilancia y seguridad privada SEA029_2 (60 h, 2023).",
            "Cursos de inglés B1 (120 h) y B2 parte 1 (60 h) — formación "
            "cursada, <strong>sin acreditación oficial de nivel</strong>.",
            "Carné de conducir.",
        ],
        "experiencia": [
            "2025 – actualidad: voluntaria de Protección Civil de El Rosario, más "
            "de 100 h de servicio; participación en el simulacro internacional "
            "EU MODEX Tenerife 2025 en Garachico (10 h certificadas).",
            "2025: prácticas en la Residencia de mayores Ofra.",
            "2013 – 2022: atención comercial en Amarca, Beauty Brands Canarias y "
            "Chiqui Chic.",
            "2013: Media Markt.",
            "2012: administrativa en NewTeks.",
            "2007 – 2011: agente de reservas en Viajes Marsans, Mundicolor y Traveltool.",
        ],
    },
    {
        "sigla": "CR",
        "nombre": "Cristóbal Rubes Gómez",
        "area": "Operaciones de Vuelo y Seguridad (UAS Ops)",
        "resumen": "Manual de Operaciones AESA, coordinación con ENAIRE, "
                   "SORA y PDRA, piloto al mando y mantenimiento de la flota.",
        "aviso": None,
        "reglada": [], "complementaria": [], "experiencia": [],
    },
    {
        "sigla": "IP",
        "nombre": "Irene Padrón Ribera",
        "area": "Sostenibilidad Ambiental y Control de Insumos",
        "resumen": "Responsabilidad social corporativa, indicadores de los ODS, "
                   "fichas SDS y CLP de los insumos e impacto ecológico.",
        "aviso": None,
        "reglada": [], "complementaria": [], "experiencia": [],
    },
    {
        "sigla": "DP",
        "nombre": "David Pérez Brito",
        "area": "Tecnología y Procesamiento Geoespacial",
        "resumen": "Software GIS, fotogrametría, ortomosaicos térmicos, "
                   "calibración infrarroja y cumplimiento del RGPD y la LOPDGDD.",
        "aviso": None,
        "reglada": [], "complementaria": [], "experiencia": [],
    },
]

POLIVALENCIA = [
    ("Licitaciones y gestión comercial", "Lidia Luque López", "Irene Padrón Ribera", None),
    ("Planificación de vuelo y trámites de AESA", "Cristóbal Rubes Gómez", "David Pérez Brito", None),
    ("Piloto al mando", "Cristóbal Rubes Gómez", "David Pérez Brito",
     "El sustituto necesita la cualificación correspondiente."),
    ("Evaluación ambiental y fichas CLP", "Irene Padrón Ribera", "Lidia Luque López", None),
    ("Datos térmicos y GIS", "David Pérez Brito", "Cristóbal Rubes Gómez", None),
    ("Contabilidad y facturación", "Lidia Luque López", "Gestoría externa subcontratada", None),
]

# ---------------------------------------------------------------------------
# Flota prevista.  Datos técnicos según la documentación de los fabricantes.
# Las marcas son propiedad de sus titulares; no existe vinculación comercial.
# ---------------------------------------------------------------------------
FLOTA = [
    {
        "fase": "Fase 1", "clase": "fase1",
        "modelo": "DJI Matrice 5T",
        "papel": "Plataforma principal de vigilancia e inspección térmica",
        "datos": ["Sensor térmico radiométrico de 1280 × 1024 píxeles",
                  "Protección ambiental IP55 frente a polvo y agua",
                  "Hasta 59 minutos de autonomía de vuelo"],
        "resumen": "Térmico radiométrico 1280 × 1024, IP55, hasta 59 min",
    },
    {
        "fase": "Fase 1", "clase": "fase1",
        "modelo": "DJI Matrice 4T / 30T",
        "papel": "Respuesta rápida y segunda unidad de patrulla",
        "datos": ["Sensores térmicos de 640 × 512 píxeles",
                  "Plataformas industriales de respuesta rápida",
                  "Permiten doblar turnos sin interrumpir la vigilancia"],
        "resumen": "Térmico 640 × 512, plataformas industriales de respuesta rápida",
    },
    {
        "fase": "Fase 2 · En investigación", "clase": "fase2",
        "modelo": "DJI FlyCart 30",
        "papel": "Objeto de estudio de la línea de I+D, no servicio",
        "datos": ["Hasta 30 kg con doble batería o con cabrestante",
                  "Dimensión característica de 3,085 m",
                  "Supera los 3 m de la PDRA-S01[F]: exigiría SORA completo"],
        "resumen": "Hasta 30 kg con doble batería o cabrestante; dimensión "
                   "característica 3,085 m",
    },
    {
        "fase": "Fase 2 · Solo referente comparativo", "clase": "neutro",
        "modelo": "DJI Agras T50",
        "papel": "Referente de comparación: no forma parte de la flota",
        "datos": ["Pulverización agrícola con 40 L de capacidad",
                  "Masa máxima al despegue (MTOM) de 92 kg",
                  "Sirve para dimensionar el salto normativo, nada más"],
        "resumen": "Pulverización agrícola, 40 L, MTOM 92 kg; solo comparativo",
    },
]

ODS = [
    (8, "Trabajo decente y crecimiento económico",
     "Creación de cuatro puestos de trabajo cualificados en el archipiélago."),
    (9, "Industria, innovación e infraestructura",
     "Radiometría térmica procesada en GIS aplicada a infraestructuras críticas."),
    (12, "Producción y consumo responsables",
     "Modelo de servicio y renting en lugar de acumular equipamiento."),
    (13, "Acción por el clima",
     "Prevención del incendio forestal como medida de mitigación."),
    (15, "Vida de ecosistemas terrestres",
     "Protección de la laurisilva y del pino canario."),
    (17, "Alianzas para lograr los objetivos",
     "Cooperación con administraciones, centros formativos y entidades ambientales."),
]
