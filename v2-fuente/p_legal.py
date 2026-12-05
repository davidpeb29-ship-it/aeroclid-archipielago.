# -*- coding: utf-8 -*-
"""Aviso legal."""
from datos import AMBITO, CENTRO, CICLO, CORREO, EMPRESA, MODULO
from web import documento, encabezado, esc, nota, seccion

APARTADOS = [
    ("1. Naturaleza académica y empresa simulada", """
        <p>Este sitio web forma parte de un <strong>proyecto académico</strong>
           realizado en el {centro} (Tenerife, Islas Canarias), dentro del
           {ciclo}, módulo de {modulo}.</p>
        <p><strong>{empresa} es una empresa simulada con fines educativos.</strong>
           No está constituida, no tiene personalidad jurídica, no está inscrita en
           ningún registro mercantil y no presta servicios reales de ningún tipo.</p>
        <p>Todos los contenidos —servicios, cifras, previsiones financieras, plazos
           y planes— son un ejercicio formativo y <strong>no constituyen una oferta
           comercial, una propuesta contractual ni asesoramiento
           profesional</strong>.</p>"""),
    ("2. Esta es la segunda versión del sitio", """
        <p>El repositorio del proyecto contiene dos versiones de la web. La primera
           se construyó siguiendo el plan de empresa; esta segunda se rehízo desde
           cero con otro diseño, apartados nuevos y gráficos propios. Las dos
           conviven a propósito, para poder compararlas en clase.</p>
        <p>Las cifras económicas son <strong>idénticas en ambas versiones</strong>,
           porque proceden del mismo plan de empresa. Si alguna vez discreparan,
           manda el plan.</p>"""),
    ("3. Datos de contacto de muestra", """
        <p>La dirección <code>{correo}</code> y la referencia «{ambito}» son
           <strong>datos de muestra</strong>. El dominio <code>.example</code> está
           reservado para documentación y ejemplos, por lo que esa dirección no
           existe ni recibe correo.</p>
        <p>En este sitio <strong>no se publican teléfonos, direcciones postales,
           correos personales, fotografías ni currículums</strong> de las personas
           del equipo.</p>"""),
    ("4. El formulario no recoge datos", """
        <p>El formulario de la página de contacto es una <strong>demostración</strong>.
           No envía información a ningún servidor y <strong>no almacena absolutamente
           nada</strong>: no hay base de datos, ni servicio de correo, ni cookies, ni
           herramientas de analítica o seguimiento. La validación se ejecuta por
           completo dentro del navegador y el mensaje de confirmación es únicamente
           visual.</p>
        <p>El único dato que este sitio guarda en el navegador es la
           <strong>preferencia de tema claro u oscuro</strong>, en el almacenamiento
           local del propio dispositivo. No se envía a ninguna parte y se puede
           borrar vaciando los datos del sitio.</p>"""),
    ("5. Opiniones y casos de uso simulados", """
        <p>La página de casos de uso contiene <strong>opiniones simuladas</strong>
           firmadas por perfiles inventados, y <strong>escenarios de ejemplo</strong>
           que describen cómo se usaría cada servicio.</p>
        <p>No son reseñas reales ni trabajos realizados: la empresa no existe y no ha
           prestado ningún servicio. Ninguna opinión se atribuye a una persona o
           entidad real, y ningún caso se refiere a un cliente, una zona o un
           incendio concreto.</p>"""),
    ("6. Propiedad intelectual y marcas de terceros", """
        <p>Los textos, los gráficos SVG y el diseño de este sitio se han elaborado
           para el proyecto académico. Las <strong>marcas, nombres comerciales y
           logotipos citados son propiedad de sus respectivos titulares</strong> y se
           mencionan únicamente con finalidad informativa, descriptiva o comparativa,
           en el contexto de un trabajo de clase.</p>
        <p><strong>No existe vinculación, patrocinio, colaboración ni relación
           comercial alguna</strong> con las entidades mencionadas, sean públicas o
           privadas. Cuando se citan organismos o empresas, se hace exclusivamente a
           título de <strong>público objetivo, cliente potencial o referencia
           técnica</strong>. En ningún caso son clientes, colaboradores ni
           proveedores, y no se utilizan sus logotipos.</p>
        <p>Las insignias de los Objetivos de Desarrollo Sostenible que aparecen en el
           plan de empresa son un <strong>diseño propio</strong>; no son los iconos
           oficiales de Naciones Unidas y no existe vinculación con dicha
           organización.</p>"""),
    ("7. Logotipo", """
        <p>El logotipo de Aero-CLID Archipiélago ha sido creado con
           <strong>herramientas de inteligencia artificial</strong> para este
           proyecto académico.</p>"""),
    ("8. Situación regulatoria", """
        <p>A fecha de publicación de este sitio, el proyecto <strong>no dispone de
           ninguna autorización de AESA obtenida</strong>, ni de registro de operador
           UAS, ni de seguros contratados, ni de certificaciones o premios de ningún
           tipo.</p>
        <p>Las referencias normativas (RD 517/2024, Reglamento de Ejecución (UE)
           2019/947, Ley 9/2017, Ley 7/2022, RGPD y Decreto 17/2026) describen el
           <strong>marco que resultaría aplicable</strong> a una empresa de estas
           características, no un cumplimiento ya acreditado.</p>
        <p>La <strong>Fase 2</strong> del proyecto es una línea de investigación y
           desarrollo experimental. <strong>No es un servicio contratable</strong> y
           <strong>no existe ningún acuerdo ni convenio firmado</strong> con la
           Universidad de La Laguna, el CSIC ni ningún otro organismo.</p>"""),
    ("9. Exactitud de los contenidos", """
        <p>Las cifras económicas son <strong>previsiones académicas</strong>
           elaboradas por el equipo para el módulo y no proceden de contabilidad
           real. Los datos técnicos de las aeronaves proceden de la documentación
           pública de sus fabricantes y pueden variar.</p>
        <p>El mapa de posicionamiento del apartado de marketing sitúa
           <strong>tipos de oferta, no empresas concretas</strong>, y es una
           valoración propia del equipo referida a un nicho específico. Los niveles
           del análisis de las cinco fuerzas también son estimaciones propias.</p>"""),
    ("10. Enlaces y responsabilidad", """
        <p>Este sitio es <strong>estático y no incorpora recursos externos</strong>:
           todo el código, los estilos, las imágenes y los gráficos se sirven desde el
           propio repositorio. No hay tipografías remotas, ni bibliotecas de terceros,
           ni mapas o vídeos incrustados.</p>
        <p>Las personas autoras no asumen responsabilidad por el uso que terceros
           hagan de la información aquí publicada, que tiene carácter exclusivamente
           educativo. Si detectas algún dato que consideres incorrecto o inadecuado,
           puedes indicarlo a través del repositorio del proyecto.</p>"""),
]


def construye():
    partes = [encabezado(
        "Aviso legal",
        "Información sobre la naturaleza de este sitio web, sobre el tratamiento de "
        "datos y sobre los límites de todo lo que aquí se publica.",
        [("index.html", "Inicio"), (None, "Aviso legal")])]

    interior = []
    for i, (titulo, texto) in enumerate(APARTADOS):
        interior.append('      <section class="apartado-legal" id="legal-%d">\n'
                        '        <h2>%s</h2>%s\n      </section>'
                        % (i + 1, esc(titulo),
                           texto.format(centro=esc(CENTRO), ciclo=esc(CICLO),
                                        modulo=esc(MODULO), empresa=esc(EMPRESA),
                                        correo=esc(CORREO), ambito=esc(AMBITO))))
    partes.append('  <section class="seccion seccion--lisa">\n'
                  '    <div class="contenedor contenedor--estrecho">\n'
                  + "\n".join(interior) + "\n    </div>\n  </section>")
    return documento(
        "Aviso legal · Aero-CLID Archipiélago",
        "Naturaleza académica del sitio, empresa simulada, datos de contacto de "
        "muestra, formulario sin recogida de datos, marcas de terceros y situación "
        "regulatoria.",
        "\n".join(partes), "")
