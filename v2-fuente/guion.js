/* ===========================================================================
   Aero-CLID Archipiélago · versión 2 · guion.js
   JavaScript sin dependencias, en ES5, para que funcione también en tabletas
   y navegadores antiguos del aula. Todo es mejora progresiva: si este archivo
   no se carga, la web sigue siendo navegable y legible.
   =========================================================================== */
(function () {
  "use strict";

  /* El archivo se carga con defer: al ejecutarse, el HTML ya está parseado y
     aún no se ha pintado, asi que retirar la clase aqui evita que se vean por
     un instante los controles en su version sin JavaScript. */
  document.documentElement.classList.remove("sin-js");

  /* El desplazamiento suave se enciende cuando la página ya ha cargado y
     después de haber colocado el ancla de golpe. El navegador aplaza el salto
     del fragmento hasta que la página está lista, así que sin esto abrir
     plan-de-empresa.html#ap7 obliga a ver pasar diez mil píxeles de página
     antes de llegar al apartado. */
  if (window.addEventListener) {
    window.addEventListener("load", function () {
      var destino = window.location.hash
        ? document.getElementById(window.location.hash.slice(1)) : null;
      if (destino && destino.scrollIntoView) {
        try { destino.scrollIntoView({ behavior: "instant", block: "start" }); }
        catch (e) { destino.scrollIntoView(true); }
      }
      var enciende = function () {
        document.documentElement.classList.add("desplaza-suave");
      };
      if (window.requestAnimationFrame) {
        window.requestAnimationFrame(function () {
          window.requestAnimationFrame(enciende);
        });
      } else { enciende(); }
    });
  }

  /* --- utilidades ------------------------------------------------------- */
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) {
    var l = (ctx || document).querySelectorAll(sel), a = [], i;
    for (i = 0; i < l.length; i++) { a.push(l[i]); }
    return a;
  }
  function on(el, ev, fn, opts) { if (el) { el.addEventListener(ev, fn, opts || false); } }

  var fmt = (function () {
    try {
      var e = new Intl.NumberFormat("es-ES", {
        minimumFractionDigits: 2, maximumFractionDigits: 2, useGrouping: "always"
      });
      var n = new Intl.NumberFormat("es-ES", {
        minimumFractionDigits: 0, maximumFractionDigits: 0, useGrouping: "always"
      });
      return {
        euro: function (v) {
          var s = e.format(Math.abs(v)) + "\u00a0€";
          return v < 0 ? "\u2212" + s : s;
        },
        num: function (v) {
          var s = n.format(Math.abs(v));
          return v < 0 ? "\u2212" + s : s;
        },
        /* Valor para escribir dentro de un campo editable: sin símbolo y con
           dos decimales solo cuando los tiene, para que 27107,5 se lea
           27.107,50 y 750 se lea 750. */
        campo: function (v) {
          return (v % 1 === 0 ? n : e).format(v);
        }
      };
    } catch (err) {
      return {
        euro: function (v) {
          var s = Math.abs(v).toFixed(2).replace(".", ",") + "\u00a0€";
          return v < 0 ? "\u2212" + s : s;
        },
        num: function (v) {
          var s = String(Math.round(Math.abs(v)));
          return v < 0 ? "\u2212" + s : s;
        },
        campo: function (v) {
          return v % 1 === 0 ? String(v) : v.toFixed(2).replace(".", ",");
        }
      };
    }
  }());

  /* Lee una cifra escrita a la española: el punto separa millares y la coma
     marca los decimales. Admite también el punto decimal, porque es lo que
     sale de un teclado numérico. */
  function aNumero(txt) {
    var t = String(txt).replace(/[\s\u00a0€]/g, "");
    if (t.indexOf(",") >= 0) { t = t.replace(/\./g, "").replace(",", "."); }
    else if (/^-?\d{1,3}(\.\d{3})+$/.test(t)) { t = t.replace(/\./g, ""); }
    return parseFloat(t);
  }

  function guarda(clave, valor) {
    try { window.localStorage.setItem(clave, valor); } catch (e) { /* modo privado */ }
  }
  function lee(clave) {
    try { return window.localStorage.getItem(clave); } catch (e) { return null; }
  }

  /* =======================================================================
     1. Tema claro / oscuro
     ======================================================================= */
  function tema() {
    var boton = $(".tema");
    if (!boton) { return; }
    var raiz = document.documentElement;
    var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

    function actual() {
      var t = raiz.getAttribute("data-tema");
      if (t === "claro" || t === "oscuro") { return t; }
      return (mq && mq.matches) ? "oscuro" : "claro";
    }
    function pinta() {
      var oscuro = actual() === "oscuro";
      boton.setAttribute("aria-pressed", oscuro ? "true" : "false");
      boton.setAttribute("aria-label",
        oscuro ? "Cambiar al tema claro" : "Cambiar al tema oscuro");
      var t = $(".solo-lector", boton);
      if (t) { t.textContent = oscuro ? "Tema claro" : "Tema oscuro"; }
    }
    on(boton, "click", function () {
      var nuevo = actual() === "oscuro" ? "claro" : "oscuro";
      raiz.setAttribute("data-tema", nuevo);
      guarda("aeroclid-tema", nuevo);
      pinta();
      redibujaGraficos();
    });
    if (mq && mq.addEventListener) {
      mq.addEventListener("change", function () { pinta(); redibujaGraficos(); });
    } else if (mq && mq.addListener) {
      mq.addListener(function () { pinta(); redibujaGraficos(); });
    }
    pinta();
  }

  /* =======================================================================
     2. Menú de navegación en pantallas estrechas
     ======================================================================= */
  function menu() {
    var boton = $(".menu-boton");
    var nav = $(".nav");
    if (!boton || !nav) { return; }

    function abre(si) {
      boton.setAttribute("aria-expanded", si ? "true" : "false");
      nav.classList.toggle("nav--abierto", si);
      var t = $(".menu-boton__texto", boton);
      if (t) { t.textContent = si ? "Cerrar" : "Menú"; }
    }
    on(boton, "click", function () {
      abre(boton.getAttribute("aria-expanded") !== "true");
    });
    on(document, "click", function (ev) {
      if (boton.getAttribute("aria-expanded") !== "true") { return; }
      if (nav.contains(ev.target) || boton.contains(ev.target)) { return; }
      abre(false);
    });
    on(document, "keydown", function (ev) {
      if (ev.key === "Escape" && boton.getAttribute("aria-expanded") === "true") {
        abre(false);
        boton.focus();
      }
    });
    $$("a", nav).forEach(function (a) { on(a, "click", function () { abre(false); }); });
    on(window, "resize", function () {
      if (window.innerWidth > 920) { abre(false); }
    });
  }

  /* =======================================================================
     3. Índice lateral: marca el apartado visible
     ======================================================================= */
  function indice() {
    var caja = $(".indice");
    if (!caja) { return; }
    var enlaces = $$('a[href^="#"]', caja);
    if (!enlaces.length) { return; }

    var destinos = [];
    enlaces.forEach(function (a) {
      var id = a.getAttribute("href").slice(1);
      var el = document.getElementById(id);
      if (el) { destinos.push({ a: a, el: el }); }
    });
    if (!destinos.length) { return; }

    var activo = null;
    function marca() {
      var tope = (parseInt(getComputedStyle(document.documentElement)
                  .getPropertyValue("--cabecera-alto"), 10) || 68) + 40;
      var elegido = destinos[0];
      for (var i = 0; i < destinos.length; i++) {
        if (destinos[i].el.getBoundingClientRect().top <= tope) { elegido = destinos[i]; }
      }
      // Al final de la página, el último apartado siempre gana.
      if (window.innerHeight + window.pageYOffset >=
          document.body.scrollHeight - 4) {
        elegido = destinos[destinos.length - 1];
      }
      if (elegido === activo) { return; }
      if (activo) { activo.a.removeAttribute("aria-current"); }
      elegido.a.setAttribute("aria-current", "true");
      activo = elegido;
    }
    var pendiente = false;
    function pide() {
      if (pendiente) { return; }
      pendiente = true;
      window.requestAnimationFrame(function () { pendiente = false; marca(); });
    }
    on(window, "scroll", pide, { passive: true });
    on(window, "resize", pide);
    marca();
  }

  /* =======================================================================
     4. Botón de volver arriba
     ======================================================================= */
  function arriba() {
    var b = $(".arriba");
    if (!b) { return; }
    function mira() { b.classList.toggle("visible", window.pageYOffset > 700); }
    on(window, "scroll", mira, { passive: true });
    on(b, "click", function () {
      var destino = $("#principal") || document.body;
      try { window.scrollTo({ top: 0, behavior: "smooth" }); }
      catch (e) { window.scrollTo(0, 0); }
      destino.setAttribute("tabindex", "-1");
      destino.focus();
    });
    mira();
  }

  /* =======================================================================
     5. Conmutador de paneles (DAFO / CAME y similares)
     ======================================================================= */
  function paneles() {
    $$("[data-conmutador]").forEach(function (grupo) {
      var botones = $$('[role="tab"]', grupo);
      if (botones.length < 2) { return; }
      var paneles = botones.map(function (b) {
        return document.getElementById(b.getAttribute("aria-controls"));
      });
      function activa(i, mueveFoco) {
        botones.forEach(function (b, j) {
          var si = i === j;
          b.setAttribute("aria-selected", si ? "true" : "false");
          b.setAttribute("tabindex", si ? "0" : "-1");
          if (paneles[j]) {
            if (si) { paneles[j].removeAttribute("hidden"); }
            else { paneles[j].setAttribute("hidden", "hidden"); }
          }
        });
        if (mueveFoco) { botones[i].focus(); }
      }
      botones.forEach(function (b, i) {
        on(b, "click", function () { activa(i, false); });
        on(b, "keydown", function (ev) {
          var k = ev.key, n = botones.length, d = -1;
          if (k === "ArrowRight" || k === "ArrowDown") { d = (i + 1) % n; }
          else if (k === "ArrowLeft" || k === "ArrowUp") { d = (i - 1 + n) % n; }
          else if (k === "Home") { d = 0; }
          else if (k === "End") { d = n - 1; }
          if (d >= 0) { ev.preventDefault(); activa(d, true); }
        });
      });
      activa(0, false);
    });
  }

  /* =======================================================================
     6. Tablas anchas: envoltorio desplazable y accesible por teclado
     ======================================================================= */
  function tablas() {
    $$(".tabla-envoltorio").forEach(function (caja) {
      function mira() {
        var desborda = caja.scrollWidth > caja.clientWidth + 1;
        if (desborda) {
          caja.setAttribute("tabindex", "0");
          caja.setAttribute("role", "region");
          if (!caja.getAttribute("aria-label")) {
            var cap = $("caption", caja);
            caja.setAttribute("aria-label",
              (cap ? cap.textContent.split("\n")[0].trim() : "Tabla") + " (desplazable)");
          }
        } else {
          caja.removeAttribute("tabindex");
          caja.removeAttribute("role");
        }
        var pista = caja.nextElementSibling;
        if (pista && pista.classList.contains("pista-scroll")) {
          pista.hidden = !desborda;
        }
      }
      on(window, "resize", mira);
      mira();
    });
  }

  /* =======================================================================
     7. Imprimir: abrir todos los desplegables
     ======================================================================= */
  function impresion() {
    var abiertos = [];
    function antes() {
      abiertos = [];
      $$("details").forEach(function (d) {
        if (!d.open) { abiertos.push(d); d.open = true; }
      });
    }
    function despues() {
      abiertos.forEach(function (d) { d.open = false; });
      abiertos = [];
    }
    on(window, "beforeprint", antes);
    on(window, "afterprint", despues);
    if (window.matchMedia) {
      var mq = window.matchMedia("print");
      if (mq.addEventListener) {
        mq.addEventListener("change", function (e) { if (e.matches) { antes(); } else { despues(); } });
      }
    }
  }

  /* =======================================================================
     8. Simulador de rentabilidad
     ======================================================================= */
  function simulador() {
    var caja = $("#simulador");
    if (!caja) { return; }

    var campos = {};
    ["jornadas", "precio", "variable", "fijos"].forEach(function (n) {
      var rango = $("#r-" + n, caja);
      var numero = $("#n-" + n, caja);
      if (!rango || !numero) { return; }
      campos[n] = { rango: rango, numero: numero, min: +rango.min, max: +rango.max, paso: +rango.step || 1 };
    });
    if (!campos.jornadas) { return; }

    var salida = {
      ingresos: $("#s-ingresos", caja),
      variables: $("#s-variables", caja),
      margen: $("#s-margen", caja),
      fijos: $("#s-fijos", caja),
      resultado: $("#s-resultado", caja),
      impuesto: $("#s-impuesto", caja),
      neto: $("#s-neto", caja),
      umbral: $("#s-umbral", caja),
      umbralEuros: $("#s-umbral-euros", caja),
      seguridad: $("#s-seguridad", caja),
      veredicto: $("#s-veredicto", caja)
    };

    function limita(c, v) {
      if (isNaN(v)) { return null; }
      // Solo se recorta al intervalo: redondear al paso falsearía las cifras
      // del plan, que no son múltiplos exactos del paso del deslizador.
      return Math.min(c.max, Math.max(c.min, v));
    }
    function valor(n) {
      var c = campos[n];
      var v = limita(c, aNumero(c.numero.value));
      return v === null ? +c.rango.value : v;
    }
    function calcula() {
      var J = valor("jornadas"), P = valor("precio"), V = valor("variable"), F = valor("fijos");
      var mu = P - V;
      var ingresos = J * P, variables = J * V, margen = J * mu;
      var bai = margen - F;
      // Primero el impuesto redondeado a dos decimales y luego la resta: es el
      // orden del plan de empresa (883,88 € sobre 5.892,50 €).
      var impuesto = bai > 0 ? Math.round(bai * 15) / 100 : 0;
      var neto = bai - impuesto;

      if (salida.ingresos) { salida.ingresos.textContent = fmt.euro(ingresos); }
      if (salida.variables) { salida.variables.textContent = "−" + fmt.euro(variables); }
      if (salida.margen) { salida.margen.textContent = fmt.euro(margen); }
      if (salida.fijos) { salida.fijos.textContent = "−" + fmt.euro(F); }
      if (salida.resultado) {
        salida.resultado.textContent = fmt.euro(bai);
        salida.resultado.classList.toggle("negativo", bai < 0);
      }
      if (salida.impuesto) {
        salida.impuesto.textContent = impuesto > 0 ? "\u2212" + fmt.euro(impuesto) : fmt.euro(0);
      }
      if (salida.neto) {
        salida.neto.textContent = fmt.euro(neto);
        salida.neto.classList.toggle("negativo", neto < 0);
      }

      if (mu > 0) {
        var exacto = F / mu;
        var jornadasUmbral = Math.ceil(exacto - 1e-9);
        if (salida.umbral) { salida.umbral.textContent = fmt.num(jornadasUmbral) + " jornadas"; }
        if (salida.umbralEuros) { salida.umbralEuros.textContent = fmt.euro(exacto * P); }
        if (salida.seguridad) {
          if (J > 0) {
            var ms = ((J - exacto) / J) * 100;
            salida.seguridad.textContent = ms.toFixed(1).replace(".", ",") + "\u00a0%";
            salida.seguridad.classList.toggle("negativo", ms < 0);
          } else {
            salida.seguridad.textContent = "\u2014";
            salida.seguridad.classList.remove("negativo");
          }
        }
        if (salida.veredicto) {
          salida.veredicto.textContent = J >= jornadasUmbral
            ? "Con " + fmt.num(J) + " jornadas se cubren los costes: hacen falta "
              + fmt.num(jornadasUmbral) + "."
            : "Con " + fmt.num(J) + " jornadas no se cubren los costes: hacen falta "
              + fmt.num(jornadasUmbral) + ".";
          salida.veredicto.className = "resultado__veredicto "
            + (J >= jornadasUmbral ? "resultado__veredicto--ok" : "resultado__veredicto--no");
        }
      } else {
        if (salida.umbral) { salida.umbral.textContent = "No alcanzable"; }
        if (salida.umbralEuros) { salida.umbralEuros.textContent = "—"; }
        if (salida.seguridad) { salida.seguridad.textContent = "—"; }
        if (salida.veredicto) {
          salida.veredicto.textContent = "El precio por jornada no cubre su coste variable: "
            + "con este margen el negocio no llega a cubrir costes nunca.";
          salida.veredicto.className = "resultado__veredicto resultado__veredicto--no";
        }
      }
    }

    Object.keys(campos).forEach(function (n) {
      var c = campos[n];
      on(c.rango, "input", function () {
        c.numero.value = fmt.campo(+c.rango.value);
        calcula();
      });
      on(c.numero, "input", function () {
        var v = limita(c, aNumero(c.numero.value));
        if (v !== null) { c.rango.value = v; }
        calcula();
      });
      // Al salir del campo, se normaliza al valor realmente usado y se
      // reescribe con el formato español.
      on(c.numero, "change", function () {
        var v = limita(c, aNumero(c.numero.value));
        if (v === null) { v = +c.rango.value; }
        c.numero.value = fmt.campo(v);
        c.rango.value = v;
        calcula();
      });
    });

    var reinicia = $("#s-reiniciar", caja);
    on(reinicia, "click", function () {
      Object.keys(campos).forEach(function (n) {
        var c = campos[n];
        var d = c.numero.getAttribute("data-inicial");
        if (d !== null) { c.numero.value = fmt.campo(+d); c.rango.value = d; }
      });
      calcula();
    });

    calcula();
  }

  /* =======================================================================
     9. Validación del formulario de contacto
     ======================================================================= */
  function formulario() {
    var form = $("#form-contacto");
    if (!form) { return; }
    form.setAttribute("novalidate", "novalidate");

    var resumen = $("#errores", form);
    var exito = $("#enviado", form);
    var lista = resumen ? $("ul", resumen) : null;

    var reglas = [
      { id: "nombre", msg: "Escribe tu nombre." },
      { id: "correo", msg: "Escribe un correo electrónico válido, por ejemplo nombre@dominio.com.",
        comprueba: function (v) { return /^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$/.test(v); } },
      { id: "tipo", msg: "Elige el motivo de tu mensaje." },
      { id: "mensaje", msg: "Cuéntanos brevemente qué necesitas (al menos 20 caracteres).",
        comprueba: function (v) { return v.length >= 20; } },
      { id: "acepto", msg: "Necesitamos tu confirmación para poder responderte.",
        comprueba: function (v, el) { return el.checked; } }
    ];

    function pinta(el, mal) {
      var campo = el.closest ? el.closest(".campo") : null;
      if (!campo) {
        var p = el.parentNode;
        while (p && p !== form && !(p.classList && p.classList.contains("campo"))) { p = p.parentNode; }
        campo = (p && p.classList && p.classList.contains("campo")) ? p : null;
      }
      if (campo) { campo.classList.toggle("campo--error", mal); }
      el.setAttribute("aria-invalid", mal ? "true" : "false");
    }

    function revisa(regla) {
      var el = document.getElementById(regla.id);
      if (!el) { return null; }
      var v = (el.value || "").trim();
      var ok = regla.comprueba ? regla.comprueba(v, el) : v.length > 0;
      pinta(el, !ok);
      var hueco = document.getElementById("e-" + regla.id);
      if (hueco) { hueco.textContent = ok ? "" : regla.msg; }
      return ok ? null : { id: regla.id, msg: regla.msg };
    }

    reglas.forEach(function (r) {
      var el = document.getElementById(r.id);
      if (!el) { return; }
      on(el, "blur", function () { revisa(r); });
      on(el, "input", function () {
        var campo = el.closest ? el.closest(".campo") : null;
        if (campo && campo.classList.contains("campo--error")) { revisa(r); }
      });
      on(el, "change", function () { revisa(r); });
    });

    on(form, "submit", function (ev) {
      ev.preventDefault();
      if (exito) { exito.classList.remove("visible"); }
      var fallos = [];
      reglas.forEach(function (r) {
        var f = revisa(r);
        if (f) { fallos.push(f); }
      });

      if (fallos.length) {
        if (resumen && lista) {
          lista.innerHTML = "";
          fallos.forEach(function (f) {
            var li = document.createElement("li");
            var a = document.createElement("a");
            a.href = "#" + f.id;
            a.textContent = f.msg;
            on(a, "click", function (e) {
              e.preventDefault();
              var el = document.getElementById(f.id);
              if (el) { el.focus(); }
            });
            li.appendChild(a);
            lista.appendChild(li);
          });
          resumen.classList.add("visible");
          resumen.setAttribute("tabindex", "-1");
          resumen.focus();
        } else {
          var primero = document.getElementById(fallos[0].id);
          if (primero) { primero.focus(); }
        }
        return;
      }

      if (resumen) { resumen.classList.remove("visible"); }
      if (exito) {
        exito.classList.add("visible");
        exito.setAttribute("tabindex", "-1");
        exito.focus();
      }
      form.reset();
      $$(".campo--error", form).forEach(function (c) { c.classList.remove("campo--error"); });
      $$("[aria-invalid]", form).forEach(function (c) { c.setAttribute("aria-invalid", "false"); });
      $$(".error-campo", form).forEach(function (c) { c.textContent = ""; });
    });
  }

  /* =======================================================================
     10. Capa de información sobre los gráficos
     Cada marca del SVG lleva data-rotulo y data-valor; al pasar el puntero o
     al enfocarla con el teclado se muestra una etiqueta flotante. Los datos
     están además en una tabla desplegable bajo cada figura, para que nunca
     dependan del puntero.
     ======================================================================= */
  var globo = null;
  var marcaGlobo = null;

  function creaGlobo() {
    if (globo) { return globo; }
    globo = document.createElement("div");
    globo.className = "globo";
    globo.setAttribute("role", "status");
    globo.setAttribute("aria-live", "polite");
    document.body.appendChild(globo);
    return globo;
  }

  function colocaGlobo(marca) {
    var g = globo;
    var caja = marca.getBoundingClientRect();
    var ancho = g.offsetWidth, alto = g.offsetHeight;
    var x = caja.left + caja.width / 2 - ancho / 2;
    var y = caja.top - alto - 10;
    if (y < 8) { y = caja.bottom + 10; }
    x = Math.max(8, Math.min(window.innerWidth - ancho - 8, x));
    g.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px)";
  }

  function muestraGlobo(marca) {
    var g = creaGlobo();
    marcaGlobo = marca;
    var rotulo = marca.getAttribute("data-rotulo") || "";
    var valor = marca.getAttribute("data-valor") || "";
    var extra = marca.getAttribute("data-extra") || "";
    g.innerHTML = "";
    if (rotulo) {
      var r = document.createElement("b");
      r.textContent = rotulo;
      g.appendChild(r);
    }
    if (valor) {
      var v = document.createElement("span");
      v.className = "globo__valor";
      v.textContent = valor;
      g.appendChild(v);
    }
    if (extra) {
      var e = document.createElement("small");
      e.textContent = extra;
      g.appendChild(e);
    }
    g.classList.add("visible");
    colocaGlobo(marca);
  }

  function ocultaGlobo() {
    marcaGlobo = null;
    if (globo) { globo.classList.remove("visible"); }
  }

  /* Enfocar una marca con el teclado desplaza la página, y ese desplazamiento
     no debe cerrar el globo que acaba de abrirse: solo se recoloca. */
  function globoAlDesplazar() {
    if (!marcaGlobo) { return; }
    if (document.activeElement === marcaGlobo) { colocaGlobo(marcaGlobo); }
    else { ocultaGlobo(); }
  }

  function graficos() {
    $$(".figura svg [data-valor]").forEach(function (marca) {
      if (!marca.getAttribute("tabindex")) { marca.setAttribute("tabindex", "0"); }
      if (!marca.getAttribute("role")) { marca.setAttribute("role", "img"); }
      if (!marca.getAttribute("aria-label")) {
        marca.setAttribute("aria-label",
          (marca.getAttribute("data-rotulo") || "") + ": " + (marca.getAttribute("data-valor") || ""));
      }
      on(marca, "mouseenter", function () { muestraGlobo(marca); });
      on(marca, "focus", function () { muestraGlobo(marca); });
      on(marca, "mouseleave", ocultaGlobo);
      on(marca, "blur", ocultaGlobo);
    });
    on(document, "keydown", function (ev) { if (ev.key === "Escape") { ocultaGlobo(); } });
    on(window, "scroll", globoAlDesplazar, { passive: true });
    on(window, "resize", globoAlDesplazar);
  }

  function redibujaGraficos() {
    // Los SVG toman sus colores de las variables CSS, asi que el cambio de
    // tema no exige redibujar nada: basta con retirar el globo abierto.
    ocultaGlobo();
  }

  /* =======================================================================
     11. Arranque
     ======================================================================= */
  function arranca() {
    tema();
    menu();
    indice();
    arriba();
    paneles();
    tablas();
    impresion();
    simulador();
    formulario();
    graficos();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", arranca);
  } else {
    arranca();
  }
}());
