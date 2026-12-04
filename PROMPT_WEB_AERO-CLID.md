# ENCARGO: construye la web completa de Aero-CLID Archipiélago

Actúa como desarrollador frontend senior y diseñador UI/UX. Construye **ahora** la web completa, no me entregues solo un plan. Todo el contenido necesario está en este mensaje. Si algo no está aquí, no lo inventes.

Es un proyecto académico (CIFP Los Gladiolos, Tenerife; CFGS Coordinación de Emergencias y Protección Civil; módulo Empresa e Iniciativa Emprendedora, EMR). La web debe servir a la vez como **web corporativa creíble** y como **apoyo para defender el plan de empresa en clase**. Se irá ampliando poco a poco.

## 1. Reglas obligatorias

1. **Empresa simulada.** En el pie de todas las páginas: "Proyecto académico · CIFP Los Gladiolos · Módulo EMR. Aero-CLID Archipiélago S.L. es una empresa simulada con fines educativos."
2. **No inventes** precios al público, NIF, dirección postal, teléfono, clientes ya conseguidos, testimonios, premios, certificaciones, autorizaciones AESA obtenidas ni datos de los socios.
3. **Entidades reales** (Cabildo, Gobierno de Canarias, REE, Endesa, resorts, etc.): preséntalas siempre como "público objetivo" o "clientes potenciales", nunca como clientes o colaboradores. No uses sus logotipos ni los de DJI, y no uses fotos de terceros.
4. **Fase 1** es el servicio comercial previsto de arranque. **Fase 2** es I+D experimental futura: nunca se presenta como servicio contratable, y **no existe ningún acuerdo ni convenio firmado** con la ULL, el CSIC ni ningún organismo. Muéstralo con un distintivo visible ("En investigación") en cada aparición.
5. **Privacidad:** no publiques teléfonos, correos personales, fotos ni CV en archivo. Contacto de muestra: `contacto@aeroclid.example`, "Tenerife, Islas Canarias". Si en el repositorio hay CV, informes u otros archivos con datos personales, no los enlaces ni los copies, **no borres nada sin preguntarme** y avísame antes de que active GitHub Pages.
6. Todo en **español de España**. Importes con formato español (5.008,62 €).

## 2. Requisitos técnicos

- HTML5, CSS3 y JavaScript puros. **Sin frameworks, sin compilación y sin dependencias externas (ni CDN)**, para que funcione en GitHub Pages y también sin conexión en clase.
- Gráficos e iconos en **SVG propio**. Fuentes del sistema.
- Rutas siempre relativas.
- Estructura:
  ```
  index.html  servicios.html  equipo.html  plan-de-empresa.html  contacto.html
  aviso-legal.html  404.html  .nojekyll  README.md
  css/styles.css  js/main.js  assets/img/
  ```
- Cabecera y pie escritos en cada HTML (la navegación debe funcionar sin JavaScript). Menú móvil accesible.
- Responsive de verdad: móvil (390 px), tablet (800–1280 px) y proyector (1920 px). Las tablas anchas se desplazan dentro de su contenedor.
- Accesibilidad: HTML semántico, contraste AA, navegación por teclado, foco visible, `alt`, respeto a `prefers-reduced-motion`.
- SEO básico: `title`, `meta description` y Open Graph en cada página.
- En `README.md`: cómo editar textos, cómo publicar y qué queda pendiente.

## 3. Identidad visual

**Logotipo:** está en el repositorio (`AEROCLID_LOGO.png` o `.jpeg`; si no lo encuentras, pídemelo y no lo sustituyas por uno inventado). Úsalo en la cabecera, el hero y el favicon. Tiene fondo blanco: colócalo sobre superficies blancas.

| Color | Hex orientativo | Significado |
|---|---|---|
| Azul noche | `#0B2545` | Operatividad nocturna y marina |
| Azul océano | `#133C68` | Seguridad y confianza institucional |
| Azul tecnológico | `#1769AA` | Precisión aeronáutica y normativa |
| Cian | `#38BDF8` | Haz de escaneo térmico |
| Verde forestal | `#1B7A43` | Corona forestal y conservación |
| Verde vivo | `#7AB929` | Sostenibilidad y ODS |
| Gris grafito | `#1F2937` | Sobriedad técnica |
| Blanco | `#FFFFFF` | Legibilidad en informes |

Estilo: tecnológico y ambiental, limpio, con mucho aire, tarjetas, cifras grandes y animaciones suaves. Motivos propios permitidos: ondas oceánicas, curvas de nivel y haz de escaneo térmico.

## 4. Identidad de la empresa

- **Denominación social:** Aero-CLID Archipiélago S.L. **Nombre comercial:** Aero-CLID Archipiélago.
- **Eslogan:** «Más vale Aero-CLID volando que bosque quemando».
- **Nombre:** *Aero* = el espacio aéreo y la perspectiva cenital, desde la cumbre hasta la orilla del mar. *CLID* = Cristóbal, Lidia, Irene y David. *Archipiélago* = las Islas Canarias. La urgencia: los cambios en las masas de aire cálido de los vientos del Este desplazan al alisio, vital para la laurisilva, bosque de la era terciaria que sobrevive en la Macaronesia. El nombre simboliza unión, anticipación y resiliencia.
- **Eslogan, justificación:** adapta «Más vale pájaro en mano que ciento volando» y aprovecha la memoria colectiva; rima y musicalidad; los gerundios expresan vigilancia continua; contrasta una acción preventiva y económica con una consecuencia irreversible; «quemando» activa la urgencia. Idea asociada: «el mejor incendio es aquel que no ocurre».
- **Logotipo:** dron con cámara y sensores en plano cenital, haz celeste sobre Tenerife con un árbol autóctono (pino canario y laurisilva), resto del archipiélago, óvalo dinámico, tipografía robusta y ondas oceánicas. Versátil para vallas, vehículos, tarjetas, uniformes, documentos, web y reproducción monocroma.
- **Misión:** proporcionar servicios aéreos de observación técnica, radiometría térmica y análisis geoespacial para la prevención del riesgo forestal en Canarias, entregando datos de alta precisión al Puesto de Mando Avanzado (PMA) e impulsando la I+D ecocompatible.
- **Visión:** ser la empresa canaria de referencia en servicios auxiliares con drones para la protección del medio natural y de infraestructuras críticas, por excelencia operativa y cumplimiento de la normativa AESA.
- **Aportación:** apoyo a la seguridad de las brigadas terrestres (BRIFOR / EIRIF); información analítica para clientes públicos y privados; preservación de la biodiversidad sin contaminar el suelo volcánico.
- **8 valores:** seguridad operacional ante todo; rigor científico y veracidad; coordinación y subordinación técnica a la autoridad de emergencia; compromiso ambiental real; transparencia y privacidad (RGPD); igualdad de oportunidades; innovación responsable; responsabilidad mercantil.

## 5. Contenido de cada página

### index.html (portada)
Hero con logotipo, eslogan, subtítulo "Vigilancia térmica y cartografía GIS para la prevención de incendios forestales en Canarias" y botones "Ver servicios" y "Plan de empresa". Cifras destacadas: modelo en 2 fases · 4 socios · hasta 59 min de autonomía (Matrice 5T, dato del fabricante) · 6 ODS. Después: el problema, la propuesta diferencial, resumen de las dos fases, a quién nos dirigimos y llamada al contacto.

**Propuesta diferencial:** no vendemos vuelos genéricos de dron, sino análisis térmico radiométrico geoespacial ya procesado (ortomosaicos y coordenadas) para decidir en emergencias, cubriendo la vigilancia nocturna en terrenos abruptos, donde no vuelan helicópteros y los retenes tardan en llegar, e impulsando I+D ecocompatible.

### servicios.html
**Fase 1 · Servicio comercial inmediato:** vigilancia aérea preventiva; inspección térmica radiométrica de puntos calientes (*hotspots*) de noche o bajo humo denso; cartografía GIS de masas forestales e infraestructuras críticas; verificación de fajas de seguridad en tendidos eléctricos.
Flujo (línea de pasos): 1) pre-vuelo y espacio aéreo en ENAIRE Drones → 2) patrullaje térmico → 3) envío inmediato de coordenadas al CECOES 112 / PMA → 4) procesado GIS y entrega de ortomosaicos térmicos.

**Fase 2 · I+D experimental (en investigación):** estudio de drones de carga pesada para aplicar extintores biodegradables (como hidrogeles) en conatos de difícil acceso. Una línea que se podrá proponer en el futuro a administraciones y a centros como la ULL, sin acuerdo ni convenio firmado. Pasos: ensayos con carga inerte en recinto cerrado → ecotoxicidad sobre suelo volcánico y pino canario → autorizaciones de AESA y del PMA.

**Modalidades de precio** (todas con "Consultar presupuesto"): jornada de 8 horas; cuota mensual de disponibilidad o retén (administraciones y energéticas); presupuesto por hectárea o proyecto cerrado (fincas, resorts, aseguradoras).

**Flota prevista** (en alquiler o *renting*; tarjetas técnicas):

| Fase | Plataforma | Datos |
|---|---|---|
| 1 | DJI Matrice 5T | Térmico radiométrico 1280 × 1024, IP55, hasta 59 min |
| 1 | DJI Matrice 4T / 30T | Térmico 640 × 512, plataformas industriales de respuesta rápida |
| 2 | DJI FlyCart 30 | Hasta 30 kg con doble batería o cabrestante; dimensión característica 3,085 m |
| 2 (referente) | DJI Agras T50 | Pulverización agrícola, 40 L, MTOM 92 kg; solo comparativo |

**Normativa y seguridad:**
- Registro de operador UAS: RD 517/2024 y Reglamento de Ejecución (UE) 2019/947.
- En categoría Abierta está prohibido soltar material. Dispersar cargas exige categoría Específica y autorización de AESA.
- La PDRA-S01[F] de AESA (dispersión de productos agrícolas y forestales) admite aeronaves de hasta 3 m. El FlyCart 30 (3,085 m) la supera y requiere SORA completo.
- Protocolo de actuación de aeronaves pilotadas por control remoto en situaciones de Protección Civil: Decreto 17/2026, de 2 de marzo (BOC núm. 046, de 9 de marzo de 2026), incorporado al PLATECA.
- Subordinación al Director Técnico de Extinción en el PMA, coordinación con ENAIRE y aterrizaje inmediato ante cualquier medio aéreo tripulado.
- RGPD en la captación y custodia de imágenes.
- Mantenimiento: inspecciones pre y post vuelo, libro de mantenimiento, estanqueidad de depósitos de ensayo y reciclaje certificado de baterías LiPo con gestores autorizados en Canarias (Ley 7/2022).

### equipo.html
Cuatro tarjetas del mismo tamaño y jerarquía (25 % y 1.000 € cada socio), con avatar de iniciales:
- **Lidia Luque López — Comercial, Financiera y Alianzas.** Tesorería, licitaciones (Ley 9/2017), gestoría, captación B2G/B2B, patrocinadores, financiación, alianzas, entidades formadoras y subvenciones. La coordinación de cursos no implica impartir formación ni operar drones sin la cualificación correspondiente.
  - Perfil desplegable. Formación: CFGS Coordinación de Emergencias y Protección Civil (en curso, fin previsto junio 2027); Técnico en Atención a Personas en Situación de Dependencia (CIFP Los Gladiolos, 2025); Certificado de Profesionalidad en Gestión Comercial de Ventas nivel 3 (2013); TS Administración y Finanzas (IES César Manrique, 2013); TS Agencias de Viajes (IES Virgen de la Candelaria, 2007).
  - Complementaria: Cambio climático y salud (Fundación General ULL, 40 h, nota 10, 2026); tres cursos de 25 h sobre competencias blandas, gestión de equipos y gestión del tiempo (2026); Transformación digital (SEPE, 60 h, 2025); Vigilancia y seguridad privada SEA029_2 (60 h, 2023); cursos de inglés B1 (120 h) y B2 parte 1 (60 h), **formación cursada, sin acreditación oficial de nivel**; carné de conducir.
  - Experiencia: voluntaria de Protección Civil de El Rosario (2025–actualidad, más de 100 h; EU MODEX Tenerife 2025 en Garachico, 10 h certificadas); prácticas en la Residencia de mayores Ofra (2025); atención comercial en Amarca, Beauty Brands Canarias y Chiqui Chic (2013–2022); Media Markt (2013); administrativa en NewTeks (2012); agente de reservas en Viajes Marsans, Mundicolor y Traveltool (2007–2011).
- **Cristóbal Rubes Gómez — Operaciones de Vuelo y Seguridad (UAS Ops).** Manual de Operaciones AESA, coordinación con ENAIRE, SORA/PDRA, piloto al mando y mantenimiento de flota.
- **Irene Padrón Ribera — Sostenibilidad Ambiental y Control de Insumos.** RSC, indicadores ODS, fichas SDS/CLP e impacto ecológico.
- **David Pérez Brito — Tecnología y Procesamiento Geoespacial.** Software GIS, fotogrametría, ortomosaicos térmicos, calibración infrarroja y RGPD/LOPD.

Para Cristóbal, Irene y David deja un comentario `<!-- TODO: formación y experiencia -->`, sin texto de relleno visible.

**Organigrama** (HTML y CSS, no imagen), 4 niveles: Junta General de Socios (4 × 25 %) → Administrador/a Único/a (representación ante AESA, notaría, AEAT y bancos) → 4 direcciones: Comercial, Financiera y Alianzas (Lidia); Operaciones Aéreas y Seguridad (Cristóbal); Sostenibilidad Ambiental e I+D (Irene); Tecnología y GIS (David) → soporte externo: gestoría laboral y fiscal, consultoría AESA y SPRL ajeno.

**Matriz de polivalencia** (función: responsable → sustituto): Licitaciones y gestión comercial: Lidia → Irene. Planificación de vuelo y AESA: Cristóbal → David. Piloto al mando: Cristóbal → David (el sustituto necesita la cualificación correspondiente). Evaluación ambiental y fichas CLP: Irene → Lidia. Datos térmicos y GIS: David → Cristóbal. Contabilidad y facturación: Lidia → gestoría externa.

### plan-de-empresa.html
Página larga con índice lateral fijo (desplegable en móvil), sección activa resaltada, barra de progreso, botón "Imprimir / guardar PDF" y hoja de estilos de impresión. Los **12 apartados**:

**1. Idea de negocio.** Evolución: el planteamiento inicial era la intervención nocturna con drones y cargas biodegradables; por inversión y normativa se reestructuró como *Lean Start-up* en dos fases. Resume las fases.
Público objetivo: **B2G, 70 % estimado** (Cabildo de Tenerife: Medio Natural, BRIFOR, Seguridad y Emergencias; Gobierno de Canarias: DG de Emergencias, CECOES 112, EIRIF; Consorcio de Bomberos de Tenerife; ayuntamientos con masa forestal) y **B2B, 30 % estimado**.
Competencia: 14 drones en el Cabildo de Tenerife y 23 en el Gobierno de Canarias (GES y EIRIF), según el plan; operadores privados: Dron Services Canarias, Aerofox / Fox Seguridad, Canarias Dron y Tecnofly Canarias (sobre todo audiovisual, topografía e inspección convencional).
9 indicadores EMR (tarjetas): útil (necesidad real de prevención); innovadora (radiometría nocturna en GIS e I+D); hueco de mercado (noche, terreno abrupto y nichos B2B); rentabilidad (beneficio previsto de 5.008,62 € el año 1); dificultad media-alta (AESA y contratación pública, mitigada por las fases); conocimientos (formación en emergencias y perfiles en finanzas, GIS, operaciones y sostenibilidad); escasa competencia especializada; inversión reducida (renting; 4.000 € de capital y 17.500 € de necesidad total); legislación compleja (RD 517/2024, Reg. UE 2019/947, Ley 9/2017, Ley 7/2022, RGPD, Decreto 17/2026).

**2. Promotores y organigrama.** Resumen con enlace a `equipo.html`. Dos socios están desempleados: capitalización de la prestación (Pago Único del SEPE) para capital y gastos o RETA, y subvenciones del Servicio Canario de Empleo (SCE). No indiques quiénes son.

**3. Nombre, logotipo y eslogan.** Contenido del bloque 4 y paleta con muestras.

**4. Estudio de mercado.**
PESTEL: *Político*: apoyo institucional (SODECAN, Aval Canarias SGR, SCE), contratación pública y subordinación al PMA. *Económico*: alquiler y renting reducen el riesgo. *Sociocultural*: concienciación y demanda de prevención tras los grandes incendios. *Tecnológico*: sensores en rápida evolución; el renting evita la obsolescencia. *Ecológico*: Ley 7/2022, reciclaje e insumos biodegradables. *Legal*: RD 517/2024, Reg. UE 2019/947, Ley 9/2017 y SORA para cargas.
5 fuerzas de Porter: competencia en el nicho medio-baja; nuevos entrantes baja-media (AESA, manual, seguros, conocimientos, inversión); sustitutivos media (helicópteros, que según el plan no operan de noche en este terreno; torres y cámaras; patrullas; satélite); proveedores media (varios fabricantes y empresas de renting, liderazgo de DJI); clientes alta en B2G (pliegos) y media en B2B.
5 nichos B2B en Tenerife: energéticas (fajas de seguridad; REE, Endesa / e-distribución); montes privados y custodia (fincas de medianías, Fundación Foresta); turismo en interfaz forestal (perímetros de autoprotección; p. ej. Abama Resort, Buenavista Golf, hoteles rurales); contratistas ambientales B2B2G (EULEN, Licuas, Talher, GESPLAN); aseguradoras (peritajes post-incendio; Agroseguro y privadas).

**5. DAFO y CAME.** Cuadrícula 2×2 interactiva con conmutador DAFO ↔ CAME.
- Debilidades: nueva creación sin historial en licitaciones; capital de 4.000 €; alta exigencia AESA; Fase 2 sin homologación. → Corregir: empezar en Fase 1 para crear historial; alquiler por servicio; Fase 2 como I+D.
- Amenazas: flotas públicas (14 y 23 drones); restricciones de espacio aéreo (CTR, Parques Nacionales); viento y calima en cumbre; burocracia en ayudas y concursos. → Afrontar: procedimientos operativos (SOP) meteorológicos; coordinación con ENAIRE y PMA; diversificar en B2B.
- Fortalezas: modelo *Lean*; equipo multidisciplinar; análisis térmico GIS; sostenibilidad real. → Mantener: capacidad comercial y financiera; polivalencia; sin *greenwashing*.
- Oportunidades: demanda de protección forestal; mercado B2B en Tenerife; Pago Único y SCE; Aval Canarias SGR y SODECAN. → Explotar: tramitar el Pago Único; pedir el aval; packs de auditoría de riesgo térmico para complejos turísticos.

**6. Cultura empresarial.** Misión, visión, aportación y 8 valores.

**7. RSC y Agenda 2030.** Igualdad de género, PRL adaptada al monte, formación continua y conciliación. Ley 7/2022: reciclaje de baterías LiPo, insumos biodegradables, modelo de servicio y renting (PaaS). Proveedores locales, tolerancia cero a la corrupción y veracidad comercial. ODS 8, 9, 12, 13, 15 y 17, con insignias propias (no los iconos oficiales).

**8. Marketing.** Posicionamiento: alta calidad técnica y precio competitivo-medio. Mapa SVG precio (eje X) / calidad (eje Y) con Aero-CLID y los operadores generalistas, rotulado "Posicionamiento objetivo, valoración propia del equipo". Las flotas públicas quedan fuera del mapa (sin precio de mercado; Aero-CLID actúa como recurso complementario).
Producto: Fase 1 comercial y Fase 2 I+D. Precio: coste más valor añadido; las tres modalidades. Distribución: canal directo y selectivo (licitaciones, contratos menores, reuniones B2B). Promoción: publicidad (web, LinkedIn, dossier; presupuesto de 800 € para publicidad y web); merchandising (rotulación, uniformes, documentos); promoción de ventas (packs de auditoría, demostraciones de informes GIS); fidelización (contratos anuales de retén y seguimiento); relaciones públicas (simulacros, jornadas, colaboración futura con la ULL y entidades ambientales); venta directa (Lidia Luque).
Plan a 60 días (línea temporal): dossier técnico; base de 25 contactos clave en Tenerife; reuniones técnicas; ofertas marco de auditoría preventiva.

**9. Forma jurídica.** S.L.: responsabilidad limitada y solvencia ante administraciones y empresas. Capital 4.000 € (4 × 1.000 €); al superar 3.000 € no se aplican las reglas especiales de las S.L. con capital inferior. IS al 15 % (nueva creación, primer periodo con base imponible positiva y el siguiente). Junta General y Administrador/a Único/a. Constitución telemática con DUE en la Ventanilla Única Empresarial de Tenerife, red CIRCE.

**10. Inversión y financiación.** Tablas y gráfico SVG.

| Inversiones iniciales (más de 1 año) | € |
|---|---|
| Equipos informáticos (material) | 2.000 |
| Software GIS y licencias (intangible) | 1.200 |
| Registro de marca (intangible) | 200 |
| Equipamiento de campo (material) | 600 |
| **Total** | **4.000** |

| Gastos iniciales (menos de 1 año) | € |
|---|---|
| Constitución y notaría | 600 |
| Seguros AESA y responsabilidad civil | 1.200 |
| Publicidad y web | 800 |
| Consultoría AESA | 1.500 |
| Fondo de alquiler / renting | 3.000 |
| Suministros | 900 |
| **Total** | **8.000** |

Necesidad total: 4.000 + 8.000 + 5.500 (fondo de maniobra) = **17.500 €**.
Financiación: propia 4.000 € (22,86 %) y préstamo a largo plazo 13.500 € (77,14 %), tipo estimado 4,5 %, con aval de Aval Canarias SGR o fondos de SODECAN (previstos, no concedidos). Renting para drones; subvenciones SCE como posible refuerzo. Sin Business Angels ni *crowdfunding* al inicio, para que los promotores conserven el 100 % del capital.

**Simulador del umbral de rentabilidad** con deslizadores y campos numéricos:
- Precio por jornada (inicial 750 €, ilustrativo), coste variable por jornada (200 €), costes fijos anuales (27.107,50 € = 18.000 personal y RETA + 7.500 servicios y seguros + 1.000 amortización + 607,50 intereses), jornadas previstas (60).
- Jornadas de equilibrio = ceil(fijos / (precio − variable)). Facturación de equilibrio = fijos / (1 − variable/precio), sin redondear el margen.
- Resultado antes de impuestos = jornadas × (precio − variable) − fijos.
- Con los valores iniciales debe dar **50 jornadas**, **36.964,77 €** y **5.892,50 €**.
- Si precio ≤ variable, muestra un aviso en lugar de un número. Incluye gráfico de ingresos frente a costes y botón "Restablecer".

**11. Análisis contable.** Cuenta de resultados previsional del año 1, con tabla y gráfico de cascada SVG:

| Concepto | € |
|---|---|
| Ingresos de explotación | 45.000,00 |
| Alquileres de equipos y consumibles | −12.000,00 |
| Personal y RETA | −18.000,00 |
| Servicios exteriores y seguros | −7.500,00 |
| Amortización | −1.000,00 |
| **EBIT** | **6.500,00** |
| Intereses (4,5 % de 13.500) | −607,50 |
| **Resultado antes de impuestos** | **5.892,50** |
| Impuesto sobre Sociedades (15 %) | −883,88 |
| **Beneficio neto** | **5.008,62** |

Balance inicial previsional (usa estas cifras literalmente):

| Activo | € | Patrimonio neto y pasivo | € |
|---|---|---|---|
| Inmovilizado intangible | 1.400 | Capital social | 4.000 |
| Inmovilizado material | 2.600 | Deudas a largo plazo | 13.500 |
| Gastos de constitución diferidos | 8.000 | Pasivo corriente | 0 |
| Banco y tesorería | 5.500 | | |
| **Total activo** | **17.500** | **Total PN y pasivo** | **17.500** |

Tesorería: indica que se prevén 5.500 € de saldo inicial como colchón ante retrasos de cobro B2G. No inventes la tabla mensual; deja `<!-- TODO: plan de tesorería enero-diciembre -->`.

**12. Desarrollo técnico y normativa.** Flujo de ambas fases, flota, mantenimiento y normativa (reutiliza lo de `servicios.html`).

### contacto.html
Formulario (nombre, entidad, correo, tipo de cliente, servicio de interés, mensaje y casilla de privacidad) con validación. Indica claramente que es de demostración: no envía ni guarda datos, solo muestra una confirmación que lo dice.

### aviso-legal.html
Naturaleza académica y simulada; el formulario no recoge datos; marcas citadas propiedad de sus titulares, sin vinculación; logotipo creado con herramientas de IA.

### 404.html
Mensaje breve con el estilo de la marca y enlace al inicio (comprueba que cargue bien estilos bajo la ruta del repositorio en GitHub Pages).

## 6. Método de trabajo y verificación

1. Revisa el repositorio sin borrar nada. Crea la estructura, los estilos comunes y después las páginas.
2. Comprueba: las sumas y cifras coinciden con este documento; los cuatro valores del simulador; no hay enlaces rotos, rutas absolutas, errores de consola ni datos personales.
3. Si dispones de Playwright o un navegador, haz capturas a 1440 px y 390 px, revisa que no haya desbordamientos horizontales y corrige lo que falle. Si no, dime que no lo has podido comprobar visualmente.
4. Haz commits en español y sube los cambios.
5. Termina con: resumen breve, lista de pendientes y pasos exactos, pensados para hacerlos desde una tablet, para llevar los cambios a `main` y activar GitHub Pages (Settings → Pages → Deploy from a branch → `main` / root).
