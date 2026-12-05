# Aero-CLID Archipiélago S.L. — web del proyecto

> **Proyecto académico · CIFP Los Gladiolos · Módulo EMR.**
> Aero-CLID Archipiélago S.L. es una **empresa simulada con fines educativos**.
> No está constituida, no presta servicios y no tiene clientes.

Web corporativa estática que sirve a la vez como presentación de la empresa simulada y
como apoyo para defender el plan de empresa en clase.

---

## 0. Dos versiones de la web

El repositorio contiene **dos sitios completos e independientes**:

| | Dónde está | Dirección publicada |
| --- | --- | --- |
| **Versión 1** (la original) | la raíz del repositorio | `…github.io/aeroclid-archipielago./` |
| **Versión 2** (rehecha desde cero) | la carpeta `v2/` | `…github.io/aeroclid-archipielago./v2/` |

La versión 2 no toca ni un archivo de la versión 1. Es más grande: once
páginas en lugar de siete, con páginas nuevas de **tecnología y flota**,
**casos de uso y nueve opiniones simuladas**, **normativa y seguridad** y
**preguntas frecuentes**; ocho gráficos propios en SVG con su tabla de datos;
y un diseño distinto, con tema claro y oscuro de verdad.

El programa que genera la versión 2 está en `v2-fuente/`, con sus
instrucciones y sus dos auditorías. Ver `v2-fuente/README.md`.

Las dos versiones dicen lo mismo en las cifras, porque las dos salen del mismo
plan de empresa.

---

## 1. Qué hay en el repositorio (versión 1)

```
index.html             Portada: hero, problema, propuesta diferencial, fases, público, cifras
servicios.html         Fase 1 (comercial), Fase 2 (I+D), precios, flota, normativa
equipo.html            Los 4 socios, organigrama y matriz de polivalencia
plan-de-empresa.html   Los 12 apartados, con índice lateral, simulador y gráficos
contacto.html          Formulario de demostración (no envía ni guarda nada)
aviso-legal.html       Naturaleza académica, marcas de terceros, logotipo con IA
404.html               Página de error (autocontenida: lleva su CSS dentro)
.nojekyll              Evita que GitHub Pages procese el sitio con Jekyll
README.md              Este archivo

css/styles.css         Única hoja de estilos (incluye la hoja de impresión)
js/main.js             Menú, índice, simulador, DAFO/CAME, formulario, animaciones

assets/img/
  aeroclid-logo.png      Logotipo para web (820 px)
  aeroclid-logo-640.png  Versión para la imagen grande de portada
  aeroclid-logo-320.png  Versión para pantallas de alta densidad
  aeroclid-logo-160.png  Versión para cabecera y pie
  favicon.png            Icono de pestaña (96 px)
  og-aeroclid.png        Imagen para redes sociales (1200 × 630)

robots.txt                     Indicaciones para los buscadores
sitemap.xml                     Mapa del sitio
AEROCLID_LOGO.png              Logotipo original a máxima resolución (1965 × 1407)
```

Las imágenes de `assets/img/` se han generado a partir de `AEROCLID_LOGO.png`.
**El original no se ha modificado ni se ha borrado ningún archivo.**

Los documentos internos del proyecto (`PROMPT_WEB_AERO-CLID.md` e
`INFORME_AERO-CLID_sin_contacto.md`) están en el disco local pero **no se versionan**:
`.gitignore` los excluye para que no se publiquen en GitHub Pages. Ten en cuenta que
siguen siendo recuperables de los commits anteriores mientras el repositorio sea público.

### Requisitos técnicos

HTML5, CSS3 y JavaScript puros. **Sin frameworks, sin compilación y sin dependencias
externas (ni CDN)**: la web funciona en GitHub Pages y también sin conexión a internet,
abriendo `index.html` directamente desde el navegador. Todas las rutas son relativas.

La navegación, el contenido y las tablas funcionan **con JavaScript desactivado**.
JavaScript solo añade mejoras: menú móvil plegable, índice que resalta la sección activa,
barra de progreso, conmutador DAFO/CAME, simulador y validación del formulario.

---

## 2. Cómo editar los textos

No hace falta instalar nada: los archivos son texto plano y se pueden editar desde el
propio GitHub (botón del lápiz) o desde cualquier editor.

| Qué quieres cambiar | Dónde |
|---|---|
| Un texto de una página | El `.html` correspondiente |
| Un color de la marca | `css/styles.css`, bloque `:root` del principio |
| El menú de navegación | La lista `<ul class="nav__lista">` **de cada uno de los HTML** |
| El pie de página | El bloque `<footer class="pie">` **de cada uno de los HTML** |
| Los valores de partida del simulador | `js/main.js`, objeto `VALORES_INICIALES`, y los `value=` de los `<input>` en `plan-de-empresa.html` |
| Las cifras de las tablas | Directamente en `plan-de-empresa.html` |

> **Importante:** la cabecera y el pie están escritos dentro de cada HTML (es un requisito
> del encargo, para que la navegación funcione sin JavaScript). Si cambias uno,
> **cámbialo en los seis archivos**: `index.html`, `servicios.html`, `equipo.html`,
> `plan-de-empresa.html`, `contacto.html` y `aviso-legal.html`. `404.html` tiene su propia
> cabecera y pie simplificados.

### Reglas de contenido que conviene respetar

- No publicar precios al público, NIF, dirección postal, teléfono, clientes conseguidos,
  testimonios, premios, certificaciones ni autorizaciones de AESA obtenidas.
- Las entidades reales (Cabildo, Gobierno de Canarias, REE, Endesa, resorts…) se citan
  siempre como **público objetivo o clientes potenciales**, nunca como clientes o
  colaboradores. Sin sus logotipos.
- La **Fase 2** lleva siempre el distintivo visible **«En investigación»** y la aclaración
  de que **no existe ningún acuerdo ni convenio firmado** con la ULL, el CSIC ni ningún
  organismo.
- Contacto de muestra: `contacto@aeroclid.example` y «Tenerife, Islas Canarias».
  Sin teléfonos, correos personales, fotos ni CV.
- Todo en español de España, con importes en formato español (5.008,62 €).

---

## 3. Cómo ver la web antes de publicarla

- **Lo más rápido:** descarga el repositorio y abre `index.html` con doble clic. Funciona
  entero, sin servidor.
- **Con un servidor local** (opcional, si tienes Python instalado):
  ```bash
  python3 -m http.server 8000
  ```
  y abre `http://localhost:8000`.

---

## 4. Cómo publicar con GitHub Pages

Los pasos detallados, pensados para hacerlos **desde una tablet**, están al final de este
archivo, en el apartado **«Publicar desde la tablet, paso a paso»**.

En resumen: `Settings` → `Pages` → `Deploy from a branch` → rama `main` → carpeta `/ (root)`
→ `Save`.

---

## 5. Qué queda pendiente

- [ ] **Formación y experiencia de Cristóbal, Irene y David.** En `equipo.html` hay un
      comentario `<!-- TODO: formación y experiencia -->` en cada una de las tres tarjetas.
      Al rellenarlas, copia la estructura del bloque `<details class="perfil">` de Lidia.
- [ ] **Plan de tesorería mes a mes (enero–diciembre).** En `plan-de-empresa.html`,
      apartado 11, hay un comentario `<!-- TODO: plan de tesorería enero-diciembre -->`.
      El plan solo fija el saldo inicial de 5.500 €; el reparto mensual no está calculado y
      no se ha inventado.
- [ ] **URL absoluta para Open Graph.** Las etiquetas `og:image` usan ruta relativa porque
      al construir la web no se conocía el dominio final. Cuando GitHub Pages esté activo,
      se puede cambiar por la URL completa para que la vista previa en redes sociales y en
      WhatsApp funcione siempre.
- [ ] **Revisar el nombre del repositorio.** Termina en un punto
      (`aeroclid-archipielago.`), lo que deja una URL con un punto final
      (`…github.io/aeroclid-archipielago./`). Funciona, pero es raro de dictar y algunos
      programas lo recortan al detectar enlaces. Se puede renombrar en
      `Settings` → `General` → `Repository name`.
- [ ] **Revisar el logotipo en imprenta.** El `.png` del repositorio está limpio, pero si
      se recupera la versión `.jpeg` original hay que comprobar que no lleve la marca de
      agua «Contenido generado por IA» en la esquina inferior izquierda.

---

## 6. Publicar desde la tablet, paso a paso

Todo se hace desde el navegador de la tablet, en `github.com`. No hace falta instalar nada.
Si la página se te ve en versión móvil y no encuentras un menú, baja del todo y pulsa
**«Desktop version»** o **«Vista de escritorio»**.

### Paso 1 · Llevar los cambios a `main`

Los cambios están en la rama **`ccr-67024a13-pv98fz`**, no en `main`. Para pasarlos:

1. Entra en `github.com/davidpeb29-ship-it/aeroclid-archipielago.`
2. Normalmente verás un aviso amarillo que dice
   **«ccr-67024a13-pv98fz had recent pushes»** con un botón verde
   **«Compare & pull request»**. Púlsalo.
   - Si no aparece, pulsa la pestaña **«Pull requests»** → botón verde **«New pull request»**
     y elige: *base* = `main`, *compare* = `ccr-67024a13-pv98fz`.
3. Comprueba arriba que pone `base: main ← compare: ccr-67024a13-pv98fz`.
4. Pulsa el botón verde **«Create pull request»**.
5. En la página que se abre, baja y pulsa **«Merge pull request»** y después
   **«Confirm merge»**.
6. Ya está: `main` tiene la web.

> **Atajo:** si prefieres no usar pull requests, entra en la pestaña **«Code»**, pulsa el
> selector de ramas (pone `main`), elige `ccr-67024a13-pv98fz`, y desde ahí
> **«Contribute»** → **«Open pull request»**. Acaba igual que arriba.

### Paso 2 · Activar GitHub Pages

1. En el repositorio, pulsa la pestaña **«Settings»** (el engranaje). En móvil puede estar
   dentro del menú **«…»** que hay a la derecha de las pestañas.
2. En la columna de la izquierda, busca y pulsa **«Pages»**.
3. En **«Build and deployment»** → **«Source»**, elige **«Deploy from a branch»**.
4. Justo debajo, en **«Branch»**, elige **`main`** y, en la carpeta, **`/ (root)`**.
5. Pulsa **«Save»**.

### Paso 3 · Esperar y abrir la web

1. Espera entre **1 y 3 minutos**. Puedes recargar la página de *Pages*: cuando esté lista
   aparece un recuadro verde con **«Your site is live at…»** y la dirección.
2. La dirección será:
   **`https://davidpeb29-ship-it.github.io/aeroclid-archipielago./`**
   (ojo al punto final antes de la barra: forma parte del nombre del repositorio).
3. Si quieres seguir el despliegue, en la pestaña **«Actions»** verás el proceso
   *pages build and deployment* con una marca verde cuando termine.

### Si algo no sale bien

| Qué ves | Qué hacer |
|---|---|
| Error 404 al abrir la web | Espera 2–3 minutos más y recarga. Comprueba en *Settings → Pages* que la rama es `main` y la carpeta `/ (root)`. |
| La web se ve sin estilos, como texto plano | Comprueba que el archivo `.nojekyll` sigue en la raíz del repositorio. |
| Los cambios nuevos no aparecen | Fuerza la recarga: mantén pulsado el botón de recargar del navegador y elige recarga completa, o abre la web en una pestaña privada. |
| No encuentras la pestaña «Settings» | Activa la vista de escritorio del navegador, al final de la página. |

### Cada vez que cambies algo más adelante

Edita el archivo en GitHub con el lápiz, baja, escribe una descripción breve del cambio y
pulsa **«Commit changes»** eligiendo **«Commit directly to the `main` branch»**.
La web se vuelve a publicar sola en 1–2 minutos.

---

## 7. Accesibilidad y comprobaciones

- HTML semántico, un solo `<h1>` por página y jerarquía de encabezados correcta.
- Enlace «Saltar al contenido principal», foco visible y navegación completa por teclado.
- Todas las imágenes tienen `alt`; los SVG informativos tienen `<title>` y `<desc>`.
- Las tablas anchas se desplazan dentro de su contenedor y son accesibles por teclado.
- Se respeta `prefers-reduced-motion`.
- Probado a 390 px (móvil), 800 y 1280 px (tablet) y 1920 px (proyector).

Para la defensa en clase, `plan-de-empresa.html` tiene un botón
**«Imprimir / guardar PDF»** con una hoja de estilos de impresión propia: oculta el menú y
el índice, despliega los perfiles y evita que las tablas se partan entre páginas.
