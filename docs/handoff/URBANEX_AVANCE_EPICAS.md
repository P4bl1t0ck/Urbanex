# Urbanex — Avance verificable de épicas (EP-1, EP-2 y EP-5)

Ultima actualizacion de continuidad: 2026-11-18 - respaldo de rama autorizado; HU-11 en Pruebas.

| Campo | Valor |
|---|---|
| Última actualización · Lote 2 HU-50 sincronización V-52 | 2026-12-23 · Sebas (con Antigravity) · rama `feat/URB-52-HU-50-historial-avaluos`: §5I actualizada con `V-52.1..5` **Aprobado por Sebas** (`57f89e0`; fecha de `V-52.1` `2026-12-21 23:51` por confirmar frente a `DT-131`); **3/3 criterios implementados, verificados y validados**; suite post-merge `d4bc94a` SQLite **707 OK** y frontend **95/95**; `HU-50` sigue en **Pruebas** (`0/1 HU · 0/2 pts`) hasta auditoría §11 y merge en `develop` |
| Última actualización · Lote 2 HU-50 historial de avalúos (A-05) | 2026-12-21 · Sebas (con Antigravity) · rama `feat/URB-52-HU-50-historial-avaluos`: nueva §5I (`EP-6`, `HU-50` / `URB-52`, 2 pts; `DS-44`, `FX-30`, `FX-31`): **3/3 criterios implementados y verificados** en SQLite (618 OK) y frontend (`npm test` 82/82), **0/3 validados** (`V-52.1..5` Pendiente); **0/1 HU · 0/2 pts** completas hasta validación humana de Sebas, auditoría §11 y merge |
| Última actualización lote 10, ampliación | 2026-12-21 · Pablo (con Claude Code) · misma rama, con `develop` `d94fd49` integrado (`0177b01`): nueva §5J (EP-3, HU-13 y HU-14; DS-59): **4/4 criterios implementados y verificados** en SQLite, 0/4 validados (V-146 a V-149 Pendiente); **0/2 HU · 0/5 pts** en Pruebas |
| Última actualización lote 10 · revalidación de V-148 | 2026-12-22 · Pablo (con Claude Code) · misma rama: §5J, criterios de la ampliación de nuevo **4/4 validados** (V-148 aprobado en la revalidación, ~23:22); sin cambios en las métricas |
| Última actualización lote 10 · auditoría §11 | 2026-12-22 · Pablo (con Claude Code) · misma rama: §5J, DT-237 y DT-238 (B1 y B2 de la auditoría) Resueltos en código; **V-148 en ~~Revalidación Pendiente~~** (Aprobado después, ~23:22); conteos de pruebas corregidos (17, 14 y 4) |
| Última actualización lote 10 · Ronda 14 | 2026-12-22 · Pablo (con Claude Code) · misma rama: §5J, HU-13 y HU-14 con la Ronda 14 Aprobada por Pablo el 2026-12-22 (V-146 a V-149): **4/4 criterios validados**; siguen en **Pruebas** (0/2 HU · 0/5 pts) hasta la auditoría §11 |
| Última actualización lote 10 · Ronda 13 | 2026-12-22 · Pablo (con Claude Code) · misma rama: §5I, HU-32 con la Ronda 13 Aprobada por Pablo el 2026-12-22 (V-139 a V-145; V-144 con observación, ya registrada en DT-156 y en el hallazgo V-108 (c)): **2/2 criterios validados**; sigue en **Pruebas** (0/1 HU · 0/5 pts) hasta la Ronda 14 y la auditoría §11 |
| Última actualización lote 10 | 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (desde `develop` `7e2d185`): nota en las filas de HU-32 de EP-5 y nueva §5I (HU-32; DS-58): **2/2 criterios implementados y verificados** en SQLite, 0/2 validados (V-139 a V-145 Pendiente); **0/1 HU · 0/5 pts** hasta la Ronda 13, la auditoría §11 y el merge |
| Última actualización lote 9 · Ronda 12 | 2026-12-16 · Pablo (con Claude Code) · misma rama `feat/URB-41-43-HU-37-39-documentos-lote9`: §5H con la Ronda 12 (V-133 a V-138, 6 de 6 **Aprobado** por Pablo, 2026-12-15): 3/3 criterios validados (venta); HU-37 y HU-39 siguen en **Pruebas** (0/6 pts) hasta la auditoría §11 y el merge; DT-164 (venta) y DT-172 **Resuelto** |
| Última actualización HU-11 · revisión Pablo y V-48 | 2026-12-14 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle`: restauradas filas originales `D-05` (con adenda); validación humana **V-48** (`a`–`g`) **Aprobado** por Sebas; **sin cambio de métricas** hasta el merge del PR y cierre de HU-11 |
| Última actualización lote 9 | 2026-12-14 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9`: nueva §5H (EP-6, HU-37 y HU-39; DS-57): **3/3 criterios implementados y verificados** en SQLite, 0/3 validados (V-133 a V-138 Pendiente); **0/2 HU · 0/6 pts** hasta la Ronda 12, la auditoría §11 y el merge |
| Última actualización · auditoría §11 del PR #32 | 2026-12-13 · Pablo (con Claude Code) · misma rama (PR #32): §6, DS-55 en la fila C-02; §5G, errata en la fila DS-56 |
| Última actualización · ronda del motor | 2026-12-13 · Pablo (transcrito por Claude Code) · misma rama (PR #32): sección del motor, columna Valid.: ronda V-123 a V-132 **completa**, 10 de 10 **Aprobado** por Pablo (2026-12-13; V-131 con observación); fila nueva para DS-56 (HU-53, URB-13). Sin cambio de HU ni puntos |
| Última actualización lote 8 · auditoría §11 del PR #31 | 2026-12-13 · Pablo (con Claude Code) · §5F: claves de Jira corregidas (URB-44 a URB-47; manda Jira, DS-54); auditoría §11 Apto con correcciones; sigue **0/4 HU · 0/14 pts** en Pruebas hasta el merge |
| Última actualización · publicación sin avalúo obligatorio | 2026-12-11 · Pablo (con Claude Code) · misma rama (PR #32): EP-2, **HU-53** cambia por **DS-56** (el avalúo aprobado ya no bloquea la publicación; alerta no bloqueante): implementado y verificado con pruebas, **0 validado** (V-131 y V-132 Pendiente). HU-53 sigue En Curso; los conteos de HU y puntos no cambian |
| Última actualización lote 8 · Ronda 11 completa | 2026-12-11 · Pablo (con Claude Code) · §5F: **7/7 criterios validados** (Ronda 11 completa, V-117 a V-122 Aprobado por Pablo el 2026-12-11, con observaciones); sigue **0/4 HU · 0/14 pts** en Pruebas hasta la auditoría §11 y el merge; DT-178 a DT-187 |
| Última actualización · motor de avalúos C-02 y DT-80 | 2026-12-08 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80`: nueva §5F (hoy §5G) (EP-2, DS-55): 6 cambios implementados y verificados, 0 validados (V-123 a V-130 Pendiente); sin puntos nuevos hasta la confirmación de C-02 por el tutor |
| Última actualización lote 8 · Ronda 11 parcial | 2026-12-08 · Pablo (con Claude Code) · §5F: **3/7 criterios validados** (V-113 a V-115 Aprobado con observación, V-116 Aprobado; HU-41 espera V-117); sigue **0/4 HU · 0/14 pts** en Pruebas; DT-177 |
| Última actualización lote 8 | 2026-12-07 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8`: nueva §5F (EP-6, HU-40 a HU-43; DS-54): **7/7 criterios implementados y verificados** en SQLite, 0/7 validados (Ronda 11 Pendiente); **0/4 HU · 0/14 pts** hasta la validación, la auditoría §11 y el merge (2026-12-13: Ronda 11 completa, 10 de 10; auditoría §11 Apto con correcciones, corregida en este commit) |
| Última actualización HU-11 · cierre de alcance | 2026-12-05 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle`: **sin cambio de métricas**; la limpieza de alcance (DS-41) y la integración de `origin/develop` `a13e8ab` no agregan criterios validados ni HU completas; HU-11 sigue en Pruebas |
| Última actualización lote 7 · Ronda 10 completa | 2026-12-02 · Pablo (con Claude Code) · §5E: **4/4 criterios validados** (Ronda 10 completa: V-107 tras `51db8d2` y V-108 con observación); DT-158 y DT-163 validados; sigue **0/2 HU · 0/6 pts** hasta la auditoría §11 y el merge del PR #29 |
| Última actualización lote 7 · Ronda 10 parcial | 2026-12-02 · Pablo (con Claude Code) · §5E: **2/4 criterios validados** (HU-35 con V-104 y V-105 Aprobado por Pablo, 2026-12-01); HU-36 con V-107 Fallido (corregido en código, por repetir) y V-108 Pendiente; V-110 a V-112 Aprobado; sigue 0/2 HU · 0/6 pts hasta la auditoría §11 y el merge |
| Última actualización lote 7 | 2026-11-28 · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7`: nueva §5E (EP-6, HU-35 y HU-36; DS-53): **4/4 criterios implementados y verificados, 0/4 validados** (V-104 a V-108 Pendiente); **0/2 HU · 0/6 pts** completas (Pruebas). HU-29 sigue Listo; la repetición de V-91 a V-93 (V-110 a V-112) se registra en §5E |
| Última actualización lotes 5 y 6 · Ronda 9 y auditoría del PR #26 | 2026-11-25 · Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6`: correcciones C-1 a C-3 de la auditoría §11 del PR #26; EP-5 validado (lotes 5 y 6) **14/20 = 70 %** (V-96 a V-99) y EP-4 §5D 2/2 validados (V-100 a V-103); HU-21, HU-23, HU-31 y HU-33 siguen en Pruebas hasta el merge |
| Última actualización · HU-09 Listo | 2026-11-13 · Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6`: EP-2, HU-09 en **Listo** tras el merge del PR #24: **1/10 HU · 2/33 pts (6,1 %)** completas en `develop` (nota aditiva bajo la actualización EP-2/HU-09) |
| Última actualización lotes 5 y 6 | 2026-11-13 · Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6`: §5 (EP-5), HU-31 y HU-33 implementadas y verificadas: **14/20 implementado y verificado**, validado sin cambio (10/20; V-96 a V-99 Pendiente); nueva §5D (HU-21 y HU-23 de EP-4, V-100 a V-103 Pendiente). HU completas y puntos sin cambio: las cuatro en **Pruebas** (DS-52) |
| Última actualización HU-10 · correcciones PR #27 | 2026-11-13 · Decisión de Pablo: Anexo 2 POR CONFIRMAR; DT-121..123; HU-10 en Pruebas sin sumar puntos; correcciones solo documentales sobre 43b1e18 |
| Última actualización HU-10 · integración comprobada | 2026-11-13 · develop c420e56 integrado; SQLite 372 OK, frontend 41/41 y check sin cambios; DT-92 Resuelto; sin push |
| Última actualización HU-10 · integración de develop | 2026-11-13 · Integración de c420e56, conflictos documentales conservados y pruebas de HU-09 adaptadas a results; suite integrada en ejecución |
| Última actualización HU-10 · preparación de integración | 2026-11-13 · DT-92 corregido con storage callable y migración de estado; commits e integración autorizados por Sebas |
| Última actualización HU-10 · distribución | 2026-11-13 · Filtrar, grupos uniformes y orden junto al conteo; V-46 humana Pendiente |
| Última actualización HU-10 · orden y simplificación | 2026-11-13 · Interfaz depurada y orden global; validación humana/métricas sin cambio |
| Última actualización HU-10 · preferencias | 2026-11-12 · Cantidades de parqueaderos acordadas por Sebas; pruebas registradas; sin cambios de métricas |
| Última actualización HU-10 · slider e histograma | 2026-11-12 · Interfaz y consultas sobre campos existentes; sin aprobación humana ni cambios de métricas |
| Última actualización HU-10 · barra superior | 2026-11-11 · Rediseño P-02 y comprobaciones automáticas; V-46 Pendiente, métricas sin cambio |
| Última actualización HU-10 · usabilidad | 2026-11-11 · Mejora móvil y datos de paginación locales; sin aprobaciones ni cambios de métricas |
| Última actualización HU-10 | 2026-11-11 · Implementación de catálogo en rama URB-16; V-46 Pendiente; métricas sin cambio |
| Última actualización · EP-1 con DS-35 | 2026-11-13 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo`: §3 (EP-1), el criterio "solo usuarios activos" de HU-46 se cierra con la salida de `test_inactive_users_cannot_log_in` (DS-35, decisión de Pablo); EP-1 validado **4/6**, **2/3 HU · 5/8 pts (62,5 %)** |
| Última actualización · HU-45 Listo | 2026-11-12 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo`: §3 (EP-1), HU-45 en **Listo** (según Pablo, confirmado por Sebas); métricas sin cambio |
| Última actualización · HU-46 Listo | 2026-11-12 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo`: §3 (EP-1), HU-46 en **Listo** por decisión de Pablo; EP-1 validado 3/6; por el método de §2 sigue 1/3 HU · 2/8 pts (el criterio "solo usuarios activos" no tiene validación humana propia, POR CONFIRMAR) |
| Última actualización lote 4 · merge PR #22 | 2026-11-12 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo`: §5C, 4/4 HU · 15/15 pts del lote 4 en **Listo**; §5 (EP-5), **4/9 HU · 16/32 pts (50 %)** (PR #22 auditado (§11: apta según el comentario de Pablo en el PR #22, "Auditoría §11: apta, 12-nov", publicado el 2026-11-13) y fusionado, `c64b41a`) |
| Última actualización lote 4 · Ronda 8 | 2026-11-12 · Pablo (con Claude Code) · §5 (EP-5): validado 10/20 con HU-29 y HU-30 (V-91 a V-95); §5C: HU-15 y HU-16 validadas (V-86 a V-90); 0/4 HU del lote completas hasta la auditoría y el merge del PR #22 |
| Última actualización lote 3 · merge PR #21 | 2026-11-11 · Pablo (con Claude Code) · §5B: 3/3 HU · 10/10 pts del lote 3 en **Listo** (PR #21 auditado y fusionado, `5ed0e3b`) |
| Última actualización lote 3 · Ronda 7 | 2026-11-11 · Pablo (con Claude Code) · §5B: los 3 criterios del lote 3 validados (V-78 a V-85, Pablo); 0/3 HU completas hasta la auditoría y el merge del PR #21 |
| Última actualización de corrección HU-09 | 2026-11-11 · bloque histórico de EP-2 restaurado; actualización vigente en sección aditiva; privacidad del motivo cubierta por pruebas |
| Última actualización aditiva HU-09 | 2026-11-11 · V-45 aprobada por Sebas el 2026-11-10; EP-2: 17/24 implementados, 15/24 verificados y 12/24 validados |
| Última actualización HU-46 · precisión JWT | 2026-11-09 · Corrección posterior a auditoría PR #20; HU-46 permanece en Pruebas |
| Última actualización · registro humano V-44 | 2026-11-09 · Fila incorporada por Sebas; auditoría y revisión pendientes |
| Última actualización HU-46 · desbloqueo | 2026-11-09 · Decisión de Sebas aplicada; validación visual del comportamiento nuevo Pendiente |
| Última actualización de integración HU-46 | 2026-11-09 · D-05 revisada; registro humano V-44 conservado; HU-46 en Pruebas |
| Última actualización aditiva HU-46 | 2026-11-06 · EP-1: recuperación implementada y verificada en SQLite; V-44 Pendiente |
| Actualización HU-45 (2026-11-04) | Según Sebas, V-43 cubrió ambos criterios de HU-45 después del último ajuste. Suite integrada: 159/159 OK en SQLite. Ver actualización de EP-1 |
| Propósito | Medir el avance real de EP-1, EP-2 y EP-5 con un método reproducible, separando lo escrito de lo probado y de lo validado |
| Fecha de auditoría | 2026-10-22 · rama `develop` con cambios sin commit |
| Última actualización | 2026-11-09 (noche) · Pablo (con Claude Code) · rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm` (lote 4): §5 con notas añadidas en HU-29 y HU-30 (EP-5 implementado y verificado 10/20; validado sin cambio 4/20) y nueva **§5C** (HU-15 y HU-16); 0/4 HU completas del lote. Antes: 2026-11-09 · Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21, borrador): nueva **§5B, EP-4 (lote 3)**: HU-19, HU-20 y HU-25 con 3/3 criterios implementados y verificados, 0/3 validados (V-78 a V-85 Pendiente); 0/3 HU completas; métricas de EP-1, EP-2 y EP-5 sin cambio. Antes: 2026-11-08 (noche) · Pablo (con Claude Code) · rama `docs/post-merge-pr15` (PR #18): nueva §8, **plan de reparto** (Sebas: HU-09 y HU-10; Pablo: lote 3 y lote 4) registrado como PLAN; **métricas sin cambio**. Antes: 2026-11-08 · Pablo (con Claude) · rama `feat/URB-19-18-27-HU-22-HU-18-HU-24-visitas` (PR #19): nueva sección **§5A, EP-4 (lote 2)**: HU-22, HU-18 y HU-24 con su validación visual aprobada (V-65 a V-77); **siguen en Pruebas** hasta la auditoría y el merge; métricas de EP-1, EP-2 y EP-5 sin cambio. Antes: 2026-11-04 (tras el merge del PR #15) · Pablo (con Claude Code) · rama `docs/post-merge-pr15`: EP-5 **2/9 HU · 6/32 pts (18,8 %)** completas, HU-27 y HU-34 (PR #15 fusionado en `develop`, `043cfb5`, DS-32); criterios sin cambio (4/20 implementados, verificados y validados). Antes: 2026-11-04 (noche) · Pablo (con Claude Code) · correcciones de la auditoría del PR #15: EP-5 cita también la repetición con hora y captura de V-26 a V-32 (2026-11-03); **métricas sin cambio**. Antes: 2026-11-04 · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades`: merge de `origin/develop` (`5fb3910`, con los PR #14 y #16); se conservan las entradas de ambos lados. Antes (develop): 2026-11-02 · HU-44 sigue con **0/6 criterios validados**; V-33..V-42 Pendiente. Las observaciones previas de V-33..V-39 se atribuyen a Sebas; no hay evidencia visual adjunta. Suite automatizada reportada en SQLite (116/116); prueba local contra PostgreSQL **No ejecutado**. EP-2 sin cambios (**10/24 validados, 41,7 %**). Antes: 2026-10-31 · HU-44, Validado **0/6**; EP-2 sin cambios. Antes: 2026-10-30 · ronda 3 validada (V-20 a V-25): HU-04, HU-06 y HU-08 completas POR CONFIRMAR. Antes: 2026-10-28 (noche) · motor DS-21 (FX-17): EP-2 **16/24 implementados (66,7 %)** y **13/24 verificados (54,2 %)**; validados sin cambio (6/24). Antes: 2026-10-28 · validación V-13 a V-18 (tarea 3): **sin cambio de métricas** (ver la actualización del 2026-10-28). Antes: 2026-10-27 · validación de Pablo (V-01 a V-12): EP-2 **6/24 validados (25 %)**; HU-08 completa POR CONFIRMAR. Antes: 2026-10-25 · HU-08: sus 2 criterios pasan a implementados y verificados con la pantalla I-12 (EP-2: 11/24 implementados, 8/24 verificados, 0/24 validados). Antes: 2026-10-24, filas de HU-01, HU-04, HU-08 y HU-53 · Rama HU-12: 2026-11-02 · HU-12 validada en local (V-60 a V-62): **sin cambio de métricas** (rama sin fusionar; EP-3 no se mide aquí). Antes: 2026-11-01 · HU-12 (EP-3, rama `feat/URB-17-HU-12-compartir-ficha`, FX-24): **sin cambio de métricas**. EP-3 no se mide aquí; la fila de HU-53 "URL con metaetiquetas" anota el avance (metaetiquetas implementadas en una rama sin fusionar ni validar; sin `slug`, DT-111). Antes: 2026-10-30 · ronda 3 validada (V-20 a V-25): EP-2 **10/24 validados (41,7 %)**; HU-04, HU-06 y HU-08 completas POR CONFIRMAR. Antes: 2026-10-28 (noche) · motor DS-21 (FX-17): EP-2 **16/24 implementados (66,7 %)** y **13/24 verificados (54,2 %)**; validados sin cambio (6/24). Antes: 2026-10-28 · validación V-13 a V-18 (tarea 3): **sin cambio de métricas** (ver la actualización del 2026-10-28). Antes: 2026-10-27 · validación de Pablo (V-01 a V-12): EP-2 **6/24 validados (25 %)**; HU-08 completa POR CONFIRMAR. Antes: 2026-10-25 · HU-08: sus 2 criterios pasan a implementados y verificados con la pantalla I-12 (EP-2: 11/24 implementados, 8/24 verificados, 0/24 validados). Antes: 2026-10-24, filas de HU-01, HU-04, HU-08 y HU-53 · Rama de oportunidades: 2026-11-03 (noche) · correcciones de la auditoría: EP-5 verificado con 37 pruebas y sin la razón vieja de DT-105; métricas sin cambio. Antes: 2026-11-03 (tarde) · rama de oportunidades: pruebas de DT-106 y DT-107 (FX-25, suite 155 OK); **sin cambio de métricas** (EP-5 sigue en 4/20 validados; HU-27 y HU-34 en Pruebas hasta el merge). Antes: 2026-11-03 · Pablo (con Claude Code), rama `feat/URB-30-34-HU-27-HU-34-oportunidades`: merge de `origin/develop` (`a071b97`, con los PR #9 y #13); se conservan las entradas de ambos lados. Antes (rama de oportunidades, sin develop): 2026-11-01 · EP-5: validación visual aprobada 2026-11-01 (V-26 a V-32, Pablo): **4/20 validados (20 %)**; HU-27 y HU-34 siguen en Pruebas (0/9 HU completas). Antes: 2026-10-30 (tarde) · nueva sección **EP-5** (§5), primer corte (FX-19): **4/20 implementados y verificados (20 %)**, 0/20 validados (V-26 a V-32 pendientes). |
| Fuentes | Composición de épicas: tesis, Anexo 4 (columna "Épica"), y contexto maestro §9.1 y §10. Criterios: tesis, Anexo 2. Evidencia: [Estado de procesos](URBANEX_ESTADO_PROCESOS.md) y [Auditoría de código](URBANEX_AUDITORIA_CODIGO.md) |
| No disponible | Tablero de Jira y planillas Excel (no están en el repositorio). El estado en Jira es **POR CONFIRMAR** |

### Actualización aditiva EP-1/HU-46 — 2026-11-09

Las referencias anteriores a V-44 pendiente de registro son históricas: Sebas registró el 2026-11-07 a las 16:19 su comprobación de los cinco pasos y una captura local en `Project_Progress.md`, V-44. Se conserva esa declaración humana; el agente no aprueba validaciones ni recalcula porcentajes. HU-46 permanece en Pruebas para la revisión de integración y de cobertura de evidencia por criterio. D-05 está aplicada en código; no es una decisión técnica todavía por elegir.

### Decisión de recuperación y desbloqueo — 2026-11-09

**Decisión indicada por Sebas el 2026-11-09:** una cuenta activa que completa correctamente la recuperación segura de contraseña queda con `is_locked=False` y `failed_attempts=0`. El cambio se guarda junto con la contraseña dentro de la transacción existente de `PasswordResetConfirmView`; conserva la invalidación de JWT por `password_changed_at` y el consumo de los enlaces. Solicitar el correo no desbloquea. Los enlaces inválidos, vencidos o usados no cambian la contraseña, el bloqueo ni los contadores. Esta nota supersede la pregunta anterior sobre conservar el bloqueo; no se atribuye esta decisión a Pablo.

**Evidencia humana:** según Sebas en esta conversación (2026-11-09), las evidencias existentes están bien. Se conserva la fila humana de V-44 del 2026-11-07 sin añadir una aprobación del agente. El nuevo comportamiento de desbloqueo requiere una comprobación visual adicional por una persona; queda Pendiente y no se considera cubierto por la evidencia anterior.
No se recalculan porcentajes ni se declara HU-46 Listo con esta revisión. La evidencia previa se mantiene atribuida a Sebas; la ampliación de desbloqueo queda en Pruebas.


### Registro humano de ampliación V-44 — 2026-11-09

Sebas incorporó personalmente en `Project_Progress.md`, ampliación V-44, su comprobación del 2026-11-09 a las 15:13:56: recuperación válida con desbloqueo, reinicio de intentos e inicio de sesión con la contraseña nueva. Evidencia local: `evidence/ResetPasswordUsuarioBloqueado.png`; la fecha y hora fueron confirmadas por Sebas en la conversación. La fila humana supersede las menciones anteriores que dejaban esa comprobación o su transcripción Pendiente. El agente conserva ese registro sin emitir una aprobación nueva ni recalcular porcentajes. HU-46 permanece en Pruebas; auditoría de solo lectura y revisión para el merge pendientes. DT-92, DT-68 y los riesgos de seguridad no se cierran con esta nota.

## 1. Alcance de las épicas (comprobado)

| Épica | Nombre (tesis, tabla 23) | Alcance | HU (Anexo 4) | Puntos |
|---|---|---|---|---|
| EP-1 | Acceso y administración de usuarios | Autenticación, sesión, recuperación de contraseña, usuarios y roles, desbloqueo | HU-44, HU-45, HU-46 | 8 |
| EP-2 | Gestión de propiedades y avalúos | Registro y publicación, captador, inventario, documentación inicial, motor de avalúos HITL | HU-01, 02, 03, 04, 05, 06, 07, 08, 09, 53 | 33 |
| EP-5 | Seguimiento comercial (seguimiento de oportunidades, DS-27) | Conversaciones iniciales, apertura manual, asignación, avance de estados, interacciones, Perdida, recordatorios, detalle y filtros | HU-26, 27, 28, 29, 30, 31, 32, 33, 34 | 32 |

La tabla 23 dice "9 historias" para EP-2, pero el Anexo 4 asigna 10 (contradicción C-03). Aquí se usan las **10**, igual que el contexto maestro.

## 2. Método de cálculo

**Unidad de medida:** criterio de aceptación del Anexo 2 de la tesis. **Denominador:** todos los criterios de las HU de la épica, incluidos los de HU bloqueadas o no iniciadas, que cuentan como no cumplidos.

Cada criterio se clasifica en tres niveles acumulativos:

| Nivel | Condición para contarlo |
|---|---|
| **Implementado** | El código del backend (y del frontend, si aplica) cumple el criterio completo; por lectura de código |
| **Verificado** | Implementado **y** una prueba automatizada que lo ejercita pasó en esta auditoría |
| **Validado** | Verificado **y** el flujo funcional/visual fue confirmado por una persona, con evidencia registrada |

```
Avance implementado = criterios implementados / criterios totales
Avance verificado   = criterios verificados   / criterios totales
Avance validado     = criterios validados     / criterios totales
HU completa (100 %) ⇔ todos sus criterios están validados y no queda ninguno obligatorio pendiente
Avance por puntos   = puntos de HU completas / puntos de la épica
```

Un criterio parcialmente implementado cuenta como **no** implementado. El avance por puntos solo cuenta HU completas.

## 3. EP-1 — Acceso y administración de usuarios

| HU | Criterio | Impl. | Verif. | Valid. | Motivo |
|---|---|:-:|:-:|:-:|---|
| HU-44 | Cada usuario tiene correo único | ✔ | ✔ | ✗ | `apps.users.tests` 53/53 y suite backend 116/116 reportadas en SQLite. V-33..V-39 Pendiente; observaciones históricas atribuidas a Sebas, sin capturas. `users.0007` editada localmente después de aplicarse en Supabase; seguimiento en DT-93/DT-96 |
| HU-44 | Admin no puede desactivar su propia cuenta | ✔ | ✔ | ✗ | Endpoint API probado; HU-44 no se marca validada hasta completar las V-33..V-42 con la evidencia humana requerida |
| HU-45 | Solo el administrador desbloquea | ✗ | ✗ | ✗ | Sin endpoint ni UI |
| HU-45 | Bloqueo tras cinco intentos fallidos | ✔ | ✔ | ✗ | `LoginView` y prueba automatizada de cinco intentos |
| HU-46 | Solo usuarios activos inician sesión | ✔ | ✔ | ✗ | Inactivos rechazados antes de emitir JWT; prueba API |
| HU-46 | Enlace de recuperación de 60 min y de un solo uso | ✗ | ✗ | ✗ | No existe |

| Métrica | Valor |
|---|---|
| Implementado | 4/6 = **66,7 %** |
| Verificado | 4/6 = **66,7 %** |
| Validado | 0/6 = **0 %** |
| HU completas / puntos | 0/3 HU · 0/8 pts = **0 %** |

### Actualización aditiva de EP-1 para HU-46 (2026-11-06)

| HU | Criterio | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-46 | Enlace de recuperación de 60 min y de un solo uso | ✔ | ✔ | ✗ | Modelo y endpoints con pruebas automáticas; V-44 Pendiente |

El criterio agregado eleva a 6/6 los criterios de EP-1 implementados y verificados según el corte anterior y esta evidencia. La política D-05 está implementada y probada, pero no agrega un criterio al denominador. La validación humana/visual de HU-46 sigue Pendiente; no se declara completa la HU.

| Métrica EP-1 (corte aditivo HU-46) | Valor |
|---|---|
| Implementado | 6/6 = **100 %** |
| Verificado | 6/6 = **100 %** |

**Aclaración aditiva (2026-11-06):** el párrafo «Lectura» y las métricas iniciales son un corte histórico; las actualizaciones aditivas de HU-45 y HU-46 describen el código vigente. V-44 sigue **Pendiente**. Esta sesión actualiza implementación/verificación técnica, no la validación humana ni el avance por puntos.

### Actualización aditiva de EP-1 para HU-45 (2026-11-03)

| HU | Criterio | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-45 | Solo el administrador desbloquea | ✔ | ✔ | ✗ | Endpoint, A-01 y pruebas incluidas en la suite de 120 OK en SQLite en memoria; V-43 Pendiente |

| Métrica EP-1 actualizada | Valor |
|---|---|
| Implementado | 5/6 = **83,3 %** |
| Verificado | 5/6 = **83,3 %** |
| Validado | 0/6 = **0 %** |
| HU completas / puntos | 0/3 HU · 0/8 pts = **0 %** |

### Actualización aditiva de HU-45 (2026-11-04)

La pantalla de inicio de sesión ahora borra la contraseña después de un rechazo `401` y muestra «No se pudo iniciar sesión. Revisa tus credenciales.». Según Sebas, V-43 se completó después del último ajuste y cubrió el flujo de desbloqueo y el comportamiento del login; ver el registro detallado en `Project_Progress.md`.

| Actualización de validación EP-1 (2026-11-04) | Valor |
|---|---|
| Criterio HU-45 «Solo el administrador desbloquea» | Validado por Sebas mediante V-43; los estados Pendiente de la nota del 2026-11-03 quedan supersedidos |
| Validado | 1/6 = **16,7 %** |
| HU completas / puntos | 0/3 HU · 0/8 pts = **0 %**; HU-45 conserva otro criterio sin validación registrada |

### Actualización de validación HU-45 tras integrar `develop` (2026-11-04)

Esta actualización supersede la lectura anterior de hoy: el flujo detallado de V-43 sí incluyó los dos criterios de HU-45. Según Sebas, la validación se realizó después del último ajuste y cubrió bloquear la cuenta tras cinco intentos, desbloquearla como administrador y volver a iniciar sesión. DT-117 (notificación persistente al administrador) sigue fuera del alcance de HU-45.

| Métrica / criterio | Resultado vigente |
|---|---|
| HU-45: bloqueo tras cinco intentos fallidos | Validado por Sebas mediante V-43 |
| HU-45: solo el administrador desbloquea | Validado por Sebas mediante V-43 |
| EP-1 implementado | 5/6 = **83,3 %** |
| EP-1 verificado | 5/6 = **83,3 %**; suite backend integrada 159/159 OK en SQLite |
| EP-1 validado | 2/6 = **33,3 %** |
| HU completas / puntos | 1/3 HU · 2/8 pts = **25 %**; HU-45 aporta 2 puntos según `URBANEX_MASTER_CONTEXT.md` §10 |

### Actualización aditiva de EP-1 para HU-45 (2026-11-12)

HU-45 pasa a **Listo**: según Pablo (2026-11-12), Sebas confirmó que está terminada (V-43, PR #17 fusionado, `94843c7`). **Métricas sin cambio:** la actualización del 2026-11-04 ya la contaba como completa (1/3 HU · 2/8 pts). DT-120 queda abierto aparte (DT-157).

### Actualización aditiva de EP-1 para HU-46 (2026-11-12, decisión de Pablo)

HU-46 pasa a **Listo** (decisión de Pablo, 2026-11-12, DT-157): auditoría §11 del PR #20, V-44 aprobada por Sebas (2026-11-07 y 2026-11-09) y PR #20 y #23 fusionados (`47d09ed`, `97f0e0c`). No se reescriben las notas anteriores de Sebas.

| Métrica / criterio | Resultado vigente |
|---|---|
| HU-46: enlace de recuperación de 60 min y de un solo uso | Validado por Sebas mediante V-44 (pasos 1 a 3, 2026-11-07, 16:19) |
| HU-46: solo los usuarios activos inician sesión | ~~**Sin validación humana propia**: V-44 no lo prueba (sus pasos cubren recuperación, sesión y logout). Lo cubre la prueba automática de `LoginView`; la observación de Sebas en V-37 (HU-44, asesor inactivo rechazado) sigue Pendiente~~ **(2026-11-13, decisión de Pablo, DS-35)** Cuenta como validado con la salida de su prueba automática: `apps.users.tests.UserManagementApiTests.test_inactive_users_cannot_log_in` (`backend/apps/users/tests.py:1361`; `POST /api/auth/login/` con el asesor inactivo → 401, regla `not user.is_active` de `LoginView` en `backend/apps/users/views.py:165`). Ejecutada el 2026-11-13 en SQLite: "Ran 1 test … OK", exit 0. La HU conserva su validación humana (V-44, Sebas). V-37 (HU-44) sigue Pendiente y no cambia esto |
| EP-1 validado | ~~3/6 = 50 % (2 de HU-45 y 1 de HU-46)~~ **(2026-11-13)** 4/6 = **66,7 %** (2 de HU-45 y 2 de HU-46) |
| HU completas / puntos (método §2) | ~~Sin cambio: 1/3 HU · 2/8 pts = 25 %. Con el método de §2, HU-46 no cuenta como completa mientras su primer criterio no tenga validación humana, aunque su estado sea **Listo** por decisión de Pablo. POR CONFIRMAR (Pablo): aceptar la prueba automática para ese criterio o validarlo con V-37~~ **(2026-11-13)** 2/3 HU · 5/8 pts = **62,5 %** (HU-45, 2 pts; HU-46, 3 pts). POR CONFIRMAR cerrado: Pablo acepta la prueba automática para ese criterio según DS-35 ("si lo prueba una prueba automática, basta su salida") |

## 4. EP-2 — Gestión de propiedades y avalúos

| HU | Criterio | Impl. | Verif. | Valid. | Motivo |
|---|---|:-:|:-:|:-:|---|
| HU-01 | Campos obligatorios y al menos una fotografía | ✗ | ✗ | ✗ | La foto solo se exige en el frontend |
| HU-01 | En captación, sin exhibirse al público | ✗ | ✗ | ✗ | (2026-10-24) Oculta para anónimos y `POST` siempre en captación (DT-07 y DT-09 resueltos, probado); sigue ✗ porque un `cliente` autenticado la ve (DT-39) |
| HU-01 | Asesor como captador y responsable inicial | ✔ | ✔ | ✗ | `test_create_property_as_agent`; falta validación visual posterior al refactor |
| HU-02 | Asignación automática al asesor autenticado | ✔ | ✔ | ✗ | Misma prueba |
| HU-02 | El captador no es editable | ✗ | ✗ | ✗ | Editable desde el admin de Django |
| HU-02 | Responsable inicial hasta reasignación | ✗ | ✗ | ✗ | Campo único `agent` |
| HU-03 | Acepta PDF e imágenes | ✔ | ✗ | ✗ | Hay pruebas para PDF; ninguna sube una imagen |
| HU-03 | Registra fecha de vigencia | ✔ | ✔ | ✔ | Pruebas de API y modelo. (2026-10-27) **V-03** (Pablo): v2 vigente hasta 2026-10-31 con el aviso "vence pronto" |
| HU-03 | Asociado a la propiedad | ✔ | ✔ | ✔ | Pruebas de API. (2026-10-27) **V-03**: el contrato aparece en el expediente de `#32` y la versión vigente pasa de v1 a v2 |
| HU-04 | Entre 3 y 5 comparables | ✔ | ✔ | ✔ | (2026-10-28, FX-17) El motor rechaza más de 5 y con menos de 3 no calcula; el servidor vuelve a validar tipo, estado, antigüedad y zona. Pruebas `test_invalid_selections_are_rejected`, `test_invalid_comparables_are_rejected_without_creating`, `test_candidates_are_same_type_zone_and_ranked`. Pantalla I-11: validación visual pendiente (V-20). **(2026-10-30) V-20 y V-21** (Pablo): con 6 o con menos de 3 marcados no deja calcular; con La Carolina 1 a 5 da el ejemplo de DS-21 §8 |
| HU-04 | Avalúo requisito para publicar | ✔ | ✔ | ✔ | (2026-10-24) Exigido en `PropertyPublishView`, única vía de publicación tras FX-11; `test_publish_rejected_with_draft_appraisal_only`. (2026-10-27) **V-02** (el avalúo aparece entre los requisitos faltantes) y **V-11** (publica tras aprobarlo en I-12) |
| HU-04 | Registro manual sin comparables suficientes | ✔ | ✔ | ✔ | (2026-10-28) Con 0–2 comparables el avalúo es manual y guarda los encontrados como referencia (C-02, opción A, provisional); botón "Registrar avalúo manual" en I-11. `test_fewer_than_three_is_manual_with_reference`, `test_two_comparables_give_manual_with_reference`. **(2026-10-29) V-23** (2 locales: manual, confianza Bajo, aprobado en $123.000) y **V-24** (sin comparables: Calcular desactivado, manual activo) |
| HU-05 | Valores numéricos o selectores | ✔ | ✗ | ✗ | Los campos existentes cumplen; no hay prueba específica |
| HU-05 | Obligatorios validados antes de calcular | ✔ | ✔ | ✗ | (2026-10-28) `subject_blocker()` exige superficie y coordenadas (zona provisional, DS-21 §7) antes de calcular; `test_candidates_exclude_stale_data_and_explain_blockers`. Cuando exista `zone` (N-03) también se exigirá |
| HU-06 | Factores ponderados | ✔ | ✔ | ✔ | (2026-10-28) DS-21: factores registrados y configurables por tipo, pesos por ajuste bruto. Ejemplo de DS-21 §8 como prueba (`test_worked_example_of_ds21`). **(2026-10-29/30) V-21** (factor, USD/m² ajustado y peso por comparable; $143.861,35, ALTO, atípico en gris) y **V-22** (Medio, CV 21,27 %) |
| HU-06 | Cálculo registrado | ✔ | ✔ | ✔ | (2026-10-28) Al crear el avalúo se guardan el valor, la confianza, la traza completa en `comparables_snapshot` y la versión de θ (inmutables). `test_create_with_comparables_runs_the_engine`, `test_engine_fields_stay_immutable`. **(2026-10-30) V-21** (I-12 muestra el valor, la confianza, la traza y "Motor paramétrico · parámetros v1") y **V-25** (θ v2 creada y v1 reactivada desde el admin, tras FX-18) |
| HU-07 | Borrador editable desde el cálculo | ✗ | ✗ | ✗ | No iniciado |
| HU-07 | Justificación manual si el servicio falla | ✗ | ✗ | ✗ | No iniciado |
| HU-08 | Conserva valor del motor, calibrado y diferencia | ✔ | ✔ | ✔ | (2026-10-25) Backend verificado (`apps.appraisals.tests`) + pantalla I-12 (`af9b416`: `tsc`, `eslint`, `build`). (2026-10-27) **V-05 a V-08** (Pablo). **Matiz:** se validó con el registro manual (DS-02): valor del motor "No disponible (D-04)" y diferencia "No aplica" |
| HU-08 | El avalúo aprobado no se sobrescribe | ✔ | ✔ | ✔ | (2026-10-25) Backend verificado. (2026-10-27) **V-08** (solo lectura tras aprobar) y **V-09** (la reevaluación crea otro folio y conserva el aprobado) |
| HU-09 | Cambiar entre estados; No disponible con motivo | ✗ | ✗ | ✗ | La regla del motivo está en el serializer, pero la UI no permite cambiar el estado y el PATCH acepta estados no previstos (DT-09) |
| HU-09 | No asignar Vendido/Arrendado manualmente | ✔ | ✗ | ✗ | En el serializer; sin prueba |
| HU-53 | Requiere avalúo y contrato de corretaje | ✔ | ✔ | ✔ | (2026-10-24) 8 pruebas de publicación + 2 de `status` de solo lectura (FX-11). (2026-10-27) **V-02** (lista de requisitos faltantes en `#35`), **V-11** y **V-12** (`#33` publicada y visible sin sesión): **DT-40 cerrado** |
| HU-53 | Pasa a Disponible y genera URL con metaetiquetas | ✗ | ✗ | ✗ | Sin `slug` ni OpenGraph. **(2026-11-01)** Las metaetiquetas de la ficha ya existen en la rama de HU-12 (FX-24, sin fusionar; V-60 a V-62 aprobadas por Pablo el 2026-11-02, V-63 Pendiente por DT-110). Las marcas no cambian: falta el `slug` (DT-111) y la rama no está en `develop` |

| Métrica | Valor |
|---|---|
| Total de criterios | 24 |
| Implementado | 16/24 = **66,7 %** (2026-10-28: +5 del motor DS-21; antes 11/24) |
| Verificado | 13/24 = **54,2 %** (2026-10-28: +5 del motor DS-21; antes 8/24) |
| Validado | 10/24 = **41,7 %** (2026-10-30: +4 de la ronda 3, HU-04 ×2 y HU-06 ×2; antes 6/24: HU-03 ×2, HU-04 ×1, HU-08 ×2, HU-53 ×1) |
| HU completas / puntos | 0/10 HU · 0/33 pts = **0 %** (HU-04, HU-06 y HU-08 tienen todos sus criterios validados; si cuentan como completas está **POR CONFIRMAR**: ver la actualización del 2026-10-30) |

```mermaid
pie showData title EP-2 — criterios de aceptación (24)
  "Validados (persona + test)" : 10
  "Verificados sin validar" : 3
  "Implementados sin test" : 3
  "No implementados" : 8
```

**Lectura:** el trabajo hecho se concentra en el registro de propiedades y el expediente. Las HU de avalúo (HU-04, 06, 07, 08), que suman 16 de 33 puntos, están sin iniciar. HU-53 (publicar) y la parte "sin exhibirse al público" de HU-01 fallan respecto del proceso de negocio.

**Actualización 2026-10-24.** Con DT-09 cerrado (FX-11), HU-04 "requisito para publicar" y HU-53 "avalúo y corretaje" pasan a verificados: EP-2 sube a **6/24 verificados (25 %)**. Quedan 3 criterios con el backend verificado que esperan una sola condición:

| Criterios | Condición que falta para contarlos ✔ |
|---|---|
| HU-01 "sin exhibirse" | Cerrar **DT-39** (rol `cliente`) |
| HU-08 (los 2 criterios) | Pantalla **I-12** (DT-40) |

Con I-12, el verificado subiría a **8/24 (33,3 %)**; con DT-39, a **9/24 (37,5 %)**.

**Actualización 2026-10-25.** I-12 existe (commits `161f845` y `af9b416`): los 2 criterios de HU-08 pasan a ✔ implementado y ✔ verificado → **8/24 verificados (33,3 %)**. Criterio aplicado: la regla de negocio está probada en el backend (52/52) y la pantalla compila sin errores (`tsc`, `eslint`, `next build`); la UI no tiene pruebas automáticas (DT-37), así que **la validación visual de Pablo es la que confirmará el flujo**. HU-08 completa (5 pts) exige esa validación. El validado de EP-2 sigue en 0/24.

**Actualización 2026-10-27.** Pablo validó en el navegador V-01 a V-12 (evidencia en `Project_Progress.md`) con los datos de `setup_demo_data`. Seis criterios pasan a ✔ validado → **6/24 (25,0 %)**; implementado (11/24) y verificado (8/24) no cambian. **DT-40 queda cerrado.**

- **HU-08 (5 pts), POR CONFIRMAR si cuenta como completa:** sus 2 criterios del Anexo 2 están validados, pero con el registro manual (DS-02). El criterio "conservar el valor del motor, el calibrado y su diferencia" se cumple sin motor solo en sentido estricto: el motor no existe (D-04, HU-06). **Pablo decide** si HU-08 suma sus 5 pts ahora (EP-2 pasaría a 1/10 HU · 5/33 pts = 15,2 %) o cuando exista el motor. Hasta entonces, 0 pts. **Decisión de Pablo (2026-10-27): ¡QUEDA POR CONFIRMAR!** Espera la fórmula de D-04 hasta el **2026-10-28 a las 08:00**; si no llega, se diseñará el motor con la normativa de valoración del municipio de Quito y de Ecuador (ver la directiva de plazo en `Project_Progress.md`).
- **Candidatos que no se cuentan por inferencia:** HU-01 "Asesor como captador" y HU-02 "Asignación automática". En V-01 la propiedad creada apareció en el dashboard del asesor, pero ninguna prueba miró el captador. Para validarlos basta con que una persona compruebe, en el admin de Django o en la ficha, que `agent` es `asesor.demo`.
- **Sin cambio de métricas:** HU-01 "sin exhibirse al público" (V-01 aprobado para anónimos, sigue abierto DT-39) y HU-05 "valores numéricos" (V-04 aprobó el mapa, pero el criterio no tiene prueba automática).

**Actualización 2026-10-28.** Pablo aprobó V-13 a V-18 (tarea 3, FX-16: modales y requisitos del servidor). **Las métricas no cambian:** EP-2 sigue en 11/24 implementados, 8/24 verificados y 6/24 validados, con 0/33 pts. La tarea 3 mejora la forma en que el asesor ve y corrige los requisitos de HU-53, pero no agrega ningún criterio del Anexo 2: "requiere avalúo y contrato de corretaje" ya estaba validado desde el 2026-10-27 y "URL con metaetiquetas" sigue sin implementar (sin `slug` ni OpenGraph). HU-08 completa sigue **POR CONFIRMAR** (D-04).

**Actualización 2026-10-28 (noche).** El motor DS-21 (FX-17) pasa a ✔ implementado y ✔ verificado cinco criterios: HU-04 ×2, HU-05 ×1 y HU-06 ×2. **EP-2: 16/24 implementados (66,7 %) y 13/24 verificados (54,2 %).** Los validados no cambian (6/24) hasta la ronda V-20 a V-24 de Pablo. HU-08 completa sigue **POR CONFIRMAR**: el motor ya existe, pero falta validarlo en la interfaz y que el tutor confirme C-02.

**Actualización 2026-10-30.** Pablo validó la ronda 3 (V-20 a V-25; evidencia en `Project_Progress.md`). Cuatro criterios pasan a ✔ validado: HU-04 ×2 (V-20, V-21, V-23 y V-24) y HU-06 ×2 (V-21, V-22 y V-25, esta tras FX-18) → **EP-2: 10/24 validados (41,7 %)**; implementado (16/24) y verificado (13/24) no cambian. HU-05 "obligatorios antes de calcular" sigue sin validar, porque ninguna prueba de la ronda probó una propiedad sin superficie o sin coordenadas.

- **HU-04 (todos sus criterios validados), HU-06 (ídem) y HU-08: si cuentan como completas está POR CONFIRMAR (Pablo).** El motor existe y está validado, pero C-02 (1–2 comparables → manual) es provisional hasta el tutor y θ v1 sigue EN OBSERVACIÓN. Hasta la decisión, 0 pts.

## 5. EP-5 — Seguimiento de oportunidades (2026-10-30)

Composición: contexto maestro §9.1 y §10 (9 HU, 32 pts, sprints 5 y 6). Criterios: tesis, Anexo 2 (`ProyectoCapstoneV4 (3).md`, sección "Seguimiento de oportunidades"). El orden se adelantó por DS-26; el primer corte es HU-27 y HU-34 (FX-19).

| HU | Criterio | Impl. | Verif. | Valid. | Motivo |
|---|---|:-:|:-:|:-:|---|
| HU-26 | Lista las conversaciones pendientes | ✗ | ✗ | ✗ | No iniciado (`InitialConversation`, Messenger) |
| HU-26 | El asesor puede marcarlas como atendidas | ✗ | ✗ | ✗ | No iniciado |
| HU-27 | Exige un teléfono válido | ✔ | ✔ | ✔ | (2026-10-30, FX-19) Celular de Ecuador normalizado (DS-28). `NormalizePhoneTests`, `test_invalid_phone_is_rejected_and_nothing_is_created`. Validación visual aprobada 2026-11-01 (V-27, Pablo); **(2026-11-04)** repetida con hora y captura el 2026-11-03 |
| HU-27 | Reutiliza el contacto si ya existe | ✔ | ✔ | ✔ | (2026-10-30) Por teléfono, sin cambiar sus datos y con aviso (DS-28). `test_existing_contact_is_reused_without_changing_its_data`. Validación visual aprobada 2026-11-01 (V-28, Pablo); **(2026-11-04)** repetida con hora y captura el 2026-11-03 |
| HU-28 | La reasignación exige un motivo | ✗ | ✗ | ✗ | No iniciado (`AssignmentHistory`) |
| HU-28 | Notifica al asesor entrante y al saliente | ✗ | ✗ | ✗ | No iniciado |
| HU-29 | Avanza en la secuencia de RF-06 | ✔ | ✔ | ~~✗~~ ✔ | Corte posterior (DS-26); los estados existen en el modelo, sin transiciones. **(2026-11-09, lote 4, nota añadida)** `advance_status()`: un paso a la vez hasta Pendiente de cierre, sin Reservada ni Evaluación documental (corte temporal, C-09); `test_full_sequence_with_its_requirements`, `test_cannot_skip_steps_or_go_back`. V-91 y V-92 Pendiente · **(2026-11-12)** V-91 y V-92 aprobada (Pablo) |
| HU-29 | Cada cambio registra fecha, hora y usuario | ✔ | ✔ | ~~✗~~ ✔ | Parcial: `OpportunityStatusHistory` registra la apertura (inmutable, probado), pero aún no hay cambios de estado. Parcial = no cuenta. **(2026-11-09, lote 4, nota añadida)** cada avance usa `change_status()` con el usuario; `test_full_sequence_with_its_requirements`, `test_admin_can_advance_any_opportunity`. V-91 Pendiente · **(2026-11-12)** V-91 aprobada (Pablo) |
| HU-29 | Pendiente de Cierre es el tope del asesor | ✔ | ✔ | ~~✗~~ ✔ | No iniciado. **(2026-11-09, lote 4, nota añadida)** desde Pendiente de cierre no hay siguiente paso (`next_status` null); `test_states_outside_the_cut_do_not_advance`. V-93 Pendiente · **(2026-11-12)** V-93 aprobada (Pablo) |
| HU-29 | Registra el precio final acordado al pasar a Pendiente de Cierre | ✔ | ✔ | ~~✗~~ ✔ | El campo `agreed_final_price` existe (DS-28), sin uso. **(2026-11-09, lote 4, nota añadida)** obligatorio y > 0 solo en ese paso; `test_price_only_on_the_step_to_pendiente_cierre_and_positive`. V-93 Pendiente · **(2026-11-12)** V-93 aprobada (Pablo) |
| HU-30 | La negociación no modifica el precio público | ✔ | ✔ | ~~✗~~ ✔ | No iniciado (`OpportunityInteraction`). **(2026-11-09, lote 4, nota añadida)** `OpportunityInteraction` (`opportunities.0003`), CONTRAOFERTA con `offered_price`; `test_counteroffer_does_not_change_the_public_price`. V-94 Pendiente · **(2026-11-12)** V-94 aprobada (Pablo) |
| HU-30 | El historial no es editable retroactivamente | ✔ | ✔ | ~~✗~~ ✔ | No iniciado. **(2026-11-09, lote 4, nota añadida)** sin edición ni borrado (modelo, QuerySet y admin); `OpportunityInteractionModelTests`. V-95 Pendiente · **(2026-11-12)** V-95 aprobada (Pablo) |
| HU-31 | Exige un motivo | ~~✗~~ ✔ | ~~✗~~ ✔ | ~~✗~~ ✔ | El campo `loss_or_reversion_reason` existe, sin uso. **(2026-11-13, lotes 5 y 6, nota añadida)** `mark_lost()` con motivo de lista cerrada y observación opcional (DS-52); `MarkLostApiTests`. V-98 Pendiente · **(2026-11-25)** V-98 aprobada (Pablo) |
| HU-31 | Puede hacerse desde cualquier estado | ~~✗~~ ✔ | ~~✗~~ ✔ | ~~✗~~ ✔ | No iniciado. **(2026-11-13, lotes 5 y 6, nota añadida)** Cualquier estado activo (DS-28, DS-52); `test_can_be_marked_from_every_active_status`. V-99 Pendiente; con reserva: DT-158 · **(2026-11-25)** V-99 aprobada (Pablo; Contacto inicial y Pendiente de cierre por la prueba automática) |
| HU-32 | Recordatorios por inactividad, visita, documento o asignación | ✗ | ✗ | ✗ | No iniciado (`Reminder`, D-06) **(2026-12-16, lote 10, nota añadida)** Implementado y verificado (DS-58; ver §5I). V-139, V-140 y V-143 Pendiente **(2026-12-22)** Validado: Ronda 13 Aprobada por Pablo (ver §5I) |
| HU-32 | No se duplican para la misma oportunidad | ✗ | ✗ | ✗ | No iniciado **(2026-12-16, lote 10, nota añadida)** Implementado y verificado (restricción parcial y comando idempotente; ver §5I). V-139 y V-141 Pendiente **(2026-12-22)** Validado: Ronda 13 Aprobada por Pablo (ver §5I) |
| HU-33 | Muestra estado, interacciones y documentos vinculados | ~~✗~~ ✔ | ~~✗~~ ✔ | ~~✗~~ ✔ | Sin I-06A; los documentos dependen de DT-31. **(2026-11-13, lotes 5 y 6, nota añadida)** I-06A (lote 4) + documentos **de la propiedad** en la línea de tiempo, sin enlace (DS-52; DT-31 sigue abierta para HU-36); `OpportunityFollowUpApiTests`. V-96 Pendiente · **(2026-11-25)** V-96 aprobada (Pablo) |
| HU-33 | El historial se presenta en orden cronológico | ~~✗~~ ✔ | ~~✗~~ ✔ | ~~✗~~ ✔ | El modelo ya ordena por fecha, pero no hay pantalla que lo muestre. **(2026-11-13, lotes 5 y 6, nota añadida)** `buildTimeline` con estados, interacciones y documentos; `test_history_and_interactions_are_chronological` y `npm test`. V-97 Pendiente · **(2026-11-25)** V-97 aprobada (Pablo) |
| HU-34 | Los filtros se combinan | ✔ | ✔ | ✔ | (2026-10-30) Asesor, propiedad, estado y fechas en hora de Ecuador. `test_filters_combine`, `test_date_range_is_read_in_ecuador_time`. Validación visual aprobada 2026-11-01 (V-30, Pablo); **(2026-11-04)** repetida con hora y captura el 2026-11-03 |
| HU-34 | El asesor ve su cartera; el administrador ve todas | ✔ | ✔ | ✔ | (2026-10-30) `test_agent_sees_only_his_portfolio_and_admin_sees_all`, `test_agent_filter_does_not_leak_other_portfolios`. Validación visual aprobada 2026-11-01 (V-31, Pablo); **(2026-11-04)** repetida con hora y captura el 2026-11-03 |

| Métrica | Valor |
|---|---|
| Total de criterios | 20 |
| Implementado | 4/20 = **20 %** (2026-10-30). **(2026-11-09, lote 4, nota añadida) 10/20 = 50 %** (+4 de HU-29 y +2 de HU-30). **(2026-11-13, lotes 5 y 6, nota añadida) 14/20 = 70 %** (+2 de HU-31 y +2 de HU-33) |
| Verificado (lotes 5 y 6) | **(2026-11-13, nota añadida) 14/20 = 70 %** (HU-31 y HU-33 con pruebas en `apps.opportunities.tests` y `npm test`; suite en Estándares §4) |
| Validado (lotes 5 y 6) | ~~**(2026-11-13, nota añadida)** sin cambio, **10/20 = 50 %**: V-96 a V-99 Pendiente~~ **(2026-11-25, nota añadida) 14/20 = 70 %** (+2 de HU-31 y +2 de HU-33: V-96 a V-99 aprobadas por Pablo, Ronda 9). HU-31 y HU-33 siguen en **Pruebas** hasta el merge del PR #26 |
| Verificado | **(2026-11-09, lote 4, nota añadida) 10/20 = 50 %** (HU-29 y HU-30 con pruebas en `apps.opportunities.tests`, suite 318 OK). Antes: 4/20 = **20 %** (backend: ~~35~~ 37 pruebas de `apps.opportunities.tests`, FX-25 (corregido por Pablo, 2026-11-03); las pantallas I-06 e I-07 compilan con `tsc`, `eslint` y `next build`, sin pruebas automáticas, DT-37) |
| Validado | ~~4/20 = **20 %**, sin cambio el 2026-11-09 (V-91 a V-95 Pendiente)~~ **(2026-11-12) 10/20 = 50 %** (+4 de HU-29 y +2 de HU-30, V-91 a V-95, Pablo). Antes: 4/20 = 20 % (validación visual aprobada 2026-11-01, V-26 a V-32, Pablo; **(2026-11-04)** repetida con hora y captura el 2026-11-03, 22:50 a 23:49) |
| HU completas / puntos | **(2026-11-09, lote 4, nota añadida)** sin cambio: HU-29 y HU-30 quedan en **Pruebas** (0 pts más) hasta la validación de Pablo (V-91 a V-95), la auditoría y el merge. 0/9 HU · 0/32 pts = **0 %** (2026-11-01: los 4 criterios de HU-27 y HU-34 están validados, pero las dos siguen en **Pruebas** por decisión de Pablo: ~~falta comprobar DT-105 con HU-44 fusionada,~~ faltan la auditoría y el merge; DT-105 se comprobó el 2026-11-03, FX-25) (corregido por Pablo, 2026-11-03). **(2026-11-04, nota añadida) 2/9 HU · 6/32 pts = 18,8 %**: HU-27 (3 pts) y HU-34 (3 pts) completas tras el merge del PR #15 en `develop` (`043cfb5`, DS-32). **(2026-11-12, nota añadida)** HU-29 y HU-30 validadas (V-91 a V-95), pero siguen en **Pruebas** hasta la auditoría y el merge del PR #22: sin cambio, 2/9 HU · 6/32 pts. **(2026-11-12, nota añadida, DT-157) 4/9 HU · 16/32 pts = 50 %**: HU-29 (5 pts) y HU-30 (5 pts) completas tras la auditoría y el merge del PR #22 en `develop` (`c64b41a`) |

**Lectura:** el primer corte cubre los dos criterios de HU-27 y los dos de HU-34 en el backend y en la interfaz, y su validación visual se aprobó el 2026-11-01 (V-26 a V-32) y se repitió con hora y captura el 2026-11-03 (Pablo, 22:50 a 23:49; filas nuevas en `Project_Progress.md`, Ronda 4) (corregido por Pablo, 2026-11-04). HU-27 (3 pts) y HU-34 (3 pts) pasarán a completas (**2/9 HU · 6/32 pts, 18,8 %**) cuando se fusionen en `develop` después de la auditoría (criterio conservador, decisión de Pablo del 2026-11-01). **(2026-11-04, nota añadida)** Se cumplió: el PR #15 se fusionó en `develop` (`043cfb5`) y las dos pasan a completas (**2/9 HU · 6/32 pts, 18,8 %**). Lo fusionó el administrador sin la revisión del compañero; Sebas revisa después (DS-32).

## 5A. EP-4 — Agendamiento de visitas: lote 2 (2026-11-08)

Composición: HU-22 (3 pts), HU-18 (3 pts) y HU-24 (2 pts) del backlog (contexto maestro §10). Los criterios del Anexo 2 de la tesis para estas HU no están en el repositorio: **POR CONFIRMAR**. Mientras tanto se usan las reglas del backlog; el total de criterios y de puntos de EP-4 también queda POR CONFIRMAR, por eso no se calcula un porcentaje de la épica.

| HU | Criterio (backlog §10) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-22 | Reglas semanales y excepciones, mínimo 30 min | ✔ | ✔ | ✔ | Pruebas de `apps.visits` (suite 228/228, 2026-11-06); V-68 a V-71 (Pablo, 2026-11-07) |
| HU-18 | Muestra solo franjas libres reales | ✔ | ✔ | ✔ | Ídem; V-72 a V-74 (Pablo, 2026-11-07/08) |
| HU-24 | Agenda restringida al asesor | ✔ | ✔ | ✔ | Ídem; V-75 a V-77 (Pablo, 2026-11-08) |

| Métrica | Valor |
|---|---|
| Criterios del lote 2 (backlog) | 3/3 implementados, verificados y validados |
| HU completas / puntos | **0/3 HU · 0/8 pts** del lote: siguen en **Pruebas** hasta la auditoría y el merge del PR #19 (mismo criterio que HU-27 y HU-34). Tras el merge: 3 HU · 8 pts |

## 5B. EP-4 — Agendamiento de visitas: lote 3 (2026-11-09)

Composición: HU-19 (5 pts), HU-20 (3 pts) y HU-25 (2 pts) del backlog (contexto maestro §10); decisiones en DS-39. Anexo 2 de la tesis: **POR CONFIRMAR** (igual que el lote 2), así que no se calcula un porcentaje de la épica.

| HU | Criterio (backlog §10) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-19 | Bloqueo transaccional sin doble reserva | ✔ | ✔ (SQLite) | ✔ | `VisitRequestTests`, `VisitRequestThrottleTests` (suite 263 OK, 2026-11-09); PostgreSQL **No ejecutado** (DT-143); ~~V-78 a V-81 Pendiente~~ **(2026-11-11)** V-78 a V-81 aprobadas (Pablo) |
| HU-20 | Confirmación por canal permitido | ✔ | ✔ | ✔ | `VisitNotificationTests`, `PublicVisitTests`; ~~V-79, V-82, V-83 Pendiente~~ **(2026-11-11)** V-79, V-82, V-83 aprobadas (Pablo; evidencia: bitácora por correo) |
| HU-25 | Resultado de la visita (solo Realizada habilitará la negociación, HU-29) | ✔ | ✔ | ✔ | `VisitOutcomeTests`; ~~V-84, V-85 Pendiente~~ **(2026-11-11)** V-84, V-85 aprobadas (Pablo) |

| Métrica | Valor |
|---|---|
| Criterios del lote 3 (backlog) | 3/3 implementados y verificados; ~~0/3 validados~~ **(2026-11-11)** 3/3 validados (Ronda 7, Pablo) |
| HU completas / puntos | ~~**0/3 HU · 0/10 pts**: en **Pruebas** hasta la validación de Pablo, la auditoría (§11) y el merge del PR #21~~ **(2026-11-11)** **3/3 HU · 10/10 pts** del lote: **Listo** (PR #21 auditado y fusionado en `develop`, `5ed0e3b`) |

## 5C. EP-4 y EP-5 — Contactos y seguimiento: lote 4 (2026-11-09)

Composición: HU-15 (3 pts) y HU-16 (2 pts) de EP-4, más HU-29 (5 pts) y HU-30 (5 pts) de EP-5 (contexto maestro §10); decisiones en DS-50. Los criterios de HU-29 y HU-30 se cuentan en la tabla de EP-5 (§5); aquí, los de EP-4 (backlog §10, Anexo 2 **POR CONFIRMAR**).

| HU | Criterio (backlog §10) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-15 | Botón de WhatsApp solo con propiedad Disponible y asesor activo con celular (RF-02) | ✔ | ✔ | ~~Pendiente~~ ✔ | `WhatsAppContactApiTests` (7), `opportunityPipeline.test.mjs`; ~~V-86, V-87 Pendiente~~ **(2026-11-12)** V-86 y V-87 aprobadas (Pablo). "Registrar lead antes de redirección" **no se implementa** (simplificación, DS-50) |
| HU-16 | Consentimiento y no duplicación | ✔ | ✔ | ~~Pendiente~~ ✔ | `WebInterestApiTests` (11), `WebInterestThrottleTests` (3); ~~V-88 a V-90 Pendiente~~ **(2026-11-12)** V-88 a V-90 aprobadas (Pablo) |

| Métrica | Valor |
|---|---|
| Criterios del lote 4 (EP-4) | 2/2 implementados y verificados (HU-15 con la desviación de DS-50); ~~0/2 validados~~ **(2026-11-12)** 2/2 validados (Ronda 8, Pablo) |
| HU completas / puntos del lote | **0/4 HU · 0/15 pts**: en **Pruebas** hasta la validación de Pablo (V-86 a V-95), la auditoría (§11) y el merge (después del PR #21 del lote 3). **(2026-11-12)** Validación hecha (V-86 a V-95, Pablo); faltan la auditoría y el merge del PR #22. **(2026-11-12, nota añadida, DT-157)** **4/4 HU · 15/15 pts** del lote: **Listo** (PR #22 auditado (§11: apta según el comentario de Pablo en el PR #22, "Auditoría §11: apta, 12-nov", publicado el 2026-11-13) y fusionado en `develop`, `c64b41a`) |

## 5D. EP-4 y EP-5 — Seguimiento y visitas: lotes 5 y 6 (2026-11-13)

Composición: HU-33 (3 pts) y HU-31 (2 pts) de EP-5, más HU-21 (3 pts) y HU-23 (3 pts) de EP-4 (contexto maestro §10); decisiones en DS-52. Los criterios de HU-33 y HU-31 se cuentan en la tabla de EP-5 (§5); aquí, los de EP-4 (backlog §10, Anexo 2 **POR CONFIRMAR**).

| HU | Criterio (backlog §10) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-21 | Enlace válido; liberar horario y retroceso si aplica (cliente hasta 1 h antes; asesor o admin con motivo hasta el inicio) | ✔ | ✔ (SQLite) | ~~Pendiente~~ ✔ | `ClientVisitCancelTests`, `AgentVisitCancelTests` (suite de Estándares §4, 2026-11-13); V-100 y V-101 Pendiente · **(2026-11-25)** V-100 y V-101 aprobadas (Pablo) |
| HU-23 | Registrar la visita coordinada y reprogramar sin solapes, con aviso | ✔ | ✔ (SQLite) | ~~Pendiente~~ ✔ | `CoordinatedVisitTests`, `RescheduleVisitTests`; V-102 y V-103 Pendiente · **(2026-11-25)** V-102 y V-103 aprobadas (Pablo); PostgreSQL **No ejecutado** (DT-143) |

| Métrica | Valor |
|---|---|
| Criterios de los lotes 5 y 6 (EP-4) | 2/2 implementados y verificados; ~~0/2 validados~~ **(2026-11-25, nota añadida) 2/2 validados** (V-100 a V-103, Pablo) |
| HU completas / puntos del lote | **0/4 HU · 0/11 pts**: en **Pruebas** hasta la validación de Pablo (V-96 a V-103), la auditoría (§11) y el merge. **(2026-11-25, nota añadida)** Validación hecha (V-96 a V-103 aprobadas por Pablo) y auditoría §11 apta con correcciones de documentación (aplicadas); sigue 0/4 HU · 0/11 pts hasta el merge del PR #26 |

## 5E. EP-6 — Reserva y documentos de la transacción: lote 7 (2026-11-28)

Composición: HU-35 (3 pts, URB-39) y HU-36 (3 pts, URB-40) de EP-6 (contexto maestro §10, 44 pts en la épica); decisiones en DS-53. Criterios del Anexo 2 de la tesis (`ProyectoCapstoneV4 (3).md`, HU-35 y HU-36), con las reglas de RF-06 y RF-10. EP-6 no tenía sección propia: esta es la primera, aditiva.

| HU | Criterio (Anexo 2) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-35 | Cambia el inmueble a estado Reservado | ✔ | ✔ (SQLite) | ✔ (V-104, Pablo, 2026-12-01) | `ReservationApiTests` (9), `ReservationDepositModelTests` (5); ~~V-104 Pendiente~~ V-104 Aprobado (Pablo, 2026-12-01, 22:32) |
| HU-35 | Bloquea nuevas reservas y el contacto directo desde el portal | ✔ | ✔ (SQLite) | ✔ (V-105, Pablo, 2026-12-01) | `FrozenOpportunityTests` (5), `ReservedPropertyVisitTests` (4), `test_second_reservation_on_the_same_property_returns_409`; ~~V-105 Pendiente~~ V-105 Aprobado (Pablo, 2026-12-01, 22:48). La ficha pública (Sebas) aún no lee el 409: DT-167 |
| HU-36 | Los documentos se versionan, no se eliminan | ✔ | ✔ (SQLite) | ✔ (V-107, Pablo, 2026-12-02, tras `51db8d2`) | `TransactionDocumentApiTests` (~~11~~ 12, 2026-12-02); ~~V-107 Pendiente~~ V-107 Fallido (Pablo, 2026-12-01, 23:08: la versión 1 reemplazada no se descargaba); corregido el 2026-12-02 (`test_replaced_version_is_downloadable_by_deal_agent_and_admin_only`); V-107 Aprobado al repetir (Pablo, 2026-12-02, ~18:35) |
| HU-36 | La versión vigente es la más reciente | ✔ | ✔ (SQLite) | Pendiente | `test_replacement_creates_a_new_version_and_keeps_the_previous_one`, `npm test` (`groupDocumentVersions`); ~~V-107 y V-108 Pendiente~~ ~~V-107 Fallido (por repetir la descarga de la versión 1) y V-108 Pendiente~~ V-107 y V-108 Aprobado (Pablo, 2026-12-02; V-108 con observación en (c), sin ID, Deuda §3) |

| Métrica | Valor |
|---|---|
| Criterios del lote 7 (EP-6) | 4/4 implementados y verificados; ~~0/4 validados (V-104 a V-108 Pendiente)~~ ~~**2/4 validados** (2026-12-02: HU-35 con V-104 y V-105 Aprobado; HU-36 con V-107 Fallido, por repetir, y V-108 Pendiente)~~ **4/4 validados** (Ronda 10 completa, Pablo, 2026-12-02) |
| HU completas / puntos del lote | **0/2 HU · 0/6 pts**: en **Pruebas** hasta la validación de Pablo (Ronda 10), la auditoría (§11) y el merge |
| Relacionados (sin puntos nuevos) | DT-158 y DT-163 resueltos en código (HU-31; V-106 y V-109 Pendiente). HU-29 cambia de secuencia (DS-53): repetición de V-91 a V-93 como V-110 a V-112, ~~Pendiente~~ Aprobado (Pablo, 2026-12-01); V-106 Aprobado y ~~V-109 Pendiente~~ V-109 Aprobado (Pablo, 2026-12-02): DT-158 y DT-163 validados; HU-29 no cambia de estado (Listo) |
| PostgreSQL | **No ejecutado** (Nivel 1, DT-68); la concurrencia real de dos reservas simultáneas no se prueba con SQLite |

## 5F. EP-6 — Cierre, comisión, reversión y reapertura: lote 8 (2026-12-07)

Composición (contexto maestro §10; EP-6 tiene 44 pts):
- HU-40 (5 pts, ~~URB-43~~ URB-44);
- HU-41 (3 pts, ~~URB-44~~ URB-45);
- HU-42 (3 pts, ~~URB-45~~ URB-46);
- HU-43 (3 pts, ~~URB-46~~ URB-47).

**(2026-12-13, nota añadida, auditoría §11 del PR #31)** Claves de Jira corregidas: manda Jira (DS-54). Los commits anteriores y el nombre de la rama conservan URB-43 a 46.

Las decisiones están en DS-54. El Anexo 2 de la tesis no está en esta copia (**POR CONFIRMAR**), así que los criterios son las verificaciones del backlog §10 más RF-07 y la Regla D-01.

| HU | Criterio (backlog §10 y RF-07) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-40 | Solo el admin confirma el cierre; transacción atómica | ✔ | ✔ (SQLite) | ✔ (V-113, Pablo, 2026-12-08) | `ClosingPermissionTests` (6), `test_the_closing_is_atomic`; ~~V-113 Pendiente~~ V-113 Aprobado con observación (Pablo, 2026-12-08, 22:05) |
| HU-40 | Confirmar el precio final (corrección con motivo) y Cierre directo si coincide el captador | ✔ | ✔ (SQLite) | ✔ (V-114, Pablo, 2026-12-08) | `ConfirmClosingApiTests` (12); ~~V-114 Pendiente~~ V-114 Aprobado con observación (Pablo, 2026-12-08, 22:29; DT-177) |
| HU-40 | Efecto del Cierre: inmueble Vendido o Arrendado y las demás oportunidades cerradas con motivo | ✔ | ✔ (SQLite; arriendo solo con un inmueble simulado) | ✔ venta (V-115, Pablo, 2026-12-08) | `test_other_opportunities_are_lost_with_the_automatic_reason`, `test_rental_operation_sets_the_property_to_arrendado`; ~~V-115 Pendiente~~ V-115 Aprobado con observación (Pablo, 2026-12-08, 22:45; la cancelación de visitas no aplicó con estos datos). **Arriendo: No verificado** hasta el PR #30 |
| HU-40 | Devolver al asesor si está incompleta | ✔ | ✔ (SQLite) | ✔ (V-118, Pablo, 2026-12-11) | `ReturnToAgentApiTests` (6); ~~V-118 Pendiente~~ V-118 Aprobado (Pablo, 2026-12-11, ~16:00 a 16:10) |
| HU-41 | Acuerdo obligatorio antes del cierre co-intermediado, inmutable | ✔ | ✔ (SQLite) | ✔ (V-116 y V-117, Pablo, 2026-12-08 y 2026-12-11) | `CommissionApiTests` (7), `test_co_brokerage_goes_to_pending_commission`, `npm test` (`commissionPreview`); ~~V-116 y V-117 Pendiente~~ V-116 Aprobado (Pablo, 2026-12-08, 22:52); ~~V-117 Pendiente~~ V-117 Aprobado con observación (Pablo, 2026-12-11, ~14:30 a 14:40; DT-178) |
| HU-42 | Motivo obligatorio y liberación coherente | ✔ | ✔ (SQLite) | ✔ (V-119 y V-121, Pablo, 2026-12-11) | `RevertReservationApiTests` (8); ~~V-119 Pendiente~~ V-119 y V-121 Aprobado con observación (Pablo, 2026-12-11, ~16:10 a 16:25; DT-179 y DT-180). El aviso a la Lista de Interesados es un gancho vacío hasta HU-14 |
| HU-43 | Motivo; vuelve a Reservada y Reservado sin duplicar el abono ni avisar a la lista | ✔ | ✔ (SQLite) | ✔ (V-120 y V-121, Pablo, 2026-12-11) | `ReopenClosingApiTests` (7); ~~V-120 y V-121 Pendiente~~ V-120 Aprobado y V-121 Aprobado con observación (Pablo, 2026-12-11, ~16:17 a 16:25) |

| Métrica | Valor |
|---|---|
| Criterios del lote 8 (EP-6) | 7/7 implementados y verificados; ~~0/7 validados (Ronda 11, V-113 a V-122, Pendiente)~~ ~~**3/7 validados** (2026-12-08: Ronda 11 parcial, V-113 a V-116 Aprobado; V-117 a V-122 Pendiente)~~ **7/7 validados** (2026-12-11: Ronda 11 completa, V-113 a V-122 Aprobado por Pablo; V-122 de punta a punta con observaciones, DT-178 a DT-187). Arriendo: No verificado hasta el PR #30 |
| HU completas / puntos del lote | **0/4 HU · 0/14 pts**: en **Pruebas** hasta la validación de Pablo (Ronda 11), la auditoría §11 y el merge **(2026-12-11)** La Ronda 11 ya está completa; siguen en Pruebas hasta la auditoría §11 y el merge |
| Relacionados (sin puntos nuevos) | DT-168 parcial (texto de Perdida con reserva sin código de HU). Documentos de la transacción también en Pendiente de comisión (HU-36, DS-54 punto 11) |
| PostgreSQL | **No ejecutado** (Nivel 1, DT-68). Con PostgreSQL falta probar el orden de bloqueos al cerrar las demás oportunidades del inmueble |

## 5G. EP-2 — Motor de avalúos: C-02 y DT-80 (2026-12-08; era §5F en la rama, renombrada al integrar `develop` el 2026-12-13 porque §5F es el lote 8)

HU-04 (URB-7), HU-06 (URB-9) y HU-08 (URB-11) ya estaban implementadas y validadas en la ronda 3, en **Pruebas** con la HU completa **POR CONFIRMAR** (C-02 y θ v1). DS-55 cambia el comportamiento con 1-2 comparables y la presentación de I-11 e I-12; **no suma puntos** mientras C-02 no lo confirme el tutor (2026-12-09).

| Cambio | Impl. | Verif. | Valid. | Evidencia |
|---|:-:|:-:|:-:|---|
| 0 comparables: solo registro manual | ✔ | ✔ (SQLite) | ~~Pendiente~~ ✔ (2026-12-13, ronda del motor) | `test_no_comparables_is_manual`, `test_blockers_have_no_codes`; V-123 ~~Pendiente~~ Aprobado |
| 1-2 comparables: cálculo con confianza media, aviso y rango ±20 % | ✔ | ✔ (SQLite) | ~~Pendiente~~ ✔ (2026-12-13, ronda del motor) | `EngineFewComparablesTests`, `FewComparablesApiTests`; V-124 y V-125 ~~Pendiente~~ Aprobado |
| 3-5 comparables: resultados iguales a `develop` | ✔ | ✔ (SQLite) | ~~Pendiente~~ ✔ (2026-12-13, ronda del motor) | `test_three_to_five_give_the_same_snapshot_as_develop`; V-126 ~~Pendiente~~ Aprobado |
| Comparables legibles con ayuda por columna (DT-80) | ✔ | ✔ (SQLite, `npm test`) | ~~Pendiente~~ ✔ (2026-12-13, ronda del motor) | `test_old_snapshot_shows_current_title_without_rewriting_it`, `appraisalConfidence.test.mjs`; V-127 ~~Pendiente~~ Aprobado |
| Aviso suave fuera del rango al calibrar | ✔ | ✔ (`npm test`) | ~~Pendiente~~ ✔ (2026-12-13, ronda del motor) | `isOutsideRange`; V-128 ~~Pendiente~~ Aprobado |
| Textos sin códigos (DT-176) y registro manual siempre disponible | ✔ | ✔ (SQLite, `npm test`) | ~~Pendiente~~ ✔ (2026-12-13, ronda del motor) | `assert_no_codes`, `test_manual_without_comparables_is_always_available`; V-129 y V-130 ~~Pendiente~~ Aprobado |
| Publicar sin avalúo aprobado: alerta no bloqueante (DS-56; HU-53, URB-13) | ✔ | ✔ (SQLite, `npm test`) | ✔ (2026-12-13, ronda del motor), con observación | `test_publish_without_appraisal_succeeds_with_warning`, `appraisalReference.test.mjs`; V-131 Aprobado con observación y V-132 Aprobado; **(2026-12-13, 22:25, nota añadida)** V-131 repetida con #47, sin avalúo: Aprobado, sin observación |

| Métrica | Valor |
|---|---|
| HU completas / puntos | Sin cambio: HU-04, HU-06 y HU-08 siguen en **Pruebas**, completas **POR CONFIRMAR** |
| PostgreSQL | **No ejecutado** (Nivel 1, DT-68) |

## 5I. EP-5 — Recordatorios: lote 10 (2026-12-16)

Composición (contexto maestro §10): HU-32 (5 pts, **URB-36** según Jira; el contexto maestro dice URB-37, DS-58). Decisiones en DS-58. Criterios: el backlog §10 y RF-16 (Anexo 2 **POR CONFIRMAR**).

| HU | Criterio | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-32 | Recordatorios por inactividad, visita, documento o asignación | ✔ | ✔ (SQLite) | ✔ **(2026-12-22)** | `GenerateRemindersTests` (15), `AssignmentReminderTests` (6), `ReminderPrecisionTests` (13), `ReminderApiTests` (11), `RemindersEndToEndTests` (1); ~~V-139, V-140 y V-142 a V-145 Pendiente~~ **Aprobado** por Pablo el 2026-12-22 (V-144 con observación, DT-156) |
| HU-32 | No se duplican para la misma oportunidad | ✔ | ✔ (SQLite) | ✔ **(2026-12-22)** | `ReminderModelTests` (5), `test_two_runs_do_not_duplicate`, `test_q8_*`; ~~V-139 y V-141 Pendiente~~ **Aprobado** por Pablo el 2026-12-22 |

| Métrica | Valor |
|---|---|
| Criterios del lote 10 (EP-5) | 2/2 implementados y verificados; ~~0/2 validados (Ronda 13 Pendiente)~~ **2/2 validados** (Ronda 13, Pablo, 2026-12-22) |
| HU completas / puntos del lote | **0/1 HU · 0/5 pts**: en **Pruebas** hasta la Ronda 13, la auditoría §11 y el merge **(2026-12-22)** Ronda 13 hecha; sigue en Pruebas hasta la Ronda 14, la auditoría §11 y el merge **(2026-12-22, Ronda 14 hecha)** sigue en Pruebas hasta la auditoría §11 y el merge |
| Relacionados | D-06 resuelto en parte (comando manual, DT-230); DT-195 a DT-197 y DT-231 abiertos; C-14 para la empresa |
| PostgreSQL | **No ejecutado** (Nivel 1, DT-68) |


## 5J. EP-3 — Lista de interesados y aviso de disponibilidad: lote 10 ampliación (2026-12-21)

Composición (contexto maestro §10, EP-3): HU-13 (3 pts, **URB-17** según Jira) y HU-14 (2 pts, **URB-18** según Jira); el contexto maestro dice URB-47 y URB-48 (DS-59). Criterios: los de Jira, literales.

| HU | Criterio | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-13 | Canal exclusivo habilitado en propiedades Reservadas | ✔ | ✔ (SQLite) | ✔ **(2026-12-22)** | `ReservedInterestApiTests` (17), `npm test` (`lib/reservedInterest.test.mjs`, 5); ~~V-146 Pendiente~~ V-146 **Aprobado** por Pablo el 2026-12-22 |
| HU-13 | Abre la oportunidad en estado Lista de Interesados | ✔ | ✔ (SQLite) | ✔ **(2026-12-22)** | `ReservedInterestApiTests`, `InterestListEndToEndTests` (1); ~~V-147 Pendiente~~ V-147 **Aprobado** por Pablo el 2026-12-22 |
| HU-14 | Notificación automática al liberarse la reserva | ✔ | ✔ (SQLite) | ✔ **(2026-12-22)** | `ReleaseNoticeTests` (14), `InterestListEndToEndTests`; ~~V-148 Pendiente~~ V-148 **Aprobado** por Pablo el 2026-12-22 **(2026-12-22) Revalidación:** el saludo del correo cambió en `f605da2` ("Hola:", sin nombre) y un correo de aviso ya guardado no se reemplaza (DT-238). ~~Pendiente~~ **Aprobado en la revalidación** (Pablo, 2026-12-22, ~23:22; DT-238) |
| HU-14 | Dirigida a los contactos en la Lista de Interesados | ✔ | ✔ (SQLite) | ✔ **(2026-12-22)** | `ReleaseNoticeTests`; ~~V-149 Pendiente~~ V-149 **Aprobado** por Pablo el 2026-12-22 |

| Métrica | Valor |
|---|---|
| Criterios de la ampliación (EP-3) | 4/4 implementados y verificados; ~~0/4 validados (Ronda 14 Pendiente)~~ **4/4 validados** (Ronda 14, Pablo, 2026-12-22) ~~**(2026-12-22)** 3/4 validados y 1 en Revalidación Pendiente (V-148, DT-238)~~ **4/4 validados** (V-148 aprobado en la revalidación, Pablo, 2026-12-22, ~23:22) |
| HU completas / puntos | **0/2 HU · 0/5 pts**: en **Pruebas** hasta la Ronda 14, la auditoría §11 y el merge **(2026-12-22)** Ronda 14 hecha; siguen en Pruebas hasta la auditoría §11 y el merge |
| Relacionados | DT-167 resuelto en parte; DT-233 (retirada de un inmueble Reservado) y DT-235 (bloqueos en PostgreSQL) abiertos **(2026-12-22)** DT-237 (B1) y DT-238 (B2) de la auditoría §11, Resueltos en código (`f605da2`) |
| PostgreSQL | **No ejecutado** (Nivel 1, DT-68) |

## 5H. EP-6 — Validar documentos y alertas documentales: lote 9 (2026-12-14)

Composición (contexto maestro §10; EP-6 tiene 44 pts):
- HU-37 (3 pts, URB-41);
- HU-39 (3 pts, URB-43 según Pablo; el contexto maestro dice URB-42, DS-57).

Las decisiones están en DS-57. Criterios: los del Anexo 2 para HU-37 (Estado de procesos); para HU-39, el backlog §10 (Anexo 2 **POR CONFIRMAR**).

| HU | Criterio | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-37 | Solo el administrador valida (aprueba o rechaza con motivo) | ✔ | ✔ (SQLite) | ✔ (V-133 y V-134, Pablo, 2026-12-15) | `DocumentValidationApiTests` (7), `ReviewDocumentServiceTests` (8); ~~V-133 y V-134 Pendiente~~ V-133 y V-134 Aprobado (Pablo, 2026-12-15) |
| HU-37 | Un documento rechazado o faltante bloquea el avance (y el cierre, DT-172) | ✔ | ✔ (SQLite) | ✔ venta (V-135 y V-136, Pablo, 2026-12-15) | `ClosingDocumentsStatusTests` (7), `AdvanceWithDocumentsApiTests` (4), `ClosingDocumentsBlockTests` (5), `ClosingDocumentsEndToEndTests` (1); ~~V-135 y V-136 Pendiente~~ V-135 y V-136 Aprobado (Pablo, 2026-12-15). Arriendo: No verificado hasta el PR #30 |
| HU-39 | Aviso de faltantes y de vencimiento en 30 días o menos | ✔ | ✔ (SQLite) | ✔ (V-137 con nota y V-138, Pablo, 2026-12-15) | `DocumentAlertsServiceTests` (7), `DocumentAlertsApiTests` (3); ~~V-137 y V-138 Pendiente~~ V-137 y V-138 Aprobado (Pablo, 2026-12-15). Nota de V-137: "Por vencer" estaba en 0 porque #13 ya se había cerrado; el aviso de 30 días se vio en I-06A ("Vence en 19 días") y en la página lo cubre `test_problems_and_the_30_day_window` |

| Métrica | Valor |
|---|---|
| Criterios del lote 9 (EP-6) | 3/3 implementados y verificados; ~~0/3 validados~~ 3/3 validados (Ronda 12, V-133 a V-138, 6 de 6 Aprobado por Pablo, 2026-12-15; venta) |
| HU completas / puntos del lote | **0/2 HU · 0/6 pts**: en **Pruebas** hasta ~~la validación de Pablo,~~ la auditoría §11 y el merge (validación de Pablo hecha el 2026-12-15) |
| Relacionados (sin puntos nuevos) | ~~DT-164 y DT-172 Resuelto en código (validación Pendiente)~~ DT-164 (venta) y DT-172 **Resuelto** (Ronda 12, 2026-12-16); vigencia de los documentos con el día de Ecuador (DS-57) |
| PostgreSQL | **No ejecutado** (Nivel 1, DT-68) |

## 5I. EP-6 — Supervisión de historial de avalúos: lote 2 de Sebas (2026-12-21)

Composición (contexto maestro §10; EP-6 tiene 44 pts):
- HU-50 (2 pts, URB-52, pantalla A-05).

Decisiones en **DS-44** (`FX-30` y `FX-31`). Criterios tomados de las verificaciones del backlog §10 y `RF-11` (Anexo 2 literal **POR CONFIRMAR**). Sin migraciones nuevas.

| HU | Criterio (backlog §10 y RF-11) | Impl. | Verif. | Valid. | Evidencia |
|---|---|:-:|:-:|:-:|---|
| HU-50 | Consulta exclusiva del Administrador en solo lectura (401 anónimo, 403 asesor, histórico inmutable de `APROBADO`) | ✔ | ✔ (SQLite) | ✔ (`57f89e0`, nota*) | `AppraisalHistoryAdminTests.test_history_and_csv_enforce_admin_only_permissions`; `V-52.1` **Aprobado por Sebas** (`2026-12-21 23:51`, fecha por confirmar frente a `DT-131`) |
| HU-50 | Comparativa de valor sugerido del motor vs. calibrado aprobado, diferencia USD, varianza %, justificación final, folio, código `INM-0001`, versión `θ` y fecha | ✔ | ✔ (SQLite, `npm test`) | ✔ (`57f89e0`) | `test_history_excludes_drafts_and_returns_audit_fields_and_summary`, `frontend/lib/appraisals.test.mjs`; `V-52.2` y `V-52.4` **Aprobado por Sebas** (`57f89e0`) |
| HU-50 | Filtros combinables (asesor, tipo, confianza, manual/motor y fechas en `America/Guayaquil`) y exportación CSV segura | ✔ | ✔ (SQLite, `npm test`) | ✔ (`57f89e0`) | `test_history_filters_combinable_and_ecuador_night_boundary`, `test_history_and_csv_reject_invalid_filters_with_400`, `test_history_paginates_twenty_and_csv_exports_all_filtered_with_safe_cells`; `V-52.3` y `V-52.5` **Aprobado por Sebas** (`57f89e0`) |

| Métrica | Valor |
|---|---|
| Criterios del lote 2 de Sebas (EP-6) | 3/3 implementados y verificados; ~~0/3 validados (`V-52.1..5` Pendiente)~~ **3/3 validados** (`V-52.1..5` **Aprobado por Sebas**, `57f89e0`; *nota: fecha de `V-52.1` `2026-12-21 23:51` por confirmar frente a `DT-131`) |
| HU completas / puntos del lote | **0/1 HU · 0/2 pts**: `HU-50` permanece en **Pruebas** hasta la auditoría §11 y el merge en `develop` (validación humana `V-52.1..5` completada en `57f89e0`) |
| PostgreSQL | **No ejecutado** (Nivel 1 `DS-35`, `DT-68`) |

## 6. Bloqueos y dependencias que afectan al avance

| Bloqueo | HU afectadas | Cómo se desbloquea |
|---|---|---|
| ~~D-04: fórmula, factores y umbrales del motor~~ **Resuelta provisionalmente (2026-10-28, DS-21)** | HU-04, HU-06, HU-08 y, por extensión, HU-53 | Implementación en curso (`feat/URB-10-11-motor-avaluos`). Falta la confirmación del tutor para C-02 |
| C-02: 1–2 comparables, ¿cálculo o manual? | HU-04, HU-06 | Decisión de negocio. **(2026-12-13, nota añadida tras la auditoría §11)** Propuesta de Pablo en **DS-55** (2026-12-08, §5G): con 1-2 comparables el motor calcula con confianza media y rango ±20 %; con 0, solo registro manual. Validada por Pablo en la ronda V-123 a V-132 (2026-12-13); falta la confirmación del tutor |
| Faltan `zone` y los demás campos de RF-01 | HU-04, HU-05 | Definir los campos y crear una migración en `users` |
| ~~No hay usuarios `asesor`/`admin` en la BD de desarrollo~~ | ~~Validación de todas las HU con reglas por rol~~ | **Resuelto 2026-10-27:** `pipenv run python manage.py setup_demo_data` (DT-14) |
| D-05: política de JWT y sesión | HU-46 | Decisión técnica |

## 7. Siguientes pasos para mover los porcentajes
1. **Validado (barato):** que una persona pruebe en el navegador HU-03 (subida de PDF e imagen, versión v2) y HU-01 (creación y asignación al asesor) y lo registre. Puede subir el avance validado de EP-2 a 3/24 sin escribir código.
2. **Verificado:** agregar una prueba que suba una imagen (HU-03) y otra para el bloqueo a los 5 intentos (HU-45).
3. ~~**Implementado:** filtrar el catálogo público (HU-01) y comenzar `apps.appraisals`~~ Hecho el 2026-10-24 (backend), junto con DT-09. ~~Construir I-12~~ Hecho el 2026-10-25. **Siguiente:** fase 3 de DT-40 (dashboard) y cerrar DT-39.
4. **Validado (en curso, 2026-10-25):** las 3 fases de DT-40 están implementadas (la fase 3 no cambia las métricas: HU-53 ya estaba verificado). Pablo valida I-12 y el dashboard. La validación de extremo a extremo (aprobar → publicar → ver en el catálogo anónimo) puede subir a la vez HU-08 (2 criterios), HU-04 "requisito para publicar" y HU-53 "avalúo y corretaje".

Cada vez que cambie un criterio, actualizar esta tabla y anotar la fecha y la evidencia (commit, prueba o captura).

## 8. Plan de reparto (2026-11-08) **[PLAN]**

Decisión de Pablo (2026-11-08, PR #18). **Es un plan, no avance:** ninguna de estas HU cambia de estado ni suma en las métricas de arriba hasta que esté completa según el §2. Puntos según la matriz del [USM §5](URBANEX_USM_TRAZABILIDAD.md#5-matriz-por-épica-hu--rf-prioridad-puntos).

| Persona | Orden | HU | Pts | Épica |
|---|---|---|---|---|
| Sebas | 1 | HU-09 Actualizar una propiedad publicada | 2 | EP-2 |
| Sebas | 2 | HU-10 Filtrar el catálogo | 5 | EP-3 |
| Pablo | Lote 3 | HU-19 Solicitar la visita · HU-20 Confirmación · HU-25 Registrar el resultado de la visita | 5 + 3 + 2 = 10 | EP-4 |
| Pablo | Lote 4 | HU-15 Contacto por WhatsApp · HU-16 Interés por formulario · HU-29 Avanzar el estado de la oportunidad · HU-30 Registrar interacciones y negociación | 3 + 2 + 5 + 5 = 15 | EP-4, EP-5 |

### Actualización aditiva EP-2/HU-09 — 2026-11-09

HU-09 incorpora retirada con motivo, reactivación a captación y edición sin asignación manual de estados finales. `PropertyWithdrawalApiTests` cubre sus reglas en SQLite; resultados en Estándares §4. Sebas aprobó V-45 el 2026-11-10 a las 14:59 (Bogotá): los dos criterios quedan Implementados, Verificados y Validados. HU-09 permanece en **Pruebas** hasta la auditoría y el merge; por eso sus 2 puntos todavía no se suman al avance de `develop`. La definición de las transiciones procede de Sebas en la conversación del 2026-11-09; no se atribuye a Pablo.

### Corrección posterior a auditoría PR #20 — precisión de JWT (2026-11-09)

La corrección de HU-46 agrega dos pruebas de regresión para JWT emitidos en el mismo segundo y para tokens heredados sin versión precisa. La sesión nueva debe funcionar y las anteriores deben rechazarse. Los resultados técnicos se registran en [Estándares §4](URBANEX_ESTANDARES_DOD.md#4-pruebas-y-definition-of-done-por-hu). No se recalculan porcentajes ni se modifican registros humanos; HU-46 permanece en Pruebas.

### HU-10 / URB-16 — catálogo con filtros (2026-11-11)

Implementación en rama `feat/URB-16-HU-10-catalogo-filtros`, **Pruebas**: filtros combinados por campos existentes según DS-16, paginación de 20, búsqueda conservada en URL, estados públicos y etiqueta Reservado. Evidencia automática en Estándares §4 y validación humana propuesta V-46 en Progress, **Pendiente**. Sin aprobación del agente ni recálculo de porcentajes; criterios literales del Anexo 2 pendientes de cotejo. No está fusionada en develop.

### HU-10 — ampliación de usabilidad (2026-11-11)

Panel de filtros lateral en escritorio y desplegable en móvil, selectores de mínimos y decimales guiados; cuatro pruebas nuevas de utilidades frontend y seis del comando de preparación de datos. En SQLite local se agregaron 24 ejemplos por el flujo HU-53, conservando exactamente usuarios y propiedades anteriores; permite ejecutar el caso humano de paginación. Se aplicaron dos migraciones existentes de visits para corregir tablas locales faltantes, sin modificar HU-22 ni sus estados. V-46, móvil, fixture Reservado y cotejo literal del Anexo 2 siguen **Pendiente**; no se recalculan porcentajes ni se declaran aprobaciones humanas.

### HU-10 — rediseño de barra superior (2026-11-11)

La barra superior sustituye el lateral para dar ancho al inventario; paneles con borrador/Aplicar/Cancelar, diálogo móvil y tarjetas compactas. Comprobaciones automáticas registradas en Estándares §4 y capturas locales en evidence/HU-10; no constituyen aprobación humana. Estado **Pruebas**, V-46 **Pendiente** y métricas sin cambio. No se amplían RF, campos del modelo, filtros de API ni estados de negocio.

### HU-10 — slider doble e histograma (2026-11-12)

Se conecta distribución agregada real (antes de precio y paginación), una pista con dos controles a pasos de 100 USD y parqueaderos mínimos sobre el campo existente. El mínimo visual proviene de inventario; no se impone cero o una campana ficticia. Pruebas automáticas y evidencia local en Estándares §4. La validación humana V-46 sigue Pendiente, la HU sigue Pruebas y no cambian porcentajes. Ascensor, mascotas y decisiones de modelo se posponen por indicación de Sebas.

### HU-10 — selección Sin preferencia (2026-11-12)

Botones y consulta ajustados al acuerdo de Sebas: habitaciones/baños con mínimos; parqueaderos con exactos 0/1/2 y 3+. Sin preferencia elimina la restricción en los tres grupos; cero no equivale a sin filtro. Evidencia automática en Estándares §4; V-46 humana sigue Pendiente, HU-10 en Pruebas y métricas sin cambio. Sin modelos, migraciones o datos nuevos.

### HU-10 — orden y simplificación (2026-11-13)

Orden global por precio/recientes con conservación de filtros y paginación; UI sin botón de preferencia ni explicaciones visibles; importe junto al control de precio. Parqueaderos 1+/2+/3+ como mínimos por aclaración de Sebas posterior a Fase 0, sin cero visible. Evidencia automática en Estándares §4; HU-10 sigue Pruebas, V-46 humana Pendiente y métricas sin cambio. Pasos de slider por operación/modelos siguen pospuestos.


### HU-10 — distribución de controles (2026-11-13)

Fase 0 aprobada por Sebas para tres archivos frontend y siete documentos. `CatalogFilters.tsx` distribuye botones de igual ancho: habitaciones/baños en cuatro columnas, parqueaderos en tres y tipos en dos con Todos en fila completa. El único botón de acción del panel es **Filtrar**; se elimina Cancelar visible y se conservan X, Escape y cierre exterior que descartan el borrador, con retorno del foco. **Limpiar filtros** es global junto a las etiquetas activas, que permiten eliminación individual; no se repite dentro de los paneles y conserva el orden.

El nuevo `CatalogResultsHeader.tsx` muestra conteo a la izquierda y **Ordenar por** a la derecha, fuera de la barra, con ajuste de filas en móvil. `app/properties/page.tsx` conecta conteo, filtros y errores; sin respuesta válida muestra Resultados sin inventar cero coincidencias. Opciones: Más recientes, Precio: menor a mayor y Precio: mayor a menor. No cambia la API. Sin modelos, migraciones, datos, dependencias, SiteNav o layout modificados en esta ampliación.

UX: [Baymard, filtros aplicados](https://baymard.com/research-articles/how-to-design-applied-filters) respalda visibilidad y eliminación de filtros; ubicar el borrado global junto a etiquetas es una aplicación al catálogo, no un requisito literal. [W3C APG, diálogo modal](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) contempla cierre visible, Escape y retorno del foco; la X permite quitar Cancelar. Referencias consultadas el 2026-11-13.

Edge automático: orden fuera de barra, sin Cancelar y con Filtrar; tipos con Todos de 366 px y otras opciones de 179 px. A 320 px, documento de 320 px, botones de habitaciones/baños de 57.5 px y parqueaderos de aproximadamente 79.33 px. Escape cierra y devuelve el foco a Filtros. Capturas locales `evidence/HU-10/distribucion-*-20261113.png`, ignoradas por Git. Los primeros envíos de Escape por CDP no cerraron; activar pestaña y enviar código virtual 27 permitió comprobar el cierre. No se atribuye ese fallo del arnés al producto.

HU-10 sigue **Pruebas**, V-46 humana **Pendiente**. Pasos humanos adicionales: revisar alineación y grupos en escritorio/móvil; Filtrar aplica; X/Escape/exterior descartan; foco retorna al disparador; cada etiqueta quita su filtro; Limpiar filtros elimina todos conservando orden; ordenar conserva filtros y reinicia página. Cotejo literal Anexo 2, Reservado humano y auditoría en chat nuevo pendientes. No se cambian porcentajes ni aprobaciones.


### HU-10 — DT-92 y preparación de integración (2026-11-13)

Sebas autorizó corregir DT-92, crear commits por grupos e incorporar develop; no autorizó push ni PR. `backend/apps/documents/models.py` cambia private_storage de instancia con ruta absoluta a función que resuelve BASE_DIR/private_media en el equipo actual; FileField conserva su contrato y serializa la función. `backend/apps/documents/migrations/0002_alter_document_file.py` usa SeparateDatabaseAndState con database_operations vacío: actualiza el estado de migraciones sin reconstruir tablas, mover archivos o reescribir rutas guardadas. No se modifica documents.0001 ni se aplica migrate a la SQLite de trabajo o Supabase. `backend/apps/documents/tests.py` agrega tres casos de serialización sin ruta de equipo, traslado de carpeta y lectura/escritura privada fuera de MEDIA_ROOT. Sin dependencias nuevas.

DT-92: corrección implementada; resultado técnico y criterio de cierre en Estándares §4. Historial previo de exit 1 se conserva. Seguridad: N/A, mantiene ubicación privada y permisos; no cambia exposición pública. V-46 mantiene las nueve aprobaciones humanas de Sebas, con el alcance y limitaciones escritos por él; Reservado humano permanece Pendiente y HU-10 en Pruebas. La decisión de Sebas de no usar Anexo 2 para esta entrega consta en V-46; no se reescriben reglas generales ni registros anteriores.

Archivos compartidos de HU-10: users/views.py, frontend/types/property.ts y frontend/lib/api.ts se preparan en commits propios. Incorporar origin/develop traerá también los cambios ajenos ya fusionados (incluido HU-09), sin atribuirlos a HU-10. Los conflictos se resolverán conservando ambas aportaciones; si requieren nuevos cambios funcionales fuera de alcance, se consultará. Auditoría de solo lectura en chat nuevo sigue Pendiente.


### Corrección aditiva de auditoría HU-09 — 2026-11-11

El bloque original de criterios, métricas y gráfico de EP-2 se conserva literalmente respecto de `origin/develop`. Es histórico: para HU-09 prevalecen las filas siguientes y la actualización aditiva del 2026-11-09. Se corrige así la sustitución de filas anteriores detectada en la revisión, conforme a `AGENTS.md` §4.

| HU | Criterio | Implementado | Verificado | Validado | Evidencia |
|---|---|---|---|---|---|
| HU-09 | Cambiar entre estados; No disponible con motivo | ✔ | ✔ | ✔ | Acciones explícitas de retirada/reactivación, `PropertyWithdrawalApiTests` y V-45 registrada por Sebas el 2026-11-10 a las 14:59 (Bogotá) |
| HU-09 | No asignar Vendido/Arrendado manualmente | ✔ | ✔ | ✔ | `status` de solo lectura, pruebas de edición/transiciones y la misma V-45; no se añade una aprobación humana |

| Métrica EP-2 actualizada en esta rama | Valor |
|---|---|
| Total de criterios | 24 |
| Implementado | 17/24 = **70,8 %** (+1 de HU-09 respecto del bloque histórico) |
| Verificado | 15/24 = **62,5 %** (+2 de HU-09) |
| Validado | 12/24 = **50,0 %** (+2 de HU-09, según V-45 de Sebas) |
| HU completas / puntos en `develop` | 0/10 HU · 0/33 pts; los 2 puntos de HU-09 no se suman antes de la auditoría y el merge |

```mermaid
pie showData title EP-2 — actualización HU-09 en rama (2026-11-11)
  "Validados (persona + test)" : 12
  "Verificados sin validar" : 3
  "Implementados sin test" : 2
  "No implementados" : 7
```

La corrección de privacidad del motivo de retiro se verifica por pruebas automáticas; no cambia las marcas de aceptación ni el registro humano V-45. HU-09 permanece en **Pruebas**. Resultados de ejecución en Estándares §4.

**(2026-11-13, nota añadida, merge del PR #24)** HU-09 pasa a **Listo**: PR #24 auditado (§11: apta, según Pablo, 2026-11-13) y fusionado en `develop` (`c420e56`, 2026-11-13); sus 2 criterios están validados (V-45, Sebas). **HU completas / puntos en `develop`: 1/10 HU · 2/33 pts = 6,1 %** (antes 0/10 · 0/33). Implementado, verificado y validado sin cambio (17/24, 15/24 y 12/24). HU-04, HU-06 y HU-08 siguen **POR CONFIRMAR** como completas.


### HU-10 — integración de develop c420e56 (2026-11-13)

`git pull --no-rebase --no-commit origin develop` incorporó `c420e56` (PR #24, incluye HU-09 y lotes anteriores). Hubo conflictos solo en los siete documentos de seguimiento. Resolución aditiva: conserva todas las líneas de develop y todas las adiciones de HU-10 respecto de la base común; comprobación por conteos de líneas → ALL_HU10_ADDITIONS_AND_ALL_DEVELOP_LINES_PRESERVED. El primer control que comparaba también líneas históricas de HEAD señaló metadatos modificados legítimamente en develop; se ajustó el control a adiciones de HU-10 frente a base común y contenido completo de develop. No se descartaron aportaciones ajenas. AGENTS incorpora únicamente el cambio entrante de rango DS-50..69 de Pablo.

Las pruebas de retirada/privacidad de HU-09 necesitaban leer results del catálogo paginado. `users/tests.py` adapta cuatro lecturas, conservando las aserciones de ausencia del motivo público y visibilidad interna; /properties/mine/ mantiene array. Primer intento focal: 10 pruebas, 1 error por una lectura heredada adicional; corregida → 10 OK (2.539s), exit 0. No se cambia el serializer ni la implementación de HU-09. La primera suite integrada se interrumpió voluntariamente al detectar la incompatibilidad para corregirla; no cuenta como ejecución completa.

La SQLite de trabajo no se migró: showmigrations devuelve pendientes documents.0002, visits.0003 y opportunities.0002/0003. Las suites usan base de prueba independiente y aplican allí las migraciones. Antes de usar en navegador las funcionalidades entrantes, coordinar respaldo y aplicación local de las migraciones pendientes; no se atribuye la suite a esa SQLite. PostgreSQL No ejecutado (DT-68). Las aprobaciones humanas previas se conservan, Reservado humano y auditoría permanecen Pendiente. Sin push ni PR.


**Resultado final de integración HU-10 (2026-11-13):** suite integrada SQLite 372 OK (443.805s), exit 0; migraciones No changes detected, exit 0; frontend 41/41, TypeScript/ESLint/build exit 0, un aviso previo. DT-92 Resuelto por su criterio técnico; sqlmigrate de documents.0002 no-op. Se conserva develop c420e56 y el alcance de HU-10; controles documentales 7/7 y nueve aprobaciones humanas conservadas. Sin push, PR ni migrate en la base de trabajo. PostgreSQL No ejecutado (DT-68). Las notas previas de integración/suite en curso son historial y quedan sustituidas por este resultado. HU-10 en Pruebas; Reservado humano y auditoría Pendiente. Las migraciones locales pendientes indicadas arriba requieren respaldo y aplicación coordinada antes de usar los flujos entrantes en la SQLite de trabajo.


### HU-10 — correcciones documentales PR #27 (2026-11-13)

HU-10/URB-16 sigue **Pruebas**, con 5 puntos de estimación y **0 puntos completados atribuibles a HU-10**; no se alteran porcentajes ni totales históricos de otras historias. El catálogo entregado es la primera parte; falta Reservado humano con HU-35. Deudas DT-121..123 registradas. Referencia aceptada por Pablo: contexto maestro/DS-16/ampliaciones; Anexo 2 POR CONFIRMAR.
# Actualización aditiva HU-11 — 2026-11-16

Última actualización HU-11: 2026-11-16. URB-14 / EP-3 en **Pruebas** en `feat/URB-14-HU-11-ficha-detalle`, sin commit ni integración. Galería y ficha ampliadas sobre la página existente. Validación humana **Pendiente**; criterios literales del Anexo 2 **POR CONFIRMAR**. No se modifica el porcentaje ni los puntos completados. Ver sección HU-11 de Estado de procesos y pasos pendientes en Project_Progress.
# Ampliación aditiva HU-11 · proveedor de imágenes — 2026-11-16

Última actualización de esta ampliación: 2026-11-16. Cloudinary configurable por entorno autorizado por Sebas e implementado para fotos nuevas, con compatibilidad de referencias locales. HU-11 en **Pruebas**, sin puntos nuevos: falta Anexo 2, revisión humana y prueba real del proveedor. DT-69 sigue abierto; no cambia el avance de otras historias.
# Fixes aditivos HU-11 — 2026-11-16

Última actualización de estos fixes: 2026-11-16. Borrado owner/admin con protección de última foto publicada, galería ampliada, enlace desde foto del catálogo y nav duplicado corregidos en código. HU-11 en **Pruebas**, aceptación literal y validación humana pendientes. Comprobación técnica HTTP 200 de una foto real en Cloudinary no suma puntos ni aprueba validación funcional/visual.
**Actualización aditiva HU-11 (2026-11-16, tarjeta completa):** tarjeta como único vínculo a ficha implementada en PropertyCard; revisión humana Pendiente. HU-11 en Pruebas, sin cambios de puntos ni porcentajes.
**Última actualización aditiva HU-11 (2026-11-17, disposición/collage):** presentación aprobada por Sebas e implementada en tres archivos frontend: nueva pestaña desde catálogo, resumen/galería laterales y collage blanco con scroll. HU-11 en **Pruebas**, validación humana Pendiente; sin puntos nuevos ni cambio de porcentaje.
**Última actualización aditiva HU-11 (2026-11-17, proporciones/navegación):** disposición corregida y navegación de principal implementadas en ficha; imágenes conservan proporción natural y collage sin leyendas/separación. HU-11 en Pruebas, revisión humana escritorio/móvil Pendiente, sin cambios de puntos o porcentaje.
**Última actualización aditiva HU-11 (2026-11-17, formato final):** ficha uniforme y collage de proporción natural con separación pequeña implementados por corrección de Sebas. HU-11 en Pruebas, sin puntos nuevos y con revisión humana Pendiente.
**Última actualización aditiva HU-11 (2026-11-17, principal completa):** ajuste de encaje de foto principal implementado sin cambiar avance; HU-11 en Pruebas y validación humana Pendiente.
**Última actualización aditiva HU-11 (2026-11-17, operación/terrenos/muestra):** contrato de operación, comparables separados y muestra local de siete implementados con autorización de Sebas. HU-11 en Pruebas, validación humana Pendiente, sin puntos nuevos o cambio de porcentaje. Migración no aplicada a base de trabajo/Supabase; prueba en copia y muestra no cierra validación humana de HU-01/05/10 ni avalúos.
**Última actualización aditiva (2026-11-17, alcance por HU):** ampliaciones realizadas en la rama de HU-11 se atribuyen como fixes a HU-01/05/09/10/04/06/12, con URB y evidencia de código en Deuda/GPS. No se presentan como funcionalidades propias ni avance adicional de HU-11; no cambian puntos/porcentajes o estados de otras HU. Publicación no recibió un nuevo chequeo independiente de operación. Validación humana Pendiente.
**Última actualización aditiva (2026-11-17, siete demos activos):** base habitual preparada por autorización de Sebas, cuentas conservadas y backup de 28; API 200/siete resultados comprobado. Soporte de validación DT-14; no cambia estados, puntos o porcentajes. Revisión humana Pendiente.
**Última actualización aditiva (2026-11-17, barra/acciones/similares):** composición HU-11/URB-14 y fixes UX a HU-15/16/18/19 implementados bajo alcance aprobado. No modifica estados o puntos de esas HU; HU-11 en Pruebas. Tests/Edge automáticos son evidencia técnica, validación humana Pendiente; porcentaje sin cambios.


### Ajuste HU-11: caracteristicas y acciones al desplazarse - 2026-11-17

Ultima actualizacion: 2026-11-17. Rama `feat/URB-14-HU-11-ficha-detalle`. Solicitud y autorizacion de Sebas: tarjetas blancas sobre fondo gris, titulo a la izquierda, valor encima de etiqueta y solo datos positivos/aplicables. Acciones iniciales junto a las caracteristicas; `IntersectionObserver` muestra barra inferior solo cuando el bloque inicial ya paso por encima de la pantalla. Contactar agente es principal azul; Agendar visita secundario con borde. Dialogos nativos abiertos (incluida galeria) ocultan barra; altura de pantalla <=450px tambien la oculta. Se conservan restricciones de Reservado, formularios bajo demanda, datos en memoria y consentimientos independientes. Sin dependencias nuevas ni cambios de backend/BD.

Archivos: `frontend/app/properties/[id]/page.tsx` y `frontend/components/PropertyActions.tsx`. Composicion HU-11/URB-14; presentacion de contacto fix HU-15/URB-21 y HU-16/URB-20, visitas fix HU-18/URB-18 y HU-19/URB-23; no cambian contratos ni reglas de esos flujos. Riesgos a revisar: transicion de barra, retorno de foco, zoom, teclado/safe area y telefono fisico. Validacion humana Pendiente; HU-11 en Pruebas, sin puntos ni nueva V aprobada.

Limpieza expresamente autorizada: `evidence/` conserva solo seis PNG de `HU11-ux/`. Se eliminaron borradores, scripts, JSON, perfil temporal y bases auxiliares/respaldo. `backend/db.sqlite3` se conserva. Las rutas historicas a archivos eliminados se mantienen como historial; ya no son evidencias disponibles. Los seis PNG conservados corresponden a la version anterior del footer y no verifican este ajuste. No se guardaran archivos auxiliares ni bases en evidence; solo capturas segun instruccion de Sebas. Sin commit/push/PR.


### Fixes de contacto, visita y ayuda de celular - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama `feat/URB-14-HU-11-ficha-detalle`. Alcance autorizado tras Fase 0: WhatsApp primero en panel Contactar agente, numero del asesor visible, separador antes del formulario. Fix HU-15/URB-21 y HU-16/URB-20. Si no hay asesor activo/celular valido o falla API, no se inventa enlace; se conserva formulario. No se agrega WhatsApp al selector de horarios; se agrega en tarjetas de asesores del detalle de visita existente (fix HU-20), solo celular ecuatoriano valido, normalizado a 5939 seguido de ocho digitos, target blank y rel noopener noreferrer.

Fix HU-19/URB-23 y HU-20: por instruccion expresa de Sebas se sustituye la casilla de confirmacion por correo de DS-39 por campo Correo para recibir la confirmacion (opcional) con ayuda visible de finalidad/canal. Campo vacio al montar visita, aunque haya correo en el borrador de interes. `visitConfirmation` recorta espacios y envia email_opt_in=true solo con email no vacio; vacio/blancos envia false. Backend mantiene validacion de email, envio tras commit y ausencia de token en respuesta. No cambia API, migraciones, backend ni opt-in del formulario de interes; privacidad LOPDP sigue obligatoria. La regla anterior de DS-39 queda como historial; esta modificacion de interfaz se atribuye a Sebas, sin reescribir decision de Pablo ni asignar DS nuevo.

Ayuda visual de celular: convencion del proyecto `09XXXXXXXX` (ocho X), no norma internacional ni mascara de entrada. Guias consultadas no prescriben X mayuscula/minuscula/asterisco: ONS https://service-manual.ons.gov.uk/design-system/patterns/phone-numbers y GOV.UK https://design-system.service.gov.uk/components/text-input/ recomiendan tipo de telefono explicito y ayuda visible. Se agrega texto permanente de diez digitos/prefijo 09; internacional +5939XXXXXXXX solo donde ya se acepta. Registro de usuarios conserva su entrada local de diez digitos. Fix HU-44/URB-02 y ayudas de contacto/oportunidad/visita, sin cambiar validadores.

Archivos: PropertyActions.tsx, WhatsAppContactButton.tsx, VisitRequestForm.tsx, InterestForm.tsx, app/visits/[token]/PublicVisitView.tsx, app/dashboard/users/page.tsx, app/dashboard/opportunities/new/page.tsx, lib/propertyDetail.ts y propertyDetail.test.mjs. Sin dependencias nuevas. Pruebas frontend 47/47; tipos/lint/build exit 0, aviso previo SiteNav. Validacion humana Pendiente: orden WhatsApp/formulario y numero, visita con/sin correo, enlace de asesores valido/invalido y ayudas en movil. Envios reales No verificado. HU-11 permanece en Pruebas; sin commit/push/PR. evidence conserva seis PNG anteriores; no se generaron archivos adicionales ni bases.


### HU-11: mapa de ficha y estadisticas operativas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama `feat/URB-14-HU-11-ficha-detalle`. Fase 0 y ok explicito: mapa publico con punto exacto guardado, estadisticas solo admin. HU-11/URB-14: `PropertyLocationMap.tsx` entre descripcion y similares, Leaflet/OSM existente, marcador azul propio, contenedor redondeado, zoom con rueda desactivado, carga al acercarse a viewport, sin SSR de Leaflet y enlace Abrir en Google Maps. No se cambia proveedor/estilo de calles ni se usan mapas de Google; estetica propia en controles/marcador/contenedor. Coordenadas finitas y dentro de rango; faltantes/invalidas muestran mensaje y no inicializan mapa. No se agrega mapa al catalogo (ampliacion HU-10/URB-16 pendiente) ni se ocultan coordenadas del dashboard en esta etapa.

Trabajo transversal adicional, no criterio original HU-11: modulo `backend/apps/telemetry/` (apps.py, models.py, views.py, urls.py, tests.py, __init__.py, migrations/0001_initial.py y migrations/__init__.py), settings.py y urls.py compartidos. Una tabla DailyMapLoads en la MISMA BD, agregados por dia local/pantalla/proveedor, incremento F atomico y clave unica. Solo detail/leaflet instrumentado. POST /api/telemetry/map-loads/ anonimo con CSRF obligatorio, payload cerrado de valores admitidos, propiedad publica existente y throttle 30/min/IP. No guarda IP, property_id ni datos personales en tabla; throttle DRF usa IP transitoriamente en cache. Cache limitadora actual por proceso: no proteccion global distribuida. Contador susceptible de reportes perdidos/repetidos/falsificados, bots y bloqueo de cookies/JS; no sirve para garantizar ausencia de cobros ni visitantes unicos. Reporte best effort, no reintenta ni bloquea mapa; cookie CSRF debe ser accesible en despliegue conforme configuracion compartida frontend/backend.

GET /api/dev/stats/ requiere usuario activo con role admin, no is_staff, Cache-Control private,no-store. Incluye periodo mes actual hasta hoy en zona configurada, total/serie diaria, referencias de fotos locales/cloudinary, versiones actuales/totales y suma file_size_bytes de TODAS las versiones documentales. Tamano de fotos, trafico, transformaciones y cobro oficial son null/no medidos; no se escanea disco ni se consulta Cloudinary. Documento usa private_storage local existente; traslado a almacenamiento privado remoto es HU-38, no implementado. Inventario no verifica existencia fisica ni archivos huerfanos. Correos, tamano BD, hosting y facturacion oficial declarados unmeasured, sin inventar ceros ni umbral de Google. Referencias de costos: Cloudinary storage/bandwidth/transformations (https://cloudinary.com/documentation/developer_onboarding_faq_track_credits), Supabase compute/disk/egress (https://supabase.com/docs/guides/platform/billing-on-supabase).

Migracion nueva telemetry.0001 aplicada solo SQLite backend/db.sqlite3 tras assert de motor y ruta; no nuevas bases, no Supabase, no alteraciones a usuarios/propiedades ni migraciones existentes. Comprobacion APIClient local: stats anonimo 401, admin 200; 7 fotos locales, 0 cloudinary, 7 versiones/7 vigentes, 1351 bytes declarados documentales, 0 cargas; propiedades 7, usuarios 3. Sin contenido de .env ni claves expuestas. Sin dependencias nuevas, Google key ni cambio automatico de proveedor. Seis pruebas de permisos, agregacion, mes, CSRF/throttle, propiedad privada y valores invalidos e inventario. Frontend nueva prueba de coordenadas (incluye cero y limites).

Validacion humana Pendiente: revisar Ubicacion en escritorio/movil, scroll sin zoom accidental, marcador y popup, abrir Google, galeria/formularios sobre mapa y endpoint admin con sesion real. Revisar contador antes/despues de abrir mapa; APIClient y suite no sustituyen navegador ni facturacion oficial. HU-11 en Pruebas, sin nueva V aprobada ni puntos; Anexo 2 POR CONFIRMAR. Sin commit/push/PR; evidence solo seis PNG anteriores, sin capturas nuevas ni scripts/bases auxiliares.

Uso del endpoint: backend /api/dev/stats/ no es una pagina frontend /dev; requiere Authorization Bearer del acceso de un administrador, igual que otras API internas. No poner token en URL ni compartirlo. GET no modifica contadores. Cargas instrumentadas solo al inicializar el mapa cercano a viewport, no por marcador, imagen de mosaico o gesto de zoom. La medicion empieza con este despliegue; no reconstruye meses anteriores.


### HU-11: posicion del zoom - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Solicitud de Sebas dentro del alcance del mapa: PropertyLocationMap.tsx desactiva zoomControl por defecto y agrega ZoomControl bottomright, titulos Acercar/Alejar. Sin cambio de proveedor, mosaicos, marcador, telemetria, dependencias ni backend. Iconos de lugares estan integrados en mosaicos raster OSM y no se ocultaron; estilo base mas limpio requiere evaluar proveedor/estilo, pendiente de decision. Revision visual desktop/movil y convivencia con atribucion Pendiente; HU-11 sigue en Pruebas. Frontend 48/48, tipos/lint/build exit 0, aviso previo SiteNav; sin commit/push/PR ni nuevas capturas.


### Acceso visual a estadisticas operativas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Solicitud expresa de Sebas: no depender de consola para consultar estadisticas. Trabajo transversal adicional a HU-11: nueva pantalla `frontend/app/dashboard/dev/page.tsx` en /dashboard/dev, contrato `frontend/types/telemetry.ts`, enlace Estadisticas solo admin junto a Administrar usuarios en `frontend/app/dashboard/page.tsx` (archivo compartido), grupo de botones con flex-wrap para movil. No se toca SiteNav. Usa authFetch y sesion existente, renovacion de token habitual y respuesta 401/403 controlada; no muestra token ni lo pone en URL. Suscripcion a cambios de sesion y cancelacion logica de respuestas obsoletas evitan mostrar datos anteriores a cambio/cierre de sesion. Backend conserva autorizacion admin real; ocultar enlace no es permiso de seguridad.

Pantalla con estados de sesion, carga, error/reintento y sin actividad; Actualizar manual sin polling, tarjetas de mapas/fotos/versiones, peso documental registrado y tabla diaria desplazable en movil. Indica ausencia de medicion de costos/trafico/transformaciones/correos, inventario vs archivos reales y estimaciones vs factura. No incluye comparacion con cupos gratuitos ni API de facturacion externa. Sin cambios backend/BD/migraciones ni dependencias. Atribucion: pantalla de consumo transversal y enlace en panel, no nuevo criterio HU-11; HU-11 permanece en Pruebas. Sin ID nuevo ni V aprobada.

Comprobaciones: linea base y final npm test 48/48; tsc y eslint exit 0 con aviso previo SiteNav; backend focal telemetry 6 OK en 0.085s. Resultado build en registro de Estandares. Validacion humana Pendiente: administrador ve boton y datos, Actualizar, sin actividad/error y telefono; asesor no ve enlace y no consulta endpoint. API autorizacion cubierta por pruebas, GUI no verificada en navegador. Sin commit/push/PR ni archivos nuevos en evidence. Siguiente paso: Sebas entra como administrador a Panel del agente > Estadisticas.


### HU-11: prueba de fondos CARTO - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Continuacion del cambio de fondo autorizado por Sebas; segun Sebas ya obtuvo API key, no entregada ni leida por agente. `PropertyLocationMap.tsx` lee NEXT_PUBLIC_CARTO_BASEMAP_API_KEY: con valor no vacio inicia Voyager, sin clave mantiene OSM sin peticiones anonimas a CARTO. En NODE_ENV development, con clave presente muestra selector OSM/Voyager/Positron. Cambia solo TileLayer, mantiene MapContainer, marcador, zoom y contador de inicializaciones; selector no se muestra en build de produccion. No atribuir a la prueba de build comparacion visual de estilos: no clave configurada ni pruebas reales de CARTO por agente. tileerror muestra aviso generico sin imprimir URL/key; no se agrega fallback automatico de proveedor. Ayuda y controles existentes conservados.

`lib/propertyDetail.ts` agrega mapTileSource y MapStyle, prueba nueva en propertyDetail.test.mjs para fallback sin clave, rutas voyager/positron, encodeURIComponent de valor ficticio y atribucion OSM+CARTO. No dependencias nuevas ni cambio backend/API/BD. Flujo de configuracion: Sebas crea/edita frontend/.env.local con NEXT_PUBLIC_CARTO_BASEMAP_API_KEY=<valor local>, sin compartir clave; reinicia npm run dev. En produccion variables NEXT_PUBLIC se fijan al compilar, requiere rebuild/redeploy al cambiarlas. Archivo ignorado por .gitignore, no escrito por agente. Clave browser-delivered visible en solicitudes: restringir dominios autorizados en CARTO, no afirmar que .env la oculta al navegador. No modificar backend/.env.

Fuente oficial de estilos/rutas/atribucion y consumo: https://carto.com/basemaps/ y https://carto.com/basemaps/apikey/; condiciones https://carto.com/legal/basemap-terms/. Solicitudes de mosaicos no equivalen a inicializaciones del contador actual; mover/zoom/cambiar fondo puede consumir mas mosaicos. Sin medicion de velocidad ni uso facturado. Validacion humana Pendiente: configurar clave, comparar Quito en tres fondos, atribucion, errores, telefono y controles inferiores; uso real de CARTO No verificado. Sin V aprobada ni puntos; HU-11 en Pruebas. Sin commit/push/PR, sin nuevos archivos evidence. Siguiente paso: Sebas configura variable local y revisa selector en ficha.


### 2026-11-18 - Codex con Sebas - retirar prueba CARTO y diagnostico de consistencia

Ultima actualizacion: 2026-11-18. Rama feat/URB-14-HU-11-ficha-detalle. Sebas solicita mantener solo Leaflet y evitar consumo CARTO. Se retira lectura de clave, selector desarrollo, URLs/atribucion CARTO, helper y prueba especifica; queda Leaflet + mosaicos OSM, zoom inferior derecho y aviso generico de error. Archivos de entorno intactos y clave ya no referenciada por codigo del mapa. Esta version no solicita CARTO; otras pestanas/despliegues anteriores deben recargarse/reemplazarse. No prometer ausencia de condiciones/capacidad limitada del servicio OSM.

Diagnostico pendiente de nuevo alcance: catalogo py-6 (24px), panel/oportunidades/disponibilidad/agenda py-10 (40px), enlaces Volver al panel agregan altura. Se propone componente PageLayout + guia de vistas, ajustar paginas y retirar enlaces redundantes de vistas principales tras confirmar alcance. Sesion access en sessionStorage y enlaces target blank con noopener no comparten acceso; cookie refresh HttpOnly existe pero frontend no restaura al iniciar pesta?a nueva. No se desactiva autenticacion ni se comparte token con localStorage. Pregunta a Sebas pendiente: molestia en desarrollo se refiere a perdida de sesion o mensaje Browser Use. No cambio de sesiones, plantillas ni margenes en esta etapa.

Resultados: linea base 49/49 frontend; tras retirar caso exclusivo CARTO quedan 48/48, tsc y eslint exit 0 (aviso previo SiteNav), build exit 0 16/16 paginas, sin mostrar valores .env. Backend sin cambios, suite no repetida; referencia previa sqlite 406 OK/check sin cambios. Validacion humana Pendiente, HU-11 en Pruebas, PostgreSQL No ejecutado DT-68. Sin commit/push/PR ni evidencia auxiliar. Siguiente paso: confirmar alcance de plantilla/espacios y aclarar problema de desarrollo.


### Fix HU-10/URB-16: navegacion de tarjetas durante desarrollo - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas aclara que la molestia es acumular pestanas al probar; solicita mantener nueva pestana al publicar sin depender de recordar un cambio. PropertyCard.tsx usa NODE_ENV production: solo entonces target blank, rel noopener noreferrer y anuncio accesible de nueva pestana. npm run dev y test navegan misma pestana; npm run build/npm start y despliegues produccion abren nueva. Aplica a catalogo y similares porque reutilizan tarjeta. Sin flag extra, credenciales ni bypass de autenticacion. CTRL/cmd+clic del navegador sigue disponible.

Sesion: navegar en misma pestana conserva sessionStorage en desarrollo, pero NO implementa restauracion en pestanas nuevas de produccion. Cookie refresh existe, bootstrap de sesion pendiente de alcance separado; no prometer solucion ni cambiar seguridad/localStorage. No se modifica Browser Use (aclarado que no era la molestia). Ajustes de PageLayout/espacios y enlaces principales siguen pendientes del ok de alcance visual anterior. Sin backend/BD/migraciones/dependencias nuevos. HU-11 sigue en Pruebas; GUI y prueba humana de admin Pendiente.

Resultado: frontend48/48, tipos/lint/build exit0, aviso previo SiteNav. Lectura HTML local /properties: 7 enlaces de tarjeta, 0 target blank y 0 anuncios de pesta?a nueva. Eso verifica atributos servidos, no validacion humana ni restauracion real de sesion. Sin commit/push/PR ni archivos evidence. Siguiente paso: Sebas prueba misma pestana y confirma alcance de plantilla visual.


### Fixes visuales: plantilla comun de paginas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Alcance visual confirmado por Sebas: nuevo `frontend/components/PageLayout.tsx` (PageLayout y PageHeader) y `docs/handoff/PLANTILLA_VISTA.md`; adopcion en `frontend/app/properties/page.tsx`, `frontend/app/dashboard/page.tsx`, `frontend/app/dashboard/opportunities/page.tsx`, `frontend/app/dashboard/availability/page.tsx`, `frontend/app/dashboard/agenda/page.tsx`. Archivo dashboard compartido avisado antes. Separacion principal py-6=24px con configuracion actual, gutters px-4/sm:px-6/lg:px-8, ancho conservado catalogo1600/standard6xl/narrow5xl. Antetitulo/titulo/descripcion y acciones responsivas uniformes. PageHeader mb-6; carga de panel/disponibilidad/agenda tambien usa contenedor comun. SiteNav raiz intacto, sin duplicarlo.

Se retira Volver al panel de listas principales oportunidades/disponibilidad/agenda, conservando navegacion superior. Sin retirar regresos contextuales de detalles/formularios fuera de alcance. Sin cambios de autenticacion, pesta?as, backend, DB, migraciones, reglas de negocio, dependencias ni proveedor de mapas. Sesion entre pesta?as nuevas de produccion sigue pendiente, misma pesta?a en desarrollo ya implementada antes. No se agrega template a login, ficha o estadisticas porque no forman parte de esta adopcion.

Trazabilidad: ajuste catalogo fix HU-10/URB-16; panel plantilla compartida transversal; oportunidades fix HU-34/URB-34; disponibilidad fix HU-22/URB-19; agenda fix HU-24/URB-27. No son nuevos criterios HU-11 ni se cambian estados de otras HU. Sin IDs nuevos. Guia documenta ejemplo de nueva vista, anchos, espaciado, acciones, carga, limites y que autorizacion sigue en API. Seguridad sin cambio de riesgos.

Comprobaciones: linea base y final frontend48/48, tsc/ESLint/build exit0 (aviso previo SiteNav), build16/16. No se crean pruebas que solo repliquen clases visuales. Sin backend nuevo: referencia anterior sqlite406 OK/check sin cambios, no repetidos. PostgreSQL No ejecutado DT-68. Validacion humana Pendiente: comparar los cinco antetitulos a24px bajo la misma navegacion en escritorio/movil, acciones sin overflow, pantallas de carga, ausencia de enlaces redundantes y funcionalidad de filtros/formularios/agenda. No hay captura nueva ni V aprobada. HU-11 sigue en Pruebas sin puntos adicionales; sin commit/push/PR. Siguiente paso: Sebas revisa las cinco vistas y la guia.


### Correccion de ancho agenda/disponibilidad - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas reporta diferencia de ancho tras plantilla. Causa confirmada: availability y agenda usaban width narrow=max-w-5xl, a diferencia de panel/oportunidades standard=max-w-6xl. Se corrigen ambos estados carga/contenido a standard en las dos paginas; PLANTILLA_VISTA.md actualiza standard para cuatro vistas internas y reserva narrow para futuros casos justificados. Correccion sustituye indicacion anterior de conservar5xl en esas dos vistas; historial previo conservado. Fix HU-22/URB-19 y HU-24/URB-27, sin logica/auth/backend/BD/dependencias nuevos. Frontend48/48, tsc/lint/build exit0, aviso previo SiteNav. Validacion visual humana Pendiente; HU-11 sigue en Pruebas. Sin commit/push/PR ni capturas nuevas; siguiente paso comparar anchos en escritorio y movil.


### Respaldo de trabajo para retomar - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama `feat/URB-14-HU-11-ficha-detalle`. Sebas autoriza expresamente commits y push para conservar avance en GitHub y retomar en dos dias (2026-11-20); NO solicita abrir PR ni integrar develop. Ajuste final pedido: ficha reduce direccion de text-lg/mt-2 a text-base/mt-1, espacio hasta precio y cuadro de mt-6 a mt-4, titulo Caracteristicas principales centrado. Implementado en `frontend/app/properties/[id]/page.tsx`; revision visual humana Pendiente.

Estado de continuidad: 16 commits de codigo por capa guardados desde b75e227 hasta 3d5552a; contratos serializer+Property juntos conforme GPS y archivos compartidos con commits dedicados. Documentacion se guarda despues de registrar resultados. git fetch origin ejecutado; origin/develop sigue 6e0caca, misma base (comparacion previa HEAD...origin/develop 0/0), sin cambios que integrar. No se abre PR ni se declara Apto para PR; auditoria obligatoria en chat nuevo sigue pendiente antes del futuro PR. Esta subida es respaldo de trabajo, HU-11 sigue en Pruebas y validaciones humanas Pendiente.

Comprobacion final nueva: con PIPENV_DONT_LOAD_ENV=1, DB_ENGINE=sqlite, EMAIL_PROVIDER=console, MEDIA_PROVIDER=local, suite completa incluyendo telemetry 406 OK en 164.451s, SUITE_EXIT=0; makemigrations --check --dry-run No changes detected, MIGRATIONS_EXIT=0. Frontend48/48, tsc/ESLint/build exit0 y aviso previo SiteNav; build16/16. Sin PostgreSQL (No ejecutado DT-68, Nivel1), sin capturas nuevas. No se versionan archivos .env, DB, media/private_media o evidence; fotos antiguas ya rastreadas en develop no cambiaron y no se incluyeron en estos commits.

Al retomar: abrir esta rama y leer esta nota primero; comprobar git status y referencias remotas. Base local habitual backend/db.sqlite3 conserva siete propiedades y tres usuarios; no se sube, ni se suben sus fotos/documentos locales. Otras maquinas deben configurar su propio entorno, aplicar migraciones solo contra BD local comprobada y recrear datos demo si corresponde. Migraciones nuevas: users.0010 y telemetry.0001; no editar aplicadas ni migrar Supabase desde rama. CARTO retirado, clave local sin uso; mapa Leaflet/OSM. Desarrollo navega fichas en misma pestana y produccion en nueva.

Pendientes para continuar: recuperacion de sesion al iniciar nueva pestana en produccion (sin bypass ni localStorage), validacion humana movil/desktop y envios de formularios, criterios Anexo2 POR CONFIRMAR, auditoria de solo lectura antes de PR y documentar cualquier hallazgo. No mapa de catalogo ni medicion de facturacion oficial implementados. Plantilla visual PageLayout y guia PLANTILLA_VISTA disponibles; panel/oportunidades/disponibilidad/agenda usan standard y24px arriba. Estadisticas en Panel > Estadisticas, solo admin. Explicacion de backend/frontend y fixes por HU permanece en notas anteriores/GPS. Push se confirma por hash remoto al terminar, no se presume exito en esta nota.


### HU-11: distinguir tarjetas de caracteristicas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Tras respaldo remoto cebd44f, Sebas solicita distinguir cuadritos de area/banos/etc. Ficha [id]/page.tsx: fondo general slate-100 en vez de slate-50; tarjetas blancas con borde slate-200/70 y shadow-sm, titulo centrado conservado. Solo presentacion, sin reglas/backend/BD/dependencias nuevos. Frontend48/48, tsc/lint/build exit0, aviso previo SiteNav. Revision visual humana Pendiente; HU-11 en Pruebas. Cambio local sin commit ni push nuevos; no se presume que el respaldo remoto ya lo incluye. Sin capturas nuevas. Siguiente paso: Sebas revisa contraste y autoriza guardar este ajuste si corresponde.


### Buscador inicial y catalogo por operacion - 2026-11-18

Ultima actualizacion: 2026-11-18. EP-3, fix/ampliacion HU-10/URB-16, portada de entrada y tarjetas compartidas con similares HU-11. Sebas aprueba operacion unica por busqueda y venta por defecto al entrar directo; tipo opcional. Implementado en frontend, no nuevos criterios ni puntos sumados; validacion humana Pendiente. Backend/API permiten aun filtros opcionales para consumidores existentes; la regla de entrada es de la UI publica. Pruebas51/51 y build16/16, sin commit/push nuevos.


### Ajuste HU-10: nombres fijos y operacion eliminable - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas solicita retirar CTA Acceso Portal Asesores de portada, mantener nombre de filtros aunque se seleccione opcion, evitar repeticion Venta o alquiler y permitir limpiar operacion. Tras preguntar sobre limpieza, Sebas aclara que quiere nombre fijo y sin opcion por defecto; se comunica interpretacion aplicada: catalogo directo sin operacion muestra ventas y alquileres, eleccion desde portada se conserva. Esto sustituye el anterior default venta/no mezclar en UI; API no cambia. Boton fijo propuesto Comprar o alquilar y Tipo de inmueble; azul solo con filtro aplicado, opciones elegidas en chips eliminables. Limpiar filtros elimina operacion y conserva orden; quitar chip de operacion limpia tambien precios para no arrastrar rangos de otra modalidad. Repetir opcion de operacion permite desmarcarla. Panel desktop tiene un solo titulo; movil tiene leyenda dentro de filtros. HomeSearch conserva sus radios de entrada Venta/Alquiler y no pierde la eleccion al buscar. CTA asesores eliminado solo de portada, navegacion raiz intacta.

Archivos: app/page.tsx, app/properties/page.tsx, components/CatalogFilters.tsx, lib/catalogFilters.ts y test. No nuevo backend, modelo, dependencia, datos ni claves. Pruebas51/51, tsc/lint/build exit0. Prueba Edge aislada por stdin: desktop1440x1000, portada sin CTA duplicado, catalogo7 sin operacion, venta4 y chip elimina operacion/precio a7, alquiler3 y tipoCasa1 con nombres invariables, titulo panel una vez, limpiar restaura7. Movil375x812 elimina chip Alquiler a7 y sin overflow. No formularios contacto/visita ni archivos evidence, navegador cerrado. Validacion humana Pendiente sobre etiqueta Comprar o alquilar y revision visual; observacion automatizada no aprueba V. Fix/ampliacion HU-10/URB-16, HU-11 permanece en Pruebas sin puntos. Sin commit/push/PR. Cambios previos de ficha y tarjetas conservados. Siguiente paso: Sebas revisa nombres y confirma UX.


### Busqueda opcional y filtros compatibles - 2026-11-19

Ultima actualizacion: 2026-11-19. EP-3/HU-10/URB-16: busqueda inicial opcional Comprar/Alquilar, limpieza por grupo y compatibilidad de terreno implementadas en frontend sobre API existente. Aprobacion de alcance por Sebas; no equivale a validacion humana ni nuevos puntos. Semantica de borrador/confirmacion verificada automaticamente, revisiones visuales y telefono fisico Pendiente. Sin backend/BD/dependencias nuevas ni commit/push.


### Fix HU-10: resaltado de grupos aplicados - 2026-11-19

Ultima actualizacion: 2026-11-19. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Reporte de Sebas confirmado: CatalogFilters solo resaltaba tipo/operacion. Ahora usa panelKeys para precio, habitaciones/banos, tipo y mas filtros; grupo azul si tiene algun campo aplicado, no por borrador sin confirmar. Boton movil Filtros tambien azul cuando hay filtros activos. Precio0 cuenta como filtro; desmarcar precio deja otros grupos azules. Solo CatalogFilters.tsx y docs, sin backend/BD/dependencias nuevos. npm test54/54, tsc/lint/build exit0; lectura HTTP+HTMLParser de3URLs verifica estados precio/rooms/more [false,false,false], [true,true,true], [false,true,true]. Validacion visual humana Pendiente. HU-11 en Pruebas, sin nuevos commits/push ni evidence. Siguiente paso: Sebas revisa resaltado al aplicar/quitar filtros.


### Contacto: WhatsApp y correo opcional sin novedades - 2026-11-19

Ultima actualizacion: 2026-11-19. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas reporta WhatsApp ausente, pide ayuda celular solo ante error y retirar casilla de novedades; posteriormente pregunta finalidad del correo segun contexto maestro. RF-03 lineas72-73 contempla correo opcional y opt-in novedades, no obliga correo para interes. HU-20/URB-24 confirma visitas en flujo distinto. Lectura de servicios confirma register_web_interest no envia email; correo se muestra al asesor en oportunidades/[id]/page.tsx:239. Se propone mantener correo opcional como canal para consulta, no se implementa confirmacion automatica ni campana, pendiente decision de alcance futura. Retirar casilla es solicitud explicita de Sebas; no se reescribe RF-03 ni DS-50 historicos.

Diagnostico WhatsApp comprobado sin mostrar numeros: GET de las7propiedades200 y whatsapp_phone ausente; SQLite modo solo lectura confirma asesores activos sin celular registrado en las7asignaciones. No es problema del enlace: falta dato de asesor. No se inventa numero ni se modifica usuario; configurar desde Administrar usuarios > editar asesor > Telefono. WhatsAppContactButton.tsx mantiene reglas de backend, muestra estado de carga/no disponible/error en lugar de desaparecer sin explicacion, Reintentar ante fallo; numero valido produce wa.me existente. Ningun numero real leido en salida ni clave expuesta.

InterestForm.tsx y VisitRequestForm.tsx retiran ayuda permanente de celular, agregan validacion contactPhoneError al salir del campo/enviar y mensaje accesible solo ante error. Helper acepta formatos DS-28 (local09 o +5939, separadores permitidos). InterestForm retira casilla novedades/validacion asociada y envia email_opt_in=false; correo sigue opcional, LOPDP obligatorio. No implica alta publicitaria ni modifica consentimientos previos de contactos existentes: DS-28 conserva datos de contacto reutilizado. Sin backend, migraciones o dependencias nuevas. Fix HU-15/URB-21, HU-16/URB-20 y presentacion celular HU-19/URB-23.

Pruebas:55/55 frontend, tipos/lint/build exit0, build16/16. Helper nuevo cubre formatos validos, faltante, corto/largo y extranjero. Navegador real datos demo: aviso no disponible, una sola casilla LOPDP, ayuda no aparece inicialmente, teclado real invalido+blur muestra error y corregir lo retira. Primera prueba con eventos sinteticos fallo; repetida con Input de CDP verifico validacion. Pruebas mock iniciales de reintento fallaron por asumir una sola consulta al montar: StrictMode hace dos y el mock daba exito en la segunda. Mock corregido para mantener fallo hasta Reintentar -> WHATSAPP_RETRY_OK,3GET simulados, enlace visible con numero sintetico, nunca abierto. No contactos/visitas enviados, correos, cambios en usuarios ni archivos evidence; navegadores cerrados. Revision visual/telefono humano Pendiente, HU-11 en Pruebas, sin aprobacion V, commit/push/PR. Siguiente paso: Sebas registra celular de trabajo en asesor y decide si quiere confirmacion transaccional como funcion nueva. Suite backend no repetida; PostgreSQL No ejecutado DT-68.
