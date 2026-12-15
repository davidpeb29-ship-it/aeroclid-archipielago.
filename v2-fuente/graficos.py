# -*- coding: utf-8 -*-
"""Gráficos SVG propios, calculados con las cifras de datos.py.

Reglas que se respetan en todos ellos:
  · un solo eje de valores por gráfico (nunca doble escala);
  · leyenda siempre que haya dos o más series, y además rótulo directo;
  · marcas finas, rejilla discreta y color asignado a la entidad, no al orden;
  · cada marca lleva data-rotulo/data-valor para la capa de información;
  · bajo cada figura hay una tabla desplegable con los mismos datos, para que
    nunca dependan del puntero ni del color.
"""
from __future__ import annotations

from datos import (
    APORTACION_SOCIO, BAI, BENEFICIO, C_ALQUILERES, C_AMORTIZA, C_PERSONAL,
    C_SERVICIOS, CAPITAL_SOCIAL, D, EBIT, FIJOS_ANUALES, FONDO_MANIOBRA,
    GASTOS_INICIALES, IMPUESTO, INGRESOS, INTERESES, INVERSIONES,
    JORNADAS_MES, JORNADAS_PREV, MESES, NECESIDAD_TOTAL, PRECIO_JORNADA,
    PRESTAMO, SALDO_INICIAL, VARIABLE_JORNADA, euro, num, tesoreria,
)

SERIES = ("var(--serie-1)", "var(--serie-2)", "var(--serie-3)")


# --------------------------------------------------------------------------
# utilidades
# --------------------------------------------------------------------------
def esc(t: str) -> str:
    return (str(t).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def f(x) -> str:
    """Número para un atributo SVG: sin ceros ni comas sobrantes."""
    v = round(float(x), 2)
    return ("%g" % v)


def pct(parte, total, dec=2) -> str:
    v = (D(parte) / D(total)) * 100
    return num(v, dec) + " %"


def figura(id_, titulo, subtitulo, svg, pie, tabla, alto_min=None):
    """Envuelve un SVG con su título, su nota al pie y su tabla desplegable.

    `alto_min` es la anchura mínima que necesita el dibujo para que los
    rótulos sigan siendo legibles; por debajo de eso el lienzo se desplaza en
    horizontal en lugar de encoger la letra.
    """
    minw = ' style="--lienzo-min:%dpx"' % alto_min if alto_min else ""
    ley = ""
    if svg.startswith('<ul class="leyenda"'):
        corte = svg.index("</ul>") + 5
        ley, svg = svg[:corte], svg[corte:]
    return """<figure class="figura" id="{id}">
  <figcaption>
    <p class="figura__titulo">{titulo}</p>
    <p class="figura__sub">{sub}</p>
  </figcaption>
  {ley}
  <div class="figura__lienzo" tabindex="0" role="region" aria-label="{titulo} (gráfico desplazable)"{minw}>
{svg}
  </div>
  <p class="figura__pie">{pie}</p>
  <details class="desplegable figura__datos">
    <summary>Ver estos datos en una tabla</summary>
    <div class="desplegable__cuerpo">
{tabla}
    </div>
  </details>
</figure>""".format(id=id_, titulo=esc(titulo), sub=esc(subtitulo), ley=ley,
                    svg=svg, pie=pie, tabla=tabla, minw=minw)


def leyenda(items):
    li = "".join(
        '<li><i style="background:%s"></i>%s</li>' % (c, esc(t)) for t, c in items)
    return '<ul class="leyenda" role="list">%s</ul>' % li


def tabla_simple(encabezados, filas, cap=None, alinea_num=True):
    th = "".join('<th scope="col"%s>%s</th>'
                 % (' class="cifra-celda"' if alinea_num and i else "", esc(h))
                 for i, h in enumerate(encabezados))
    tr = []
    for fila in filas:
        celdas = ['<th scope="row">%s</th>' % esc(fila[0])]
        for c in fila[1:]:
            celdas.append('<td class="cifra-celda">%s</td>' % esc(c))
        tr.append("<tr>%s</tr>" % "".join(celdas))
    caption = "<caption>%s</caption>" % esc(cap) if cap else ""
    return ('<div class="tabla-envoltorio"><table>%s<thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>'
            % (caption, th, "".join(tr)))


# --------------------------------------------------------------------------
# 1 · Necesidad total de capital inicial (barra apilada al 100 %)
# --------------------------------------------------------------------------
def barra_apilada(partes, total, descripcion):
    """Barra apilada al 100 %.

    Los rótulos van fuera de la barra —nombre arriba, importe y peso abajo—
    porque ningún color de serie alcanza 4,5:1 con texto blanco encima.
    """
    W, H = 760, 200
    x0, barra_y, barra_h = 20, 58, 46
    ancho = W - 2 * x0
    piezas, x = [], float(x0)
    for i, (nombre, valor, color, nota) in enumerate(partes):
        w = float(ancho) * float(valor) / float(total)
        w_vis = w - (2.0 if i < len(partes) - 1 else 0)
        piezas.append(
            '<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" '
            'data-rotulo="{n}" data-valor="{v}" data-extra="{e}"><title>{n}: {v}</title></rect>'
            .format(x=f(x), y=barra_y, w=f(max(w_vis, 1)), h=barra_h, c=color,
                    n=esc(nombre), v=esc(euro(valor, 0)),
                    e=esc("%s del total \u00b7 %s" % (pct(valor, total), nota))))
        cx = x + w / 2
        piezas.append(
            '<text class="g-nombre" x="{x}" y="{y}" text-anchor="middle">{t}</text>'
            .format(x=f(cx), y=barra_y - 16, t=esc(nombre)))
        piezas.append(
            '<text class="g-valor" x="{x}" y="{y}" text-anchor="middle">{t}</text>'
            .format(x=f(cx), y=barra_y + barra_h + 26, t=esc(euro(valor, 0))))
        piezas.append(
            '<text class="g-eje" x="{x}" y="{y}" text-anchor="middle">{t}</text>'
            .format(x=f(cx), y=barra_y + barra_h + 44, t=esc(pct(valor, total, 1))))
        x += w
    piezas.append('<line class="g-base" x1="{a}" y1="{y}" x2="{b}" y2="{y}"/>'
                  .format(a=x0, b=W - x0, y=barra_y + barra_h + 8))
    piezas.append('<text class="g-eje" x="{a}" y="{y}">0 €</text>'
                  '<text class="g-eje" x="{b}" y="{y}" text-anchor="end">{t}</text>'
                  .format(a=x0, b=W - x0, y=H - 6, t=esc(euro(total, 0))))
    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="{d}">{p}</svg>'
           .format(W=W, H=H, d=esc(descripcion), p="".join(piezas)))
    return leyenda([(n, c) for n, _, c, _ in partes]) + svg



def g_necesidad():
    partes = [
        ("Inversiones iniciales", INVERSIONES, SERIES[0],
         "Equipos, software GIS, marca y equipamiento de campo"),
        ("Gastos iniciales", GASTOS_INICIALES, SERIES[1],
         "Constitución, seguros, publicidad, consultoría, renting y suministros"),
        ("Fondo de maniobra", FONDO_MANIOBRA, SERIES[2],
         "Colchón de tesorería para los retrasos de cobro"),
    ]
    svg = barra_apilada(partes, NECESIDAD_TOTAL,
                        "Reparto de la necesidad total de capital inicial de "
                        + euro(NECESIDAD_TOTAL, 0))
    filas = [(n, euro(v, 0), pct(v, NECESIDAD_TOTAL)) for n, v, _, _ in partes]
    filas.append(("Necesidad total", euro(NECESIDAD_TOTAL, 0), "100,00\u00a0%"))
    return figura(
        "g-necesidad",
        "Necesidad total de capital inicial: %s" % euro(NECESIDAD_TOTAL, 0),
        "Inversiones a más de un año, gastos del primer ejercicio y colchón de tesorería",
        svg,
        "Previsión académica del plan de empresa. Las tres partidas suman la "
        "necesidad total: %s + %s + %s = %s."
        % (euro(INVERSIONES, 0), euro(GASTOS_INICIALES, 0),
           euro(FONDO_MANIOBRA, 0), euro(NECESIDAD_TOTAL, 0)),
        tabla_simple(["Partida", "Importe", "Peso"], filas,
                     "Necesidad total de capital inicial"),
        alto_min=560)
# --------------------------------------------------------------------------
# 2 · Estructura de financiación (barra apilada)
# --------------------------------------------------------------------------
def g_financiacion():
    partes = [
        ("Financiación propia", CAPITAL_SOCIAL, SERIES[0],
         "Capital social: 4 aportaciones de %s" % euro(APORTACION_SOCIO, 0)),
        ("Préstamo a largo plazo", PRESTAMO, SERIES[1],
         "Tipo estimado del 4,5\u00a0% · aval previsto, no concedido"),
    ]
    svg = barra_apilada(partes, NECESIDAD_TOTAL,
                        "Estructura de financiación de la necesidad inicial")
    filas = [(n, euro(v, 0), pct(v, NECESIDAD_TOTAL)) for n, v, _, _ in partes]
    filas.append(("Total financiado", euro(NECESIDAD_TOTAL, 0), "100,00\u00a0%"))
    return figura(
        "g-financiacion",
        "Estructura de financiación",
        "Cómo se cubren los %s de necesidad inicial" % euro(NECESIDAD_TOTAL, 0),
        svg,
        "El renting de las plataformas no aparece aquí porque no genera deuda: "
        "es un gasto corriente del ejercicio. El aval y los fondos públicos "
        "están <strong>previstos, no concedidos</strong>.",
        tabla_simple(["Fuente", "Importe", "Peso"], filas,
                     "Estructura de financiación prevista"),
        alto_min=560)
# --------------------------------------------------------------------------
# 3 · Umbral de rentabilidad (tres series de líneas)
# --------------------------------------------------------------------------
def g_umbral():
    W, H = 760, 400
    mi, md, ms, mb = 76, 28, 28, 52
    pw, ph = W - mi - md, H - ms - mb
    jmax, vmax = 80, 60000
    mu = PRECIO_JORNADA - VARIABLE_JORNADA
    j_eq = float(FIJOS_ANUALES) / float(mu)
    v_eq = j_eq * float(PRECIO_JORNADA)

    def X(j): return mi + pw * (float(j) / jmax)
    def Y(v): return ms + ph - ph * (float(v) / vmax)

    piezas = []
    # rejilla y eje de valores
    for v in range(0, vmax + 1, 10000):
        y = Y(v)
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(mi), f(y), f(mi + pw), f(y)))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="end">%s</text>'
                      % (f(mi - 10), f(y + 4), esc(num(D(v), 0) + " €")))
    # eje de jornadas
    for j in range(0, jmax + 1, 10):
        x = X(j)
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s" opacity=".55"/>'
                      % (f(x), f(ms), f(x), f(ms + ph)))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">%d</text>'
                      % (f(x), f(ms + ph + 20), j))
    piezas.append('<line class="g-base" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                  % (f(mi), f(ms + ph), f(mi + pw), f(ms + ph)))
    piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">Jornadas vendidas al año</text>'
                  % (f(mi + pw / 2), f(ms + ph + 42)))

    # zona de pérdidas / beneficio
    piezas.append('<rect x="%s" y="%s" width="%s" height="%s" fill="var(--alarma)" '
                  'opacity=".055"/>' % (f(mi), f(ms), f(X(j_eq) - mi), f(ph)))
    piezas.append('<rect x="%s" y="%s" width="%s" height="%s" fill="var(--bosque)" '
                  'opacity=".07"/>' % (f(X(j_eq)), f(ms), f(mi + pw - X(j_eq)), f(ph)))

    lineas = [
        ("Ingresos", SERIES[0], lambda j: float(PRECIO_JORNADA) * j),
        ("Costes totales", SERIES[1],
         lambda j: float(FIJOS_ANUALES) + float(VARIABLE_JORNADA) * j),
        ("Costes fijos", SERIES[2], lambda j: float(FIJOS_ANUALES)),
    ]
    for nombre, color, fn in lineas:
        d = "M %s %s L %s %s" % (f(X(0)), f(Y(fn(0))), f(X(jmax)), f(Y(fn(jmax))))
        piezas.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.5" '
                      'stroke-linecap="round"/>' % (d, color))
        piezas.append('<text class="g-valor" x="%s" y="%s" text-anchor="end" fill="%s">%s</text>'
                      % (f(X(jmax) - 4), f(Y(fn(jmax)) - 9), color, esc(nombre)))

    # punto de equilibrio
    piezas.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="var(--tinta-2)" '
                  'stroke-width="1.5" stroke-dasharray="5 4"/>'
                  % (f(X(j_eq)), f(Y(v_eq)), f(X(j_eq)), f(ms + ph)))
    piezas.append(
        '<circle cx="%s" cy="%s" r="7" fill="var(--tinta)" stroke="var(--superficie)" '
        'stroke-width="2.5" data-rotulo="Punto de equilibrio" data-valor="%s" '
        'data-extra="%s"><title>Punto de equilibrio: %s</title></circle>'
        % (f(X(j_eq)), f(Y(v_eq)), esc(euro(D(str(round(v_eq, 2))))),
           esc("%s jornadas exactas, %d jornadas completas"
               % (num(D(str(round(j_eq, 2))), 2), int(j_eq) + 1)),
           esc(euro(D(str(round(v_eq, 2)))))))
    # El rótulo cruza la línea de costes totales, así que lleva halo; y las
    # jornadas salen del cálculo, no escritas a mano.
    piezas.append('<text class="g-valor g-halo" x="%s" y="%s" text-anchor="end">%s</text>'
                  % (f(X(j_eq) - 12), f(Y(v_eq) - 12),
                     esc("%d jornadas · %s"
                         % (int(j_eq) + 1, euro(D(str(round(v_eq, 2))))))))
    # jornadas previstas
    piezas.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="var(--acento)" '
                  'stroke-width="1.5" stroke-dasharray="2 4"/>'
                  % (f(X(JORNADAS_PREV)), f(ms), f(X(JORNADAS_PREV)), f(ms + ph)))
    piezas.append('<text class="g-eje g-halo" x="%s" y="%s" fill="var(--acento)">%s</text>'
                  % (f(X(JORNADAS_PREV) + 6), f(ms + 16),
                     esc("%d previstas" % JORNADAS_PREV)))

    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="Umbral de '
           'rentabilidad: ingresos frente a costes según las jornadas vendidas">'
           '{p}</svg>'.format(W=W, H=H, p="".join(piezas)))
    svg = leyenda([(n, c) for n, c, _ in lineas]) + svg

    filas = []
    for j in (0, 20, 40, 49, 50, 60, 80):
        ing = D(PRECIO_JORNADA) * j
        cos = FIJOS_ANUALES + VARIABLE_JORNADA * j
        filas.append((num(D(j), 0), euro(ing, 0), euro(cos), euro(ing - cos)))
    return figura(
        "g-umbral",
        "Umbral de rentabilidad: 50 jornadas",
        "Con %s por jornada y %s de coste variable, cada jornada aporta %s de margen"
        % (euro(PRECIO_JORNADA, 0), euro(VARIABLE_JORNADA, 0), euro(mu, 0)),
        svg,
        "Jornadas de equilibrio = costes fijos ÷ (precio − coste variable) = "
        "%s ÷ %s = %s, que al redondear al alza son <strong>50 jornadas</strong>. "
        "Facturación de equilibrio = %s."
        % (euro(FIJOS_ANUALES), euro(mu, 0), num(D(str(round(j_eq, 2))), 2),
           euro(D(str(round(v_eq, 2))))),
        tabla_simple(["Jornadas", "Ingresos", "Costes totales", "Resultado"], filas,
                     "Ingresos y costes según las jornadas vendidas"),
        alto_min=600)


# --------------------------------------------------------------------------
# 4 · De los ingresos al beneficio neto (cascada)
# --------------------------------------------------------------------------
def g_cascada():
    SUB, MAS, MENOS = SERIES[0], "var(--bosque)", "var(--brasa)"
    # Cada paso lleva su nombre completo —que es el que va al título emergente
    # y a la tabla— y un nombre corto para el eje: girados, los nombres largos
    # se salían del gráfico por la izquierda.
    pasos = [
        ("Ingresos de explotación", "Ingresos", INGRESOS, "mas",
         "Previsión de 60 jornadas a %s" % euro(PRECIO_JORNADA, 0)),
        ("Alquileres y consumibles", "Alquileres", -C_ALQUILERES, "menos",
         "Renting de plataformas y consumibles"),
        ("Personal y RETA", "Personal", -C_PERSONAL, "menos",
         "%s al mes" % euro(C_PERSONAL / 12)),
        ("Servicios exteriores y seguros", "Servicios ext.", -C_SERVICIOS, "menos",
         "%s al mes" % euro(C_SERVICIOS / 12)),
        ("Amortización", "Amortización", -C_AMORTIZA, "menos",
         "No supone salida de caja"),
        ("EBIT", "EBIT", EBIT, "sub", "Resultado de explotación"),
        ("Intereses del préstamo", "Intereses", -INTERESES, "menos",
         "4,5 %% sobre %s" % euro(PRESTAMO, 0)),
        ("Resultado antes de impuestos", "BAI", BAI, "sub",
         "Base imponible del ejercicio"),
        ("Impuesto sobre Sociedades", "Impuesto", -IMPUESTO, "menos",
         "Tipo reducido del 15 %"),
        ("Beneficio neto", "Beneficio neto", BENEFICIO, "sub",
         "Resultado del año 1"),
    ]
    W, H = 760, 400
    mi, md, ms, mb = 76, 16, 34, 92
    pw, ph = W - mi - md, H - ms - mb
    vmax = 48000
    n = len(pasos)
    paso_w = pw / float(n)
    barra_w = min(46.0, paso_w * 0.62)

    def Y(v): return ms + ph - ph * (float(v) / vmax)

    piezas = []
    for v in range(0, vmax + 1, 8000):
        y = Y(v)
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(mi), f(y), f(mi + pw), f(y)))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="end">%s</text>'
                      % (f(mi - 10), f(y + 4), esc(num(D(v), 0) + " €")))

    acum = D("0")
    for i, (nombre, corto, valor, tipo, nota) in enumerate(pasos):
        cx = mi + paso_w * (i + 0.5)
        x = cx - barra_w / 2
        if tipo == "sub":
            desde, hasta, color = D("0"), valor, SUB
            acum = valor
        elif valor >= 0:
            desde, hasta, color = acum, acum + valor, MAS
            acum = hasta
        else:
            desde, hasta, color = acum + valor, acum, MENOS
            acum = desde
        y1, y2 = Y(max(desde, hasta)), Y(min(desde, hasta))
        alto = max(y2 - y1, 2.0)
        piezas.append(
            '<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" '
            'data-rotulo="{n}" data-valor="{v}" data-extra="{e}"><title>{n}: {v}</title></rect>'
            .format(x=f(x), y=f(y1), w=f(barra_w), h=f(alto), c=color, n=esc(nombre),
                    v=esc(euro(valor)), e=esc(nota)))
        # conector con el paso siguiente
        if i < n - 1 and pasos[i + 1][2] != "sub":
            piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s" '
                          'stroke-dasharray="3 3"/>'
                          % (f(x + barra_w), f(Y(acum)), f(cx + paso_w - barra_w / 2), f(Y(acum))))
        etiqueta = euro(valor, 0) if abs(valor) >= 1000 else euro(valor)
        if valor < 0:
            etiqueta = "−" + etiqueta.lstrip("−-")
        piezas.append('<text class="g-valor" x="%s" y="%s" text-anchor="middle">%s</text>'
                      % (f(cx), f(y1 - 8), esc(etiqueta)))
        # nombre girado bajo el eje
        piezas.append('<text class="g-nombre" transform="translate(%s %s) rotate(-40)" '
                      'text-anchor="end">%s</text>'
                      % (f(cx + 4), f(ms + ph + 16), esc(corto)))

    piezas.append('<line class="g-base" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                  % (f(mi), f(Y(0)), f(mi + pw), f(Y(0))))
    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="De los ingresos '
           'al beneficio neto previsto del año 1">{p}</svg>'
           .format(W=W, H=H, p="".join(piezas)))
    svg = leyenda([("Ingresos", MAS), ("Gastos", MENOS), ("Resultados", SUB)]) + svg

    filas = [(n_, euro(v), ("Resultado" if t == "sub" else ("Ingreso" if v >= 0 else "Gasto")))
             for n_, _c, v, t, _ in pasos]
    return figura(
        "g-cascada",
        "De los %s de ingresos a los %s de beneficio neto" % (euro(INGRESOS, 0), euro(BENEFICIO)),
        "Cuenta de pérdidas y ganancias previsional del año 1, paso a paso",
        svg,
        "Cifras previsionales del plan de empresa. La amortización de %s es un "
        "gasto contable, no una salida de caja: por eso no aparece en el plan de "
        "tesorería." % euro(C_AMORTIZA, 0),
        tabla_simple(["Concepto", "Importe", "Naturaleza"], filas,
                     "Cuenta de pérdidas y ganancias previsional del año 1"),
        alto_min=620)


# --------------------------------------------------------------------------
# 5 · Saldo acumulado de tesorería
# --------------------------------------------------------------------------
def g_tesoreria():
    filas = tesoreria()
    W, H = 760, 350
    mi, md, ms, mb = 76, 24, 30, 62
    pw, ph = W - mi - md, H - ms - mb
    vmax = 16000
    n = len(filas)

    def X(i): return mi + pw * (i / float(n - 1))
    def Y(v): return ms + ph - ph * (float(v) / vmax)

    piezas = []
    for v in range(0, vmax + 1, 4000):
        y = Y(v)
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(mi), f(y), f(mi + pw), f(y)))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="end">%s</text>'
                      % (f(mi - 10), f(y + 4), esc(num(D(v), 0) + " €")))
    # referencia: saldo inicial
    piezas.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="var(--tinta-3)" '
                  'stroke-width="1.5" stroke-dasharray="6 4"/>'
                  % (f(mi), f(Y(SALDO_INICIAL)), f(mi + pw), f(Y(SALDO_INICIAL))))
    piezas.append('<text class="g-eje g-halo" x="%s" y="%s">%s</text>'
                  % (f(mi + 6), f(Y(SALDO_INICIAL) - 8),
                     esc("Saldo inicial " + euro(SALDO_INICIAL, 0))))

    puntos = [(X(i), Y(fila["saldo"])) for i, fila in enumerate(filas)]
    area = ("M %s %s " % (f(puntos[0][0]), f(Y(0)))
            + " ".join("L %s %s" % (f(x), f(y)) for x, y in puntos)
            + " L %s %s Z" % (f(puntos[-1][0]), f(Y(0))))
    piezas.append('<path d="%s" fill="%s" opacity=".13"/>' % (area, SERIES[0]))
    linea = "M " + " L ".join("%s %s" % (f(x), f(y)) for x, y in puntos)
    piezas.append('<path d="%s" fill="none" stroke="%s" stroke-width="2.5" '
                  'stroke-linejoin="round" stroke-linecap="round"/>' % (linea, SERIES[0]))

    minimo = min(range(n), key=lambda i: filas[i]["saldo"])
    for i, fila in enumerate(filas):
        x, y = puntos[i]
        esencial = i in (0, minimo, n - 1)
        piezas.append(
            '<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="var(--superficie)" '
            'stroke-width="2" data-rotulo="{m}" data-valor="{v}" data-extra="{e}">'
            '<title>{m}: {v}</title></circle>'
            .format(x=f(x), y=f(y), r=6 if esencial else 4.5,
                    c="var(--tinta)" if i == minimo else SERIES[0],
                    m=esc(fila["mes"]), v=esc(euro(fila["saldo"])),
                    e=esc("%d jornadas · flujo neto %s"
                          % (fila["jornadas"], euro(fila["flujo"])))))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">%s</text>'
                      % (f(x), f(ms + ph + 22), esc(fila["mes"][:3])))
        # Solo se rotulan el mes más bajo y el cierre: son los dos datos que
        # sostienen la conclusión. Enero cae justo sobre la línea del saldo
        # inicial, así que su cifra se consulta en el globo o en la tabla.
        if i in (minimo, n - 1):
            # El cierre lleva la cifra debajo: encima tropieza con el punto
            # de noviembre, que queda más alto.
            anclaje = "end" if i == n - 1 else "middle"
            dx, dy = (0, 24) if i == n - 1 else (0, -14)
            piezas.append('<text class="g-valor g-halo" x="%s" y="%s" '
                          'text-anchor="%s">%s</text>'
                          % (f(x + dx), f(y + dy), anclaje,
                             esc(euro(fila["saldo"], 0))))
    piezas.append('<line class="g-base" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                  % (f(mi), f(Y(0)), f(mi + pw), f(Y(0))))
    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="Saldo acumulado '
           'de tesorería mes a mes durante el año 1">{p}</svg>'
           .format(W=W, H=H, p="".join(piezas)))
    tab = tabla_simple(
        ["Mes", "Jornadas", "Cobros", "Total pagos", "Flujo neto", "Saldo acumulado"],
        [(x["mes"], num(D(x["jornadas"]), 0), euro(x["cobros"]), euro(x["pagos"]),
          euro(x["flujo"]), euro(x["saldo"])) for x in filas],
        "Plan de tesorería previsional mensual")
    return figura(
        "g-tesoreria",
        "El saldo no baja de cero en ningún mes",
        "Saldo acumulado en cuenta, de enero a diciembre del año 1",
        svg,
        "El punto más bajo es %s, con %s. El colchón inicial de %s absorbe el "
        "primer trimestre, cuando los pagos fijos corren antes de que arranque la "
        "campaña forestal; el ejercicio cierra con %s."
        % (filas[minimo]["mes"].lower(), euro(filas[minimo]["saldo"]),
           euro(SALDO_INICIAL, 0), euro(filas[-1]["saldo"])),
        tab, alto_min=600)


# --------------------------------------------------------------------------
# 6 · Flujo neto mensual (barras divergentes)
# --------------------------------------------------------------------------
def g_flujo():
    filas = tesoreria()
    W, H = 760, 320
    mi, md, ms, mb = 82, 20, 28, 64
    pw, ph = W - mi - md, H - ms - mb
    vmin, vmax = -2000, 3000
    n = len(filas)
    paso = pw / float(n)
    bw = min(34.0, paso * 0.56)

    def Y(v): return ms + ph - ph * ((float(v) - vmin) / (vmax - vmin))

    piezas = []
    for v in range(vmin, vmax + 1, 1000):
        y = Y(v)
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(mi), f(y), f(mi + pw), f(y)))
        et = ("−" if v < 0 else "") + num(D(abs(v)), 0) + " €"
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="end">%s</text>'
                      % (f(mi - 10), f(y + 4), esc(et)))
    cero = Y(0)
    for i, fila in enumerate(filas):
        v = float(fila["flujo"])
        cx = mi + paso * (i + 0.5)
        y = Y(v) if v >= 0 else cero
        alto = max(abs(Y(v) - cero), 2.0)
        color = "var(--flujo-mas)" if v >= 0 else "var(--flujo-menos)"
        signo = "+" if v >= 0 else "−"
        piezas.append(
            '<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" '
            'data-rotulo="{m}" data-valor="{v}" data-extra="{e}"><title>{m}: {v}</title></rect>'
            .format(x=f(cx - bw / 2), y=f(y), w=f(bw), h=f(alto), c=color,
                    m=esc(fila["mes"]), v=esc(signo + euro(abs(fila["flujo"]))),
                    e=esc("%d jornadas · saldo acumulado %s"
                          % (fila["jornadas"], euro(fila["saldo"])))))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">%s</text>'
                      % (f(cx), f(ms + ph + 22), esc(fila["mes"][:3])))
        ty = (Y(v) - 8) if v >= 0 else (Y(v) + 16)
        piezas.append('<text class="g-valor" x="%s" y="%s" text-anchor="middle">%s</text>'
                      % (f(cx), f(ty), esc(signo + num(abs(fila["flujo"]), 0))))
    piezas.append('<line class="g-base" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                  % (f(mi), f(cero), f(mi + pw), f(cero)))
    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="Flujo neto de '
           'tesorería mes a mes">{p}</svg>'.format(W=W, H=H, p="".join(piezas)))
    svg = leyenda([("Flujo positivo", "var(--flujo-mas)"),
                   ("Flujo negativo", "var(--flujo-menos)")]) + svg
    negativos = [x["mes"] for x in filas if x["flujo"] < 0]
    return figura(
        "g-flujo",
        "Cinco meses en negativo, siete en positivo",
        "Diferencia entre cobros y pagos de cada mes, sin acumular",
        svg,
        "Los meses en negativo son %s: en todos ellos el saldo acumulado sigue "
        "siendo positivo gracias al fondo de maniobra. Las cifras del eje están "
        "en euros." % esc(", ".join(x.lower() for x in negativos)),
        tabla_simple(["Mes", "Cobros", "Pagos", "Flujo neto"],
                     [(x["mes"], euro(x["cobros"]), euro(x["pagos"]), euro(x["flujo"]))
                      for x in filas],
                     "Flujo neto mensual previsional"),
        alto_min=620)


# --------------------------------------------------------------------------
# 7 · Jornadas previstas por mes
# --------------------------------------------------------------------------
def g_jornadas():
    # El margen superior deja sitio al rótulo de la franja de campaña, que
    # antes se montaba encima de las cifras de las barras más altas.
    W, H = 760, 310
    mi, md, ms, mb = 56, 20, 50, 62
    pw, ph = W - mi - md, H - ms - mb
    vmax = 10
    n = len(JORNADAS_MES)
    paso = pw / float(n)
    bw = min(36.0, paso * 0.58)

    def Y(v): return ms + ph - ph * (float(v) / vmax)

    piezas = []
    for v in range(0, vmax + 1, 2):
        y = Y(v)
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(mi), f(y), f(mi + pw), f(y)))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="end">%d</text>'
                      % (f(mi - 10), f(y + 4), v))
    # franja de campaña forestal (junio–septiembre)
    piezas.append('<rect x="%s" y="%s" width="%s" height="%s" fill="var(--brasa)" '
                  'opacity=".09" rx="4"/>'
                  % (f(mi + paso * 5), f(ms - 28), f(paso * 4), f(ph + 28)))
    piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle" '
                  'fill="var(--brasa-fuerte)">Campaña forestal</text>'
                  % (f(mi + paso * 7), f(ms - 11)))
    for i, j in enumerate(JORNADAS_MES):
        cx = mi + paso * (i + 0.5)
        y = Y(j)
        piezas.append(
            '<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}" '
            'data-rotulo="{m}" data-valor="{v}" data-extra="{e}"><title>{m}: {v}</title></rect>'
            .format(x=f(cx - bw / 2), y=f(y), w=f(bw), h=f(max(ms + ph - y, 2)),
                    c=SERIES[0], m=esc(MESES[i]), v=esc("%d jornadas" % j),
                    e=esc("%s de cobros previstos" % euro(D(j) * PRECIO_JORNADA, 0))))
        piezas.append('<text class="g-valor" x="%s" y="%s" text-anchor="middle">%d</text>'
                      % (f(cx), f(y - 8), j))
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">%s</text>'
                      % (f(cx), f(ms + ph + 22), esc(MESES[i][:3])))
    piezas.append('<line class="g-base" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                  % (f(mi), f(ms + ph), f(mi + pw), f(ms + ph)))
    piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">'
                  'Jornadas de servicio previstas</text>'
                  % (f(mi + pw / 2), f(ms + ph + 44)))
    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="Reparto de las 60 '
           'jornadas previstas a lo largo del año">{p}</svg>'
           .format(W=W, H=H, p="".join(piezas)))
    verano = sum(JORNADAS_MES[5:9])
    return figura(
        "g-jornadas",
        "Las %d jornadas se concentran en verano" % JORNADAS_PREV,
        "Reparto estacional previsto de la actividad durante el año 1",
        svg,
        "De junio a septiembre se prevén %d de las %d jornadas (%s del total), "
        "coincidiendo con el máximo riesgo de incendio forestal en Canarias. Es "
        "una previsión del equipo, no una serie histórica."
        % (verano, JORNADAS_PREV, pct(verano, JORNADAS_PREV, 1)),
        tabla_simple(["Mes", "Jornadas", "Cobros previstos"],
                     [(MESES[i], str(j), euro(D(j) * PRECIO_JORNADA, 0))
                      for i, j in enumerate(JORNADAS_MES)]
                     + [("Total año", str(JORNADAS_PREV), euro(INGRESOS, 0))],
                     "Jornadas previstas por mes"),
        alto_min=600)


# --------------------------------------------------------------------------
# 8 · Mapa de posicionamiento (precio / especialización)
# --------------------------------------------------------------------------
def g_posicionamiento():
    # Posiciones en una escala propia de 0 a 10. Se sitúan TIPOS de oferta, no
    # empresas con nombre: el equipo no tiene datos para calificar a nadie.
    puntos = [
        ("Aero-CLID Archipiélago", 5.4, 8.6, SERIES[0], True,
         "Precio competitivo-medio y especialización alta: el modelo de alquiler "
         "evita trasladar amortizaciones al cliente."),
        ("Operadores audiovisuales y de topografía", 3.4, 3.2, SERIES[1], False,
         "Precio bajo y servicio generalista: vídeo, fotogrametría RGB y "
         "levantamientos, sin radiometría térmica forestal."),
        ("Ingeniería ambiental generalista", 7.8, 6.0, SERIES[2], False,
         "Precio alto por el componente de consultoría; el dron es un medio "
         "auxiliar, no el núcleo del servicio."),
        ("Flotas públicas", 1.2, 6.8, "var(--tinta-3)", False,
         "Fuera de mercado: no tienen precio de venta. Aero-CLID actúa frente a "
         "ellas como recurso complementario, no como competidor."),
    ]
    W, H = 760, 430
    mi, md, ms, mb = 70, 26, 34, 64
    pw, ph = W - mi - md, H - ms - mb

    def X(v): return mi + pw * (v / 10.0)
    def Y(v): return ms + ph - ph * (v / 10.0)

    piezas = []
    for k in range(0, 11, 2):
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(mi), f(Y(k)), f(mi + pw), f(Y(k))))
        piezas.append('<line class="g-rejilla" x1="%s" y1="%s" x2="%s" y2="%s"/>'
                      % (f(X(k)), f(ms), f(X(k)), f(ms + ph)))
    # cuadrantes
    piezas.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="var(--borde-fuerte)" '
                  'stroke-width="1.5"/>' % (f(X(5)), f(ms), f(X(5)), f(ms + ph)))
    piezas.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="var(--borde-fuerte)" '
                  'stroke-width="1.5"/>' % (f(mi), f(Y(5)), f(mi + pw), f(Y(5))))
    for texto, qx, qy in (("Especialización alta · precio bajo", 2.5, 9.4),
                          ("Especialización alta · precio alto", 7.5, 9.4),
                          ("Especialización baja · precio bajo", 2.5, 0.5),
                          ("Especialización baja · precio alto", 7.5, 0.5)):
        piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle" '
                      'opacity=".75">%s</text>' % (f(X(qx)), f(Y(qy)), esc(texto)))
    # ejes
    piezas.append('<text class="g-eje" x="%s" y="%s" text-anchor="middle">'
                  'Precio percibido →</text>' % (f(mi + pw / 2), f(ms + ph + 42)))
    piezas.append('<text class="g-eje" transform="translate(%s %s) rotate(-90)" '
                  'text-anchor="middle">Especialización técnica →</text>'
                  % (f(mi - 44), f(ms + ph / 2)))

    for nombre, px, py, color, propio, nota in puntos:
        cx, cy = X(px), Y(py)
        r = 11 if propio else 8
        piezas.append(
            '<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="var(--superficie)" '
            'stroke-width="2.5" data-rotulo="{n}" data-valor="{v}" data-extra="{e}">'
            '<title>{n}</title></circle>'
            .format(x=f(cx), y=f(cy), r=r, c=color, n=esc(nombre),
                    v=esc("Precio %s/10 · especialización %s/10"
                          % (num(D(str(px)), 1), num(D(str(py)), 1))), e=esc(nota)))
        anclaje = "end" if px > 6.5 else "start"
        dx = -16 if anclaje == "end" else 16
        piezas.append('<text class="g-valor" x="%s" y="%s" text-anchor="%s">%s</text>'
                      % (f(cx + dx), f(cy + 4), anclaje, esc(nombre)))
    piezas.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" '
                  'stroke="var(--borde-fuerte)" stroke-width="1"/>'
                  % (f(mi), f(ms), f(pw), f(ph)))
    svg = ('<svg viewBox="0 0 {W} {H}" role="group" aria-label="Mapa de '
           'posicionamiento por precio y especialización técnica">{p}</svg>'
           .format(W=W, H=H, p="".join(piezas)))
    return figura(
        "g-posicionamiento",
        "Posicionamiento objetivo: especialización alta, precio medio",
        "Valoración propia del equipo sobre una escala de 0 a 10, referida solo a "
        "este nicho",
        svg,
        "<strong>Este mapa sitúa tipos de oferta, no empresas concretas.</strong> "
        "Es una estimación del equipo para el trabajo de clase, no un estudio de "
        "mercado ni una valoración de ninguna empresa real. Las flotas públicas "
        "aparecen porque condicionan la demanda, aunque no compiten por precio.",
        tabla_simple(["Tipo de oferta", "Precio (0-10)", "Especialización (0-10)"],
                     [(n, num(D(str(x)), 1), num(D(str(y)), 1))
                      for n, x, y, _, _, _ in puntos],
                     "Posiciones estimadas en el mapa"),
        alto_min=620)


TODOS = {
    "necesidad": g_necesidad,
    "financiacion": g_financiacion,
    "umbral": g_umbral,
    "cascada": g_cascada,
    "tesoreria": g_tesoreria,
    "flujo": g_flujo,
    "jornadas": g_jornadas,
    "posicionamiento": g_posicionamiento,
}
