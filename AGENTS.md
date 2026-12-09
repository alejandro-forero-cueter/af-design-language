# AF Design Language — Repository Guide

Fuente de verdad única del sistema de diseño personal de Alejandro Forero.
Repositorio público en GitHub (fuente de verdad): https://github.com/alejandro-forero-cueter/af-design-language. Esta carpeta es su clon local; todo cambio termina con `scripts/sync_repo.ps1` (commit + push). Nunca subir datos personales reales.

Este repositorio gobierna interfaces de software (HTML, React/Next.js/Tailwind), visualizaciones de datos editoriales (HTML/SVG, Python/Matplotlib) y presentaciones 16:9.

## Estructura

```
projects/af-design-language/
├── README.md                   ← portada pública del repo
├── AGENTS.md                   ← este archivo (estado, convenciones y próximos pasos)
├── skill/SKILL.md              ← copia publicada de la skill (se edita en Agent_OS/skills)
├── scripts/sync_repo.ps1       ← copia la skill, commit y push
├── tokens.json                 ← fuente de verdad única (tipografía, acentos, 4 packs)
├── tokens.css                  ← variables CSS listas para HTML puro o Tailwind/Next.js
├── feedback_log.md             ← memoria viva de gustos, ajustes y lista negra (anti-patrones)
├── python/
│   └── charts_style.py         ← adaptador Matplotlib/Python que lee tokens.json
├── demos/
│   ├── demo_ui_software.html   ← demo real a pantalla completa (Dark T3 + Light Folk + Dock)
│   ├── demo_presentacion_graficos.html ← demo 16:9 (Social Capital + Concept Decks + Vercel), limpio v1.3
│   ├── demo_misfinanzas_flujo_caja.html
│   ├── P2, W3, W4, W5, D1, D2, M2, M3, V1 (*.html) ← aprobados del lab 2026-12
│   └── _af.css, _reveal-5.1.0.css ← dependencias de los demos aprobados
└── lab/                        ← exploraciones pendientes de aprobación (no son reglas todavía)
    └── 2026-12_open-source-scan/ ← 13 demos + 30 repos open source, ver README.md
```

## Los 4 Packs Separados (NO mezclar sin intención)

1. `software_dark` — Apps & webs dark (T3 Code + Vercel + Liquid Glass Pill Dock).
2. `software_light` — ERPs, CRMs & webs light (Folk CRM 3-pane hairlines + Mobbin bento).
3. `editorial_dataviz` — Gráficos de datos y memos (estructura/elegancia de Social Capital en papel cálido `#F6F5F1`, sin su morado).
4. `concept_decks` — Slides conceptuales y diagramas (estructura `01 · JUDGE` / `04 · WAIT` / `TL;DR` en lienzo `#F2F5FA`, sin su chrome).

Reglas v1.3 (8 dic 2026), transversales: paleta multicolor con significado (`tokens.json > palette`: verde sube, rojo baja, ámbar umbral, espectro por categoría; nunca todo azul ni rampas monocromáticas) y cero etiquetas decorativas (sin pills de sección, eyebrows, índices `01 ·`, encabezados corridos ni marquilla `ALEJANDRO FORERO_`).

## Protocolo de evolución continua

Cada vez que Alejandro critique un entregable visual, elija un nuevo acento o mande un screenshot nuevo:
0. `git pull --ff-only` antes de tocar nada.
1. Registrar la decisión o anti-patrón en `feedback_log.md`.
2. Actualizar `tokens.json` y `tokens.css` (y `python/charts_style.py` si aplica).
3. Reflejar cualquier regla estructural nueva en `skill/SKILL.md` (copia pública de la skill).
4. Probar siempre con demos a pantalla completa con fuentes reales, nunca en cajitas genéricas.
5. Publicar: `powershell -ExecutionPolicy Bypass -File scripts\sync_repo.ps1 -Message "..."`.

## Estado del lab (2026-12-08)
- `lab/2026-12_open-source-scan/`: 13 demos (decks, web, documentos, motion, gráficos) construidos con librerías open source reales + screenshots + videos.
- Galería de aprobación: https://claude.ai/artifact/ApkMFs4pJj38PzSvHemenD (colección db `reviews`). Cuando Alejandro diga "procesa aprobaciones del lab", seguir el README del lab.
- Nada del lab es regla hasta que se apruebe.
- Revisión procesada el 2026-12-08 (v1.3). Demos ok: P2, W3, W4, W5, D1, D2, M2, M3, V1 (copiados a `demos/`). Quizás: M1, W1, W2. No: P1 (rampa azul monocromática). Pendiente: V2.
- Repos ok: animateui, animejs, echarts, excalidraw, gsap, heroui, hyperframes, magicui, motion, motioncanvas, motionprimitives, observableplot, pagedjs, remotion, revealjs, roughnotation, shadcn, slidev, tldraw, tremor, typst. No: fumadocs, reactbits. Sin revisar: mermaid, marp, quarto, cmdk, sonner, vaul, lenis.

## Próximos pasos sugeridos
- Congelar el acento ganador tras usar los demos en 1-2 proyectos reales.
- Cuando Alejandro decida reformar `MisFinanzas`, conectar `tokens.css` directamente a `projects/MisFinanzas/app/globals.css`.
- Expandir `python/` con generadores directos de `small_multiples`, `stacked_bar` y `annotated_timeline` exportables a PNG/SVG/PPTX.
