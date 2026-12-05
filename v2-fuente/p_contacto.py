# -*- coding: utf-8 -*-
"""Página de contacto con el formulario de demostración."""
from datos import AMBITO, CORREO, MODULO
from web import (cabeza, documento, encabezado, esc, icono, lista, nota, pasos,
                 seccion, tarjeta)

TIPOS = [
    "Administración pública (B2G)",
    "Compañía energética",
    "Monte privado o custodia del territorio",
    "Turismo en interfaz forestal",
    "Contratista ambiental",
    "Compañía aseguradora",
    "Centro educativo o de investigación",
    "Otro",
]
INTERESES = [
    "Vigilancia aérea preventiva",
    "Inspección térmica radiométrica de puntos calientes",
    "Cartografía GIS de masas forestales e infraestructuras",
    "Verificación de fajas de seguridad en tendidos eléctricos",
    "Información general sobre el proyecto",
]


def _opciones(items, vacio="Selecciona una opción"):
    ops = ['<option value="">%s</option>' % esc(vacio)]
    ops += ['<option value="%s">%s</option>' % (esc(t), esc(t)) for t in items]
    return "".join(ops)


def _formulario():
    return """      <form id="form-contacto" class="formulario" action="#enviado" method="post">
        <div class="resumen-errores" id="errores" role="alert" aria-labelledby="errores-t">
          <p id="errores-t">Revisa estos campos antes de enviar:</p>
          <ul role="list"></ul>
        </div>
        <div class="enviado-ok" id="enviado" role="status">
          <p>Formulario validado correctamente. <strong>Esto es una demostración
             académica:</strong> el mensaje no se ha enviado ni se ha almacenado en
             ningún sitio. No hay servidor, ni base de datos, ni correo detrás de
             este formulario.</p>
        </div>

        <div class="campo">
          <label for="nombre">Nombre <span class="obligatorio" aria-hidden="true">*</span></label>
          <input type="text" id="nombre" name="nombre" autocomplete="name"
                 aria-describedby="e-nombre" required>
          <p class="error-campo" id="e-nombre"></p>
        </div>

        <div class="campo">
          <label for="entidad">Entidad u organización</label>
          <input type="text" id="entidad" name="entidad" autocomplete="organization">
        </div>

        <div class="campo">
          <label for="correo">Correo electrónico <span class="obligatorio" aria-hidden="true">*</span>
            <span class="pista">Usa una dirección de ejemplo: no se envía nada.</span>
          </label>
          <input type="email" id="correo" name="correo" autocomplete="email"
                 aria-describedby="e-correo" required>
          <p class="error-campo" id="e-correo"></p>
        </div>

        <div class="campo">
          <label for="tipo">Tipo de cliente <span class="obligatorio" aria-hidden="true">*</span></label>
          <select id="tipo" name="tipo" aria-describedby="e-tipo" required>[[tipos]]</select>
          <p class="error-campo" id="e-tipo"></p>
        </div>

        <div class="campo">
          <label for="interes">Servicio de interés</label>
          <select id="interes" name="interes">[[intereses]]</select>
        </div>

        <div class="campo">
          <label for="mensaje">Mensaje <span class="obligatorio" aria-hidden="true">*</span>
            <span class="pista">Cuéntanos la superficie, el terreno y la ventana
              horaria. Por favor, no escribas datos personales reales.</span>
          </label>
          <textarea id="mensaje" name="mensaje" aria-describedby="e-mensaje" required></textarea>
          <p class="error-campo" id="e-mensaje"></p>
        </div>

        <div class="campo">
          <div class="casilla">
            <input type="checkbox" id="acepto" name="acepto" aria-describedby="e-acepto" required>
            <label for="acepto">He leído y entiendo que este formulario es una
              <strong>demostración académica que no envía ni almacena datos</strong>.
              <span class="obligatorio" aria-hidden="true">*</span></label>
          </div>
          <p class="error-campo" id="e-acepto"></p>
        </div>

        <p class="formulario__nota"><span class="obligatorio" aria-hidden="true">*</span>
           Los campos marcados con un asterisco son obligatorios.</p>

        <div class="acciones">
          <button type="submit" class="boton boton--primario">Enviar (demostración)</button>
          <button type="reset" class="boton boton--secundario">Limpiar</button>
        </div>
      </form>"""


def construye():
    from web import rellena
    lateral = (
        tarjeta("Datos de contacto de muestra",
                '<p><strong>%s</strong><br><span style="color:var(--tinta-3)">Correo de muestra</span></p>'
                '<p><strong>%s</strong><br><span style="color:var(--tinta-3)">Ámbito de operación</span></p>'
                '<p class="sin-margen"><strong>Empresa simulada</strong><br>'
                '<span style="color:var(--tinta-3)">Proyecto académico del módulo de %s</span></p>'
                % (esc(CORREO), esc(AMBITO), esc(MODULO)), "sobre")
        + tarjeta("Antes de escribir",
                  lista(["La <strong>Fase 1</strong> es el servicio previsto de arranque.",
                         "La <strong>Fase 2</strong> es I+D experimental y "
                         "<strong>no se puede contratar</strong>.",
                         "Los presupuestos se estudiarían caso a caso: no publicamos "
                         "tarifas.",
                         "Nada de lo que escribas sale de tu navegador."]), "aviso")
        # Tercera ficha: equilibra la columna lateral con el formulario, que es
        # bastante más alto, y responde a la duda inmediata de quien escribiría.
        + tarjeta("Qué pasaría después",
                  pasos([("Lectura del caso",
                          "Superficie, tipo de terreno y ventana horaria: con eso se "
                          "sabe si el encargo es de una noche o de varias."),
                         ("Propuesta de alcance",
                          "Número de pasadas, resolución y entregables, con el precio "
                          "por jornada del plan como referencia."),
                         ("Vuelo y entrega",
                          "Parte de vuelo, capas para sistema de información "
                          "geográfica e informe con la metodología.")],
                        fila=False, nivel=4), "brujula"))

    cuerpo = "\n".join([
        encabezado("Contacto",
                   "Cuéntanos qué necesitas y preparamos una propuesta de alcance "
                   "para la Fase 1. El formulario es una demostración: no envía ni "
                   "guarda nada.",
                   [("index.html", "Inicio"), (None, "Contacto")]),
        seccion("contacto", "lisa",
                '      <div class="contacto__rejilla">\n'
                '        <div>\n'
                + cabeza("contacto", "Escríbenos", "Formulario de demostración")
                + "\n          " + nota(
                    "<p>Este formulario forma parte de un proyecto académico: "
                    "<strong>no envía ni guarda ningún dato</strong>. Al pulsar el "
                    "botón solo verás un mensaje de confirmación en esta misma "
                    "página; nada sale de tu navegador. Por favor, no escribas datos "
                    "personales reales.</p>", "aviso", "Importante")
                + "\n" + rellena(_formulario(),
                                 tipos=_opciones(TIPOS),
                                 intereses=_opciones(INTERESES))
                + '\n        </div>\n'
                '        <aside class="contacto__lateral" aria-label="Información de contacto">\n'
                '          ' + lateral + '\n        </aside>\n      </div>'),
    ])
    return documento(
        "Contacto · Aero-CLID Archipiélago",
        "Formulario de contacto de demostración de un proyecto académico. No envía "
        "ni almacena datos. Correo de muestra y ámbito de operación.",
        cuerpo, "contacto.html")
