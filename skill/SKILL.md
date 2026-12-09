---
name: af-design-language
description: Sistema de diseño personal y evolutivo de Alejandro Forero para software UI (HTML/React/Next.js/Tailwind), gráficos editoriales de datos y presentaciones 16:9. Separa 4 packs independientes (software_dark, software_light, editorial_dataviz estilo Social Capital sin morado, y concept_decks), con paleta multicolor semántica y cero etiquetas decorativas, y ejecuta un loop obligatorio de aprendizaje continuo que actualiza el repositorio con cada feedback visual de Alejandro. Activar cuando Alejandro pida diseñar o reformar una UI, página web, dashboard, tabla, gráfico, presentación, documento visual, o cuando dé feedback visual o comparta referencias para mejorar su design language.
---

# AF Design Language — Skill de Producción y Evolución Continua

Fuente de verdad única del sistema: el repositorio público de GitHub
https://github.com/alejandro-forero-cueter/af-design-language

Copia local de trabajo (clon git de ese repo):
`C:/Users/aleja/OneDrive/Agent_OS/projects/af-design-language/`

Antes de leer o modificar, sincronizar: `git -C "C:/Users/aleja/OneDrive/Agent_OS/projects/af-design-language" pull --ff-only` (si no hay red, seguir con la copia local). Si la carpeta no existe, clonarla con `gh repo clone alejandro-forero-cueter/af-design-language` en esa ruta.

**El repo es público:** nunca subir datos personales reales (saldos, cuentas, nombres de clientes o terceros, rutas de archivos privados, `.env`). Los datos de demos siempre ilustrativos y las marcas de terceros ficticias.

Archivos obligatorios a leer antes de diseñar cualquier pieza:
1. `C:/Users/aleja/OneDrive/Agent_OS/projects/af-design-language/tokens.json` (tokens canónicos: tipografía, acentos y 4 packs).
2. `C:/Users/aleja/OneDrive/Agent_OS/projects/af-design-language/feedback_log.md` (preferencias vigentes, historial de iteraciones y **Lista Negra de anti-patrones**).

---

## 1. Selección del Pack (SEPARACIÓN ESTRICTA)

Nunca mezcles packs sin intención explícita. Antes de generar código o gráficos, identifica cuál de los 4 packs aplica:

| Pack | Cuándo usarlo | Estética base |
|---|---|---|
| `software_dark` | Apps, workspaces, herramientas dev/AI, portadas dark | Inspiración T3 Code + Vercel + Liquid Glass Pill Dock. Negro puro `#000000`, elevación mínima `#09090B`/`#111113`, hairlines `1px rgba(255,255,255,0.085)`, botones pill (blanco sólido + ghost), `⌘K`, dock flotante esmerilado. |
| `software_light` | ERPs, CRMs, dashboards operativos light, webs corporativas | Inspiración Folk CRM + Mobbin. Blanco puro `#FFFFFF` + sidebar `#F9F9F8`, 3 columnas separadas por hairlines `1px #EBEBEB` (cero sopa de tarjetas), pills semánticas pastel suaves, tarjetas bento `#F5F5F5` sin borde solo en showcases. |
| `editorial_dataviz` | Gráficos de datos, reportes financieros, memos, artículos | Inspiración Social Capital (tipografía, elegancia y sobriedad — **NUNCA su morado**). Papel cálido `#F6F5F1`, titular de tesis resaltando 1 palabra/frase clave en su color semántico, series con la paleta multicolor (gris `#C7C9CE` solo para contexto), etiquetas directas y fuente abajo izquierda. Sin marquilla ni firma. Repertorio: `small_multiples_threshold`, `stacked_bar_direct_label`, `paired_bar_and_trend`, `stack_architecture_matrix`. |
| `concept_decks` | Slides conceptuales 16:9, frameworks, pitch decks, diagramas de ideas | Estructura de slides `01 · JUDGE` / `04 · WAIT` / `TL;DR` pero **sin su chrome**: lienzo hielo `#F2F5FA`, título grande directo, cero pills, eyebrows o índices. Cada slide o sección puede tener su propio tono. Repertorio: `annotated_timeline`, `two_col_contrast`, `scatter_with_regression`, `five_step_multihue`. Para decks de producto/técnicos: keynote oscuro estilo Slidev (`demos/P2_dark_keynote_slidev.html`). |

### Reglas transversales (aplican a los 4 packs)
- **Tipografía:** `Geist` (o `Plus Jakarta Sans` en editorial) + `JetBrains Mono` para índices, códigos y cifras. `font-variant-numeric: tabular-nums` obligatorio en toda cifra y tabla; números alineados a la derecha.
- **Cero sopa de tarjetas:** en software UI, estructurar con divisores `1px` hairlines y espacio en blanco, reservando tarjetas/elevación solo para modales, inspectores, docks y bloques bento hero.
- **Paleta multicolor con significado (v1.3, obligatoria):** nunca todo azul ni monocromático. Usar `tokens.json > palette`: sube/gana `green #0F9D63`, baja/pierde `red #E03E3E`, riesgo `amber #E09A00`, acción/info `blue #2952E3`, más `teal`, `pink`, `orange` para categorías. Categorías distintas = tonos distintos (orden blue, green, amber, red, teal, pink, orange); mínimo 2-3 tonos por pieza; gris solo para contexto. La palabra clave del titular va en el color de lo que afirma. Fondos neutros (blanco, negro, papel, hielo) se mantienen; el color vive en datos, estados, íconos y acentos. Variables CSS: `--af-blue`, `--af-green`, `--af-pos`, `--af-neg`, etc. Matplotlib: `axes.prop_cycle` ya trae el spectrum.
- **Cero etiquetas decorativas (v1.3, obligatoria):** en presentaciones, HTML, webs y documentos está prohibido: pills/badges arriba (`INFORME · Q4 2026`, `01 · JUDGE`, `NUEVO`), eyebrows en mayúsculas monoespaciadas sobre títulos, numeración `01 · RESUMEN`, índices arriba a la derecha, encabezados corridos en documentos, la marquilla `ALEJANDRO FORERO_` y chips de metadata técnica. Permitido solo lo funcional: ejes, etiquetas directas de datos, línea de fuente, número de página, navegación y pills de estado que son dato en tablas. Labels en sentence case.
- **Demos de referencia aprobados (lab 2026-12, en `demos/`):** `P2_dark_keynote_slidev`, `W3_docs`, `W4_components_cmdk_sonner_vaul`, `W5_scrollytelling_gsap_lenis`, `D1_paged_report` (informes PDF con Paged.js), `D2_onepager_memo_typst`, `M2_data_motion_animejs`, `M3_micro_interactions_motion`, `V1_editorial_charts_plot` (Observable Plot). Librerías aprobadas: shadcn/ui, Magic UI, HeroUI, Animate UI, Motion Primitives, Tremor, Motion, GSAP, anime.js, Remotion, Motion Canvas, Hyperframes, reveal.js, Slidev, Typst, Paged.js, Observable Plot, ECharts, Excalidraw, tldraw, Rough Notation. Rechazadas: React Bits, Fumadocs.
- **Previews reales:** cuando Alejandro pida ver demos o iteraciones de diseño, entregar HTML real a pantalla completa con Google Fonts reales para abrir en navegador (no cajitas miniatura aplastadas en un sandbox).
- **Cherry-picks externos (`opensourceui.in`):** en React/Next.js/Tailwind v4 se permite adaptar solo piezas sobrias (Docks, Sheen/Floating Pills, Tablas SaaS/Billing, Comboboxes, Keyboard Shortcuts, Device Mockups, Credit Card Glass puntual). Prohibido importar widgets decorativos/gimmicky.

---

## 2. Adaptadores por Tecnología

- **HTML puro / Webs / Decks 16:9:** importar o inyectar variables de `C:/Users/aleja/OneDrive/Agent_OS/projects/af-design-language/tokens.css` y cargar `Geist` + `JetBrains Mono`.
- **React / Next.js / Tailwind:** mapear `tokens.css` al `globals.css` del proyecto (usando `data-theme="dark"|"light"` y `data-accent`).
- **Python (Matplotlib / PNG / SVG / PDF / PPTX):** importar `apply_matplotlib_theme(pack=..., accent=...)` desde `C:/Users/aleja/OneDrive/Agent_OS/projects/af-design-language/python/charts_style.py`.

---

## 3. Protocolo de Aprendizaje Continuo (OBLIGATORIO)

Este sistema está diseñado para volverse cada vez más afilado con el uso real. Cada vez que Alejandro:
- critique algo que generaste ("esto se ve genérico", "demasiado borde", "cambia esta letra", "este color no"),
- apruebe un ajuste específico ("así exacto me gusta", "dejemos el verde como acento fijo"), o
- envíe nuevos screenshots o referencias visuales,

DEBE ejecutarse este ciclo inmediatamente:

1. **Diagnosticar la regla exacta:** traducir el comentario subjetivo en un parámetro concreto (hex, tamaño, tracking, radio, densidad, tipo de gráfico o anti-patrón).
2. **Actualizar `feedback_log.md`:** registrar la fecha, el aprendizaje aprobado y, si algo fue rechazado, añadirlo a la sección **Anti-Patrones / Lista Negra** para que ningún agente vuelva a repetirlo.
3. **Actualizar la fuente de verdad en el repo:** modificar `tokens.json`, `tokens.css` y/o `python/charts_style.py` (y los demos en `demos/` si el cambio es estructural) para que el cambio quede vivo en código.
4. **Actualizar esta `SKILL.md` (si aplica):** si surge un nuevo pack, una nueva plantilla de gráfico/slide o una regla nueva de comportamiento, actualizar `SKILL.md` en `C:/Users/aleja/OneDrive/Agent_OS/skills/af-design-language/SKILL.md` y ejecutar:
   `powershell -ExecutionPolicy Bypass -File "C:\Users\aleja\OneDrive\Agent_OS\scripts\sync_skills.ps1"`
5. **Publicar en GitHub (obligatorio):** revisar que no haya datos personales en lo modificado y ejecutar
   `powershell -ExecutionPolicy Bypass -File "C:\Users\aleja\OneDrive\Agent_OS\projects\af-design-language\scripts\sync_repo.ps1" -Message "<versión>: <cambio>"`
   (copia esta `SKILL.md` a `skill/SKILL.md`, hace commit y push). Un cambio no está terminado hasta que está en GitHub.
6. **Confirmar en 1-2 líneas:** informar qué regla/token se actualizó y el commit publicado.
