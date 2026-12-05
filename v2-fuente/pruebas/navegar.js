/* Auditoría en navegador de la versión 2. */
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const BASE = process.argv[2] || path.join(__dirname, 'v2out');
const PAGINAS = ['index.html','servicios.html','tecnologia.html','casos.html',
  'equipo.html','plan-de-empresa.html','normativa.html','preguntas.html',
  'contacto.html','aviso-legal.html','404.html'];
const ANCHOS = [320, 360, 414, 768, 1024, 1440];

const fallos = [];
const avisos = [];
const F = (m) => fallos.push(m);
const A = (m) => avisos.push(m);

const url = (p) => 'file://' + path.join(BASE, p);

async function conPagina(browser, ancho, alto, fn) {
  const ctx = await browser.newContext({ viewport: { width: ancho, height: alto } });
  const page = await ctx.newPage();
  const errores = [];
  page.on('console', (m) => { if (m.type() === 'error') errores.push(m.text()); });
  page.on('pageerror', (e) => errores.push('pageerror: ' + e.message));
  try { await fn(page, errores); } finally { await ctx.close(); }
}

async function desbordes(page, etiqueta) {
  const malos = await page.evaluate(() => {
    const salida = [];
    const docW = document.documentElement.clientWidth;
    if (document.documentElement.scrollWidth > docW + 1) {
      salida.push({ sel: 'html', tipo: 'documento',
                    exceso: document.documentElement.scrollWidth - docW });
    }
    document.querySelectorAll('*').forEach((el) => {
      const cs = getComputedStyle(el);
      if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') return;
      if (el.classList && el.classList.contains('solo-lector')) return;
      if (el.scrollWidth > el.clientWidth + 1 && el.clientWidth > 0) {
        // si algún ancestro declara scroll, no es un desborde del diseño
        let p = el.parentElement, ok = false;
        while (p) {
          const o = getComputedStyle(p).overflowX;
          if (o === 'auto' || o === 'scroll') { ok = true; break; }
          p = p.parentElement;
        }
        if (ok) return;
        const id = el.id ? '#' + el.id : '';
        const cl = el.className && typeof el.className === 'string'
          ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '';
        salida.push({ sel: el.tagName.toLowerCase() + id + cl, tipo: 'elemento',
                      exceso: el.scrollWidth - el.clientWidth });
      }
    });
    const anchoVista = document.documentElement.clientWidth;
    const oculto = (el) => {
      // los elementos sólo para lector de pantalla se recortan a 1px a propósito
      let p = el;
      while (p && p !== document.body) {
        if (p.classList && p.classList.contains('solo-lector')) return true;
        p = p.parentElement;
      }
      return false;
    };
    const enScroll = (el) => {
      let p = el.parentElement;
      while (p) {
        const o = getComputedStyle(p).overflowX;
        if (o === 'auto' || o === 'scroll') return true;
        p = p.parentElement;
      }
      return false;
    };
    document.querySelectorAll('body *').forEach((el) => {
      const b = el.getBoundingClientRect();
      if (b.width === 0 || b.height === 0) return;
      if (oculto(el) || enScroll(el)) return;
      if (b.right > anchoVista + 1 && getComputedStyle(el).position !== 'fixed') {
        const id = el.id ? '#' + el.id : '';
        const cl = el.className && typeof el.className === 'string'
          ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '';
        salida.push({ sel: el.tagName.toLowerCase() + id + cl, tipo: 'sale a la derecha',
                      exceso: Math.round(b.right - r.width) });
      }
    });
    return salida;
  });
  const vistos = new Set();
  for (const m of malos) {
    const clave = etiqueta + m.sel + m.tipo;
    if (vistos.has(clave)) continue;
    vistos.add(clave);
    F(`${etiqueta} desborde ${m.tipo}: ${m.sel} (+${m.exceso}px)`);
  }
}

// --- 1. cada página en cada ancho: errores de consola y desbordes ---------
async function bloque1(browser) {
  for (const p of PAGINAS) {
    for (const w of ANCHOS) {
      await conPagina(browser, w, 900, async (page, errores) => {
        const resp = await page.goto(url(p), { waitUntil: 'load' });
        await page.waitForTimeout(140);
        await desbordes(page, `${p}@${w}`);
        if (errores.length) F(`${p}@${w} consola: ${errores.join(' | ')}`);
      });
    }
  }
}

// --- 2. objetivos táctiles y foco visible --------------------------------
async function bloque2(browser) {
  for (const p of PAGINAS) {
    await conPagina(browser, 360, 800, async (page) => {
      await page.goto(url(p));
      const chicos = await page.evaluate(() => {
        const sel = 'a[href], button, input, select, textarea, summary, [tabindex="0"]';
        const out = [];
        document.querySelectorAll(sel).forEach((el) => {
          const b = el.getBoundingClientRect();
          if (b.width === 0 || b.height === 0) return;
          if (el.closest('svg')) return;
          // Los enlaces en medio de un texto están exentos (WCAG 2.5.8,
          // excepción «inline»): su tamaño lo fija la línea de texto.
          if (el.tagName === 'A' && getComputedStyle(el).display === 'inline') return;
          if (b.height < 24 || b.width < 24) {
            out.push({ t: el.tagName.toLowerCase(),
                       txt: (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 34),
                       w: Math.round(b.width), h: Math.round(b.height) });
          }
        });
        return out;
      });
      for (const c of chicos) {
        F(`${p} objetivo táctil pequeño: <${c.t}> "${c.txt}" ${c.w}×${c.h}px`);
      }
    });
  }
}

// --- 3. tema oscuro: se aplica y persiste --------------------------------
async function bloque3(browser) {
  await conPagina(browser, 1200, 900, async (page, errores) => {
    await page.goto(url('index.html'));
    const antes = await page.evaluate(() =>
      getComputedStyle(document.body).backgroundColor);
    await page.click('.tema');
    await page.waitForTimeout(120);
    const despues = await page.evaluate(() => ({
      fondo: getComputedStyle(document.body).backgroundColor,
      attr: document.documentElement.getAttribute('data-tema'),
      guardado: localStorage.getItem('aeroclid-tema'),
      pulsado: document.querySelector('.tema').getAttribute('aria-pressed'),
    }));
    if (antes === despues.fondo) F('tema: el fondo no cambia al pulsar el botón');
    if (despues.attr !== 'oscuro') F('tema: data-tema no queda en "oscuro"');
    if (despues.guardado !== 'oscuro') F('tema: no se guarda en localStorage');
    if (despues.pulsado !== 'true') F('tema: aria-pressed no pasa a true');
    // persistencia al navegar
    await page.click('a[href="servicios.html"]');
    await page.waitForLoadState('load');
    const tras = await page.evaluate(() =>
      document.documentElement.getAttribute('data-tema'));
    if (tras !== 'oscuro') F('tema: no persiste al cambiar de página');
    if (errores.length) F('tema consola: ' + errores.join(' | '));
  });
}

// --- 4. menú en pantalla estrecha ----------------------------------------
async function bloque4(browser) {
  await conPagina(browser, 360, 760, async (page, errores) => {
    await page.goto(url('index.html'));
    const visibleAntes = await page.isVisible('#nav-lista');
    if (visibleAntes) F('menú: la lista se ve antes de abrir el menú en 360px');
    await page.click('.menu-boton');
    await page.waitForTimeout(120);
    if (!(await page.isVisible('#nav-lista'))) F('menú: no se abre al pulsar');
    const exp = await page.getAttribute('.menu-boton', 'aria-expanded');
    if (exp !== 'true') F('menú: aria-expanded no pasa a true');
    await page.keyboard.press('Escape');
    await page.waitForTimeout(120);
    if (await page.isVisible('#nav-lista')) F('menú: Escape no lo cierra');
    const foco = await page.evaluate(() =>
      document.activeElement && document.activeElement.className);
    if (!String(foco).includes('menu-boton')) F('menú: Escape no devuelve el foco al botón');
    if (errores.length) F('menú consola: ' + errores.join(' | '));
  });
}

// --- 5. simulador --------------------------------------------------------
async function bloque5(browser) {
  await conPagina(browser, 1300, 1000, async (page, errores) => {
    await page.goto(url('plan-de-empresa.html'));
    const leer = () => page.evaluate(() => ({
      umbral: document.querySelector('#s-umbral').textContent.trim(),
      euros: document.querySelector('#s-umbral-euros').textContent.trim(),
      bai: document.querySelector('#s-resultado').textContent.trim(),
      neto: document.querySelector('#s-neto').textContent.trim(),
      ing: document.querySelector('#s-ingresos').textContent.trim(),
      seg: document.querySelector('#s-seguridad').textContent.trim(),
      ver: document.querySelector('#s-veredicto').textContent.trim(),
    }));
    const base = await leer();
    const esperado = {
      umbral: '50 jornadas', euros: '36.964,77 €',
      bai: '5.892,50 €', neto: '5.008,62 €', ing: '45.000,00 €',
    };
    for (const k of Object.keys(esperado)) {
      if (base[k] !== esperado[k]) {
        F(`simulador inicial ${k}: "${base[k]}" en vez de "${esperado[k]}"`);
      }
    }
    if (!/se cubren los costes/.test(base.ver)) F('simulador: veredicto inicial raro: ' + base.ver);

    // deslizador y campo numérico sincronizados
    await page.fill('#n-jornadas', '10');
    await page.dispatchEvent('#n-jornadas', 'input');
    await page.waitForTimeout(60);
    const r = await page.inputValue('#r-jornadas');
    if (r !== '10') F(`simulador: el deslizador no sigue al número (${r})`);
    const tras = await leer();
    if (!/no se cubren los costes/.test(tras.ver)) {
      F('simulador: con 10 jornadas debería avisar de que no se cubren costes: ' + tras.ver);
    }
    if (!tras.bai.startsWith('−')) F('simulador: resultado negativo sin signo menos: ' + tras.bai);

    // precio por debajo del coste variable: no hay umbral
    await page.fill('#n-precio', '300');
    await page.dispatchEvent('#n-precio', 'input');
    await page.fill('#n-variable', '600');
    await page.dispatchEvent('#n-variable', 'input');
    await page.waitForTimeout(60);
    const sin = await leer();
    if (!/No alcanzable/i.test(sin.umbral)) F('simulador: con margen negativo debería decir que no hay umbral: ' + sin.umbral);

    await page.fill('#n-variable', '200');
    await page.dispatchEvent('#n-variable', 'input');

    // campo vacío no debe romper nada
    await page.fill('#n-precio', '');
    await page.dispatchEvent('#n-precio', 'input');
    await page.waitForTimeout(60);
    const vacio = await leer();
    if (!vacio.ing || vacio.ing === 'NaN' || /NaN/.test(JSON.stringify(vacio))) {
      F('simulador: campo vacío produce NaN: ' + JSON.stringify(vacio));
    }

    // fuera de rango se recorta al salir del campo
    await page.fill('#n-jornadas', '9999');
    await page.dispatchEvent('#n-jornadas', 'change');
    await page.waitForTimeout(60);
    const recorte = await page.inputValue('#n-jornadas');
    if (recorte !== '150') F(`simulador: no recorta al máximo (${recorte})`);

    // los campos se escriben y se leen a la española
    await page.click('#s-reiniciar');
    await page.waitForTimeout(80);
    const sinDuro = (t) => t.replace(/\u00a0/g, ' ');
    const inicialFijos = await page.inputValue('#n-fijos');
    if (inicialFijos !== '27.107,50') {
      F(`simulador: los costes fijos deberían mostrarse como 27.107,50 y ponen "${inicialFijos}"`);
    }
    await page.fill('#n-precio', '1.200');
    await page.dispatchEvent('#n-precio', 'input');
    await page.waitForTimeout(60);
    const mil = await leer();
    if (sinDuro(mil.ing) !== '72.000,00 €') {
      F('simulador: "1.200" con punto de millar mal leído, ingresos ' + mil.ing);
    }
    await page.fill('#n-fijos', '30.000,50');
    await page.dispatchEvent('#n-fijos', 'change');
    await page.waitForTimeout(60);
    const coma = await page.inputValue('#n-fijos');
    if (coma !== '30.000,50') F(`simulador: "30.000,50" se normaliza mal a "${coma}"`);
    const trasComa = await leer();
    if (sinDuro(trasComa.euros) !== '36.000,60 €') {
      F('simulador: decimales con coma mal leídos, facturación ' + trasComa.euros);
    }

    // restablecer
    await page.click('#s-reiniciar');
    await page.waitForTimeout(80);
    const vuelta = await leer();
    if (vuelta.umbral !== esperado.umbral || vuelta.neto !== esperado.neto) {
      F('simulador: restablecer no devuelve los valores del plan: ' + JSON.stringify(vuelta));
    }
    if (errores.length) F('simulador consola: ' + errores.join(' | '));
  });
}

// --- 6. paneles DAFO/CAME ------------------------------------------------
async function bloque6(browser) {
  await conPagina(browser, 1300, 1000, async (page, errores) => {
    await page.goto(url('plan-de-empresa.html'));
    if (await page.isVisible('#p-came')) F('paneles: el panel CAME se ve al cargar');
    await page.click('#t-came');
    await page.waitForTimeout(100);
    if (!(await page.isVisible('#p-came'))) F('paneles: CAME no se muestra al pulsar');
    if (await page.isVisible('#p-dafo')) F('paneles: DAFO sigue visible tras pulsar CAME');
    const sel = await page.getAttribute('#t-came', 'aria-selected');
    if (sel !== 'true') F('paneles: aria-selected no se actualiza');
    // flechas del teclado
    await page.focus('#t-came');
    await page.keyboard.press('ArrowLeft');
    await page.waitForTimeout(100);
    if (!(await page.isVisible('#p-dafo'))) F('paneles: la flecha izquierda no vuelve a DAFO');
    const foco = await page.evaluate(() => document.activeElement.id);
    if (foco !== 't-dafo') F('paneles: la flecha no mueve el foco (' + foco + ')');
    if (errores.length) F('paneles consola: ' + errores.join(' | '));
  });
}

// --- 7. formulario de contacto -------------------------------------------
async function bloque7(browser) {
  await conPagina(browser, 1200, 1000, async (page, errores) => {
    await page.goto(url('contacto.html'));
    const nov = await page.getAttribute('#form-contacto', 'novalidate');
    if (nov === null) F('formulario: el JS no ha añadido novalidate');
    await page.click('#form-contacto button[type="submit"]');
    await page.waitForTimeout(140);
    if (!(await page.isVisible('#errores'))) F('formulario: no muestra el resumen de errores');
    const n = await page.evaluate(() => document.querySelectorAll('#errores li').length);
    if (n !== 5) F(`formulario: deberían listarse 5 errores y hay ${n}`);
    const rol = await page.getAttribute('#errores', 'role');
    if (rol !== 'alert') F('formulario: el resumen no es role="alert"');
    const inv = await page.getAttribute('#nombre', 'aria-invalid');
    if (inv !== 'true') F('formulario: aria-invalid no se marca');

    // correo inválido
    await page.fill('#nombre', 'Prueba');
    await page.fill('#correo', 'no-es-un-correo');
    await page.selectOption('#tipo', { index: 1 });
    await page.fill('#mensaje', 'Mensaje corto');
    await page.check('#acepto');
    await page.click('#form-contacto button[type="submit"]');
    await page.waitForTimeout(140);
    const n2 = await page.evaluate(() => document.querySelectorAll('#errores li').length);
    if (n2 !== 2) F(`formulario: con correo inválido y mensaje corto deberían quedar 2 errores y hay ${n2}`);

    // válido
    await page.fill('#correo', 'ejemplo@dominio.example');
    await page.fill('#mensaje', 'Este mensaje tiene más de veinte caracteres de sobra.');
    await page.click('#form-contacto button[type="submit"]');
    await page.waitForTimeout(160);
    if (!(await page.isVisible('#enviado'))) F('formulario: no muestra la confirmación');
    if (await page.isVisible('#errores')) F('formulario: el resumen de errores sigue visible');
    const quedo = await page.inputValue('#nombre');
    if (quedo !== '') F('formulario: no se vacía tras enviar');
    if (errores.length) F('formulario consola: ' + errores.join(' | '));
  });
}

// --- 8. índice lateral del plan y volver arriba --------------------------
async function bloque8(browser) {
  await conPagina(browser, 1400, 900, async (page, errores) => {
    await page.goto(url('plan-de-empresa.html'));
    await page.waitForTimeout(150);
    const primero = await page.evaluate(() => {
      const a = document.querySelector('.indice a[aria-current="true"]');
      return a ? a.getAttribute('href') : null;
    });
    if (primero !== '#ap1') F('índice: al cargar no marca el apartado 1 (' + primero + ')');
    await page.evaluate(() => document.querySelector('#ap8').scrollIntoView({ behavior: 'instant' }));
    await page.waitForTimeout(400);
    const act = await page.evaluate(() => {
      const a = document.querySelector('.indice a[aria-current="true"]');
      return a ? a.getAttribute('href') : null;
    });
    if (act !== '#ap8') F('índice: no sigue el desplazamiento (marca ' + act + ')');
    const marcados = await page.evaluate(() =>
      document.querySelectorAll('.indice a[aria-current="true"]').length);
    if (marcados !== 1) F('índice: hay ' + marcados + ' apartados marcados a la vez');
    if (!(await page.isVisible('.arriba'))) F('volver arriba: no aparece tras desplazarse');
    await page.click('.arriba');
    await page.waitForTimeout(1500);
    const y = await page.evaluate(() => window.pageYOffset);
    if (y > 10) F('volver arriba: no sube (y=' + y + ')');
    if (errores.length) F('índice consola: ' + errores.join(' | '));
  });
}

// --- 9. tablas desplazables y gráficos -----------------------------------
async function bloque9(browser) {
  await conPagina(browser, 360, 800, async (page) => {
    await page.goto(url('plan-de-empresa.html'));
    await page.waitForTimeout(200);
    const t = await page.evaluate(() => {
      const out = [];
      document.querySelectorAll('.tabla-envoltorio').forEach((c, i) => {
        const desborda = c.scrollWidth > c.clientWidth + 1;
        out.push({ i, desborda, tab: c.getAttribute('tabindex'),
                   rol: c.getAttribute('role'), etiq: !!c.getAttribute('aria-label') });
      });
      return out;
    });
    for (const x of t) {
      if (x.desborda && (x.tab !== '0' || x.rol !== 'region' || !x.etiq)) {
        F(`tabla ${x.i} desborda pero no es accesible por teclado (tabindex=${x.tab}, role=${x.rol}, etiqueta=${x.etiq})`);
      }
      if (!x.desborda && x.tab === '0') {
        A(`tabla ${x.i} no desborda y aun así es enfocable`);
      }
    }
    const pistas = await page.evaluate(() => {
      const out = [];
      document.querySelectorAll('.pista-scroll').forEach((p, i) => {
        const caja = p.previousElementSibling;
        out.push({ i, oculta: p.hidden,
                   desborda: caja ? caja.scrollWidth > caja.clientWidth + 1 : null });
      });
      return out;
    });
    for (const p of pistas) {
      if (p.desborda === false && !p.oculta) F(`pista de scroll ${p.i} visible sin desborde`);
      if (p.desborda === true && p.oculta) F(`pista de scroll ${p.i} oculta con desborde`);
    }
  });

  await conPagina(browser, 1300, 900, async (page, errores) => {
    await page.goto(url('plan-de-empresa.html'));
    await page.waitForTimeout(150);
    const g = await page.evaluate(() => {
      const figuras = [...document.querySelectorAll('.figura')];
      return {
        n: figuras.length,
        sinSvg: figuras.filter((f) => !f.querySelector('svg')).length,
        sinTabla: figuras.filter((f) => !f.querySelector('details table')).length,
        sinPie: figuras.filter((f) => !f.querySelector('.figura__pie')).length,
        marcas: document.querySelectorAll('.figura svg [data-valor]').length,
        sinEtiqueta: [...document.querySelectorAll('.figura svg [data-valor]')]
          .filter((m) => !m.getAttribute('aria-label')).length,
      };
    });
    if (g.sinSvg) F(`gráficos: ${g.sinSvg} figuras sin SVG`);
    if (g.sinTabla) F(`gráficos: ${g.sinTabla} figuras sin tabla de datos`);
    if (g.sinPie) F(`gráficos: ${g.sinPie} figuras sin nota al pie`);
    if (g.sinEtiqueta) F(`gráficos: ${g.sinEtiqueta} marcas sin aria-label`);
    if (g.marcas < 40) A(`gráficos: solo ${g.marcas} marcas con datos`);
    // globo al enfocar
    await page.evaluate(() => document.querySelector('.figura svg [data-valor]').focus());
    await page.waitForTimeout(160);
    const globo = await page.evaluate(() => {
      const g = document.querySelector('.globo');
      return g ? { visible: g.classList.contains('visible'), texto: g.textContent.trim() } : null;
    });
    if (!globo || !globo.visible) F('gráficos: el globo no aparece al enfocar una marca');
    else if (!globo.texto) F('gráficos: el globo aparece vacío');
    if (errores.length) F('gráficos consola: ' + errores.join(' | '));
  });
}

// --- 10. sin JavaScript --------------------------------------------------
async function bloque10(browser) {
  const ctx = await browser.newContext({ javaScriptEnabled: false,
                                         viewport: { width: 360, height: 800 } });
  const page = await ctx.newPage();
  try {
    await page.goto(url('index.html'));
    if (!(await page.isVisible('#nav-lista'))) F('sin JS: la navegación no se ve');
    if (await page.isVisible('.tema')) F('sin JS: el botón de tema sigue visible');
    if (await page.isVisible('.menu-boton')) F('sin JS: el botón de menú sigue visible');
    if (await page.isVisible('.arriba')) F('sin JS: el botón de volver arriba sigue visible');
    await page.goto(url('plan-de-empresa.html'));
    if (!(await page.isVisible('#p-dafo')) || !(await page.isVisible('#p-came'))) {
      F('sin JS: los paneles DAFO y CAME no se muestran los dos');
    }
    if (await page.isVisible('.conmutador')) F('sin JS: el conmutador sigue visible');
    const titulos = await page.evaluate(() =>
      [...document.querySelectorAll('.panel__titulo')]
        .filter((h) => getComputedStyle(h).display !== 'none').length);
    if (titulos !== 2) F('sin JS: los títulos de los paneles no se ven (' + titulos + ')');
    await page.goto(url('contacto.html'));
    const nov = await page.getAttribute('#form-contacto', 'novalidate');
    if (nov !== null) F('sin JS: el formulario lleva novalidate y pierde la validación nativa');
  } finally { await ctx.close(); }
}


// --- 11. contraste de todo el texto visible ------------------------------
const CONTRASTE = `(() => {
  const lum = (c) => {
    const f = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
    return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2];
  };
  const rgb = (s) => {
    const m = s.match(/rgba?\\(([^)]+)\\)/);
    if (!m) return null;
    const p = m[1].split(/[,\\s/]+/).filter(Boolean).map(Number);
    return { c: [p[0], p[1], p[2]], a: p.length > 3 ? p[3] : 1 };
  };
  const mezcla = (frente, fondo, a) => frente.map((v, i) => v * a + fondo[i] * (1 - a));
  const fondoDe = (el) => {
    let p = el, acumulado = null;
    while (p) {
      const b = rgb(getComputedStyle(p).backgroundColor);
      if (b && b.a > 0) {
        if (b.a >= 0.999) return acumulado ? mezcla(acumulado.c, b.c, acumulado.a) : b.c;
        acumulado = acumulado ? { c: mezcla(acumulado.c, b.c, acumulado.a), a: 1 - (1 - acumulado.a) * (1 - b.a) }
                              : { c: b.c, a: b.a };
      }
      p = p.parentElement;
    }
    return acumulado ? mezcla(acumulado.c, [255, 255, 255], acumulado.a) : [255, 255, 255];
  };
  const ratio = (a, b) => {
    const l1 = lum(a), l2 = lum(b);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  };
  const malos = [];
  const vistos = new Set();
  document.querySelectorAll('body *').forEach((el) => {
    if (el.closest('svg')) return;
    if (el.classList.contains('solo-lector')) return;
    // Lo marcado como decorativo no transmite información.
    if (el.closest('[aria-hidden="true"]')) return;
    const propio = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (!propio) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity < 0.6) return;
    const caja = el.getBoundingClientRect();
    if (caja.width === 0 || caja.height === 0) return;
    const col = rgb(cs.color);
    if (!col) return;
    const fondo = fondoDe(el);
    const texto = col.a < 1 ? mezcla(col.c, fondo, col.a) : col.c;
    const r = ratio(texto, fondo);
    const px = parseFloat(cs.fontSize);
    const grande = px >= 24 || (px >= 18.66 && +cs.fontWeight >= 700);
    const minimo = grande ? 3 : 4.5;
    if (r < minimo) {
      const sel = el.tagName.toLowerCase()
        + (el.id ? '#' + el.id : '')
        + (typeof el.className === 'string' && el.className.trim()
            ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.') : '');
      if (vistos.has(sel)) return;
      vistos.add(sel);
      malos.push({ sel, r: Math.round(r * 100) / 100, minimo, px,
                   txt: el.textContent.trim().slice(0, 32),
                   color: cs.color, fondo: 'rgb(' + fondo.map(Math.round).join(',') + ')' });
    }
  });
  return malos;
})()`;

async function bloque11(browser) {
  for (const esquema of ['light', 'dark']) {
    for (const p of PAGINAS) {
      const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 },
                                             colorScheme: esquema });
      const page = await ctx.newPage();
      await page.goto(url(p));
      await page.waitForTimeout(120);
      await page.evaluate(() => document.querySelectorAll('details').forEach((d) => { d.open = true; }));
      await page.evaluate(() => document.querySelectorAll('[data-panel]').forEach((d) => d.removeAttribute('hidden')));
      await page.waitForTimeout(80);
      const malos = await page.evaluate(CONTRASTE);
      for (const m of malos) {
        F(`contraste ${esquema} ${p}: ${m.sel} "${m.txt}" ${m.r}:1 (mínimo ${m.minimo}; ${m.color} sobre ${m.fondo})`);
      }
      await ctx.close();
    }
  }
}

// --- 12. capturas --------------------------------------------------------
async function capturas(browser) {
  const dir = path.join(__dirname, 'tomas');
  fs.mkdirSync(dir, { recursive: true });
  for (const [p, w, tema] of [['index.html', 1440, null], ['index.html', 390, null],
                              ['index.html', 1440, 'oscuro'], ['servicios.html', 1440, null],
                              ['tecnologia.html', 1440, null], ['casos.html', 1440, null],
                              ['equipo.html', 1440, null], ['plan-de-empresa.html', 1440, null],
                              ['plan-de-empresa.html', 1440, 'oscuro'],
                              ['normativa.html', 1440, null], ['preguntas.html', 1440, null],
                              ['contacto.html', 1440, null], ['aviso-legal.html', 1440, null],
                              ['404.html', 1440, null]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 900 },
                                           deviceScaleFactor: 1,
                                           colorScheme: tema === 'oscuro' ? 'dark' : 'light' });
    const page = await ctx.newPage();
    await page.goto(url(p));
    // Recorremos la pagina para que se carguen las imagenes diferidas; si no,
    // la captura de pagina completa sale con huecos en el pie.
    await page.evaluate(async () => {
      const alto = document.documentElement.scrollHeight;
      for (let y = 0; y < alto; y += 700) {
        window.scrollTo(0, y);
        await new Promise((r) => setTimeout(r, 12));
      }
      window.scrollTo(0, 0);
      document.querySelectorAll('img[loading="lazy"]').forEach((i) => {
        i.loading = 'eager';
      });
      await Promise.all(Array.prototype.map.call(
        document.images, (i) => (i.complete ? i.decode().catch(() => {}) : null)));
    });
    await page.waitForTimeout(500);
    const nombre = `${p.replace('.html', '')}-${w}${tema ? '-' + tema : ''}.png`;
    await page.screenshot({ path: path.join(dir, nombre), fullPage: true });
    await ctx.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  const bloques = [bloque1, bloque2, bloque3, bloque4, bloque5, bloque6, bloque7,
                   bloque8, bloque9, bloque10, bloque11];
  for (const b of bloques) {
    try { await b(browser); } catch (e) { F(`${b.name} ha fallado: ${e.message}`); }
  }
  if (process.argv.includes('--capturas')) {
    try { await capturas(browser); } catch (e) { F('capturas: ' + e.message); }
  }
  await browser.close();
  console.log(`\nFALLOS: ${fallos.length}`);
  fallos.forEach((f) => console.log('  ✗ ' + f));
  console.log(`\nAVISOS: ${avisos.length}`);
  avisos.forEach((a) => console.log('  · ' + a));
  if (!fallos.length) console.log('\n>>> TODO CORRECTO EN NAVEGADOR');
  process.exit(fallos.length ? 1 : 0);
})();
