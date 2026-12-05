# -*- coding: utf-8 -*-
"""Auditoría estática de la web: enlaces, identificadores, ARIA, encabezados."""
from __future__ import annotations

import os
import re
import sys
from collections import Counter
from html.parser import HTMLParser

VACIAS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
          "meta", "param", "source", "track", "wbr"}


class Analizador(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pila = []
        self.errores = []
        self.ids = []
        self.enlaces = []        # (href, linea)
        self.refs = []           # (atributo, valor, linea)
        self.labels = []         # (for, linea)
        self.imgs = []           # (dict attrs, linea)
        self.encabezados = []    # (nivel, texto, linea)
        self.clases = Counter()
        self.formularios = []
        self.en_encabezado = None
        self.texto_encabezado = []
        self.botones_sin_texto = []
        self.tablas = 0
        self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        linea = self.getpos()[0]
        if tag not in VACIAS:
            self.pila.append((tag, linea))
        if "id" in a:
            self.ids.append((a["id"], linea))
        if "class" in a:
            for c in a["class"].split():
                self.clases[c] += 1
        if tag == "a" and "href" in a:
            self.enlaces.append((a["href"], linea))
        for atr in ("aria-labelledby", "aria-controls", "aria-describedby", "headers"):
            if atr in a:
                for v in a[atr].split():
                    self.refs.append((atr, v, linea))
        if tag == "label" and "for" in a:
            self.labels.append((a["for"], linea))
        if tag == "img":
            self.imgs.append((a, linea))
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "table":
            self.tablas += 1
        if re.fullmatch(r"h[1-6]", tag):
            self.en_encabezado = (int(tag[1]), linea)
            self.texto_encabezado = []

    def handle_endtag(self, tag):
        linea = self.getpos()[0]
        if tag in VACIAS:
            return
        if not self.pila:
            self.errores.append("cierre sin apertura </%s> en la línea %d" % (tag, linea))
            return
        if self.pila[-1][0] != tag:
            # buscar hacia atrás
            if any(t == tag for t, _ in self.pila):
                abierto, la = self.pila.pop()
                self.errores.append(
                    "etiqueta <%s> (línea %d) sin cerrar antes de </%s> (línea %d)"
                    % (abierto, la, tag, linea))
                while self.pila and self.pila[-1][0] != tag:
                    ab, l2 = self.pila.pop()
                    self.errores.append("etiqueta <%s> (línea %d) sin cerrar" % (ab, l2))
                if self.pila:
                    self.pila.pop()
            else:
                self.errores.append("cierre sobrante </%s> en la línea %d" % (tag, linea))
            return
        self.pila.pop()
        if re.fullmatch(r"h[1-6]", tag) and self.en_encabezado:
            nivel, la = self.en_encabezado
            self.encabezados.append((nivel, "".join(self.texto_encabezado).strip(), la))
            self.en_encabezado = None

    def handle_data(self, d):
        if self.en_encabezado:
            self.texto_encabezado.append(d)


def audita(carpeta):
    fallos, avisos = [], []
    paginas = sorted(f for f in os.listdir(carpeta) if f.endswith(".html"))
    css = open(os.path.join(carpeta, "css", "estilos.css"), encoding="utf-8").read()
    clases_css = set(re.findall(r"\.([A-Za-z][A-Za-z0-9_-]*)", css))
    todas_clases = Counter()

    for nombre in paginas:
        ruta = os.path.join(carpeta, nombre)
        html = open(ruta, encoding="utf-8").read()
        p = Analizador()
        p.feed(html)
        p.close()
        eti = lambda m: "%s: %s" % (nombre, m)

        for e in p.errores:
            fallos.append(eti("HTML mal formado · " + e))
        for t, l in p.pila:
            fallos.append(eti("etiqueta <%s> sin cerrar (línea %d)" % (t, l)))

        # marcadores de plantilla olvidados
        for patron in (r"\[\[", r"%\(\w+\)s", r"\{[a-z_]+\}", r"%%", r"\u2014\u2014",
                       r"&amp;(?:amp|lt|gt|quot);", r"\bNone\b", r"\bnan\b",
                       # etiqueta escapada por error: el marcado se ve como texto
                       r"&lt;/?[a-z]+[ >]"):
            for m in re.finditer(patron, html):
                ctx = html[max(0, m.start() - 20):m.start() + 30].replace("\n", " ")
                fallos.append(eti("marcador de plantilla sin sustituir: …%s…" % ctx))

        # identificadores duplicados
        dup = [i for i, n in Counter(x for x, _ in p.ids).items() if n > 1]
        for d in dup:
            fallos.append(eti("identificador duplicado: #" + d))
        conjunto = {i for i, _ in p.ids}

        # un solo h1 y jerarquía sin saltos
        h1 = [h for h in p.encabezados if h[0] == 1]
        if len(h1) != 1:
            fallos.append(eti("hay %d elementos h1 (debe haber 1)" % len(h1)))
        anterior = 0
        for nivel, texto, linea in p.encabezados:
            if anterior and nivel > anterior + 1:
                fallos.append(eti("salto de encabezado h%d → h%d en la línea %d (%s)"
                                  % (anterior, nivel, linea, texto[:40])))
            if not texto:
                fallos.append(eti("encabezado h%d vacío en la línea %d" % (nivel, linea)))
            anterior = nivel

        # imágenes
        for a, linea in p.imgs:
            if "alt" not in a:
                fallos.append(eti("imagen sin alt en la línea %d" % linea))
            if "width" not in a or "height" not in a:
                avisos.append(eti("imagen sin width/height en la línea %d" % linea))
            src = a.get("src", "")
            if src and not src.startswith(("http", "data:")):
                if not os.path.exists(os.path.join(carpeta, src)):
                    fallos.append(eti("imagen inexistente: " + src))

        # enlaces
        for href, linea in p.enlaces:
            if href.startswith(("mailto:", "http://", "https://", "tel:")):
                continue
            if href.startswith("#"):
                if href != "#" and href[1:] not in conjunto:
                    fallos.append(eti("ancla interna inexistente: " + href))
                continue
            archivo, _, ancla = href.partition("#")
            if archivo and not os.path.exists(os.path.join(carpeta, archivo)):
                fallos.append(eti("enlace a un archivo inexistente: " + href))
            elif ancla:
                otro = open(os.path.join(carpeta, archivo), encoding="utf-8").read()
                if not re.search(r'id="%s"' % re.escape(ancla), otro):
                    fallos.append(eti("ancla inexistente en otra página: " + href))

        # ARIA y labels
        for atr, v, linea in p.refs:
            if v not in conjunto:
                fallos.append(eti("%s apunta a #%s, que no existe (línea %d)"
                                  % (atr, v, linea)))
        for v, linea in p.labels:
            if v not in conjunto:
                fallos.append(eti("label for=\"%s\" sin campo (línea %d)" % (v, linea)))

        if p.lang != "es":
            fallos.append(eti("falta lang=\"es\" en html"))
        todas_clases.update(p.clases)

    huerfanas = sorted(c for c in todas_clases if c not in clases_css)
    for c in huerfanas:
        avisos.append("clase usada en el HTML pero no definida en el CSS: .%s (%d usos)"
                      % (c, todas_clases[c]))

    return paginas, fallos, avisos


if __name__ == "__main__":
    carpeta = sys.argv[1]
    paginas, fallos, avisos = audita(carpeta)
    print("Páginas analizadas: %d" % len(paginas))
    if fallos:
        print("\nFALLOS (%d):" % len(fallos))
        for f in fallos:
            print("  ✗", f)
    if avisos:
        print("\nAVISOS (%d):" % len(avisos))
        for a in avisos:
            print("  ·", a)
    if not fallos:
        print("\n>>> SIN FALLOS ESTÁTICOS")
    sys.exit(1 if fallos else 0)
