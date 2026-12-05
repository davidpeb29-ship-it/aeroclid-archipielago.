# Generador de la segunda versión de la web

Esta carpeta **no se publica como página**: contiene el programa que escribe
los archivos de `../v2/`. La web publicada es la de `../v2/`, que ya está
compilada y versionada, así que **no hace falta ejecutar nada para que el
sitio funcione**.

## Qué hay aquí

| Archivo | Para qué sirve |
| --- | --- |
| `datos.py` | Todas las cifras del plan de empresa, en un único sitio. Incluye `comprobaciones()`, que cuadra el modelo y detiene la compilación si algo no suma. |
| `web.py` | Piezas comunes: cabecera, pie, tarjetas, tablas, listas, iconos. |
| `graficos.py` | Los ocho gráficos SVG, calculados a partir de `datos.py`. |
| `p_*.py` | Una página cada uno. |
| `opiniones.py`, `preguntas_datos.py` | Textos de las opiniones simuladas y de las preguntas frecuentes. |
| `estilos.css`, `guion.js` | La hoja de estilo y el guion que se copian tal cual a `../v2/`. |
| `construir.py` | Junta todo y escribe `../v2/`. |
| `pruebas/` | Las dos auditorías. |

## Cómo volver a compilar

Hace falta Python 3 con Pillow:

```bash
cd v2-fuente
python3 construir.py          # escribe ../v2/
```

Para comprobarlo:

```bash
cd v2-fuente/pruebas
python3 auditar.py ../../v2                 # enlaces, ARIA, encabezados, restos de plantilla
node navegar.js "$(cd ../../v2 && pwd)"     # navegador: contraste, teclado, formulario, móvil
```

La segunda necesita Playwright instalado. Las dos deben terminar con
«SIN FALLOS ESTÁTICOS» y «TODO CORRECTO EN NAVEGADOR».

## Aviso importante si editas a mano

Si cambias directamente un `.html` de `../v2/`, el cambio **se pierde** la
próxima vez que alguien ejecute `construir.py`. Para que el cambio sea
permanente hay que hacerlo aquí, en el `p_*.py` correspondiente.

Si solo quieres un retoque rápido desde la tableta y no vas a volver a
compilar, editar el HTML de `../v2/` funciona perfectamente.
