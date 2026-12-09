# Feedback Log & Evolución — AF Design Language

Registro vivo de preferencias, correcciones y anti-patrones de Alejandro.
Todo agente que use la skill `af-design-language` debe leer este archivo antes de diseñar y actualizarlo cada vez que Alejandro dé feedback visual.

---

## Reglas consolidadas (v1.0 — 2026-12-05)

### Lo que SÍ funciona (Aprobado)
- **Software Dark (T3 Code + Vercel + Pill Dock):** Negro puro `#000000`, elevaciones mínimas `#09090B`/`#111113`, divisores `1px` (`rgba(255,255,255,0.085)`), mucho aire negativo, botones pill (blanco sólido + ghost), `⌘K` command bar y dock flotante esmerilado.
- **Software Light (Folk CRM + Mobbin):** Blanco puro `#FFFFFF` + sidebar `#F9F9F8`, estructura de 3 columnas separadas solo por hairlines `1px #EBEBEB`, pills semánticas pastel muy suaves, y tarjetas bento `#F5F5F5` sin borde únicamente en showcases/heroes.
- **Pack Editorial Data Viz (inspirado en Social Capital — SIN su morado):** Lienzo papel cálido `#F6F5F1`, tipografía limpia tight-tracked, titular de tesis destacando 1 palabra/frase en su color semántico (v1.3), series con colores de la paleta multicolor (gris `#C7C9CE` solo para contexto), small multiples en tarjetas blancas, etiquetas directas en barras y fuente abajo izquierda. Sin marquilla (retirada en v1.3).
- **Pack Concept Decks (estructura de slides `01 · JUDGE` / `04 · WAIT` / `TL;DR`, sin su chrome desde v1.3):** Separado del pack Editorial Data Viz. Lienzo hielo suave `#F2F5FA`, título grande directo sin pills, eyebrows ni índices; timelines anotados, comparativas 2-col (rojo vs verde u otros tonos), scatter con regresión y escaleras multicolor.
- **Componentes externos aprobados (`opensourceui.in`):** Solo cherry-picks sobrios (Docks, Sheen/Floating Pills, Tablas SaaS/Billing, Comboboxes, Keyboard Shortcuts Card, Device/Browser Mockups, Credit Card Glass puntual).

### Paleta multicolor (v1.3 — 2026-12-08, reemplaza "un solo acento")
- El color codifica significado: sube/gana `green #0F9D63`, baja/pierde `red #E03E3E`, riesgo `amber #E09A00`, acción/info `blue #2952E3`; extras `teal #0E94B0`, `pink #D6407A`, `orange #EA6A1F` (ver `tokens.json > palette`).
- Categorías distintas = tonos distintos (orden `blue, green, amber, red, teal, pink, orange`). Mínimo 2-3 tonos por pieza. Gris solo para contexto.
- La palabra clave del titular toma el color semántico de lo que afirma (ej. "creció 18.4%" en verde, "cayó" en rojo).

### Anti-Patrones / Lista Negra (NO repetir)
- **NO** todo en azul ni monocromático: nada de piezas donde el único color es cobalt ni escaleras/rampas de un solo tono (rechazado P1 reveal deck, 2026-12-08).
- **NO** etiquetas decorativas en presentaciones, HTML, webs ni documentos: pills arriba a la izquierda (`INFORME · Q4 2026`, `01 · JUDGE`, `NUEVO`), eyebrows en mayúsculas monoespaciadas, numeración `01 · RESUMEN`, índices arriba a la derecha, encabezados corridos en documentos, chips de metadata técnica. "Ensucian el UI" (screenshots tachados, 2026-12-08). Permitido: ejes, etiquetas directas de datos, fuente del gráfico, número de página, navegación y pills de estado que son dato en tablas.
- **NO** firmar piezas con la marquilla `ALEJANDRO FORERO_` (retirada en v1.3).
- **NO** usar React Bits ni Fumadocs como referencia (rechazados en el lab 2026-12).
- **NO** mezclar el pack Editorial Data Viz (Social Capital) con el pack Concept Decks (`01 · JUDGE`) en el mismo gráfico sin criterio: mantenerlos como 2 módulos separados dentro del repo.
- **NO** usar el morado de Social Capital como color por defecto (le gusta la tipografía, elegancia y estructura de gráficos de Social Capital, NO sus colores morados).
- **NO** hacer "sopa de tarjetas" (encerrar cada KPI, lista o fila en cajas con sombras pesadas). Preferir divisores `1px` hairlines.
- **NO** presentar propuestas visuales como mini-tarjetas genéricas aplastadas dentro de un sandbox sin fuentes reales: siempre mostrar previews reales a pantalla completa que reflejen exactamente lo que ve el usuario final.
- **NO** meter widgets decorativos/gimmicky (botones 3D, etiquetas de precio con código de barras, gradientes neón arcoíris, pie charts con leyendas saturadas).

---

## Historial de iteraciones
- **2026-12-08 (v1.3 — Lab open source + color + cero etiquetas):** Revisión en galería de 13 demos y 30 repos. Aprobados: keynote oscuro estilo Slidev (P2), docs (W3), componentes cmdk/Sonner/Vaul (W4), scrollytelling GSAP+Lenis (W5), informe paginado Paged.js (D1), memo one-pager Typst (D2), motion de datos anime.js (M2), micro-interacciones spring (M3), gráficos Observable Plot (V1). Quizás: landing Magic UI (W1), dashboard Tremor (W2), tipografía cinética (M1). Rechazado: deck reveal.js con pills/eyebrows/rampa azul (P1). Referencias aprobadas: shadcn, Magic UI, HeroUI, Animate UI, Motion Primitives, Tremor, Motion, GSAP, anime.js, Remotion, Motion Canvas, Hyperframes, reveal.js, Slidev, Typst, Paged.js, Observable Plot, ECharts, Excalidraw, tldraw, Rough Notation. Rechazadas: React Bits, Fumadocs. Feedback con screenshots tachados: quitar todas las etiquetas decorativas y la marquilla; ampliar la paleta a verde/rojo/ámbar/teal/rosa/naranja con significado semántico. Demos aprobados limpiados y movidos a `demos/`.
- **2026-12-07 (v1.2 — CV Editorial / Documentos 1 página):** En CVs con `af-design-language` (`editorial_dataviz`), usar encabezados horizontales de ancho completo (`01 SECCIÓN` sobre hairline horizontal) con el contenido debajo a ancho total, evitando rieles laterales estrechos (~112px) que desperdician ancho útil y achican la tipografía. Omitir el footer/wordmark inferior y subtítulos promocionales en CVs. Escala recomendada para llenar la hoja Carta cómodamente: cuerpo `10.5–11.2px`, títulos `12–12.6px`, `line-height: 1.46`. Plantilla oficial integrada en `cv_templates/af_design_template.html`.
- **2026-12-06 (v1.1 — Deep Learner UI):** Aprobada tipografía `Geist` + `JetBrains Mono` en interfaces de estudio. Ajustes consolidados para `software_dark` en lectura/estudio: (1) subir contraste de texto y hairlines (`#FFFFFF`, `#C8C8D0`, `#8E8E99`, hairlines `rgba(255,255,255,0.12)` / `0.24`) porque `#63636B` + `0.085` se percibe demasiado oscuro en lectura prolongada; (2) usar monocromático puro blanco y negro (`data-accent="charcoal"`) en lugar de azul `cobalt` en herramientas de estudio/lectura.
- **2026-12-05 (v1.0):** Creación inicial del repo y skill tras 2 rondas de exploración + análisis de 14 screenshots reales + 2 demos HTML a pantalla completa (`demo_ui_software.html` y `demo_presentacion_graficos.html`). Pendiente en próximas iteraciones: confirmar acento ganador definitivo tras uso real y agregar plantillas Python/PPTX conforme salgan decks nuevos.
