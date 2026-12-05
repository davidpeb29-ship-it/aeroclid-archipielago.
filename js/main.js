/* ==========================================================================
   Aero-CLID Archipiélago S.L. — JavaScript común
   Sin dependencias externas. Toda mejora es progresiva: la web funciona
   completa (navegación, contenido y tablas) con JavaScript desactivado.
   ========================================================================== */
(function () {
  'use strict';

  /* ---------------------------------------------------------------------
     Utilidades
     --------------------------------------------------------------------- */
  var $  = function (sel, ctx) { return (ctx || document).querySelector(sel); };
  var $$ = function (sel, ctx) {
    return Array.prototype.slice.call((ctx || document).querySelectorAll(sel));
  };

  var reducirMovimiento = window.matchMedia
    ? window.matchMedia('(prefers-reduced-motion: reduce)')
    : { matches: false };

  /* useGrouping 'always' fuerza el separador de miles también en cifras de cuatro
     dígitos (5.008,62 €), tal como pide el proyecto. Los navegadores que no lo
     admiten vuelven al formato español por defecto. */
  function formateador(opciones) {
    try {
      return new Intl.NumberFormat('es-ES', opciones);
    } catch (e) {
      delete opciones.useGrouping;
      return new Intl.NumberFormat('es-ES', opciones);
    }
  }
  var fmtEuro = formateador({
    style: 'currency', currency: 'EUR', useGrouping: 'always',
    minimumFractionDigits: 2, maximumFractionDigits: 2
  });
  var fmtEuro0 = formateador({
    style: 'currency', currency: 'EUR', useGrouping: 'always',
    minimumFractionDigits: 0, maximumFractionDigits: 0
  });
  var fmtNum = formateador({ useGrouping: 'always' });

  var SVGNS = 'http://www.w3.org/2000/svg';
  function svgEl(nombre, attrs) {
    var el = document.createElementNS(SVGNS, nombre);
    for (var k in attrs) {
      if (Object.prototype.hasOwnProperty.call(attrs, k)) {
        el.setAttribute(k, attrs[k]);
      }
    }
    return el;
  }

  /* ---------------------------------------------------------------------
     1. Menú móvil accesible
     --------------------------------------------------------------------- */
  function iniciarMenu() {
    var boton = $('.menu-boton');
    var nav   = $('#navegacion-principal');
    if (!boton || !nav) { return; }

    function cerrar() {
      nav.classList.remove('esta-abierto');
      boton.setAttribute('aria-expanded', 'false');
      boton.querySelector('.menu-boton__texto').textContent = 'Menú';
    }
    function abrir() {
      nav.classList.add('esta-abierto');
      boton.setAttribute('aria-expanded', 'true');
      boton.querySelector('.menu-boton__texto').textContent = 'Cerrar';
    }

    boton.addEventListener('click', function () {
      if (boton.getAttribute('aria-expanded') === 'true') { cerrar(); }
      else { abrir(); }
    });

    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { cerrar(); }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && boton.getAttribute('aria-expanded') === 'true') {
        cerrar();
        boton.focus();
      }
    });

    document.addEventListener('click', function (e) {
      if (boton.getAttribute('aria-expanded') !== 'true') { return; }
      if (!e.target.closest('.cabecera')) { cerrar(); }
    });

    window.addEventListener('resize', function () {
      if (window.innerWidth > 920) { cerrar(); }
    });

    cerrar();
  }

  /* ---------------------------------------------------------------------
     2. Aparición suave de bloques
     --------------------------------------------------------------------- */
  function iniciarAparicion() {
    var elementos = $$('.aparece');
    if (!elementos.length) { return; }

    if (reducirMovimiento.matches || !('IntersectionObserver' in window)) {
      elementos.forEach(function (el) { el.classList.add('visible'); });
      return;
    }

    var obs = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (entrada.isIntersecting) {
          entrada.target.classList.add('visible');
          obs.unobserve(entrada.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

    elementos.forEach(function (el, i) {
      el.style.transitionDelay = Math.min(i % 4, 3) * 70 + 'ms';
      obs.observe(el);
    });
  }

  /* ---------------------------------------------------------------------
     3. Barra de progreso de lectura
     --------------------------------------------------------------------- */
  function iniciarProgreso() {
    var relleno = $('.barra-progreso__relleno');
    if (!relleno) { return; }
    var marco = false;

    function pintar() {
      marco = false;
      var doc = document.documentElement;
      var total = doc.scrollHeight - doc.clientHeight;
      var pct = total > 0 ? (doc.scrollTop / total) * 100 : 0;
      relleno.style.width = Math.max(0, Math.min(100, pct)).toFixed(2) + '%';
    }
    function alDesplazar() {
      if (!marco) { marco = true; window.requestAnimationFrame(pintar); }
    }
    window.addEventListener('scroll', alDesplazar, { passive: true });
    window.addEventListener('resize', alDesplazar);
    pintar();
  }

  /* ---------------------------------------------------------------------
     4. Índice del plan de empresa: sección activa
     --------------------------------------------------------------------- */
  function iniciarIndice() {
    var enlaces = $$('[data-indice] a[href^="#"]');
    if (!enlaces.length) { return; }

    var mapa = [];
    enlaces.forEach(function (a) {
      var destino = document.getElementById(a.getAttribute('href').slice(1));
      if (destino) { mapa.push({ enlace: a, seccion: destino }); }
    });
    if (!mapa.length) { return; }

    var activo = null;
    function marcar(entrada) {
      if (activo === entrada.seccion) { return; }
      activo = entrada.seccion;
      /* La página lleva dos copias del índice (escritorio y móvil): se marcan
         todos los enlaces que apuntan a la misma sección, no solo uno. */
      mapa.forEach(function (m) {
        var esActivo = m.seccion === entrada.seccion;
        m.enlace.classList.toggle('esta-activo', esActivo);
        if (esActivo) { m.enlace.setAttribute('aria-current', 'true'); }
        else { m.enlace.removeAttribute('aria-current'); }
      });
    }

    var marco = false;
    function revisar() {
      marco = false;
      /* Un apartado pasa a estar activo cuando su borde superior cruza la cabecera
         fija, con un pequeño margen. Coincide con scroll-padding-top de <html>. */
      var cabecera = document.querySelector('.cabecera');
      var limite = (cabecera ? cabecera.offsetHeight : 72) + 40;
      var elegido = mapa[0];
      for (var i = 0; i < mapa.length; i++) {
        if (mapa[i].seccion.getBoundingClientRect().top <= limite) {
          elegido = mapa[i];
        }
      }
      // Al final de la página, resalta el último apartado
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) {
        elegido = mapa[mapa.length - 1];
      }
      marcar(elegido);
    }
    function alDesplazar() {
      if (!marco) { marco = true; window.requestAnimationFrame(revisar); }
    }

    window.addEventListener('scroll', alDesplazar, { passive: true });
    window.addEventListener('resize', alDesplazar);
    revisar();
  }

  /* ---------------------------------------------------------------------
     5. Botón de impresión
     --------------------------------------------------------------------- */
  function iniciarImpresion() {
    $$('[data-imprimir]').forEach(function (b) {
      b.hidden = false;
      b.addEventListener('click', function () {
        // Despliega los perfiles para que salgan completos en el PDF
        $$('details.perfil').forEach(function (d) { d.open = true; });
        window.print();
      });
    });
  }

  /* ---------------------------------------------------------------------
     6. Conmutador DAFO ↔ CAME
     --------------------------------------------------------------------- */
  function iniciarConmutador() {
    var conmutador = $('[data-conmutador]');
    if (!conmutador) { return; }
    var botones = $$('.conmutador__boton', conmutador);
    var paneles = $$('[data-panel]');

    function activar(clave) {
      botones.forEach(function (b) {
        b.setAttribute('aria-selected', String(b.dataset.vista === clave));
        b.setAttribute('tabindex', b.dataset.vista === clave ? '0' : '-1');
      });
      paneles.forEach(function (p) { p.hidden = p.dataset.panel !== clave; });
    }

    botones.forEach(function (b, i) {
      b.addEventListener('click', function () { activar(b.dataset.vista); });
      b.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!d) { return; }
        e.preventDefault();
        var siguiente = botones[(i + d + botones.length) % botones.length];
        siguiente.focus();
        activar(siguiente.dataset.vista);
      });
    });

    activar('dafo');
  }

  /* ---------------------------------------------------------------------
     7. Simulador del umbral de rentabilidad
     --------------------------------------------------------------------- */
  var VALORES_INICIALES = {
    precio: 750,
    variable: 200,
    fijos: 27107.50,
    jornadas: 60
  };

  function iniciarSimulador() {
    var sim = $('#simulador');
    if (!sim) { return; }

    var campos = {};
    ['precio', 'variable', 'fijos', 'jornadas'].forEach(function (clave) {
      campos[clave] = {
        rango:  $('#rango-' + clave, sim),
        numero: $('#num-' + clave, sim)
      };
    });

    var salida = {
      jornadas:    $('#res-jornadas', sim),
      exactas:     $('#res-jornadas-exactas', sim),
      facturacion: $('#res-facturacion', sim),
      resultado:   $('#res-resultado', sim),
      neto:        $('#res-neto', sim),
      impuesto:    $('#res-impuesto', sim),
      margen:      $('#res-margen', sim)
    };
    var cajaResultado = $('#caja-resultado', sim);
    var aviso = $('#simulador-aviso', sim);
    var lector = $('#simulador-lector', sim);
    var grafico = $('#simulador-grafico', sim);

    // Recorta un valor al rango declarado en el deslizador de ese campo.
    function acotar(clave, n) {
      var r = campos[clave].rango;
      var min = parseFloat(r.min), max = parseFloat(r.max);
      if (isFinite(min)) { n = Math.max(min, n); }
      if (isFinite(max)) { n = Math.min(max, n); }
      return n;
    }

    function leer() {
      var v = {};
      for (var k in campos) {
        var n = parseFloat(campos[k].numero.value);
        v[k] = acotar(k, isFinite(n) ? n : VALORES_INICIALES[k]);
      }
      v.precio   = Math.max(0, v.precio);
      v.variable = Math.max(0, v.variable);
      v.fijos    = Math.max(0, v.fijos);
      v.jornadas = Math.max(0, Math.round(v.jornadas));
      return v;
    }

    function sincronizar(origen, clave) {
      var c = campos[clave];
      var valor = origen === 'rango' ? c.rango.value : c.numero.value;
      if (origen === 'rango') { c.numero.value = valor; }
      else if (valor !== '' && isFinite(parseFloat(valor))) {
        c.rango.value = acotar(clave, parseFloat(valor));
      }
    }

    // Al abandonar el campo se escribe el valor que de verdad se ha usado:
    // ni un campo vacio ni una cifra fuera de rango pueden contradecir al resultado.
    function consolidar(clave) {
      var c = campos[clave];
      var n = parseFloat(c.numero.value);
      if (!isFinite(n)) { n = VALORES_INICIALES[clave]; }
      n = acotar(clave, n);
      if (clave === 'jornadas') { n = Math.round(n); }
      c.numero.value = n;
      c.rango.value = n;
    }

    function calcular() {
      var v = leer();
      var margenUnit = v.precio - v.variable;

      if (margenUnit <= 0) {
        sim.classList.add('tiene-error');
        aviso.classList.add('visible');
        lector.textContent = 'Aviso: el precio por jornada no supera el coste variable, ' +
          'por lo que no existe umbral de rentabilidad.';
        dibujarGrafico(null);
        return;
      }

      sim.classList.remove('tiene-error');
      aviso.classList.remove('visible');

      var jornadasEq    = Math.ceil(v.fijos / margenUnit);
      var ratioMargen   = margenUnit / v.precio;          // margen de contribución
      var facturacionEq = v.fijos / ratioMargen;          // sin redondear el margen
      var resultado     = v.jornadas * margenUnit - v.fijos;

      // El umbral se alcanza en una fracción de jornada; se redondea al alza porque
      // una jornada no se factura a medias. Se muestran las dos cifras.
      var jornadasExactas = v.fijos / margenUnit;

      // Impuesto sobre Sociedades al 15 %, solo si hay beneficio. Se redondea el
      // impuesto y después se resta, que es el orden con el que se calcula en el plan.
      var impuesto = resultado > 0 ? Math.round(resultado * 15) / 100 : 0;
      var neto     = resultado - impuesto;

      salida.jornadas.textContent    = fmtNum.format(jornadasEq);
      salida.exactas.textContent     =
        fmtNum.format(Math.round(jornadasExactas * 100) / 100) +
        ' jornadas exactas, redondeadas al alza a jornadas completas';
      salida.facturacion.textContent = fmtEuro.format(facturacionEq);
      salida.resultado.textContent   = fmtEuro.format(resultado);
      salida.neto.textContent        = fmtEuro.format(neto);
      salida.impuesto.textContent    = resultado > 0
        ? 'tras ' + fmtEuro.format(impuesto) + ' de Impuesto sobre Sociedades al 15\u00a0%'
        : 'sin Impuesto sobre Sociedades: no hay beneficio que gravar';
      salida.margen.textContent      = fmtNum.format(Math.round(ratioMargen * 1000) / 10) + '\u00a0%';

      cajaResultado.classList.toggle('resultado--destacado', resultado >= 0);
      cajaResultado.classList.toggle('resultado--negativo', resultado < 0);

      lector.textContent = 'Umbral de rentabilidad: ' + fmtNum.format(jornadasEq) +
        ' jornadas, equivalentes a ' + fmtEuro.format(facturacionEq) +
        ' de facturación. Con ' + fmtNum.format(v.jornadas) + ' jornadas previstas, el resultado ' +
        'antes de impuestos sería de ' + fmtEuro.format(resultado) + '.';

      dibujarGrafico({
        precio: v.precio, variable: v.variable, fijos: v.fijos,
        jornadas: v.jornadas, jornadasEq: jornadasEq
      });
    }

    /* Gráfico de ingresos frente a costes, dibujado en SVG propio */
    function dibujarGrafico(d) {
      if (!grafico) { return; }
      while (grafico.firstChild) { grafico.removeChild(grafico.firstChild); }
      if (!d) { return; }

      var W = 640, H = 360;
      var m = { t: 18, r: 18, b: 46, l: 72 };
      var aw = W - m.l - m.r, ah = H - m.t - m.b;

      /* Redondea el tope de cada eje a una cifra legible (1, 2, 2,5 o 5 × 10^n) */
      function topeRedondo(valor, divisiones) {
        if (!(valor > 0)) { return divisiones; }
        var bruto = valor / divisiones;
        var magnitud = Math.pow(10, Math.floor(Math.log(bruto) / Math.LN10));
        var norm = bruto / magnitud;
        var paso = norm <= 1 ? 1 : norm <= 2 ? 2 : norm <= 2.5 ? 2.5 : norm <= 5 ? 5 : 10;
        return paso * magnitud * divisiones;
      }

      var maxJor = topeRedondo(Math.max(d.jornadas, d.jornadasEq, 10) * 1.18, 4);
      var maxY = topeRedondo(Math.max(
        maxJor * d.precio,
        d.fijos + maxJor * d.variable
      ) * 1.04, 5);
      if (!(maxY > 0)) { maxY = 1; }

      var x = function (j) { return m.l + (j / maxJor) * aw; };
      var y = function (e) { return m.t + ah - (e / maxY) * ah; };

      grafico.setAttribute('viewBox', '0 0 ' + W + ' ' + H);

      // Rejilla y eje Y
      var pasos = 5;
      for (var i = 0; i <= pasos; i++) {
        var val = (maxY / pasos) * i;
        var yy = y(val);
        grafico.appendChild(svgEl('line', {
          x1: m.l, x2: m.l + aw, y1: yy, y2: yy, class: 'svg-rejilla'
        }));
        var t = svgEl('text', { x: m.l - 9, y: yy + 4, class: 'svg-etiqueta', 'text-anchor': 'end' });
        t.textContent = fmtEuro0.format(val);
        grafico.appendChild(t);
      }

      // Eje X
      grafico.appendChild(svgEl('line', {
        x1: m.l, x2: m.l + aw, y1: m.t + ah, y2: m.t + ah, class: 'svg-eje'
      }));
      grafico.appendChild(svgEl('line', {
        x1: m.l, x2: m.l, y1: m.t, y2: m.t + ah, class: 'svg-eje'
      }));
      for (var k = 0; k <= 4; k++) {
        var jv = Math.round((maxJor / 4) * k);
        var tx = svgEl('text', { x: x(jv), y: m.t + ah + 20, class: 'svg-etiqueta', 'text-anchor': 'middle' });
        tx.textContent = fmtNum.format(jv);
        grafico.appendChild(tx);
      }
      var tituloX = svgEl('text', {
        x: m.l + aw / 2, y: H - 8, class: 'svg-titulo-eje', 'text-anchor': 'middle'
      });
      tituloX.textContent = 'JORNADAS DE SERVICIO AL AÑO';
      grafico.appendChild(tituloX);

      var tituloY = svgEl('text', {
        x: 14, y: m.t + ah / 2, class: 'svg-titulo-eje', 'text-anchor': 'middle',
        transform: 'rotate(-90 14 ' + (m.t + ah / 2) + ')'
      });
      tituloY.textContent = 'EUROS';
      grafico.appendChild(tituloY);

      // Zona de beneficio
      var jEq = d.fijos / (d.precio - d.variable);
      if (jEq < maxJor) {
        grafico.appendChild(svgEl('polygon', {
          points: [
            x(jEq) + ',' + y(jEq * d.precio),
            x(maxJor) + ',' + y(maxJor * d.precio),
            x(maxJor) + ',' + y(d.fijos + maxJor * d.variable)
          ].join(' '),
          fill: '#7AB929', 'fill-opacity': '.18'
        }));
      }

      // Costes totales
      grafico.appendChild(svgEl('line', {
        x1: x(0), y1: y(d.fijos),
        x2: x(maxJor), y2: y(d.fijos + maxJor * d.variable),
        stroke: '#B4443A', 'stroke-width': '3', 'stroke-linecap': 'round'
      }));
      // Costes fijos
      grafico.appendChild(svgEl('line', {
        x1: x(0), y1: y(d.fijos), x2: x(maxJor), y2: y(d.fijos),
        stroke: '#8A5A00', 'stroke-width': '2', 'stroke-dasharray': '6 5'
      }));
      // Ingresos
      grafico.appendChild(svgEl('line', {
        x1: x(0), y1: y(0), x2: x(maxJor), y2: y(maxJor * d.precio),
        stroke: '#1769AA', 'stroke-width': '3', 'stroke-linecap': 'round'
      }));

      // Punto de equilibrio
      if (jEq < maxJor) {
        grafico.appendChild(svgEl('line', {
          x1: x(jEq), y1: m.t, x2: x(jEq), y2: m.t + ah,
          stroke: '#0B2545', 'stroke-width': '1.5', 'stroke-dasharray': '4 4'
        }));
        grafico.appendChild(svgEl('circle', {
          cx: x(jEq), cy: y(jEq * d.precio), r: '7',
          fill: '#fff', stroke: '#0B2545', 'stroke-width': '3'
        }));
        var etq = svgEl('text', {
          x: Math.min(x(jEq) + 12, W - m.r - 4), y: m.t + 16,
          class: 'svg-etiqueta svg-etiqueta--fuerte',
          'text-anchor': x(jEq) > m.l + aw * 0.72 ? 'end' : 'start'
        });
        etq.textContent = 'Equilibrio: ' + fmtNum.format(d.jornadasEq) + ' jornadas';
        grafico.appendChild(etq);
      }

      // Jornadas previstas
      grafico.appendChild(svgEl('circle', {
        cx: x(d.jornadas), cy: y(d.jornadas * d.precio), r: '6',
        fill: '#1B7A43', stroke: '#fff', 'stroke-width': '2.5'
      }));
    }

    // Enlaces de los controles
    Object.keys(campos).forEach(function (clave) {
      var c = campos[clave];
      if (!c.rango || !c.numero) { return; }
      c.rango.addEventListener('input', function () { sincronizar('rango', clave); calcular(); });
      c.numero.addEventListener('input', function () { sincronizar('numero', clave); calcular(); });
      c.numero.addEventListener('change', function () { sincronizar('numero', clave); calcular(); });
      c.numero.addEventListener('blur', function () { consolidar(clave); calcular(); });
    });

    var restablecer = $('#simulador-restablecer', sim);
    if (restablecer) {
      restablecer.addEventListener('click', function () {
        Object.keys(campos).forEach(function (clave) {
          campos[clave].numero.value = VALORES_INICIALES[clave];
          campos[clave].rango.value = VALORES_INICIALES[clave];
        });
        calcular();
      });
    }

    calcular();
    window.addEventListener('resize', function () { calcular(); });
  }

  /* ---------------------------------------------------------------------
     8. Formulario de contacto (demostración: no envía ni guarda nada)
     --------------------------------------------------------------------- */
  function iniciarFormulario() {
    var form = $('#formulario-contacto');
    if (!form) { return; }

    var confirmacion = $('#confirmacion-envio');
    var reExpCorreo = /^[^\s@]+@[^\s@]+\.[A-Za-z]{2,}$/;

    function error(campo, mensaje) {
      var envoltorio = campo.closest('.campo') || campo.closest('.casilla');
      var hueco = envoltorio ? envoltorio.querySelector('.campo__error') : null;
      if (envoltorio) { envoltorio.setAttribute('data-error', mensaje ? 'true' : 'false'); }
      if (hueco) { hueco.textContent = mensaje || ''; }
      campo.setAttribute('aria-invalid', mensaje ? 'true' : 'false');
      return !mensaje;
    }

    function validarCampo(campo) {
      var v = (campo.value || '').trim();
      if (campo.type === 'checkbox') {
        return error(campo, campo.checked ? '' : 'Debes aceptar el aviso de privacidad para continuar.');
      }
      if (campo.required && !v) {
        return error(campo, 'Este campo es obligatorio.');
      }
      if (campo.type === 'email' && v && !reExpCorreo.test(v)) {
        return error(campo, 'Escribe una dirección de correo válida, por ejemplo nombre@dominio.example.');
      }
      if (campo.id === 'nombre' && v && v.length < 2) {
        return error(campo, 'Indica un nombre de al menos 2 caracteres.');
      }
      if (campo.id === 'mensaje' && v && v.length < 10) {
        return error(campo, 'Describe tu consulta con al menos 10 caracteres.');
      }
      return error(campo, '');
    }

    var controles = $$('input, select, textarea', form).filter(function (c) {
      return c.type !== 'submit' && c.type !== 'reset' && c.type !== 'button';
    });

    /* El envío correcto vacía el formulario con form.reset(), lo que dispara el
       evento 'reset'. Esta marca evita que ese manejador oculte la confirmación
       que el envío acaba de mostrar. */
    var limpiandoTrasEnvio = false;

    controles.forEach(function (c) {
      c.addEventListener('blur', function () { validarCampo(c); });
      c.addEventListener('input', function () {
        var env = c.closest('.campo') || c.closest('.casilla');
        if (env && env.getAttribute('data-error') === 'true') { validarCampo(c); }
      });
      if (c.type === 'checkbox' || c.tagName === 'SELECT') {
        c.addEventListener('change', function () { validarCampo(c); });
      }
    });

    form.setAttribute('novalidate', 'novalidate');

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (confirmacion) { confirmacion.classList.remove('visible'); }

      var primerFallo = null;
      controles.forEach(function (c) {
        if (!validarCampo(c) && !primerFallo) { primerFallo = c; }
      });

      if (primerFallo) {
        primerFallo.focus();
        if (primerFallo.scrollIntoView) {
          primerFallo.scrollIntoView({
            block: 'center',
            behavior: reducirMovimiento.matches ? 'auto' : 'smooth'
          });
        }
        return;
      }

      // Demostración académica: no se envía ni se almacena absolutamente nada.
      var nombre = ($('#nombre', form).value || '').trim();
      var saludo = $('#confirmacion-nombre');
      if (saludo) {
        saludo.textContent = nombre ? nombre.split(/\s+/)[0] : '';
      }
      if (confirmacion) {
        confirmacion.classList.add('visible');
        confirmacion.setAttribute('tabindex', '-1');
        confirmacion.focus({ preventScroll: true });
        confirmacion.scrollIntoView({
          block: 'center',
          behavior: reducirMovimiento.matches ? 'auto' : 'smooth'
        });
      }
      limpiandoTrasEnvio = true;
      form.reset();
      controles.forEach(function (c) { error(c, ''); });
    });

    form.addEventListener('reset', function () {
      var trasEnvio = limpiandoTrasEnvio;
      limpiandoTrasEnvio = false;
      window.setTimeout(function () {
        controles.forEach(function (c) { error(c, ''); });
        if (confirmacion && !trasEnvio) { confirmacion.classList.remove('visible'); }
      }, 0);
    });
  }

  /* ---------------------------------------------------------------------
     9. Tablas anchas accesibles por teclado
     --------------------------------------------------------------------- */
  function iniciarTablas() {
    $$('.tabla-envoltorio').forEach(function (env) {
      var tabla = env.querySelector('table');
      if (!tabla) { return; }
      function revisar() {
        var desborda = env.scrollWidth > env.clientWidth + 1;
        if (desborda) {
          env.setAttribute('tabindex', '0');
          env.setAttribute('role', 'region');
          var cap = tabla.querySelector('caption');
          env.setAttribute('aria-label',
            'Tabla desplazable' + (cap ? ': ' + cap.textContent.trim().slice(0, 90) : ''));
        } else {
          env.removeAttribute('tabindex');
          env.removeAttribute('role');
          env.removeAttribute('aria-label');
        }
      }
      revisar();
      window.addEventListener('resize', revisar);
    });
  }

  /* ---------------------------------------------------------------------
     Saltos largos sin animación
     En el plan de empresa un salto del índice puede recorrer más de 8.000 px:
     animarlo tarda varios segundos y marea. A partir de dos pantallas y media
     el salto se hace instantáneo; los cortos siguen siendo suaves.
     --------------------------------------------------------------------- */
  function iniciarSaltosLargos() {
    var raiz = document.documentElement;
    document.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a) { return; }
      var id = a.getAttribute('href').slice(1);
      if (!id) { return; }
      var destino = document.getElementById(id);
      if (!destino) { return; }
      var distancia = Math.abs(destino.getBoundingClientRect().top);
      if (distancia < window.innerHeight * 2.5) { return; }
      var previo = raiz.style.scrollBehavior;
      raiz.style.scrollBehavior = 'auto';
      window.setTimeout(function () { raiz.style.scrollBehavior = previo; }, 0);
    }, true);
  }

  /* ---------------------------------------------------------------------
     Arranque
     --------------------------------------------------------------------- */
  function arrancar() {
    iniciarMenu();
    iniciarAparicion();
    iniciarProgreso();
    iniciarIndice();
    iniciarImpresion();
    iniciarConmutador();
    iniciarSimulador();
    iniciarFormulario();
    iniciarTablas();
    iniciarSaltosLargos();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', arrancar);
  } else {
    arrancar();
  }
})();
