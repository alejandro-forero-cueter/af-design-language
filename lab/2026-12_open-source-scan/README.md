# Lab 2026-12 — Scan de recursos open source de diseño

Fecha: 2026-12-08. Objetivo: encontrar los repos de diseño más populares (presentaciones, web, documentos, motion, gráficos), construir demos en el AF Design Language y que Alejandro apruebe qué entra a la skill.

Galería de aprobación (privada, guarda decisiones en db): https://claude.ai/artifact/ApkMFs4pJj38PzSvHemenD
Colección db: `reviews`, un doc por pieza (`id` = P1..V2 para demos, `R_<repo>` para referencias), campos `status` (`ok` | `mb` | `no` | ``), `note`, `title`, `updatedAt`.

## Estructura
- `demos/` — 13 demos HTML reales (abrir con doble clic). `_af.css` = base compartida espejo de `tokens.css`. `_reveal-5.1.0.css` = CSS de reveal.js vendorizado (el sandbox de artifacts bloquea CSS externo que no sea Google Fonts).
- `shots/` — screenshots PNG de cada demo (Playwright, 1440px).
- `refs/` — screenshots de los 30 sitios oficiales.
- `videos/` — MP4 de los demos con movimiento (M1, M2, M3, W4, W5).
- `gallery/` — página de la galería + imágenes WebP comprimidas.

## Demos
| ID | Pieza | Librería real usada | Pack |
|---|---|---|---|
| P1 | Deck conceptual | reveal.js 5.1.0 | concept_decks |
| P2 | Keynote oscuro (magic move, v-click) | GSAP 3.13 | software_dark |
| W1 | Landing oscura (patrones Magic UI) | vanilla | software_dark |
| W2 | Dashboard (patrones Tremor) | ECharts 5.5.1 | software_light |
| W3 | Docs (Fumadocs/Nextra) | vanilla | software_light + dark toggle |
| W4 | cmdk + Sonner + Vaul + tabs spring | vanilla | software_dark |
| W5 | Scrollytelling | GSAP ScrollTrigger + Lenis 1.1.13 | editorial_dataviz |
| D1 | Informe paginado | Paged.js 0.4.3 | editorial_dataviz |
| D2 | Memo one-pager (Typst) | rough-notation 0.5.1 | editorial_dataviz |
| M1 | Tipografía cinética | GSAP SplitText | software_dark |
| M2 | Motion de datos | anime.js 4.0.2 | editorial_dataviz |
| M3 | Micro-interacciones spring | CSS linear() + View Transitions | software_light |
| V1 | Gráficos editoriales | Observable Plot 0.6.16 + D3 7.9 | editorial_dataviz |
| V2 | Diagramas | Mermaid 11.4.1 | concept_decks |

Los demos M1/M2 exponen `window.__seek(t)` para render determinístico frame a frame (compatible con la skill `motion-video-ai`).

## Estado (2026-12-08, v1.3)
Revisión leída y aplicada. Aprobados copiados a `../../demos/`: P2, W3, W4, W5, D1, D2, M2, M3, V1. Quizás: M1, W1, W2. Rechazado: P1. Pendiente: V2.
Todos los demos (salvo P1 y V2) se limpiaron de etiquetas decorativas y pasaron a paleta multicolor semántica; screenshots, WebP y videos regenerados.

## Cómo procesar las aprobaciones
1. `ArtifactData list` de `reviews` en la URL de la galería.
2. `ok` → mover demo a `../../demos/`, registrar regla en `feedback_log.md`, actualizar `tokens.json`/`tokens.css` (ej. tokens de motion `--spring`, themeVariables Mermaid) y `SKILL.md` si nace plantilla nueva; correr `scripts/sync_skills.ps1`.
3. `no` → agregar a la Lista Negra de `feedback_log.md` con la nota.
4. `mb` → dejar en el lab; preguntar qué cambiar usando la nota.

## Notas de licencia (verificar antes de uso comercial)
- GSAP: gratis incluyendo plugins, licencia propia (no MIT).
- Remotion: licencia propia; empresas sobre cierto tamaño pagan.
- tldraw: licencia propia con marca de agua.
- React Bits: MIT + Commons Clause.
- Hyperframes (HeyGen): licencia no verificada.
