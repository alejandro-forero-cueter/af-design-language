# AF Design Language

Sistema de diseño personal de Alejandro Forero para interfaces de software, gráficos editoriales de datos, documentos y presentaciones. Este repositorio es la fuente de verdad: tokens, reglas, adaptadores y demos de referencia viven aquí, y los agentes de IA que diseñan para mí lo leen y lo actualizan con cada iteración.

![Informe paginado](lab/2026-12_open-source-scan/shots/D1_a.png)

## Principios

- **El color significa algo.** Verde sube, rojo baja, ámbar marca umbrales y riesgos, azul informa. Las categorías se reparten en el espectro (azul, verde, ámbar, rojo, turquesa, rosa, naranja). Nunca todo en un solo tono.
- **Cero etiquetas decorativas.** Sin pills de sección, eyebrows en mayúsculas, índices `01 ·`, encabezados corridos ni marquillas. El titular hace el trabajo.
- **Hairlines, no sopa de tarjetas.** Estructura con divisores de 1px y espacio en blanco; la elevación queda para modales, docks e inspectores.
- **Cifras serias.** `tabular-nums` en toda cifra, números alineados a la derecha, etiquetas directas en los gráficos.
- **Tipografía:** Geist (o Plus Jakarta Sans en editorial) + JetBrains Mono.

## Cuatro packs

| Pack | Para qué | Base |
|---|---|---|
| `software_dark` | Apps, herramientas dev/AI | Negro puro, hairlines `rgba(255,255,255,.085)`, botones pill, dock esmerilado |
| `software_light` | Dashboards, ERPs, CRMs | Blanco + sidebar `#F9F9F8`, 3 columnas con hairlines `#EBEBEB` |
| `editorial_dataviz` | Gráficos, informes, memos | Papel cálido `#F6F5F1`, titular de tesis, color semántico |
| `concept_decks` | Slides 16:9 y frameworks | Lienzo `#F2F5FA`, título directo, un tono por sección |

## Paleta

| Tono | Claro | Oscuro | Suave | Uso |
|---|---|---|---|---|
| blue | `#2952E3` | `#7B96FF` | `#DBEAFE` | información, acción |
| green | `#0F9D63` | `#34D399` | `#DCFCE7` | crecimiento, positivo |
| red | `#E03E3E` | `#F87171` | `#FEE2E2` | caída, negativo |
| amber | `#E09A00` | `#FBBF24` | `#FEF3C7` | umbral, alerta |
| teal | `#0E94B0` | `#22D3EE` | `#CFFAFE` | categoría |
| pink | `#D6407A` | `#F472B6` | `#FCE7F3` | categoría |
| orange | `#EA6A1F` | `#FB923C` | `#FFEDD5` | categoría |

Gris de contexto: `#9CA3AF`.

## Estructura

```
tokens.json          tokens canónicos: tipografía, paleta, packs, reglas de chrome
tokens.css           variables CSS (data-theme="dark" | "light")
python/charts_style.py  tema Matplotlib que lee tokens.json
feedback_log.md      preferencias aprobadas, historial y lista negra de anti-patrones
demos/               demos de referencia aprobados (HTML a pantalla completa)
skill/SKILL.md       la skill de agente que aplica este sistema
lab/                 exploraciones en revisión; nada aquí es regla hasta aprobarse
```

## Uso

**HTML:** enlaza `tokens.css` y carga Geist + JetBrains Mono desde Google Fonts.

**React / Next.js / Tailwind:** copia las variables de `tokens.css` a `globals.css` y usa `data-theme`.

**Python:**

```python
from charts_style import apply_matplotlib_theme
apply_matplotlib_theme(pack="editorial_dataviz")
```

## Demos

| Demo | Qué muestra |
|---|---|
| [P2](demos/P2_dark_keynote_slidev.html) | Keynote oscuro con revelado por clic |
| [W3](demos/W3_docs_fumadocs.html) | Documentación con sidebar y tabla de contenido |
| [W4](demos/W4_components_cmdk_sonner_vaul.html) | Command palette, toasts y drawer |
| [W5](demos/W5_scrollytelling_gsap_lenis.html) | Scrollytelling de datos |
| [D1](demos/D1_paged_report.html) | Informe paginado listo para PDF |
| [D2](demos/D2_onepager_memo_typst.html) | Memo de decisión de una página |
| [M2](demos/M2_data_motion_animejs.html) | Motion de datos (bar race + línea) |
| [M3](demos/M3_micro_interactions_motion.html) | Microinteracciones |
| [V1](demos/V1_editorial_charts_plot.html) | Gráficos editoriales con Observable Plot |

Todos los datos de los demos son ilustrativos.

## Cómo evoluciona

Cada crítica o aprobación visual se traduce en una regla concreta (hex, tamaño, anti-patrón), se registra en `feedback_log.md`, se aplica a `tokens.*` y a los demos, y se publica aquí con un commit.

## Créditos

Los demos usan librerías open source cargadas desde CDN (reveal.js, GSAP, Lenis, anime.js, Paged.js, Observable Plot, D3, ECharts, Mermaid, rough-notation). `demos/_reveal-5.1.0.css` es una copia de reveal.js (MIT, Hakim El Hattab).
