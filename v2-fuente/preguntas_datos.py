# -*- coding: utf-8 -*-
"""Preguntas frecuentes, agrupadas por bloques."""
from datos import BENEFICIO, CAPITAL_SOCIAL, INGRESOS, NECESIDAD_TOTAL, euro

BLOQUES = [
    ("El proyecto", "proyecto", [
        ("¿Aero-CLID Archipiélago es una empresa real?",
         "<p>No. Es una <strong>empresa simulada</strong> creada para el módulo de "
         "Empresa e Iniciativa Emprendedora del CIFP Los Gladiolos. No está "
         "constituida, no tiene personalidad jurídica, no está inscrita en ningún "
         "registro mercantil y no presta servicios de ningún tipo. Todo lo que hay "
         "en esta web —servicios, cifras, plazos y previsiones— es un ejercicio "
         "formativo.</p>"),
        ("¿Entonces se puede contratar algo?",
         "<p>No. No hay oferta comercial ni propuesta contractual. El formulario de "
         "la página de contacto es una demostración que no envía ni guarda nada: la "
         "validación ocurre dentro del navegador y el mensaje de confirmación es "
         "solo visual.</p>"),
        ("¿Por qué hay dos versiones de la web?",
         "<p>La primera versión se construyó siguiendo el plan de empresa al pie de "
         "la letra. Esta segunda se ha rehecho desde cero con otro diseño, más "
         "apartados y gráficos propios, para comparar las dos y quedarse con lo "
         "mejor de cada una. Las cifras son las mismas en las dos, porque salen del "
         "mismo plan.</p>"),
        ("¿De dónde salen las cifras?",
         "<p>Del plan de empresa del módulo. Son <strong>previsiones académicas</strong> "
         "elaboradas por el equipo: %s de necesidad inicial, %s de capital social, "
         "%s de ingresos previstos y %s de beneficio neto en el año 1. No proceden "
         "de contabilidad real porque no hay actividad real.</p>"
         % (euro(NECESIDAD_TOTAL, 0), euro(CAPITAL_SOCIAL, 0), euro(INGRESOS, 0),
            euro(BENEFICIO))),
    ]),
    ("Los servicios", "servicios", [
        ("¿Qué diferencia hay entre la Fase 1 y la Fase 2?",
         "<p>La <strong>Fase 1</strong> es el servicio comercial previsto de arranque: "
         "vigilancia aérea preventiva, inspección térmica radiométrica, cartografía "
         "GIS y verificación de fajas de seguridad. Es viable en lo legal y en lo "
         "económico desde el primer día.</p>"
         "<p>La <strong>Fase 2</strong> es una línea de I+D experimental sobre cargas "
         "biodegradables. <strong>No es un servicio contratable</strong> y no existe "
         "ningún acuerdo ni convenio firmado con la Universidad de La Laguna, el "
         "CSIC ni ningún otro organismo.</p>"),
        ("¿Qué se entrega exactamente después de un vuelo?",
         "<p>Dos cosas en momentos distintos. Durante la operación, las "
         "<strong>coordenadas de los puntos calientes</strong> con su temperatura, "
         "transmitidas al CECOES 112 y al Puesto de Mando Avanzado. Después, el "
         "<strong>ortomosaico térmico georreferenciado</strong> y el informe, ya "
         "procesados, en un formato que se pueda cargar en un sistema de "
         "información geográfica.</p>"),
        ("¿Por qué un sensor radiométrico y no una cámara térmica normal?",
         "<p>Una cámara térmica convencional da contraste: dice qué está más "
         "caliente que su entorno. Un sensor <strong>radiométrico</strong> da "
         "temperatura medida en cada píxel, así que permite fijar umbrales "
         "(«avísame por encima de tantos grados») y comparar vuelos de días "
         "distintos.</p>"),
        ("¿Hay precios publicados?",
         "<p>No. Las tarifas se fijarían por costes más valor añadido técnico y se "
         "estudiarían caso a caso. El plan de empresa trabaja con un precio "
         "ilustrativo de 750 € por jornada operativa de 8 horas para poder "
         "calcular el umbral de rentabilidad; no es una tarifa ofertada.</p>"),
        ("¿Se vuela de noche?",
         "<p>La vigilancia nocturna es precisamente el hueco que el proyecto quiere "
         "cubrir. En la práctica, cualquier operación nocturna exige los "
         "procedimientos y las autorizaciones correspondientes de AESA, que "
         "<strong>el proyecto no tiene</strong>: a fecha de hoy no se dispone de "
         "ninguna autorización obtenida.</p>"),
    ]),
    ("Normativa y seguridad", "normativa", [
        ("¿Tiene el proyecto autorizaciones de AESA?",
         "<p>No. <strong>No se dispone de ninguna autorización de AESA obtenida</strong>, "
         "ni de registro de operador UAS, ni de seguros contratados, ni de "
         "certificaciones. Las referencias normativas de esta web describen el marco "
         "que <em>resultaría aplicable</em> a una empresa de estas características, "
         "no un cumplimiento ya acreditado.</p>"),
        ("¿Se puede soltar agua o producto extintor desde un dron?",
         "<p>En categoría <strong>Abierta está prohibido soltar material</strong>. "
         "Dispersar cargas exige categoría <strong>Específica</strong> y autorización "
         "de AESA. Además, el escenario estándar PDRA-S01[F] admite aeronaves de "
         "hasta 3 m; el DJI FlyCart 30, con 3,085 m de dimensión "
         "característica, lo supera y requeriría un <strong>SORA completo</strong>.</p>"),
        ("¿Quién manda en un incendio?",
         "<p>El <strong>Director Técnico de Extinción</strong> en el Puesto de Mando "
         "Avanzado. Cualquier operación con dron queda subordinada a él, se coordina "
         "de forma continua con ENAIRE y <strong>aterriza de inmediato</strong> ante "
         "la presencia de cualquier medio aéreo tripulado. El marco canario es el "
         "Decreto 17/2026, de 2 de marzo, incorporado al PLATECA.</p>"),
        ("¿Qué pasa con las imágenes y la privacidad?",
         "<p>Las imágenes aéreas se tratarían conforme al <strong>RGPD</strong>, con "
         "control de accesos y plazos de conservación definidos. Esta web, por su "
         "parte, no usa cookies, ni almacenamiento local salvo la preferencia de "
         "tema, ni analítica, ni ningún recurso externo.</p>"),
    ]),
    ("El equipo y la empresa", "equipo", [
        ("¿Quiénes son los socios?",
         "<p>Cuatro socios fundadores con la misma participación: el 25 % del "
         "capital y 1.000 € aportados cada uno. El acrónimo <strong>CLID</strong> "
         "reúne las iniciales de Cristóbal, Lidia, Irene y David. En la web no se "
         "publican teléfonos, correos personales, fotografías ni currículums.</p>"),
        ("¿Por qué una Sociedad Limitada y no autónomos?",
         "<p>Porque limita la responsabilidad al capital aportado y proyecta "
         "solvencia ante administraciones y empresas, que es donde está el 70 % "
         "estimado del mercado objetivo. Con 4.000 € de capital se superan los "
         "3.000 €, así que no se aplican las reglas especiales de las sociedades "
         "constituidas por debajo de esa cifra.</p>"),
        ("¿Qué pasa si falta una persona clave?",
         "<p>Para eso está la <strong>matriz de polivalencia</strong>: cada función "
         "crítica tiene un responsable y un sustituto directo. La única excepción "
         "importante es el puesto de piloto al mando, donde el sustituto necesita "
         "tener la cualificación correspondiente; no basta con la disponibilidad.</p>"),
    ]),
    ("Esta web", "web", [
        ("¿Funciona sin conexión?",
         "<p>Sí. Es un sitio estático sin ningún recurso externo: ni tipografías "
         "remotas, ni bibliotecas, ni mapas, ni vídeos incrustados. Todo —estilos, "
         "guion, imágenes y gráficos— se sirve desde el propio repositorio, así que "
         "se puede abrir desde una carpeta local durante una presentación.</p>"),
        ("¿Y sin JavaScript?",
         "<p>También. El menú queda desplegado, los paneles de DAFO y CAME se "
         "muestran los dos a la vez y el simulador se sustituye por sus cifras de "
         "partida. Se pierde la interacción, no el contenido.</p>"),
        ("¿Los gráficos son imágenes?",
         "<p>No, son SVG generados a partir de las cifras del plan: se pueden "
         "ampliar sin perder nitidez y se adaptan al tema claro u oscuro. Bajo cada "
         "uno hay una <strong>tabla desplegable con los mismos datos</strong>, para "
         "que la información no dependa del color ni del puntero.</p>"),
    ]),
]

# Las cuatro que se repiten en la portada.
DESTACADAS = [
    BLOQUES[0][2][0],
    BLOQUES[1][2][0],
    BLOQUES[2][2][0],
    BLOQUES[0][2][1],
]
