# Urbanex — Progreso

| Campo | Valor |
|---|---|
| Última actualización fix HU-44/HU-46 · integración de `develop` (PR #35) | 2026-12-23 · rama `fix/URB-02-04-HU-44-46-correos` (PR #28): `origin/develop` (`801e679`, PR #35) integrado sin conflictos de código; conflictos en los 8 documentos resueltos conservando ambas partes; suite backend 715 OK en SQLite (`319.650s`), `makemigrations --check --dry-run` sin cambios; PostgreSQL No ejecutado (`DT-68`) |
| Última actualización lote 10 · auditoría §11 (Apto) | 2026-12-22 · Pablo (con Claude Code) · misma rama: la auditoría sobre `3fb811e` dio **Apto para PR**; corregidos los menores (tabla índice de Estado de procesos, referencia de V-148, línea en blanco en `reminders.py`); DT-241 registrado sin corregir |
| Última actualización lote 10 · revalidación de V-148 | 2026-12-22 · Pablo (con Claude Code) · misma rama: V-148 **Aprobado en la revalidación** (Pablo, ~23:22): el correo saluda "Hola:" sin nombre y un correo de aviso guardado no se reemplaza. Ronda 14 de nuevo 4 de 4 Aprobado; sin push |
| Última actualización lote 10 · auditoría §11 | 2026-12-22 · Pablo (con Claude Code) · misma rama: correcciones B1 y B2 (`f605da2`, DT-237 y DT-238); auditoría con la suite en 701 de 701 OK; **V-148 en ~~Revalidación Pendiente~~** (Aprobado después, 2026-12-22, ~23:22), con base nueva y pasos; DT-239 y DT-240 registrados sin corregir; sin push |
| Última actualización lote 10 · Ronda 14 | 2026-12-22 · Pablo (con Claude Code) · misma rama: **Ronda 14 completa, 4 de 4 Aprobado**, hecha por Pablo sobre la base de la Ronda 13; nota en DT-156 que absorbe V-108 (c) (decisión de Pablo). HU-32, HU-13 y HU-14 siguen en **Pruebas** hasta la auditoría §11 |
| Última actualización lote 10 · Ronda 13 | 2026-12-22 · Pablo (con Claude Code) · misma rama: **Ronda 13 completa, 7 de 7 Aprobado** (V-144 con observación, ya registrada en DT-156 y V-108 (c)), hecha por Pablo con la base del worktree rehecha ese día; HU-32 sigue en **Pruebas** hasta la Ronda 14 y la auditoría §11 |
| Última actualización lote 10, ampliación | 2026-12-21 · Pablo (con Claude Code) · misma rama `feat/URB-36-HU-32-recordatorios-lote10`, con `develop` `d94fd49` integrado (`0177b01`): HU-13 (URB-17) y HU-14 (URB-18) implementadas (DS-59), en **Pruebas**; **Ronda 14** (V-146 a V-149) redactada en Pendiente; guía de la Ronda 13 con fechas relativas al día de la ronda; DT-232 a DT-236; suite completa 697 OK; commits por capa, sin push |
| Última actualización fix HU-44/HU-46 · auditoría §11 PR #28 | 2026-12-17 · rama `fix/URB-02-04-HU-44-46-correos` (PR #28): correcciones de auditoría §11 (#1–#5) y re-auditoría §11 sobre `12f2b99` (**Apto para merge**): `html-activacion.png` actualizada a **Aprobado** por Sebas (`2026-12-16 22:03`), filas `2026-12-16` en `docs/handoff/`, aclaración de activación en consola en Seguridad, y 3 pruebas nuevas (`626 OK` en SQLite, `makemigrations --check` sin cambios; PostgreSQL No ejecutado `DT-68`) |
| Última actualización fix HU-44/HU-46 · integración de `develop` (PR #30) | 2026-12-16 · rama `fix/URB-02-04-HU-44-46-correos` (PR #28): `origin/develop` (`d94fd49`, PR #30) integrado; `serializers.py` y `backend/.env.example` fusionados sin conflicto; conflictos en `tests.py` y documentación resueltos conservando ambas partes; suite backend 623 OK en SQLite, `makemigrations --check --dry-run` sin cambios |
| Última actualización lote 10 | 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (desde `develop` `7e2d185`): HU-32 implementada (DS-58) con D-06 resuelto en parte (comando manual, DT-230); **Ronda 13** (V-139 a V-145) redactada en Pendiente; DT-195 a DT-197, DT-230 y DT-231; C-14 para Marco; pruebas por app (sin la suite completa ni el build, por indicación de Pablo); commits por capa, sin push |
| Última actualización lote 9 · auditoría §11 | 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9`: auditoría §11 del PR #34 sobre `ea47cd6` (**Apto para PR**); sus 5 hallazgos atendidos sin cambiar el código: **DT-194** (P3, Potencial, sin corregir), 4 pruebas nuevas (suite 581 OK en SQLite) y notas en DS-57; PostgreSQL No ejecutado (Nivel 1, DT-68) |
| Última actualización lote 9 · Ronda 12 | 2026-12-16 · Pablo (transcrito por Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9`: **Ronda 12 completa**, 6 de 6 **Aprobado** por Pablo (V-133 a V-138, 2026-12-15, 23:26–23:55; V-137 con nota); **DT-164** (venta) y **DT-172** **Resuelto**; nuevos **DT-191** a **DT-193** (P3, sin corregir); Nivel 1 (PostgreSQL No ejecutado, DT-68; sin video); push y PR en borrador hacia `develop` por orden de Pablo |
| Última actualización fix HU-44/HU-46 · integración de `develop` | 2026-12-15 · rama `fix/URB-02-04-HU-44-46-correos` (PR #28): `origin/develop` (`ba1edaa`) integrado, conflictos en `backend/apps/users/tests.py` y documentación resueltos conservando ambas partes; suite backend 542 OK en SQLite, `makemigrations --check --dry-run` sin cambios |
| Última actualización lote 9 | 2026-12-14 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9` (desde `develop` `985184b`, con `ba1edaa` integrado en `28744f7`): HU-37 y HU-39 implementadas (DS-57); DT-164 y DT-172 Resuelto en código; **Ronda 12** (V-133 a V-138) redactada en Pendiente; DT-189 y DT-190; commits por capa, sin push |
| Última actualización · auditoría §11 del PR #32 | 2026-12-13 · Pablo (con Claude Code) · misma rama (PR #32, pasado a listo por Pablo a las 16:44, antes de la auditoría): auditoría §11 **Apto con correcciones**, corregidas solo en documentos: Pablo avisó a Sebas el 13-dic a las 23:30 por WhatsApp; respaldo de la base fuera del repo; capturas de V-123 a V-129 descritas (20:20–20:27, después de cada validación); V-132 a las ~21:00–21:05; errata |
| Última actualización · repetición de V-131 | 2026-12-13 (22:25) · Pablo (transcrito por Claude Code) · misma rama (PR #32): V-131 **repetida** con #47, sin ningún avalúo: **Aprobado** (4 capturas); la fila anterior queda como historial. Rutas de las capturas agregadas en V-123 a V-129 |
| Última actualización · ronda del motor 10 de 10 | 2026-12-13 · Pablo (transcrito por Claude Code) · misma rama (PR #32): ronda V-123 a V-132 **completa**, 10 de 10 **Aprobado** por Pablo (V-131 con observación); observaciones de la base y de las capturas en V-130 y V-131; nueva **DT-199**; clave de Jira de HU-53 corregida a **URB-13** (nota en DS-56) |
| Última actualización lote 8 · auditoría §11 del PR #31 | 2026-12-13 · Pablo (con Claude Code) · auditoría §11 sobre `160337a` (2026-12-12): **Apto con correcciones**, corregidas solo en documentos: claves de Jira (URB-44 a URB-47), Ronda 11 sin capturas guardadas (Nivel 1), rango DT de Sebas pendiente de su ok, DT-188; HU-40 a HU-43 siguen en Pruebas hasta el merge |
| Última actualización · publicación sin avalúo obligatorio (DS-56) | 2026-12-11 · Pablo (con Claude Code) · misma rama (PR #32, en borrador): por la respuesta de la empresa (2026-12-10), publicar ya no exige avalúo aprobado: alerta no bloqueante; θ v1 sin cambios de valores (solo fuentes y estados, C-13); base de demo recreada sin cambio de ids; V-131 y V-132 Pendiente; backend 479 OK y `npm test` 54 OK |
| Última actualización lote 8 · Ronda 11 completa | 2026-12-11 · Pablo (transcrito por Claude Code) · Ronda 11 completa: **10 de 10 Aprobado** (V-117 a V-122 el 2026-12-11; con observaciones en V-113, V-114, V-115, V-117, V-119, V-121 y V-122); DT-178 a DT-187 (sin corregir) y notas en DT-164 y DT-172; HU-40 a HU-43 siguen en Pruebas; arriendo No verificado hasta el PR #30 |
| Última actualización · motor de avalúos C-02 y DT-80 | 2026-12-08 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80` (desde `develop` `a13e8ab`): DS-55 implementada (1-2 comparables con confianza media y rango; 0, manual; DT-80 comparables legibles; DT-176 textos sin códigos); validación **V-123 a V-130** redactada en Pendiente, pensada para el tutor (2026-12-09); commits locales, sin push |
| Última actualización lote 7 · auditoría §11 del PR #29 | 2026-12-02 · Pablo (con Claude Code) · auditoría §11 sobre `4ea794e`: **Apto con correcciones**; correcciones 1 a 4 y 6 aplicadas (`a3e15dd` código, adenda de DS-53), la 5 queda para la suite de PostgreSQL (DT-68); comentario de la auditoría publicado en el PR #29 por orden de Pablo; HU-35 y HU-36 siguen en Pruebas hasta el merge |
| Última actualización lote 8 · Ronda 11 parcial | 2026-12-08 · Pablo (transcrito por Claude Code) · Ronda 11: 4 de 10 (V-113, V-114 y V-115 **Aprobado** con observación; V-116 **Aprobado**); quedan V-117 a V-122; DT-177 (sin corregir); pasos de la guía corregidos en V-115, V-119 y V-120 |
| Última actualización lote 8 | 2026-12-07 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8` (desde `develop` `a13e8ab`): HU-40 a HU-43 implementadas (DS-54, C-12); **Ronda 11** (V-113 a V-122) redactada en Pendiente; commits por capa; DT-170 a DT-173 (bloque nuevo aprobado por Pablo); push y PR en borrador por orden de Pablo (2026-12-13: Ronda 11 completa, 10 de 10; auditoría §11 Apto con correcciones, corregida en este commit) |
| Última actualización lote 7 · Ronda 10 completa | 2026-12-02 · Pablo (transcrito por Claude Code) · Ronda 10 cerrada: V-104 a V-112 **Aprobado** por Pablo (V-107 al repetir tras `51db8d2`; V-108 con observación en (c), registrada sin ID); DT-158 y DT-163 validados; HU-35 y HU-36 siguen en Pruebas hasta la auditoría §11 y el merge del PR #29 |
| Última actualización lote 7 · Ronda 10 parcial | 2026-12-02 · Pablo (transcrito por Claude Code) · Ronda 10 del 2026-12-01: 7 de 9 (V-104, V-105, V-106, V-110, V-111 y V-112 **Aprobado**; V-107 **Fallido**, corregido en `51db8d2` y por repetir; V-108 y V-109 Pendiente); DT-169 (observaciones de interfaz; el rango DT de Pablo queda agotado); notas en DT-167 y DT-168; PR en borrador hacia `develop` por orden de Pablo |
| Última actualización lote 7 | 2026-11-28 · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7` (desde `develop` `0b846fa`): HU-35 y HU-36 implementadas, DT-163 y DT-158 resueltos en código (DS-53); **Ronda 10** (V-104 a V-112, incluida la repetición de V-91 a V-93) redactada en Pendiente; commits por capa y push de la rama por orden de Pablo (2026-11-28) |
| Última actualización lotes 5 y 6 · Ronda 9 | 2026-11-25 · Pablo (transcrito por Claude Code) · Ronda 9 cerrada: V-96 a V-103 **Aprobado** por Pablo; observaciones e ideas de la ronda (sin IDs); HU-33, HU-31, HU-21 y HU-23 siguen en Pruebas hasta la auditoría §11 y el merge del PR #26 |
| Última actualización fix HU-44/HU-46 · nombre e integración | 2026-11-16 · fix/URB-02-04-HU-44-46-correos por decisión de Sebas; develop 6e0caca incluido sin cambios; cierre documental previo a auditoría |
| Última actualización HU-46 · commits del fix | 2026-11-16 · Sebas informó funcionamiento y autorizó commits; código guardado por grupos, 383 pruebas previas OK; sin push |
| Última actualización HU-46 · correos HTML | 2026-11-16 · Plantilla compartida de Urbanex para activación/recuperación, alternativa de texto y enlaces originales; prueba humana de HTML Pendiente |
| Última actualización HU-46 · enlace legible en consola | 2026-11-16 · Fix acotado al correo de recuperación; URL íntegra en consola, Resend conservado y regresiones de enlaces/JWT; comprobación humana Pendiente |
| Última actualización lotes 5 y 6 | 2026-11-13 · Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6`: HU-33, HU-31, HU-21 y HU-23 implementadas (DS-52); **Ronda 9** (V-96 a V-103) redactada en Pendiente; DT-158; suite 374 OK en SQLite; nota de cierre. Commits por HU con orden de Pablo: `744f062` (HU-33), `8cc4bd4` (HU-31), `eafc49d` (HU-21), `5b6a451` (HU-23) |
| Última actualización HU-10 · correcciones PR #27 | 2026-11-13 · Decisión de Pablo: Anexo 2 POR CONFIRMAR; DT-121..123; HU-10 en Pruebas sin sumar puntos; correcciones solo documentales sobre 43b1e18 |
| Última actualización HU-10 · cierre documental para push | 2026-11-13 · Nueve horas humanas y evidencia comprobadas; aclaración idéntica en ambos documentos; push autorizado por Sebas, sin apertura de PR |
| Última actualización HU-10 · aclaraciones de auditoría | 2026-11-13 · Horas corregidas por Sebas, referencia de aceptación unificada y prueba Reservado diferida a HU-35 por decisión de Sebas |
| Última actualización HU-10 · integración comprobada | 2026-11-13 · develop c420e56 integrado; SQLite 372 OK, frontend 41/41 y check sin cambios; DT-92 Resuelto; sin push |
| Última actualización HU-10 · integración de develop | 2026-11-13 · Integración de c420e56, conflictos documentales conservados y pruebas de HU-09 adaptadas a results; suite integrada en ejecución |
| Última actualización HU-10 · preparación de integración | 2026-11-13 · DT-92 corregido con storage callable y migración de estado; commits e integración autorizados por Sebas |
| Última actualización HU-10 · distribución | 2026-11-13 · Filtrar, grupos uniformes y orden junto al conteo; V-46 humana Pendiente |
| Última actualización HU-10 · orden y simplificación | 2026-11-13 · Orden global por precio/recientes, importes junto al slider y filtros numéricos sin opción vacía visible; V-46 Pendiente |
| Última actualización HU-10 · preferencias | 2026-11-12 · Sin preferencia en habitaciones/baños/parqueaderos; parqueaderos 0/1/2 exactos y 3+; V-46 Pendiente |
| Última actualización HU-10 · slider e histograma | 2026-11-12 · Una pista con dos controles, saltos de 100 USD, distribución real y parqueaderos; sin modelos/migraciones nuevos; V-46 Pendiente |
| Última actualización HU-10 · barra superior | 2026-11-11 · Rediseño aprobado por Sebas: paneles superiores, tarjetas compactas y comprobación automática Edge; V-46 humana Pendiente |
| Última actualización HU-10 · usabilidad | 2026-11-11 · Filtros laterales en escritorio y desplegables en móvil; datos de paginación; disponibilidad local reparada; V-46 Pendiente |
| Última actualización HU-10 | 2026-11-11 · URB-16: filtros en servidor, paginación de 20 y pantalla P-02; V-46 Pendiente |
| Última actualización · HU-09 integración de develop | 2026-11-13 · Pablo (con Claude Code) · rama `feat/URB-09-HU-09-actualizar-propiedad` (PR #24): `origin/develop` `78b5187` integrado en `d7318db` (conflictos solo documentales, ambas partes conservadas); 342 pruebas OK en SQLite; DT-159 (`.pyc` versionados); nota aditiva de HU-09 en Estado de procesos; nota de cierre |
| Última actualización · ajustes tras la auditoría del PR #25 | 2026-11-13 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo`: HU-46 con DS-35 (EP-1 2/3 HU · 5/8 pts), precisión de DT-157 (1) y fechas de V-86 a V-90 en las filas resumen; nota de cierre |
| Última actualización · estados tras los merges | 2026-11-12 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo`: DT-157 y DS-51; HU-12, HU-15, HU-16, HU-29, HU-30, HU-45 y HU-46 en **Listo**; nota de V-63 (No aplicable hasta el despliegue) y nota de cierre |
| Última actualización lote 4 · Ronda 8 | 2026-11-12 · Pablo (transcrito por Claude Code) · Ronda 8 cerrada: V-86 a V-95 **Aprobado** por Pablo; HU-15, HU-16, HU-29 y HU-30 siguen en Pruebas hasta la auditoría y el merge del PR #22 |
| Última actualización lote 4 · fusión de develop | 2026-11-11 · Pablo (con Claude Code) · fusión de `origin/develop` `5ed0e3b` (PR #21) en la rama del lote 4; 332 pruebas OK en SQLite (Estándares §4); HU-19, HU-20 y HU-25 en Listo |
| Última actualización lote 3 · Ronda 7 | 2026-11-11 · Pablo (transcrito por Claude Code) · Ronda 7 cerrada: las 8 Aprobado por Pablo (V-78, V-80 y V-81 tras repetirlas, ~15:46–15:55); HU-19, HU-20 y HU-25 siguen en Pruebas hasta la auditoría y el merge del PR #21 |
| Última actualización lote 3 · integración de develop | 2026-11-11 · Pablo (con Claude Code) · fusión de `origin/develop` `97f0e0c` en la rama del lote 3; 277 pruebas OK en SQLite (Estándares §4) |
| Última actualización de preparación de push HU-09 | 2026-11-11 · comprobación de rama para publicación; push autorizado por Sebas; sin integración ni merge de ramas en este paso |
| Última actualización de commits HU-09 | 2026-11-11 · correcciones guardadas en commits por archivo; push e integración del develop remoto pendientes |
| Última actualización de corrección HU-09 | 2026-11-11 · privacidad del motivo de retiro y avance documental corregidos; 253 pruebas OK en SQLite; sin commit ni push de estas correcciones |
| Última actualización aditiva HU-09 | 2026-11-11 · `origin/develop` `47d09ed` integrado en `048341a`; V-45 aprobada; 251/251 pruebas OK en SQLite; auditoría pendiente |
| Última actualización HU-46 · precisión JWT | 2026-11-09 · Corrección posterior a auditoría PR #20; resultados técnicos en Estándares §4 |
| Última actualización HU-46 · desbloqueo | 2026-11-09 · Decisión de Sebas implementada; 241 pruebas backend OK; visual nuevo Pendiente |
| Última actualización de integración HU-46 | 2026-11-09 · Revisión aislada: 238 pruebas backend y 17 frontend; registro humano V-44 conservado; fusión pendiente de commit |
| Última actualización aditiva HU-46 | 2026-11-06 · Implementación verificada en SQLite y frontend; validación humana V-44 Pendiente |
| Actualización HU-45 | 2026-11-04 · Rama avanzada a `origin/develop` (`043cfb5`, PR #15); se conservaron `PropertyOwnershipTests` y `AccountUnlockApiTests`. Según Sebas, V-43 cubrió bloqueo tras cinco intentos y desbloqueo por admin. Suite integrada: 159/159 OK en SQLite; migraciones detectan `documents/0002_alter_document_file.py` (DT-92), sin generarla ni aplicarla. |
| Última actualización aditiva | 2026-11-05 · Copilot con Sebas · corrección documental de la auditoría HU-45: DT-120, aclaraciones de Seguridad/USM y pendientes explícitos para el PR |
| Actualización HU-46 (2026-11-06) | Implementación en `feat/URB-04-HU-46-recuperar-contrasena`: recuperación I-02, refresh HttpOnly con CSRF e invalidación de JWT al cambiar contraseña; D-05 personalizado registrado según confirmación de Pablo transmitida por Sebas. V-44 Pendiente |
| Confirmación para PR #17 (2026-11-05) | Según Sebas, el cambio en `backend/apps/users/views.py` fue coordinado antes. Nota preparada para Pablo: DT-111 (`slug` de HU-12, pendiente y fuera de HU-45), DT-49 (usar `git commit -F` en PowerShell 5.1), DT-120 (notificación persistente fuera de HU-45), DT-92 (diferencia conocida; no se generó ni aplicó migración) y PostgreSQL **No ejecutado**. No se publicó la nota: el PR #17 apunta a `master`, en conflicto con `AGENTS.md` §5; requiere aclaración/corrección por Pablo. |
| Estado PR #17 (2026-11-06) | El PR ahora apunta a `develop`. DT-120 está registrado localmente en `b30e5c9`, pendiente de push. Sigue pendiente adjuntar al PR la captura solicitada de que una cuenta no administradora no puede desbloquear; la ruta referenciada por V-43 (`evidence/HU-45/V-43.png`) no existe en este checkout. |
| Última actualización | 2026-11-09 (noche) · Pablo (con Claude Code) · rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm` (lote 4, sobre el lote 3): HU-15, HU-16, HU-29 y HU-30 implementadas; **Ronda 8** (V-86 a V-95) redactada en Pendiente; DS-50, DT-154, DT-155, C-09, C-10 y nota de cierre. Antes: 2026-11-09 · Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21, borrador): lote 3 (HU-19, HU-20, HU-25) implementado; **Ronda 7** (V-78 a V-85) redactada en Pendiente; DS-39, DT-149 a DT-152 y nota de cierre. Antes: 2026-11-08 (noche, tarde) · Pablo (con Claude Code) · rama `docs/post-merge-pr15` (PR #18): nota de cierre del merge de `develop`, DS-35, DS-38, DT-148 y plan de reparto. Antes: 2026-11-08 · Pablo (con Claude) · rama `feat/URB-19-18-27-HU-22-HU-18-HU-24-visitas` (PR #19, borrador): validación visual del lote 2, **Ronda 6** (V-65 a V-77, todas Aprobadas), DS-37, DT-143 a DT-147 y nota de cierre. Antes: 2026-11-04 (noche) · Pablo (con Claude Code) · correcciones de la auditoría de solo lectura del PR #15 (No apto, solo por documentación): nota de cierre del merge al día (push ya hecho), V-26..V-32 del 2026-11-03 citadas en Estado y Avance, nueva sección **Traza de la rama** y nota de cierre. Antes: 2026-11-04 (después del merge) · Pablo (con Claude Code) · suite tras el merge (155 OK, `npm test` 9/9), conteo en el paso 6 del protocolo y nota de cierre. Antes: 2026-11-04 · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades`: merge de `origin/develop` (`5fb3910`, con los PR #14 y #16); se conservan las entradas de ambos lados. Antes (develop): 2026-11-03 (tarde) · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`: correcciones de la auditoría de solo lectura de HU-12 (rutas de las capturas de V-60 a V-62, DT-111, Seguridad §3.1), suite y nota de cierre. Antes: 2026-11-03 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`: merge de `origin/develop` (`40dd147`, sumando filas), BD del worktree reiniciada, V-64 (escape de metaetiquetas) aprobada por Pablo, Seguridad §3.1 y nota de cierre. Antes: 2026-11-03 · Pablo (con Claude Code) · rama `docs/user-story-mapping` (PR #13, borrador): merge de `origin/develop`, columna Código y anclas del USM, fila en el GPS §3 y nota de cierre. Antes: 2026-11-03 · Pablo (con Claude Code) · rama `feat/URB-02-HU-44-gestion-usuarios`: corrección de la documentación según la auditoría del PR #9 (filas de `develop` restauradas, DT-96 POR CONFIRMAR, DT-115 y DT-116). Antes: 2026-11-02 · Sebas · rama `feat/URB-02-HU-44-gestion-usuarios`: merge con `origin/develop`, documentación de HU-44 y validaciones técnicas; suite backend 116/116, build y TypeScript exit 0, ESLint exit 0 con 2 avisos; `makemigrations --check --dry-run` exit 1 por `documents/0002`. Antes: 2026-10-31 · Pablo · rama `docs/reglas-ia-y-deuda`: `AGENTS.md` (DS-25), correcciones de auditoría (FX-22, SEC-15) y nota de cierre de sesión · Rama HU-12: 2026-11-02 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`: V-60 a V-62 aprobadas por Pablo, V-63 Pendiente (DT-110), nuevo DT-112. Antes: 2026-11-01 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`: HU-12, metaetiquetas de la ficha (FX-24), validaciones V-60 a V-63 Pendientes, DT-110 y DT-111. Antes: 2026-10-31 · Pablo · rama `docs/reglas-ia-y-deuda`: `AGENTS.md` (DS-25), correcciones de auditoría (FX-22, SEC-15) y nota de cierre de sesión · Rama de oportunidades: 2026-11-03 (noche, 23:50) · Pablo (con Claude Code) · V-26 a V-32 repetidas con hora y captura (fila nueva en cada V), suite 155 OK y nota de cierre. Antes: 2026-11-03 (noche) · Pablo (con Claude Code) · correcciones de la auditoría de solo lectura: título de "Pendiente ahora" y Ronda 4 con un solo estado; DT-117/SEC-16. Antes: 2026-11-03 (tarde) · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (PR en borrador): merge de `origin/develop` (`46033df`, con los PR #9 y #13), DT-14 y DT-39 con C-08 confirmada, DT-105 comprobado, pruebas de DT-106 y DT-107 (FX-25), suite 155 OK y nota de cierre. · Rama `docs/post-merge-pr15`: 2026-11-06 · rama `docs/post-merge-pr15`: merge de `origin/develop` en la worktree correcta, conservando filas de ambos lados en `Project_Progress.md` y `URBANEX_USM_TRAZABILIDAD.md` y dejando sin tocar los cambios de código. Antes: 2026-11-05 · Copilot con Sebas · corrección documental de la auditoría HU-45: DT-120, aclaraciones de Seguridad/USM y pendientes explícitos para el PR. Antes: 2026-11-04 · Pablo (con Claude Code) · rama `docs/post-merge-pr15`: nota de cierre de sesión (HU-27 y HU-34 a Listo, DS-32; rango DT-140..169, DS-33; decisiones del diseño del lote 2). Antes: 2026-11-04 · Rama avanzada a `origin/develop` (`043cfb5`, PR #15); se conservaron `PropertyOwnershipTests` y `AccountUnlockApiTests`. Según Sebas, V-43 cubrió bloqueo tras cinco intentos y desbloqueo por admin. Suite integrada: 159/159 OK en SQLite; migraciones detectan `documents/0002_alter_document_file.py` (DT-92), sin generarla ni aplicarla. Antes: 2026-11-04 (noche) · Pablo (con Claude Code) · correcciones de la auditoría de solo lectura del PR #15 (No apto, solo por documentación): nota de cierre del merge al día, V-26..V-32 del 2026-11-03 citadas en Estado y Avance, nueva sección **Traza de la rama** y nota de cierre. Antes: 2026-11-04 (después del merge) · Pablo (con Claude Code) · suite tras el merge (155 OK, `npm test` 9/9), conteo en el paso 6 del protocolo y nota de cierre. Antes: 2026-11-03 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`: merge de `origin/develop` (`40dd147`, sumando filas), BD del worktree reiniciada, V-64 (escape de metaetiquetas) aprobada por Pablo, Seguridad §3.1 y nota de cierre. |

---

## ⚠️ DIRECTIVA DE CONTINUIDAD (GPS) — Regla estricta y obligatoria

> Resumen; la fuente de reglas es [`AGENTS.md`](AGENTS.md).

> **La carpeta `docs/handoff/` es el ecosistema central de navegación del proyecto y la única fuente de verdad.**
> Ningún desarrollador ni asistente de IA debe escribir código, implementar una HU, alterar modelos compartidos ni modificar flujos de negocio **sin antes consultar obligatoriamente** estos tres documentos:
>
> 1. [`URBANEX_ESTADO_PROCESOS.md`](docs/handoff/URBANEX_ESTADO_PROCESOS.md): qué hace hoy cada HU frente al proceso real de la inmobiliaria.
> 2. [`URBANEX_DEUDA_TECNICA.md`](docs/handoff/URBANEX_DEUDA_TECNICA.md): riesgos abiertos (P0 primero), decisiones pendientes que **no se inventan** y decisiones ya tomadas que **no se rediscuten**.
> 3. [`URBANEX_GPS_ARCHIVOS.md`](docs/handoff/URBANEX_GPS_ARCHIVOS.md): qué archivo implementa qué HU, su riesgo y qué coordinar antes de tocarlo.

### Por qué existe
Urbanex debe reflejar los **procesos de la inmobiliaria** (captación → expediente + avalúo → publicación → …), no solo un CRUD. Cada vez que se programó sin mirar el handoff aparecieron fallas de proceso: catálogo con fichas internas (DT-07), publicación sin requisitos (DT-08). Esta directiva evita perder el hilo entre sesiones, entre personas y entre asistentes de IA.

### Protocolo de inicio (cada sesión, antes de cualquier cambio)
1. `git status --short --branch` y `git pull`: confirmar rama y cambios ajenos. Si el pull trae cambios en `Pipfile`, ejecutar `pipenv sync`. Si trae migraciones nuevas: revisar `showmigrations`, confirmar que la conexión activa es la SQLite local (`DB_ENGINE=sqlite` en `backend/.env`) y recién entonces ejecutar `pipenv run python manage.py migrate`. Nunca ejecutar `migrate` contra Supabase. (corregido por Pablo, 2026-11-03)
2. Leer este archivo completo (sobre todo **Próxima tarea**).
3. Leer **Estado de procesos** → la HU objetivo y sus criterios.
4. Leer **Deuda técnica** → P0/P1 que afecten a la HU; decisiones `D-xx`/`N-xx`/`C-xx` pendientes y `DS-xx` tomadas.
5. Leer **GPS de archivos** → archivos implicados, riesgo y si son compartidos.
6. Ejecutar la línea base de pruebas (desde `backend/`) y anotar el resultado:
   `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → `develop`: **90 OK** (FX-18); con HU-44 fusionada: **116 OK** (53 de `users`), con SQLite y correo de consola. (corregido por Pablo, 2026-11-03) Si la sesión toca el frontend, también `npx tsc --noEmit -p .` (desde `frontend/`).
   Rama de oportunidades: el comando lleva además `apps.opportunities.tests` → **155 OK** (55 users, 19 documents, 44 appraisals, 37 opportunities; FX-25, 2026-11-03). Antes: 151 al fusionar `develop`; sin `develop`, 125 (FX-19). **(2026-11-04)** Tras fusionar `develop` `5fb3910` (PR #14 y #16, sin pruebas de backend nuevas): **155 OK** otra vez; en `frontend/`, `npm test` → 9/9 (HU-12).

### Reglas
- **No inventar decisiones pendientes** (D-04 fórmula del motor, C-02, N-02, N-03, etc.). Si una HU depende de una, se usa un placeholder documentado y se pregunta.
- **Si el código y el handoff se contradicen, se detiene el trabajo** y se pregunta al responsable; se corrige el que esté mal y se registra.
- **Archivos compartidos** (`backend/apps/users/models.py`, `users/migrations/`, `backend/config/settings.py`, `frontend/types/property.ts`, `frontend/app/dashboard/page.tsx`): avisar antes de tocarlos (GPS §3).
- **Las transiciones de estado no son un PATCH genérico**: cada una es una acción explícita con sus precondiciones verificadas en el servidor (contexto maestro §11).
- **Un cambio no está terminado** hasta que, en el mismo PR/commit, se actualicen Estado de procesos, Deuda técnica, GPS, Avance de épicas y este archivo, con evidencia (comando + resultado).
- Estándares de código y checklist DoD: [`URBANEX_ESTANDARES_DOD.md`](docs/handoff/URBANEX_ESTANDARES_DOD.md). Requisitos: [`URBANEX_MASTER_CONTEXT.md`](docs/handoff/URBANEX_MASTER_CONTEXT.md) (la copia de `docs/handoff/` es la de referencia).

---

## 📝 Notas de cierre de sesión (la más reciente arriba; regla de `AGENTS.md` §10)

### 2026-12-23 · rama `fix/URB-02-04-HU-44-46-correos` (integración de `origin/develop` `801e679` con PR #35)
- **Hecho:** se integró `origin/develop` (`801e679`, que incluye el PR #35) en `fix/URB-02-04-HU-44-46-correos` (`cd71c07`) sin ningún conflicto en código; los conflictos en `Project_Progress.md` y los 7 documentos de `docs/handoff/` se resolvieron conservando las filas de ambos lados (`AGENTS.md` §4).
- **Pruebas:** `connection.vendor` = `sqlite`; `manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests apps.visits.tests --verbosity 1` → `Ran 715 tests in 319.650s`, `OK`, exit 0; `makemigrations --check --dry-run` → `No changes detected`, exit 0; PostgreSQL No ejecutado (Nivel 1, DT-68).
- **Falta:** merge del PR #28 hacia `develop` en GitHub.
- **Siguiente paso:** fusionar el PR #28 en GitHub.

### 2026-12-22 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (auditoría §11 del PR #35 y correcciones; worktree `Urbanex-lote10`)

- **Auditoría §11, primera vuelta:** dio No apto, con B1 (el formulario daría 500 en PostgreSQL por el bloqueo con un `LEFT OUTER JOIN`) y B2 (el aviso saludaba con el nombre guardado y reemplazaba el correo del cliente). Ambos se corrigieron en `f605da2`, con pruebas y las decisiones de Pablo: el saludo es "Hola:" y un correo ya guardado no se reemplaza. Quedan registrados como DT-237 y DT-238. También se arregló el menor de `notify_interest_list` y se actualizaron las líneas citadas en los documentos. `1c4d0d1` corrige la fecha de dos comentarios.
- **Comentario en el PR #37** para Sebas, con los archivos que cruzan con el lote 10, publicado por orden de Pablo.
- **Auditoría §11, segunda vuelta (sobre `f605da2`):** el código está bien y la suite pasa con 701 de 701 OK, más `makemigrations` sin cambios y el frontend en 0 (Estándares §4). Dio No apto por la documentación sin commit, V-148 desactualizada, los conteos y la fecha. Corregido en esta sesión. Sus 3 observaciones quedan como DT-239 y DT-240, más una nota en DT-238, sin corregir.
- **V-148: ~~Revalidación Pendiente~~ Aprobado** (Pablo, 2026-12-22, ~23:22; ver la sección V-148, "Revalidación"). Claude Code preparó una base nueva y dejó apartada la anterior como `backend/db.sqlite3.antes-revalidacion-v148` (inmueble #5; oportunidades #1 a #4). Los pasos están en V-148.
- **Falta:** ~~la revalidación de V-148 por Pablo~~ (hecha: Aprobado, ~23:22), el push cuando Pablo lo ordene (GitHub sigue en `0b4e620`) y cerrar la auditoría. HU-32, HU-13 y HU-14 siguen en **Pruebas**. PostgreSQL No ejecutado (DT-68 y DT-237).
- **Siguiente paso:** ~~revalidar V-148~~ el push cuando Pablo lo ordene y cerrar la auditoría §11.

### 2026-12-22 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (Ronda 14; worktree `Urbanex-lote10`)

- **Preparación:** `setup_interest_list_demo --agent-id 2 --admin-id 1`, corrido por Claude Code sobre la base de la Ronda 13, terminó con exit 0: inmueble #66 Reservado, titular #26 y Lista #27 a #29.
- **Ronda 14:** la hizo Pablo, de ~18:40 a ~19:00: **4 de 4 Aprobado**. En V-146 creó la #30 con un contacto que ya existía, así que quedó probado también ese caso. Claude Code comprobó en la base, solo leyendo, que #26 no guardó correo ni cambió de estado al reenviar y que #30 no se duplicó.
- **DT-156:** nota con V-144, que absorbe el hallazgo V-108 (c) (Confirmado, sin ID nuevo; decisión de Pablo). La corrección va fuera del lote 10 (`SiteNav.tsx`, compartido con Sebas).
- **Falta:** el push cuando Pablo lo ordene y la auditoría §11 en un chat nuevo. HU-32, HU-13 y HU-14 siguen en **Pruebas**. Video o GIF del flujo completo (Nivel 2): pendiente.
- **Siguiente paso:** auditoría §11 del PR #35.

### 2026-12-22 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (Ronda 13; worktree `Urbanex-lote10`)

- **Base:** rehecha por Claude Code con el "ok" de Pablo, siguiendo la guía de la Ronda 13. La anterior quedó apartada sin borrar como `backend/db.sqlite3.antes-ronda13`, que no está en `.gitignore` y aparece sin seguir en `git status`. `migrate` y los 8 comandos de datos terminaron con exit 0, con los mismos ids que la guía (D = 22/12/2026). `generate_reminders` lo corrió Claude Code solo sobre una copia en el scratchpad (1ª corrida 1, 1, 3; 2ª en 0), que luego borró, para no gastar la 1ª corrida de V-139.
- **Ronda 13:** la hizo Pablo, de ~17:51 a ~18:25: **7 de 7 Aprobado**. En V-144 hubo una observación: I-06A no dice "no encontrada" ante una oportunidad ajena; el 404 llega bien y no se filtra ningún dato. Ya estaba registrada como DT-156 y como el hallazgo V-108 (c), y la propuesta de Claude Code espera el ok de Pablo. Capturas en `evidencias\lote10\` (12 archivos).
- **Falta:** la Ronda 14 (`setup_interest_list_demo` sobre esta misma base), el push cuando Pablo lo ordene y la auditoría §11. HU-13, HU-14 y HU-32 siguen en **Pruebas**.
- **Siguiente paso:** Ronda 14.

### 2026-12-21 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (lote 10 ampliación: HU-13 y HU-14; worktree `Urbanex-lote10`)

- **Integración:** `git merge origin/develop` (`d94fd49`, PR #30) en `0177b01`; solo hubo conflicto en este archivo y en Estándares, y se conservaron las filas de las dos ramas. `pipenv sync` para `cloudinary`. Línea base: 665 OK.
- **HU-13 (URB-17):** con el inmueble Reservado, la ficha pública muestra el formulario de la Lista de interesados; abre la oportunidad en Lista de interesados con el canal "Interés en reservada" y el asesor captador; sin duplicados; el titular de la reserva no entra; casilla "Avísame por correo si se libera" con su correo en la oportunidad (migración `opportunities/0007`). I-06A muestra a quién avisar o llamar. `PropertyActions.tsx` (compartido con el PR #37) en su propio commit, `72951d7`.
- **HU-14 (URB-18):** al revertir la reserva, la Lista pasa a Contacto inicial con historial y una "Nueva asignación" que dice a quién llamar; después del commit sale un correo por persona que lo pidió (también las congeladas con casilla); un fallo no frena a los demás; reabrir un cierre no avisa.
- **Datos:** comando `setup_interest_list_demo`. Guía de la Ronda 13 corregida con fechas relativas al día D y pasos para rehacer la base (Pablo la rehace; no se borró ninguna). **Ronda 14** (V-146 a V-149) redactada en Pendiente.
- **Deuda:** DS-59; nota en DT-167 (resuelto en parte); nuevos DT-232 (`LayoutProps`), DT-233 (retirada de un inmueble Reservado y la Lista), DT-234 (`pipenv` sin `PIPENV_PIPFILE`), DT-235 (orden de bloqueos en PostgreSQL) y DT-236 (prueba de HU-16 con el estado `reservado`).
- **Pruebas:** suite completa `Ran 697 tests`, OK, exit 0; `makemigrations --check` sin cambios; `npm test` 89/89; `tsc`, `eslint` y `npm run build` en 0. PostgreSQL No ejecutado (DT-68).
- **Commits locales, sin push** (orden de Pablo): `760fa66` a `21bccd7` y el de documentación. El PR #35 no se tocó; nada se movió en Jira.
- **Falta:** Ronda 13 (rehaciendo la base el mismo día) y Ronda 14, hechas por Pablo; push cuando Pablo lo ordene; auditoría §11 en un chat nuevo. HU-13, HU-14 y HU-32 siguen en **Pruebas**.
- **Siguiente paso:** Pablo rehace la base el día D, hace la Ronda 13, corre `setup_interest_list_demo` y hace la Ronda 14.
### 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (lote 10: HU-32 recordatorios y D-06; desde `develop` `7e2d185`, worktree `Urbanex-lote10`)

**Hecho**
- Fase 0 y el ok de Pablo con sus decisiones (2026-12-16), registradas como **DS-58** (Q1 a Q12, N1 a N4 y las precisiones 1 a 5). HU-32 = **URB-36** según Jira.
- Modelo `Reminder` (`opportunities.0006`), servicio `reminders.py` y comando `generate_reminders` (idempotente, cierra solo lo que ya no aplica y actualiza el de documentos). "Nueva asignación" al abrir una oportunidad en los tres puntos de entrada. API para listar y atender. Panel en I-03 y sección en I-06A. `setup_reminders_demo` (6 casos).
- Commits: `114e5b3` rangos DT · `5f440d4` modelo · `7e99739` servicio y comando · `54f5729` Nueva asignación · `a4ede0d` API y pruebas · `92b99bd` panel e I-06A · `0d6a6dd` I-03 (compartido, aparte) · `3b3e52d` datos de prueba · `bfa588e` punta a punta, más este commit de documentos.
- Nuevos **DT-195** (umbrales fijos), **DT-196** (el asesor de la visita no recibe aviso propio), **DT-197** (vista global del admin), **DT-230** (sin programador) y **DT-231** (enganche de HU-28, Sebas); **C-14** para Marco; nota en **D-06**; rangos DT-230..259 (Pablo) y DT-200..229 (Sebas) en `AGENTS.md` §4. **Ronda 13** (V-139 a V-145) redactada en Pendiente.
- Pruebas por app, sin la suite completa ni el build (Pablo necesitaba el equipo a las 18:00): resultados en Estándares §4 (2026-12-16).

**Falta**
- **Ronda 13:** la hace Pablo, el 2026-12-16 (la visita de #19 es el 17/12).
- Suite completa y `npm run build`, con el permiso de Pablo. PostgreSQL No ejecutado (Nivel 1, DT-68).
- Avisar a Sebas: `dashboard/page.tsx` (choque probable con el PR #30), DT-231 y su rango DT-200..229 (según Pablo, él avisa).
- **Auditoría §11** en un chat nuevo de solo lectura.
- **Push y PR en borrador hacia `develop`**: por orden de Pablo (2026-12-16, DS-31), con lo hecho hasta aquí. El PR sigue en borrador hasta la Ronda 13, la suite completa, el build y la auditoría; pasarlo a listo o fusionarlo, solo con orden de Pablo.

**Siguiente paso**
- Pablo hará la Ronda 13 más adelante. Si no es el 2026-12-16, antes hay que rehacer la base del worktree (la visita de #19 deja de ser "mañana"). Después: suite completa, build y auditoría §11.

### 2026-12-17 · rama `fix/URB-02-04-HU-44-46-correos` (re-auditoría §11 del PR #28 sobre `12f2b99`)
- **Hecho:** registrado commit `12f2b99` con la nueva captura `evidence/HU-46/html-activacion.png` aprobada por Sebas (`2026-12-16 22:03`). Re-auditoría §11 de Pablo (2026-12-17): **Apto para merge (sin bloqueantes)**. Corregidas las 3 observaciones menores de documentación (esta nota, la fila superior de cabecera y `URBANEX_SEGURIDAD_Y_DEUDA.md`).
- **Pruebas:** sin cambios de código desde `9db9221` (626 OK en SQLite, `makemigrations --check --dry-run` sin cambios; PostgreSQL No ejecutado `DT-68`, Nivel 1).
- **Falta:** enviar la captura local `evidence/HU-46/html-activacion.png` a Pablo (no versionada en Git) y hacer el merge del PR #28.
- **Siguiente paso:** merge del PR #28 hacia `develop` en GitHub.

### 2026-12-16 · rama `fix/URB-02-04-HU-44-46-correos` (correcciones de auditoría §11 del PR #28)
- **Hecho:** atendidos los 5 puntos de la auditoría §11 sobre `dfb128b`: (#1) fila de `evidence/HU-46/html-activacion.png` cambiada a **Pendiente** con aclaración fechada al no haberse tomado nueva captura; (#2) agregada la fila del `2026-12-16` (integración de `d94fd49` / PR #30, `626 OK` y PostgreSQL No ejecutado `DT-68`) en los 6 documentos de `docs/handoff/` que faltaban; (#3) aclarado en `URBANEX_SEGURIDAD_Y_DEUDA.md` que `send_activation_email` también imprime el enlace en consola solo con proveedor y backend de consola, nunca con Resend; (#4 y #5) agregadas 3 pruebas en `backend/apps/users/tests.py` (`test_console_prints_exact_activation_link_on_one_line`, `test_activation_resend_does_not_print_token` y `test_password_reset_does_not_reactivate_deactivated_user`).
- **Pruebas:** `connection.vendor` = `sqlite`; `manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests apps.visits.tests --verbosity 1` → `Ran 626 tests in 314.513s`, `OK`, exit 0; `makemigrations --check --dry-run` → `No changes detected`, exit 0; PostgreSQL No ejecutado (Nivel 1, DT-68).
- **Falta:** cuando Sebas repita la captura real de activación con el botón HTML visible en `evidence/HU-46/`, podrá registrarse en la tabla; merge del PR #28 en GitHub.
- **Siguiente paso:** revisar y hacer merge del PR #28 hacia `develop`.

### 2026-12-16 · rama `fix/URB-02-04-HU-44-46-correos` (integración de `origin/develop` con PR #30)
- **Hecho:** se integró `origin/develop` (`d94fd49`, que incluye el PR #30) en `fix/URB-02-04-HU-44-46-correos` (`c6dc743`). `backend/apps/users/serializers.py` y `backend/.env.example` se fusionaron automáticamente sin conflictos; los conflictos en `backend/apps/users/tests.py`, `Project_Progress.md` y los 7 archivos de `docs/handoff/` se resolvieron conservando ambas partes (`AGENTS.md` §4).
- **Pruebas:** `connection.vendor` = `sqlite`; `manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests apps.visits.tests --verbosity 1` → `Ran 623 tests in 262.097s`, `OK`, exit 0; `makemigrations --check --dry-run` → `No changes detected`, exit 0; PostgreSQL No ejecutado (Nivel 1, DT-68).
- **Falta:** auditoría de solo lectura (`AGENTS.md` §11) si corresponde antes del merge, y el merge del PR #28 en GitHub.
- **Siguiente paso:** revisar y fusionar el PR #28 hacia `develop`.

### 2026-12-16 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle` · correcciones de auditoría §11 (PR #30)
- **Hecho:** resueltos los 5 puntos de la auditoría §11 sobre `050ef22`: (1) `backend/.env.example` actualizado con `MEDIA_PROVIDER=local` y `CLOUDINARY_*`/`SQLITE_DB_PATH` comentados para evitar errores de arranque por variables vacías; (2) restaurada la fila original `D-05` en `docs/handoff/URBANEX_MASTER_CONTEXT.md` §14 manteniendo la resolución como adenda debajo de la tabla; (3) actualizado `PropertyImageViewSet.destroy` (`backend/apps/users/views.py`) para usar `transaction.on_commit(...)` en almacenamiento local (y registrado **DT-130** en `URBANEX_DEUDA_TECNICA.md` para el borrado previo al `COMMIT` en Cloudinary necesario para revertir BD ante error 503), junto con `test_rollback_after_db_delete_preserves_local_file` en `backend/apps/users/tests.py`; (4) aclaración explícita de claves Jira: **HU-11 = URB-15** (la rama `feat/URB-14-HU-11-ficha-detalle` conserva el prefijo histórico) y **HU-53 = URB-13**; (5) confirmadas localmente las **12 capturas** de **V-47** (`01`–`05`) y **V-48** (`v48-a`–`v48-g`) en `evidence/HU-11/` (no se suben a Git por `.gitignore` y §6).
- **Evidencia:** backend SQLite `Ran 612 tests in 268.301s` (`OK`, `SUITE_EXIT=0`), `makemigrations --check --dry-run` `No changes detected` (`MIGRATIONS_EXIT=0`); frontend sin cambios en esta corrección ([URBANEX_ESTANDARES_DOD.md](docs/handoff/URBANEX_ESTANDARES_DOD.md) §4). PostgreSQL: **No ejecutado** (`DT-68`, Nivel 1).
- **Falta:** re-ejecutar auditoría §11 en chat nuevo de solo lectura y, tras el merge del PR #30, prueba de cierre y documentos con una propiedad en arriendo de verdad (a cargo de Pablo).
- **Siguiente paso:** auditoría §11 final para merge del PR #30 hacia `develop`.

### 2026-12-16 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle` · revisión previa PR #30, merge lote 9 y corrección de borrado de fotos
- **Hecho:** integrado `origin/develop` (`7e2d185`, lote 9 / PR #34) en `feat/URB-14-HU-11-ficha-detalle`. Resueltos los 5 conflictos: `frontend/app/dashboard/opportunities/page.tsx` (conservando `PageLayout`/`PageHeader` de `DS-42` y agregando el botón `"Alertas de documentos"` junto a `"Cola de cierre"`) y los 4 documentos (`Project_Progress.md`, `URBANEX_AVANCE_EPICAS.md`, `URBANEX_ESTADO_PROCESOS.md`, `URBANEX_GPS_ARCHIVOS.md`) manteniendo las filas de ambos. Agregadas `MEDIA_PROVIDER=`, `CLOUDINARY_*=` y `SQLITE_DB_PATH=` (sin valores) en `backend/.env.example`. Corregido el orden de borrado en `PropertyImageViewSet.destroy` (`backend/apps/users/views.py`) para eliminar primero el registro en BD dentro de `transaction.atomic()` y luego el archivo en storage, con la prueba `test_db_delete_failure_preserves_local_file` (`backend/apps/users/tests.py`).
- **Evidencia:** backend SQLite `Ran 611 tests in 268.608s` (`OK`, `SUITE_EXIT=0`), `makemigrations --check --dry-run` `No changes detected` (`MIGRATIONS_EXIT=0`); frontend `npm test` `77/77`, `eslint` `0`, `npm run build` (16 rutas) `0`, `tsc` `0` ([URBANEX_ESTANDARES_DOD.md](docs/handoff/URBANEX_ESTANDARES_DOD.md) §4). PostgreSQL: **No ejecutado** (`DT-68`, Nivel 1).
- **Falta:** tomar/enviar a Pablo las capturas locales de **V-47** y **V-48** en `evidence/HU-11/` (carpeta local vacía en este equipo; no se sube a Git) y ejecutar la auditoría §11 en un chat nuevo de solo lectura.
- **Siguiente paso:** entregar capturas de V-47/V-48 a Pablo y pasar auditoría §11 para merge del PR #30.

### 2026-12-15 · rama `fix/URB-02-04-HU-44-46-correos` (integración de `origin/develop` para PR #28)
- **Hecho:** se integró `origin/develop` (`ba1edaa`) en `fix/URB-02-04-HU-44-46-correos` (`9f77ea3`, que ya había restaurado `backend/.env.example`), resolviendo los conflictos en `backend/apps/users/tests.py` (imports combinados), `Project_Progress.md` y los 7 documentos de `docs/handoff/` conservando las filas de ambos lados (`AGENTS.md` §4).
- **Pruebas:** `connection.vendor` = `sqlite`; `manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests apps.visits.tests --verbosity 1` → `Ran 542 tests in 237.886s`, `OK`, exit 0; `makemigrations --check --dry-run` → `No changes detected`, exit 0; PostgreSQL No ejecutado (Nivel 1, DT-68).
- **Falta:** auditoría de solo lectura (`AGENTS.md` §11) si corresponde antes del merge, y el merge del PR #28 por parte del equipo.
- **Siguiente paso:** revisar el PR #28 en GitHub y proceder con el merge hacia `develop`.

### 2026-12-15 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle` · integración de `origin/develop` (`ba1edaa`) para PR #30
- **Hecho:** integrado `origin/develop` (`ba1edaa`, incluye PR #31 y PR #32) en `feat/URB-14-HU-11-ficha-detalle`. Resueltos los 7 conflictos: `backend/apps/users/tests.py` (imports combinados de `DS-56` y almacenamiento), `frontend/app/dashboard/opportunities/page.tsx` (`PageLayout`/`PageHeader` de `DS-42` integrando el botón `"Cola de cierre"` de `isAdmin` del PR #31), y los 5 documentos (`Project_Progress.md`, `URBANEX_AVANCE_EPICAS.md`, `URBANEX_DEUDA_TECNICA.md`, `URBANEX_ESTADO_PROCESOS.md`, `URBANEX_GPS_ARCHIVOS.md`) conservando las entradas de ambas ramas sin reescribir las de Pablo. Ajustada `EngineFewComparablesTests.test_three_to_five_give_the_same_snapshot_as_develop` en `backend/apps/appraisals/tests.py` para excluir `'operation_type'` de `subject`, `comparables` y `outliers` al comparar contra las huellas históricas de `a13e8ab`.
- **Evidencia:** backend SQLite `Ran 560 tests in 234.415s` (`OK`, `SUITE_EXIT=0`), `makemigrations --check --dry-run` `No changes detected` (`MIGRATIONS_EXIT=0`); frontend `npm test` `72/72`, `eslint` `0`, `npm run build` (`15/15` páginas) `0`, `tsc` (tras `build`) `0` ([URBANEX_ESTANDARES_DOD.md](docs/handoff/URBANEX_ESTANDARES_DOD.md) §4). PostgreSQL: **No ejecutado** (`DT-68`, Nivel 1).
- **Falta:** commit de este merge, `git push origin feat/URB-14-HU-11-ficha-detalle` y auditoría §11 final en un chat nuevo de solo lectura antes del merge del PR #30.
- **Siguiente paso:** Sebas confirma commit y push; luego auditoría §11 para dejar el PR #30 listo para merge.

### 2026-12-14 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle` · correcciones de revisión de Pablo y cierre V-48
- **Hecho:** restauradas las casillas explícitas de `InterestForm.tsx` (HU-16, `RF-03`: `"Quiero recibir novedades de propiedades en mi correo."`) y `VisitRequestForm.tsx` (HU-19, `RF-04`: `"Quiero recibir la confirmación de la visita en mi correo. Si no la marcas, el asesor te confirmará por WhatsApp."`) idénticas a `origin/develop`. Mantenidos `PageLayout`/`PageHeader` sin el enlace redundante `"← Volver al panel"` en `agenda`, `availability` y `opportunities` (justificación UX/UI en `PLANTILLA_VISTA.md:44` y `DS-42`). Restauradas las filas originales de `D-05` y `SEC-05`; añadidas adendas para `DS-41` (modifica `DS-21`), `N-02`, `DT-19`, `DT-166`, `DT-167`, `DT-169` y nuevos `DS-42`, `DT-127`, `DT-128`, `DT-129`. Validación humana **V-48** (`a`–`g`) completada y aprobada por Sebas (`2026-12-14`).
- **Evidencia:** backend SQLite `Ran 493 tests in 209.911s` (`OK`, `SUITE_EXIT=0`), `makemigrations --check --dry-run` `No changes detected` (`MIGRATIONS_EXIT=0`); frontend `npm test` `60/60`, `eslint` `0`, `npm run build` (`15/15` páginas) `0`, `tsc` (tras `build`) `0` ([URBANEX_ESTANDARES_DOD.md](docs/handoff/URBANEX_ESTANDARES_DOD.md) §4). PostgreSQL: **No ejecutado** (`DT-68`).
- **Falta:** `git push origin feat/URB-14-HU-11-ficha-detalle`, auditoría §11 final en chat nuevo, editar título/cuerpo del PR (`feat(URB-15): HU-11 ficha de detalle` con checklist DoD completo y nota UX/UI sobre `DS-42`).
- **Siguiente paso:** hacer push, pasar auditoría §11 y actualizar el PR para merge de Pablo.

### 2026-12-05 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle` · limpieza de alcance, ajustes de Pablo e integración de `origin/develop`
- **Hecho:** respaldada telemetría y `/dashboard/dev` en la rama `feat/telemetry-estadisticas` (`4fe929d`); retirada telemetría de `feat/URB-14-HU-11-ficha-detalle` (`f95b291`, `8b8fcfb`, `1f7503e`, `c4039b3`). Aplicados los ajustes pedidos por Pablo: avalúo automático solo para `venta` con HTTP 400 y aviso manual en `arriendo` (`0ecd4ee`); `"referencial"` junto al precio en ficha y checkbox explícito de confirmación por correo en `VisitRequestForm` (`a05d792`). Integrado `origin/develop` (`a13e8ab`, PR #29) en `1911083`, resolviendo `agenda/page.tsx` con `PageLayout`/`PageHeader` + botón *"Registrar visita coordinada"* y diálogos de lotes 5 y 6, y conservando ambas partes en `Project_Progress.md` y `URBANEX_DEUDA_TECNICA.md`. Registrados `DS-41`, `DT-124`, `DT-125` y `DT-126`.
- **Evidencia:** backend SQLite `Ran 493 tests in 212.560s` (`OK`, `SUITE_EXIT=0`), `makemigrations --check --dry-run` `No changes detected` (`MIGRATIONS_EXIT=0`); frontend `npm test` `60/60`, `tsc`, `eslint` (0 errores, 0 avisos) y `npm run build` (`15/15` páginas) en `0` ([URBANEX_ESTANDARES_DOD.md](docs/handoff/URBANEX_ESTANDARES_DOD.md) §4). PostgreSQL: **No ejecutado** (`DT-68`).
- **Falta:** commit de esta documentación, `git push origin feat/URB-14-HU-11-ficha-detalle`, auditoría §11 en chat nuevo de solo lectura y apertura de PR hacia `develop` (recordar clave Jira `URB-15` y avisar `pipenv install` tras el merge por `cloudinary`).
- **Siguiente paso:** hacer commit de docs + push de la rama y ejecutar la auditoría §11.

### Sincronización de contexto maestro y corrección de login - 2026-11-21

Se toma `docs/handoff/URBANEX_MASTER_CONTEXT.md` como fuente conforme a `AGENTS.md` y se sincroniza su copia de raíz. D-05 queda Resuelta en la tabla y se identifica como política personalizada aprobada por Pablo el 2026-11-06 15:06 (-05:00), según Sebas; no es Opción A ni la recomendación B. Se corrigen los resúmenes activos de Deuda, Seguridad y Avance que aún la llamaban pendiente. También se actualiza el texto neutral de login, idéntico para cuenta bloqueada y credenciales erróneas: «No se pudo iniciar sesión. Revisa tu correo y contraseña e inténtalo de nuevo.». Sin cambio de la regla de bloqueo, tokens o permisos.

### Consolidación de decisiones D-05, HU-45 y HU-09 - 2026-11-21

Tras revisión de código, pruebas y handoffs, se actualiza `URBANEX_MASTER_CONTEXT.md` para trasladar decisiones ya implementadas: D-05 deja de figurar como pendiente; se documentan access 24 h, refresh 7 días en cookie HttpOnly/CSRF, invalidación por `password_changed_at`, recuperación neutral con token de 60 min/un uso y desbloqueo válido de cuenta activa. También se agrega la transición HU-09 No disponible → En captación, sin retorno directo a Disponible y con publicación posterior que revalida RF-01. El entorno local canónico queda `localhost:3000`/`localhost:8000`; no alternar con `127.0.0.1` en una misma sesión.

HU-45 conserva el mensaje realmente implementado «No se pudo iniciar sesión. Revisa tus credenciales.», igual para credenciales incorrectas y cuenta bloqueada; no se cambió código para adoptar otra redacción. No existe todavía un protocolo operativo aprobado ni un management command específico para recuperar el control si todos los administradores quedan bloqueados: queda pendiente de decisión. `npm test` dio 55/55 OK en esta sesión. La suite backend completa se inició pero no produjo una salida final comprobable en este entorno; no se registra como ejecución nueva. Sin commit, push, PR, migración ni cambio de datos.

### Relevo detallado para retomar HU-11 - 2026-11-20

Sebas solicita un documento para retomar el trabajo al agotarse el contexto de conversación. Se crea `docs/handoff/URBANEX_CONTINUIDAD_HU11.md`: separa lo ya respaldado en `cebd44f` de los cambios locales sin commit, enumera archivos/funcionalidad, orden propuesto de commits, pruebas y validaciones humanas pendientes, decisiones de producto y ruta hacia PR. No se hizo commit, push, PR, migración ni cambio de datos para esta nota.

Fase 0 de esta sesión: `git status --short --branch` confirmó la rama `feat/URB-14-HU-11-ficha-detalle` sincronizada con su remoto y 20 archivos modificados más `HomeSearch.tsx` nuevo, esperados de la sesión anterior. `npm test` dio 55/55 OK el 2026-11-20; `git diff --check` no dio errores de contenido (solo advertencias CRLF). Repetir `npm run build` falló porque el entorno no pudo descargar Geist/Geist Mono de Google Fonts, no se atribuye al código. La suite backend intentada no produjo salida comprobable en esta sesión: se conserva como referencia, no como ejecución nueva, la última registrada de 406 OK SQLite y migraciones sin cambios del 2026-11-18. PostgreSQL sigue No ejecutado (DT-68). Validaciones humanas y auditoría de PR Pendientes.

### Contacto: WhatsApp y correo opcional sin novedades - 2026-11-19

Ultima actualizacion: 2026-11-19. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas reporta WhatsApp ausente, pide ayuda celular solo ante error y retirar casilla de novedades; posteriormente pregunta finalidad del correo segun contexto maestro. RF-03 lineas72-73 contempla correo opcional y opt-in novedades, no obliga correo para interes. HU-20/URB-24 confirma visitas en flujo distinto. Lectura de servicios confirma register_web_interest no envia email; correo se muestra al asesor en oportunidades/[id]/page.tsx:239. Se propone mantener correo opcional como canal para consulta, no se implementa confirmacion automatica ni campana, pendiente decision de alcance futura. Retirar casilla es solicitud explicita de Sebas; no se reescribe RF-03 ni DS-50 historicos.

Diagnostico WhatsApp comprobado sin mostrar numeros: GET de las7propiedades200 y whatsapp_phone ausente; SQLite modo solo lectura confirma asesores activos sin celular registrado en las7asignaciones. No es problema del enlace: falta dato de asesor. No se inventa numero ni se modifica usuario; configurar desde Administrar usuarios > editar asesor > Telefono. WhatsAppContactButton.tsx mantiene reglas de backend, muestra estado de carga/no disponible/error en lugar de desaparecer sin explicacion, Reintentar ante fallo; numero valido produce wa.me existente. Ningun numero real leido en salida ni clave expuesta.

InterestForm.tsx y VisitRequestForm.tsx retiran ayuda permanente de celular, agregan validacion contactPhoneError al salir del campo/enviar y mensaje accesible solo ante error. Helper acepta formatos DS-28 (local09 o +5939, separadores permitidos). InterestForm retira casilla novedades/validacion asociada y envia email_opt_in=false; correo sigue opcional, LOPDP obligatorio. No implica alta publicitaria ni modifica consentimientos previos de contactos existentes: DS-28 conserva datos de contacto reutilizado. Sin backend, migraciones o dependencias nuevas. Fix HU-15/URB-21, HU-16/URB-20 y presentacion celular HU-19/URB-23.

Pruebas:55/55 frontend, tipos/lint/build exit0, build16/16. Helper nuevo cubre formatos validos, faltante, corto/largo y extranjero. Navegador real datos demo: aviso no disponible, una sola casilla LOPDP, ayuda no aparece inicialmente, teclado real invalido+blur muestra error y corregir lo retira. Primera prueba con eventos sinteticos fallo; repetida con Input de CDP verifico validacion. Pruebas mock iniciales de reintento fallaron por asumir una sola consulta al montar: StrictMode hace dos y el mock daba exito en la segunda. Mock corregido para mantener fallo hasta Reintentar -> WHATSAPP_RETRY_OK,3GET simulados, enlace visible con numero sintetico, nunca abierto. No contactos/visitas enviados, correos, cambios en usuarios ni archivos evidence; navegadores cerrados. Revision visual/telefono humano Pendiente, HU-11 en Pruebas, sin aprobacion V, commit/push/PR. Siguiente paso: Sebas registra celular de trabajo en asesor y decide si quiere confirmacion transaccional como funcion nueva. Suite backend no repetida; PostgreSQL No ejecutado DT-68.


### Fix HU-10: resaltado de grupos aplicados - 2026-11-19

Ultima actualizacion: 2026-11-19. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Reporte de Sebas confirmado: CatalogFilters solo resaltaba tipo/operacion. Ahora usa panelKeys para precio, habitaciones/banos, tipo y mas filtros; grupo azul si tiene algun campo aplicado, no por borrador sin confirmar. Boton movil Filtros tambien azul cuando hay filtros activos. Precio0 cuenta como filtro; desmarcar precio deja otros grupos azules. Solo CatalogFilters.tsx y docs, sin backend/BD/dependencias nuevos. npm test54/54, tsc/lint/build exit0; lectura HTTP+HTMLParser de3URLs verifica estados precio/rooms/more [false,false,false], [true,true,true], [false,true,true]. Validacion visual humana Pendiente. HU-11 en Pruebas, sin nuevos commits/push ni evidence. Siguiente paso: Sebas revisa resaltado al aplicar/quitar filtros.


### 2026-11-19 - Codex con Sebas - busqueda opcional y limpieza por panel

Rama feat/URB-14-HU-11-ficha-detalle. Sebas autoriza ambas mejoras propuestas y solicita Comprar/Alquilar opcional en portada. HomeSearch usa radios nativos sin seleccion inicial y Limpiar busqueda restaura todos los campos. Sin escoger operacion, GET catalogo muestra ambas. Paneles incluyen Limpiar este filtro; movil Limpiar todo. Borrado modifica solo draft/errores del panel, conserva otros campos, Filtrar confirma y Cerrar descarta. Terreno avisa que quitara habitaciones/banos, los excluye solo al aplicar, mantiene precio/ubicacion/operacion, deshabilita controles y no restaura filtros eliminados al cambiar a casa. Enlaces directos incompatibles se normalizan antes de API con aviso visible. Fix HU-10/URB-16, sin backend/DB/dependencias nuevas.

Archivos: HomeSearch.tsx, app/page.tsx, CatalogFilters.tsx, app/properties/page.tsx, lib/catalogFilters.ts y catalogFilters.test.mjs. Se conservan cambios locales anteriores sin sobrescribirlos. Linea base51/51; final54/54, tsc/lint/build exit0, build16/16, diff check exit0 con avisos CRLF. Edge aislado/CDP por stdin sin scripts/capturas en evidence: desktop1440x1000 busca sin operacion, reset nativo, Terreno avisa antes de aplicar, Cancelar conserva banos, Filtrar quita banos manteniendo venta/Quito y devuelve terreno, controles disabled, limpieza de precio cancelada y confirmada, enlace antiguo devuelve terreno y aviso. Movil375x812: tipo Terreno deshabilita controles y al confirmar limpia banos; Limpiar todo espera confirmar y devuelve7propiedades, sin overflow. No contactos/visitas enviados ni datos de prueba escritos; navegador cerrado.

Validacion humana Pendiente: claridad Comprar/Alquilar opcional, limpiar/cancelar/aplicar en cada panel, terreno y movilidad real. Suite backend/makemigrations no repetidos por frontend/docs; referencia previa2026-11-18 sqlite406 OK en164.451s y check sin cambios, No verificado de nuevo. PostgreSQL No ejecutado DT-68. HU-11 sigue en Pruebas sin V aprobada ni puntos. Sin commit/push/PR ni nueva evidencia local. Siguiente paso: Sebas revisa comportamiento y autoriza respaldo si corresponde; sesion entre pestanas de produccion permanece pendiente.


### Ajuste HU-10: nombres fijos y operacion eliminable - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas solicita retirar CTA Acceso Portal Asesores de portada, mantener nombre de filtros aunque se seleccione opcion, evitar repeticion Venta o alquiler y permitir limpiar operacion. Tras preguntar sobre limpieza, Sebas aclara que quiere nombre fijo y sin opcion por defecto; se comunica interpretacion aplicada: catalogo directo sin operacion muestra ventas y alquileres, eleccion desde portada se conserva. Esto sustituye el anterior default venta/no mezclar en UI; API no cambia. Boton fijo propuesto Comprar o alquilar y Tipo de inmueble; azul solo con filtro aplicado, opciones elegidas en chips eliminables. Limpiar filtros elimina operacion y conserva orden; quitar chip de operacion limpia tambien precios para no arrastrar rangos de otra modalidad. Repetir opcion de operacion permite desmarcarla. Panel desktop tiene un solo titulo; movil tiene leyenda dentro de filtros. HomeSearch conserva sus radios de entrada Venta/Alquiler y no pierde la eleccion al buscar. CTA asesores eliminado solo de portada, navegacion raiz intacta.

Archivos: app/page.tsx, app/properties/page.tsx, components/CatalogFilters.tsx, lib/catalogFilters.ts y test. No nuevo backend, modelo, dependencia, datos ni claves. Pruebas51/51, tsc/lint/build exit0. Prueba Edge aislada por stdin: desktop1440x1000, portada sin CTA duplicado, catalogo7 sin operacion, venta4 y chip elimina operacion/precio a7, alquiler3 y tipoCasa1 con nombres invariables, titulo panel una vez, limpiar restaura7. Movil375x812 elimina chip Alquiler a7 y sin overflow. No formularios contacto/visita ni archivos evidence, navegador cerrado. Validacion humana Pendiente sobre etiqueta Comprar o alquilar y revision visual; observacion automatizada no aprueba V. Fix/ampliacion HU-10/URB-16, HU-11 permanece en Pruebas sin puntos. Sin commit/push/PR. Cambios previos de ficha y tarjetas conservados. Siguiente paso: Sebas revisa nombres y confirma UX.


### 2026-11-18 - Codex con Sebas - buscador inicial, operacion unica y tarjetas compactas

Rama feat/URB-14-HU-11-ficha-detalle. Fase0 y ok de Sebas. Fix/ampliacion HU-10/URB-16: HomeSearch en portada, Venta/Alquiler, tipo opcional y ciudad/sector, GET nativo sin dependencia JS. Catalogo directo usa venta; eleccion desde inicio se conserva en filtros/URL/paginacion. Operacion top visible tambien en movil; panel con Filtrar, cancelar no cambia consulta, elegir otra operacion reinicia precios. Tipo de inmueble sin Todos, activo muestra nombre/azul y repetirlo permite desmarcar. Limpiar filtros conserva operacion/orden. API/modelo no cambiaron.

Tarjetas: minimo320px catalogo, foto16:10, sin Precio de venta/Alquiler mensual (conserva /mes), caracteristicas mas cerca del titulo, titulo y direccion hasta dos lineas. Seleccion de similares sin cambios; render de tarjeta compartido. Se conserva cambio local previo de contraste en ficha; no se incorpora por accidente al alcance nuevo ni se borra. Sin dependencias, migraciones, datos nuevos o solicitudes a geocodificadores. Import SiteNav sin uso se retira de portada que ya usa navegacion raiz; ESLint ahora sin avisos.

Pruebas: npm test51/51, tsc/ESLint/build exit0, build16/16. Tres casos nuevos cubren defaults/URL/paginacion, limpiar manteniendo operacion/orden y borrador/precios/inmutabilidad. Edge headless existente, perfil temporal fuera del proyecto, script por stdin sin archivos evidence: desktop1440x1000 verifica cuatro ventas por defecto, cancelar sin aplicar, confirmar tres alquileres, limpiar precios, tipo aplica/desmarca, ausencia Todos, limpiar mantiene alquiler y sin overflow. Movil375x812: formulario nativo transmite arriendo/departamento/Quito, panel operacion disponible y sin overflow. Primera prueba navegador fallo por confirmar en mismo turno JS que click, antes de React actualizar estado; script ajustado a esperar aria-pressed, repeticion exit0. No cambio de codigo para ocultar fallo, no envios de contacto/visita ni escrituras de datos demo. Navegador aislado cerrado. Sin capturas, JSON, scripts o DB nuevos en evidence.

Validacion humana Pendiente: revisar portada, legibilidad de tarjetas, tipo opcional y busqueda movil; combinaciones de precio/tipo/ubicacion. Backend suite/makemigrations no repetidos por cambios solo frontend/docs; referencia previa sqlite406 OK en164.451s/check sin cambios, PostgreSQL No ejecutado DT-68. HU-11 en Pruebas sin nuevas aprobaciones/puntos. Sin commit/push/PR. Siguiente paso: Sebas revisa UX y autoriza guardado si lo desea. Sesion entre nuevas pestanas de produccion sigue pendiente; mapa catalogo y facturacion oficial no implementados.


### HU-11: distinguir tarjetas de caracteristicas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Tras respaldo remoto cebd44f, Sebas solicita distinguir cuadritos de area/banos/etc. Ficha [id]/page.tsx: fondo general slate-100 en vez de slate-50; tarjetas blancas con borde slate-200/70 y shadow-sm, titulo centrado conservado. Solo presentacion, sin reglas/backend/BD/dependencias nuevos. Frontend48/48, tsc/lint/build exit0, aviso previo SiteNav. Revision visual humana Pendiente; HU-11 en Pruebas. Cambio local sin commit ni push nuevos; no se presume que el respaldo remoto ya lo incluye. Sin capturas nuevas. Siguiente paso: Sebas revisa contraste y autoriza guardar este ajuste si corresponde.


### Respaldo de trabajo para retomar - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama `feat/URB-14-HU-11-ficha-detalle`. Sebas autoriza expresamente commits y push para conservar avance en GitHub y retomar en dos dias (2026-11-20); NO solicita abrir PR ni integrar develop. Ajuste final pedido: ficha reduce direccion de text-lg/mt-2 a text-base/mt-1, espacio hasta precio y cuadro de mt-6 a mt-4, titulo Caracteristicas principales centrado. Implementado en `frontend/app/properties/[id]/page.tsx`; revision visual humana Pendiente.

Estado de continuidad: 16 commits de codigo por capa guardados desde b75e227 hasta 3d5552a; contratos serializer+Property juntos conforme GPS y archivos compartidos con commits dedicados. Documentacion se guarda despues de registrar resultados. git fetch origin ejecutado; origin/develop sigue 6e0caca, misma base (comparacion previa HEAD...origin/develop 0/0), sin cambios que integrar. No se abre PR ni se declara Apto para PR; auditoria obligatoria en chat nuevo sigue pendiente antes del futuro PR. Esta subida es respaldo de trabajo, HU-11 sigue en Pruebas y validaciones humanas Pendiente.

Comprobacion final nueva: con PIPENV_DONT_LOAD_ENV=1, DB_ENGINE=sqlite, EMAIL_PROVIDER=console, MEDIA_PROVIDER=local, suite completa incluyendo telemetry 406 OK en 164.451s, SUITE_EXIT=0; makemigrations --check --dry-run No changes detected, MIGRATIONS_EXIT=0. Frontend48/48, tsc/ESLint/build exit0 y aviso previo SiteNav; build16/16. Sin PostgreSQL (No ejecutado DT-68, Nivel1), sin capturas nuevas. No se versionan archivos .env, DB, media/private_media o evidence; fotos antiguas ya rastreadas en develop no cambiaron y no se incluyeron en estos commits.

Al retomar: abrir esta rama y leer esta nota primero; comprobar git status y referencias remotas. Base local habitual backend/db.sqlite3 conserva siete propiedades y tres usuarios; no se sube, ni se suben sus fotos/documentos locales. Otras maquinas deben configurar su propio entorno, aplicar migraciones solo contra BD local comprobada y recrear datos demo si corresponde. Migraciones nuevas: users.0010 y telemetry.0001; no editar aplicadas ni migrar Supabase desde rama. CARTO retirado, clave local sin uso; mapa Leaflet/OSM. Desarrollo navega fichas en misma pestana y produccion en nueva.

Pendientes para continuar: recuperacion de sesion al iniciar nueva pestana en produccion (sin bypass ni localStorage), validacion humana movil/desktop y envios de formularios, criterios Anexo2 POR CONFIRMAR, auditoria de solo lectura antes de PR y documentar cualquier hallazgo. No mapa de catalogo ni medicion de facturacion oficial implementados. Plantilla visual PageLayout y guia PLANTILLA_VISTA disponibles; panel/oportunidades/disponibilidad/agenda usan standard y24px arriba. Estadisticas en Panel > Estadisticas, solo admin. Explicacion de backend/frontend y fixes por HU permanece en notas anteriores/GPS. Push se confirma por hash remoto al terminar, no se presume exito en esta nota.


### Correccion de ancho agenda/disponibilidad - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas reporta diferencia de ancho tras plantilla. Causa confirmada: availability y agenda usaban width narrow=max-w-5xl, a diferencia de panel/oportunidades standard=max-w-6xl. Se corrigen ambos estados carga/contenido a standard en las dos paginas; PLANTILLA_VISTA.md actualiza standard para cuatro vistas internas y reserva narrow para futuros casos justificados. Correccion sustituye indicacion anterior de conservar5xl en esas dos vistas; historial previo conservado. Fix HU-22/URB-19 y HU-24/URB-27, sin logica/auth/backend/BD/dependencias nuevos. Frontend48/48, tsc/lint/build exit0, aviso previo SiteNav. Validacion visual humana Pendiente; HU-11 sigue en Pruebas. Sin commit/push/PR ni capturas nuevas; siguiente paso comparar anchos en escritorio y movil.


### Fixes visuales: plantilla comun de paginas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Alcance visual confirmado por Sebas: nuevo `frontend/components/PageLayout.tsx` (PageLayout y PageHeader) y `docs/handoff/PLANTILLA_VISTA.md`; adopcion en `frontend/app/properties/page.tsx`, `frontend/app/dashboard/page.tsx`, `frontend/app/dashboard/opportunities/page.tsx`, `frontend/app/dashboard/availability/page.tsx`, `frontend/app/dashboard/agenda/page.tsx`. Archivo dashboard compartido avisado antes. Separacion principal py-6=24px con configuracion actual, gutters px-4/sm:px-6/lg:px-8, ancho conservado catalogo1600/standard6xl/narrow5xl. Antetitulo/titulo/descripcion y acciones responsivas uniformes. PageHeader mb-6; carga de panel/disponibilidad/agenda tambien usa contenedor comun. SiteNav raiz intacto, sin duplicarlo.

Se retira Volver al panel de listas principales oportunidades/disponibilidad/agenda, conservando navegacion superior. Sin retirar regresos contextuales de detalles/formularios fuera de alcance. Sin cambios de autenticacion, pesta?as, backend, DB, migraciones, reglas de negocio, dependencias ni proveedor de mapas. Sesion entre pesta?as nuevas de produccion sigue pendiente, misma pesta?a en desarrollo ya implementada antes. No se agrega template a login, ficha o estadisticas porque no forman parte de esta adopcion.

Trazabilidad: ajuste catalogo fix HU-10/URB-16; panel plantilla compartida transversal; oportunidades fix HU-34/URB-34; disponibilidad fix HU-22/URB-19; agenda fix HU-24/URB-27. No son nuevos criterios HU-11 ni se cambian estados de otras HU. Sin IDs nuevos. Guia documenta ejemplo de nueva vista, anchos, espaciado, acciones, carga, limites y que autorizacion sigue en API. Seguridad sin cambio de riesgos.

Comprobaciones: linea base y final frontend48/48, tsc/ESLint/build exit0 (aviso previo SiteNav), build16/16. No se crean pruebas que solo repliquen clases visuales. Sin backend nuevo: referencia anterior sqlite406 OK/check sin cambios, no repetidos. PostgreSQL No ejecutado DT-68. Validacion humana Pendiente: comparar los cinco antetitulos a24px bajo la misma navegacion en escritorio/movil, acciones sin overflow, pantallas de carga, ausencia de enlaces redundantes y funcionalidad de filtros/formularios/agenda. No hay captura nueva ni V aprobada. HU-11 sigue en Pruebas sin puntos adicionales; sin commit/push/PR. Siguiente paso: Sebas revisa las cinco vistas y la guia.


### Fix HU-10/URB-16: navegacion de tarjetas durante desarrollo - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas aclara que la molestia es acumular pestanas al probar; solicita mantener nueva pestana al publicar sin depender de recordar un cambio. PropertyCard.tsx usa NODE_ENV production: solo entonces target blank, rel noopener noreferrer y anuncio accesible de nueva pestana. npm run dev y test navegan misma pestana; npm run build/npm start y despliegues produccion abren nueva. Aplica a catalogo y similares porque reutilizan tarjeta. Sin flag extra, credenciales ni bypass de autenticacion. CTRL/cmd+clic del navegador sigue disponible.

Sesion: navegar en misma pestana conserva sessionStorage en desarrollo, pero NO implementa restauracion en pestanas nuevas de produccion. Cookie refresh existe, bootstrap de sesion pendiente de alcance separado; no prometer solucion ni cambiar seguridad/localStorage. No se modifica Browser Use (aclarado que no era la molestia). Ajustes de PageLayout/espacios y enlaces principales siguen pendientes del ok de alcance visual anterior. Sin backend/BD/migraciones/dependencias nuevos. HU-11 sigue en Pruebas; GUI y prueba humana de admin Pendiente.

Resultado: frontend48/48, tipos/lint/build exit0, aviso previo SiteNav. Lectura HTML local /properties: 7 enlaces de tarjeta, 0 target blank y 0 anuncios de pesta?a nueva. Eso verifica atributos servidos, no validacion humana ni restauracion real de sesion. Sin commit/push/PR ni archivos evidence. Siguiente paso: Sebas prueba misma pestana y confirma alcance de plantilla visual.


### 2026-11-18 - Codex con Sebas - retirar prueba CARTO y diagnostico de consistencia

Ultima actualizacion: 2026-11-18. Rama feat/URB-14-HU-11-ficha-detalle. Sebas solicita mantener solo Leaflet y evitar consumo CARTO. Se retira lectura de clave, selector desarrollo, URLs/atribucion CARTO, helper y prueba especifica; queda Leaflet + mosaicos OSM, zoom inferior derecho y aviso generico de error. Archivos de entorno intactos y clave ya no referenciada por codigo del mapa. Esta version no solicita CARTO; otras pestanas/despliegues anteriores deben recargarse/reemplazarse. No prometer ausencia de condiciones/capacidad limitada del servicio OSM.

Diagnostico pendiente de nuevo alcance: catalogo py-6 (24px), panel/oportunidades/disponibilidad/agenda py-10 (40px), enlaces Volver al panel agregan altura. Se propone componente PageLayout + guia de vistas, ajustar paginas y retirar enlaces redundantes de vistas principales tras confirmar alcance. Sesion access en sessionStorage y enlaces target blank con noopener no comparten acceso; cookie refresh HttpOnly existe pero frontend no restaura al iniciar pesta?a nueva. No se desactiva autenticacion ni se comparte token con localStorage. Pregunta a Sebas pendiente: molestia en desarrollo se refiere a perdida de sesion o mensaje Browser Use. No cambio de sesiones, plantillas ni margenes en esta etapa.

Resultados: linea base 49/49 frontend; tras retirar caso exclusivo CARTO quedan 48/48, tsc y eslint exit 0 (aviso previo SiteNav), build exit 0 16/16 paginas, sin mostrar valores .env. Backend sin cambios, suite no repetida; referencia previa sqlite 406 OK/check sin cambios. Validacion humana Pendiente, HU-11 en Pruebas, PostgreSQL No ejecutado DT-68. Sin commit/push/PR ni evidencia auxiliar. Siguiente paso: confirmar alcance de plantilla/espacios y aclarar problema de desarrollo.


### 2026-11-18 - Codex con Sebas - configuracion local CARTO

Rama feat/URB-14-HU-11-ficha-detalle. Diagnostico sin mostrar valores: variable publica CARTO estaba en backend/.env; frontend/.env.local no existia. Por solicitud de revision se configuro exclusivamente esa variable en frontend/.env.local, sin modificar backend/.env ni copiar otras variables. `git check-ignore frontend/.env.local` devuelve esa ruta, exit 0; TCP localhost3000 responde True. No se imprimieron claves ni se guardaron en documentos. No cambio de codigo; suites no repetidas. Estado visual CARTO No verificado; siguiente paso reiniciar npm run dev y revisar selector en ficha. HU-11 en Pruebas, validacion humana Pendiente; sin commit/push/PR ni archivos evidence.


### HU-11: prueba de fondos CARTO - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Continuacion del cambio de fondo autorizado por Sebas; segun Sebas ya obtuvo API key, no entregada ni leida por agente. `PropertyLocationMap.tsx` lee NEXT_PUBLIC_CARTO_BASEMAP_API_KEY: con valor no vacio inicia Voyager, sin clave mantiene OSM sin peticiones anonimas a CARTO. En NODE_ENV development, con clave presente muestra selector OSM/Voyager/Positron. Cambia solo TileLayer, mantiene MapContainer, marcador, zoom y contador de inicializaciones; selector no se muestra en build de produccion. No atribuir a la prueba de build comparacion visual de estilos: no clave configurada ni pruebas reales de CARTO por agente. tileerror muestra aviso generico sin imprimir URL/key; no se agrega fallback automatico de proveedor. Ayuda y controles existentes conservados.

`lib/propertyDetail.ts` agrega mapTileSource y MapStyle, prueba nueva en propertyDetail.test.mjs para fallback sin clave, rutas voyager/positron, encodeURIComponent de valor ficticio y atribucion OSM+CARTO. No dependencias nuevas ni cambio backend/API/BD. Flujo de configuracion: Sebas crea/edita frontend/.env.local con NEXT_PUBLIC_CARTO_BASEMAP_API_KEY=<valor local>, sin compartir clave; reinicia npm run dev. En produccion variables NEXT_PUBLIC se fijan al compilar, requiere rebuild/redeploy al cambiarlas. Archivo ignorado por .gitignore, no escrito por agente. Clave browser-delivered visible en solicitudes: restringir dominios autorizados en CARTO, no afirmar que .env la oculta al navegador. No modificar backend/.env.

Fuente oficial de estilos/rutas/atribucion y consumo: https://carto.com/basemaps/ y https://carto.com/basemaps/apikey/; condiciones https://carto.com/legal/basemap-terms/. Solicitudes de mosaicos no equivalen a inicializaciones del contador actual; mover/zoom/cambiar fondo puede consumir mas mosaicos. Sin medicion de velocidad ni uso facturado. Validacion humana Pendiente: configurar clave, comparar Quito en tres fondos, atribucion, errores, telefono y controles inferiores; uso real de CARTO No verificado. Sin V aprobada ni puntos; HU-11 en Pruebas. Sin commit/push/PR, sin nuevos archivos evidence. Siguiente paso: Sebas configura variable local y revisa selector en ficha.

Resultados: frontend 49/49, tipos/lint/build exit 0; detalle en Estandares.


### Acceso visual a estadisticas operativas - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Solicitud expresa de Sebas: no depender de consola para consultar estadisticas. Trabajo transversal adicional a HU-11: nueva pantalla `frontend/app/dashboard/dev/page.tsx` en /dashboard/dev, contrato `frontend/types/telemetry.ts`, enlace Estadisticas solo admin junto a Administrar usuarios en `frontend/app/dashboard/page.tsx` (archivo compartido), grupo de botones con flex-wrap para movil. No se toca SiteNav. Usa authFetch y sesion existente, renovacion de token habitual y respuesta 401/403 controlada; no muestra token ni lo pone en URL. Suscripcion a cambios de sesion y cancelacion logica de respuestas obsoletas evitan mostrar datos anteriores a cambio/cierre de sesion. Backend conserva autorizacion admin real; ocultar enlace no es permiso de seguridad.

Pantalla con estados de sesion, carga, error/reintento y sin actividad; Actualizar manual sin polling, tarjetas de mapas/fotos/versiones, peso documental registrado y tabla diaria desplazable en movil. Indica ausencia de medicion de costos/trafico/transformaciones/correos, inventario vs archivos reales y estimaciones vs factura. No incluye comparacion con cupos gratuitos ni API de facturacion externa. Sin cambios backend/BD/migraciones ni dependencias. Atribucion: pantalla de consumo transversal y enlace en panel, no nuevo criterio HU-11; HU-11 permanece en Pruebas. Sin ID nuevo ni V aprobada.

Comprobaciones: linea base y final npm test 48/48; tsc y eslint exit 0 con aviso previo SiteNav; backend focal telemetry 6 OK en 0.085s. Resultado build en registro de Estandares. Validacion humana Pendiente: administrador ve boton y datos, Actualizar, sin actividad/error y telefono; asesor no ve enlace y no consulta endpoint. API autorizacion cubierta por pruebas, GUI no verificada en navegador. Sin commit/push/PR ni archivos nuevos en evidence. Siguiente paso: Sebas entra como administrador a Panel del agente > Estadisticas.


### HU-11: posicion del zoom - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Solicitud de Sebas dentro del alcance del mapa: PropertyLocationMap.tsx desactiva zoomControl por defecto y agrega ZoomControl bottomright, titulos Acercar/Alejar. Sin cambio de proveedor, mosaicos, marcador, telemetria, dependencias ni backend. Iconos de lugares estan integrados en mosaicos raster OSM y no se ocultaron; estilo base mas limpio requiere evaluar proveedor/estilo, pendiente de decision. Revision visual desktop/movil y convivencia con atribucion Pendiente; HU-11 sigue en Pruebas. Frontend 48/48, tipos/lint/build exit 0, aviso previo SiteNav; sin commit/push/PR ni nuevas capturas.

Siguiente paso: revision visual de Sebas; decidir si se cambia estilo base. Seguridad sin cambio de riesgos.


### HU-11: mapa de ficha y estadisticas operativas - 2026-11-18

Resultado final: suite SQLite 406 OK en 165.586s, frontend 48/48, tipos/lint/build exit 0 (aviso previo SiteNav), makemigrations sin cambios. Revision visual y validacion humana Pendiente. Siguiente paso: Sebas revisa ficha y consulta endpoint admin; PostgreSQL No ejecutado DT-68. Sin commit/push/PR.

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama `feat/URB-14-HU-11-ficha-detalle`. Fase 0 y ok explicito: mapa publico con punto exacto guardado, estadisticas solo admin. HU-11/URB-14: `PropertyLocationMap.tsx` entre descripcion y similares, Leaflet/OSM existente, marcador azul propio, contenedor redondeado, zoom con rueda desactivado, carga al acercarse a viewport, sin SSR de Leaflet y enlace Abrir en Google Maps. No se cambia proveedor/estilo de calles ni se usan mapas de Google; estetica propia en controles/marcador/contenedor. Coordenadas finitas y dentro de rango; faltantes/invalidas muestran mensaje y no inicializan mapa. No se agrega mapa al catalogo (ampliacion HU-10/URB-16 pendiente) ni se ocultan coordenadas del dashboard en esta etapa.

Trabajo transversal adicional, no criterio original HU-11: modulo `backend/apps/telemetry/` (apps.py, models.py, views.py, urls.py, tests.py, __init__.py, migrations/0001_initial.py y migrations/__init__.py), settings.py y urls.py compartidos. Una tabla DailyMapLoads en la MISMA BD, agregados por dia local/pantalla/proveedor, incremento F atomico y clave unica. Solo detail/leaflet instrumentado. POST /api/telemetry/map-loads/ anonimo con CSRF obligatorio, payload cerrado de valores admitidos, propiedad publica existente y throttle 30/min/IP. No guarda IP, property_id ni datos personales en tabla; throttle DRF usa IP transitoriamente en cache. Cache limitadora actual por proceso: no proteccion global distribuida. Contador susceptible de reportes perdidos/repetidos/falsificados, bots y bloqueo de cookies/JS; no sirve para garantizar ausencia de cobros ni visitantes unicos. Reporte best effort, no reintenta ni bloquea mapa; cookie CSRF debe ser accesible en despliegue conforme configuracion compartida frontend/backend.

GET /api/dev/stats/ requiere usuario activo con role admin, no is_staff, Cache-Control private,no-store. Incluye periodo mes actual hasta hoy en zona configurada, total/serie diaria, referencias de fotos locales/cloudinary, versiones actuales/totales y suma file_size_bytes de TODAS las versiones documentales. Tamano de fotos, trafico, transformaciones y cobro oficial son null/no medidos; no se escanea disco ni se consulta Cloudinary. Documento usa private_storage local existente; traslado a almacenamiento privado remoto es HU-38, no implementado. Inventario no verifica existencia fisica ni archivos huerfanos. Correos, tamano BD, hosting y facturacion oficial declarados unmeasured, sin inventar ceros ni umbral de Google. Referencias de costos: Cloudinary storage/bandwidth/transformations (https://cloudinary.com/documentation/developer_onboarding_faq_track_credits), Supabase compute/disk/egress (https://supabase.com/docs/guides/platform/billing-on-supabase).

Migracion nueva telemetry.0001 aplicada solo SQLite backend/db.sqlite3 tras assert de motor y ruta; no nuevas bases, no Supabase, no alteraciones a usuarios/propiedades ni migraciones existentes. Comprobacion APIClient local: stats anonimo 401, admin 200; 7 fotos locales, 0 cloudinary, 7 versiones/7 vigentes, 1351 bytes declarados documentales, 0 cargas; propiedades 7, usuarios 3. Sin contenido de .env ni claves expuestas. Sin dependencias nuevas, Google key ni cambio automatico de proveedor. Seis pruebas de permisos, agregacion, mes, CSRF/throttle, propiedad privada y valores invalidos e inventario. Frontend nueva prueba de coordenadas (incluye cero y limites).

Validacion humana Pendiente: revisar Ubicacion en escritorio/movil, scroll sin zoom accidental, marcador y popup, abrir Google, galeria/formularios sobre mapa y endpoint admin con sesion real. Revisar contador antes/despues de abrir mapa; APIClient y suite no sustituyen navegador ni facturacion oficial. HU-11 en Pruebas, sin nueva V aprobada ni puntos; Anexo 2 POR CONFIRMAR. Sin commit/push/PR; evidence solo seis PNG anteriores, sin capturas nuevas ni scripts/bases auxiliares.

Uso del endpoint: backend /api/dev/stats/ no es una pagina frontend /dev; requiere Authorization Bearer del acceso de un administrador, igual que otras API internas. No poner token en URL ni compartirlo. GET no modifica contadores. Cargas instrumentadas solo al inicializar el mapa cercano a viewport, no por marcador, imagen de mosaico o gesto de zoom. La medicion empieza con este despliegue; no reconstruye meses anteriores.


### Fixes de contacto, visita y ayuda de celular - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama `feat/URB-14-HU-11-ficha-detalle`. Alcance autorizado tras Fase 0: WhatsApp primero en panel Contactar agente, numero del asesor visible, separador antes del formulario. Fix HU-15/URB-21 y HU-16/URB-20. Si no hay asesor activo/celular valido o falla API, no se inventa enlace; se conserva formulario. No se agrega WhatsApp al selector de horarios; se agrega en tarjetas de asesores del detalle de visita existente (fix HU-20), solo celular ecuatoriano valido, normalizado a 5939 seguido de ocho digitos, target blank y rel noopener noreferrer.

Fix HU-19/URB-23 y HU-20: por instruccion expresa de Sebas se sustituye la casilla de confirmacion por correo de DS-39 por campo Correo para recibir la confirmacion (opcional) con ayuda visible de finalidad/canal. Campo vacio al montar visita, aunque haya correo en el borrador de interes. `visitConfirmation` recorta espacios y envia email_opt_in=true solo con email no vacio; vacio/blancos envia false. Backend mantiene validacion de email, envio tras commit y ausencia de token en respuesta. No cambia API, migraciones, backend ni opt-in del formulario de interes; privacidad LOPDP sigue obligatoria. La regla anterior de DS-39 queda como historial; esta modificacion de interfaz se atribuye a Sebas, sin reescribir decision de Pablo ni asignar DS nuevo.

Ayuda visual de celular: convencion del proyecto `09XXXXXXXX` (ocho X), no norma internacional ni mascara de entrada. Guias consultadas no prescriben X mayuscula/minuscula/asterisco: ONS https://service-manual.ons.gov.uk/design-system/patterns/phone-numbers y GOV.UK https://design-system.service.gov.uk/components/text-input/ recomiendan tipo de telefono explicito y ayuda visible. Se agrega texto permanente de diez digitos/prefijo 09; internacional +5939XXXXXXXX solo donde ya se acepta. Registro de usuarios conserva su entrada local de diez digitos. Fix HU-44/URB-02 y ayudas de contacto/oportunidad/visita, sin cambiar validadores.

Archivos: PropertyActions.tsx, WhatsAppContactButton.tsx, VisitRequestForm.tsx, InterestForm.tsx, app/visits/[token]/PublicVisitView.tsx, app/dashboard/users/page.tsx, app/dashboard/opportunities/new/page.tsx, lib/propertyDetail.ts y propertyDetail.test.mjs. Sin dependencias nuevas. Pruebas frontend 47/47; tipos/lint/build exit 0, aviso previo SiteNav. Validacion humana Pendiente: orden WhatsApp/formulario y numero, visita con/sin correo, enlace de asesores valido/invalido y ayudas en movil. Envios reales No verificado. HU-11 permanece en Pruebas; sin commit/push/PR. evidence conserva seis PNG anteriores; no se generaron archivos adicionales ni bases.


### Ajuste HU-11: caracteristicas y acciones al desplazarse - 2026-11-17

Ultima actualizacion: 2026-11-17. Rama `feat/URB-14-HU-11-ficha-detalle`. Solicitud y autorizacion de Sebas: tarjetas blancas sobre fondo gris, titulo a la izquierda, valor encima de etiqueta y solo datos positivos/aplicables. Acciones iniciales junto a las caracteristicas; `IntersectionObserver` muestra barra inferior solo cuando el bloque inicial ya paso por encima de la pantalla. Contactar agente es principal azul; Agendar visita secundario con borde. Dialogos nativos abiertos (incluida galeria) ocultan barra; altura de pantalla <=450px tambien la oculta. Se conservan restricciones de Reservado, formularios bajo demanda, datos en memoria y consentimientos independientes. Sin dependencias nuevas ni cambios de backend/BD.

Archivos: `frontend/app/properties/[id]/page.tsx` y `frontend/components/PropertyActions.tsx`. Composicion HU-11/URB-14; presentacion de contacto fix HU-15/URB-21 y HU-16/URB-20, visitas fix HU-18/URB-18 y HU-19/URB-23; no cambian contratos ni reglas de esos flujos. Riesgos a revisar: transicion de barra, retorno de foco, zoom, teclado/safe area y telefono fisico. Validacion humana Pendiente; HU-11 en Pruebas, sin puntos ni nueva V aprobada.

Limpieza expresamente autorizada: `evidence/` conserva solo seis PNG de `HU11-ux/`. Se eliminaron borradores, scripts, JSON, perfil temporal y bases auxiliares/respaldo. `backend/db.sqlite3` se conserva. Las rutas historicas a archivos eliminados se mantienen como historial; ya no son evidencias disponibles. Los seis PNG conservados corresponden a la version anterior del footer y no verifican este ajuste. No se guardaran archivos auxiliares ni bases en evidence; solo capturas segun instruccion de Sebas. Sin commit/push/PR.


### 2026-11-17 · Codex con Sebas · HU-11: barra fija, acciones y similares · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** Fase 0 y ok de Sebas. Cuadro gris Características principales bajo precio, valores centrados y solo positivos/aplicables; retirada repetición inferior. Barra fija precio + Contactar agente/Agendar visita, escritorio lateral/móvil apilado, safe area y espacio de reserva. Formularios/calendario ya no visibles permanentemente; se montan bajo demanda en diálogo nativo. Barra oculta mientras diálogo abierto, Escape/foco/scroll y bloqueo de cierre durante envío. Reservado no ofrece contacto/visitas.
- **Reutilización:** nombre/celular/correo en memoria de la misma ficha; se conserva entrada al cambiar de intención, sin localStorage ni consentimientos/opt-ins/mensaje/horario compartidos. Props opcionales mantienen contratos de formularios. Similar por mismo tipo, misma operación primero, públicos, sin actual/duplicados; máximo seis sobre primera página de candidatos, tarjetas existentes y fila móvil desplazable. Si no hay candidatos se omite sección; no se inventan inmuebles ni recomendaciones de valor.
- **Atribución:** composición/cuadro/barra/similares HU-11/URB-14. Reubicación/reutilización de contacto fix HU-15/URB-21 y HU-16/URB-20; horarios/solicitud fix HU-18/URB-18 y HU-19/URB-23. Sin cambios de backend, DTO de envío, reglas DS-39/DS-50, BD, permisos o dependencias.
- **Resultados:** línea base frontend 43/43, final 46/46; TypeScript/ESLint/build exit 0 y un aviso previo SiteNav. Backend sin cambios desde 400 OK/check sin cambios de esta sesión, no repetidos. Edge headless mediante CDP, sin paquetes nuevos: escritorio 1440×1000 y móvil emulado 375×812, sin overflow, footer al borde inferior incluso al hacer scroll, formularios bajo demanda, datos reutilizados y ambos consentimientos no copiados. Escape/foco correctos; terreno omite ceros; similares excluyen actual; 404 simulado de horarios muestra mensaje. Horarios simulados, cero formularios enviados/cero escrituras. Capturas/JSON/script en evidence/HU11-ux/; observación del agente no es aprobación humana.
- **Falta/siguiente paso:** Sebas revisa pantalla y teléfono real (teclado/safe area), Reservado y envíos con datos de prueba. PostgreSQL No ejecutado (DT-68), Anexo 2 POR CONFIRMAR, HU-11 en Pruebas sin puntos nuevos; auditoría en chat nuevo antes de PR. Sin commit/push/PR.

#### HU-11 · barra y flujos bajo demanda · validación humana Pendiente

1. Precio seguido del cuadro gris centrado; no mostrar ceros, campos no aplicables ni bloque inferior repetido.
2. Recorrer ficha en escritorio/móvil: barra fija y contenido inferior accesible; precio/acciones legibles y zona segura respetada. Abrir acciones y comprobar barra oculta con teclado real abierto, scroll del diálogo y foco al cerrar.
3. Contactar agente: WhatsApp y consulta disponibles según reglas actuales. Escribir datos, cerrar y abrir Agendar visita: nombre/celular/correo conservados, consentimientos sin marcar; mensaje/horario no transferidos. Elegir franja sin enviar solicitudes reales salvo validación humana planificada.
4. Reservado: sin botones habilitados ni acceso a formularios de contacto/visita. Probar sin horarios y propiedad que deja de admitir visitas; errores visibles sin aparentar éxito.
5. Similares del mismo tipo, excluyendo actual; priorizar misma operación y mostrar su etiqueta al incluir otra. En terreno único, omitir fila vacía. Tarjetas abren nueva pestaña como catálogo.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación **Pendiente**; evidencias automáticas en evidence/HU11-ux/ no completan esta tabla ni sustituyen prueba humana.

### 2026-11-17 · Codex con Sebas · activación de siete demos en db.sqlite3 · rama `feat/URB-14-HU-11-ficha-detalle`

- **Autorización:** Sebas solicita usar la base habitual y autoriza sustituir los ejemplos anteriores si se mantienen los mismos usuarios y contraseñas. Cambio de datos demo/entorno, soporte DT-14 a HU-11 y fixes relacionados; no nuevo avance de HU.
- **Hecho:** detenido exclusivamente Django local de Urbanex en puerto 8000, verificando proceso/ancestros por entorno backend-56_nAkxj y runserver. Backup completo de 28 inmuebles en evidence/HU11-operacion/backup-28-20261117-2b58429f.sqlite3. Copia preparada de siete, cuentas comparadas y registros auxiliares de cuenta preservados; sustitución de backend/db.sqlite3 con todas las conexiones cerradas. No borrados SQL de historial protegido de la base anterior ni eliminación de fotos/Cloudinary.
- **Comprobación:** mismos 3 usuarios, IDs, hashes de contraseña y todos sus campos idénticos; 1 registro de activación y 15 de recuperación conservados. Activa: 7 propiedades, 4 ventas/3 alquileres y foreign_key_check sin errores. Configuración habitual pipenv run (sin variables adicionales) confirma SQLite y backend/db.sqlite3; API catálogo HTTP 200/count 7. Backend reiniciado con pipenv run python manage.py runserver, respuesta HTTP real 200/count 7. No se imprime credencial ni contenido de .env.
- **Incidencia corregida:** primer intento de sustituir falló WinError 32 porque una conexión de verificación al staging seguía abierta; original intacta. Repetición con cierres explícitos y comprobación del backup terminó correctamente. Sin nuevos cambios de código, suites previas 400 backend/43 frontend OK no repetidas por sustitución de datos; ver Estándares §4.
- **Siguiente paso:** Sebas recarga catálogo y valida visualmente ejemplos, operaciones y terrenos; usa su cuenta habitual. Inicio normal sin SQLITE_DB_PATH adicional. Backup anterior se conserva; no aplicar migraciones en Supabase, no subir DB/backup. Sin commit/push/PR.

### 2026-11-17 · Codex con Sebas · HU-11: atribución de fixes por historia · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** Sebas pide distinguir cambios propios de HU-11 de fixes a otras HU/URB. Se agrega traza en Estado/Deuda/GPS/USM/Avance. Sin IDs FX nuevos, código o estados humanos modificados.
- **Precisiones:** operation_type y alta explícita (fix HU-01/URB-05, deuda DT-19); terrenos (fix HU-05/URB-08); edición con historial (fix HU-09/URB-09); filtro/tarjetas (fix HU-10/URB-16); comparables (fix HU-04/URB-10); rechazo de mezcla/snapshot (fix HU-06/URB-11); metadatos (fix HU-12/URB-17). Ficha/galería/texto de precio pertenecen a HU-11/URB-14. Cloudinary y demos son soporte transversal DT-69/DT-14.
- **Publicación HU-53/URB-15:** no se añadió chequeo independiente de operación en PropertyPublishView/get_missing_publication_requirements. El alta exige operación y el constraint limita el campo a venta/arriendo; el publicador recibe ese dato válido. No afirmar que se agregó un requisito/mensaje independiente en la publicación. Original sin migrar; copia/muestra sí probadas.
- **Comprobación:** solo documentación, sin repetir suites; anteriores de esta sesión 400 backend/43 frontend OK y checks registrados. Revisión humana Pendiente; siguiente paso revisar alcance cruzado antes del PR. Sin commit/push/PR.

### 2026-11-17 · Codex con Sebas · HU-11: operación, terrenos y muestra de siete · rama `feat/URB-14-HU-11-ficha-detalle`

- **Decisiones recibidas:** Sebas confirma que los registros actuales son Venta; se incorpora Venta/Alquiler mensual, terrenos sin habitaciones/baños y siete ejemplos en total. Fase 0 ampliada aprobada para selector de base SQLite; archivos compartidos avisados. Sin borrar registros anteriores.
- **Hecho:** operation_type en modelo/API/contrato, operación explícita en alta, filtro/URL/etiquetas de catálogo y precios de venta o alquiler por mes en registro/tarjetas/ficha/metadatos. Regreso al catálogo azul. Terrenos se normalizan a cero con constraint y se ocultan campos en interfaz. Comparables y motor separan operaciones y las guardan en nuevos snapshots; históricos intactos. Cambio de operación con publicación/avalúos bloqueado mientras se decide su revisión.
- **Migración:** users.0010 nueva, sin editar aplicadas. git fetch y git pull --ff-only origin develop: Already up to date, base 6e0caca. Remotos revisados sin users posterior a 0009 (trabajo local ajeno No verificado). Probada en copia evidence/HU11-operacion/migracion-0010.sqlite3: 28 ventas, terrenos inválidos 0; IDs/precios conservados, 29 imágenes/27 avalúos/26 documentos conservados. Hash de backend/db.sqlite3 sin cambios y aún sin columna nueva: no se migró la base de trabajo ni Supabase.
- **Muestra:** evidence/HU11-operacion/demo-7.sqlite3, cuatro ventas (casa/departamento/local/terreno) y tres alquileres (casa/departamento/local), siete disponibles publicados mediante HU-53. API catálogo HTTP 200/count 7, terrenos inválidos 0. Cuentas existentes copiadas localmente sin imprimir credenciales o cambiar contraseñas; archivos demo nuevos en almacenamiento local, sin subidas Cloudinary. El primer poblado se detuvo por DEBUG=False; repetido con DEBUG=True terminó correctamente, sin sobrescribir la base original.
- **Comprobaciones:** primera focalizada 70 pruebas: 2 fallos por altas sin campo nuevo y 1 etiqueta de clase inexistente, corregidos. Comprobación rápida completa con MD5 solo en proceso de test: 397 OK en 9.745s antes de añadir tres pruebas de avalúos; suite final normal en Estándares §4. Frontend 43/43, TypeScript/ESLint/build exit 0 y un aviso previo; sin dependencias nuevas.
- **Resultado final:** suite con hashers habituales 400 OK en 355.829s, exit 0; makemigrations --check --dry-run sin cambios, exit 0; foreign_key_check sin errores en copia y muestra; diff --check exit 0. Base original SHA sin cambios, 28 registros y sin columna nueva; no aplicada a Supabase. Revisión humana y PostgreSQL pendientes.
- **Falta/siguiente paso:** iniciar backend con SQLITE_DB_PATH apuntando a la muestra (guía GPS), comprobar venta/alquiler/terreno en móvil/escritorio, revisar migración con Pablo antes de ambientes compartidos. PostgreSQL No ejecutado (DT-68), Anexo 2 POR CONFIRMAR, HU-11 en Pruebas sin puntos nuevos. Barra fija, formularios bajo demanda y similares siguen como siguiente etapa UX, no incluidos en esta implementación de base. Sin commit/push/PR.

#### Venta/Alquiler y siete demos · validación humana Pendiente

1. Arrancar backend local con base demo según GPS y volver a iniciar sesión; catálogo debe mostrar siete inmuebles. Original de 28 conservada, sin aplicar migrate sobre ella.
2. Filtrar Venta → cuatro; Alquiler → tres, con USD/mes; recargar URL y comprobar conservación del filtro/orden y distribución de precios del conjunto elegido.
3. Abrir terreno: sin habitaciones/baños en tarjeta/ficha/edición. Abrir casa/departamento/local y revisar características coherentes.
4. Registrar nuevo inmueble: exige elegir operación; comprobar precios en registro/catálogo/ficha/metadatos. No intentar reclasificar una propiedad publicada o con avalúos sin decisión sobre su historial.
5. Revisar copia de migración y nueva users.0010 con Pablo. La prueba técnica de copia no autoriza migraciones en Supabase ni sustituye suite PostgreSQL local/desechable.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación **Pendiente**; móvil/visual No verificado. Sin aprobar V ni asignar ID nuevo.

### 2026-11-17 · Codex con Sebas · HU-11: foto principal completa dentro del marco · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** corrección explícita de Sebas: principal de ficha usa object-contain en marco 4:3 para mostrarla completa sin deformar; franjas libres permitidas. Miniaturas y collage sin cambios. Una clase en PropertyGallery más seguimiento.
- **Comprobado:** npm test 41/41; TypeScript/ESLint/build exit 0, un aviso previo de SiteNav; diff --check exit 0. Backend no repetido, sin cambios desde 391 OK/check sin cambios de esta sesión. PostgreSQL No ejecutado (DT-68).
- **Falta/siguiente paso:** Sebas comprueba foto vertical/horizontal completa en escritorio y móvil. Visual No verificado; validación humana Pendiente, HU-11 en Pruebas. Sin commit/push/PR, dependencias o migraciones nuevas.

### 2026-11-17 · Codex con Sebas · HU-11: formato uniforme y collage separado · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** corrección explícita de Sebas dentro del alcance aprobado: proporción natural solo en collage; principal vuelve a marco 4:3 y miniaturas a tamaño uniforme. Collage conserva alto natural, ahora con 8 px de separación y relleno exterior. Se mantiene navegación, centrado, disposición y adaptación móvil. Solo PropertyGallery y seguimiento.
- **Comprobado:** npm test 41/41; TypeScript/ESLint exit 0, un aviso previo; build y diff --check registrados en Estándares §4. Backend sin cambios desde 391 OK/check sin cambios de esta sesión, no repetidos. PostgreSQL No ejecutado (DT-68).
- **Pendiente/siguiente paso:** Sebas revisa el marco de ficha y separación suave del collage en escritorio/teléfono. Visual No verificado; validación humana Pendiente, HU-11 en Pruebas, Anexo 2 POR CONFIRMAR. Sin commit/push/PR ni nuevas dependencias.

### 2026-11-17 · Codex con Sebas · HU-11: proporciones y navegación de ficha · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** Sebas aclaró imágenes izquierda/datos derecha y navegación dentro de la ficha, no en tarjetas; Fase 0 y ok recibidos. Se invierten columnas de escritorio manteniendo fotos primero en móvil. Galería permite flechas, teclado, miniaturas y gesto horizontal sin interceptar scroll vertical; miniaturas centradas si caben y desplazables si no. Clic principal conserva collage blanco. Imágenes con proporción natural y sin recorte; collage sin relleno, separación o leyendas visibles. Catálogo/nueva pestaña sin cambios.
- **Técnica:** dos archivos de código (PropertyGallery y página de detalle). Se usan img nativas para respetar alto natural sin dimensiones impuestas; lazy loading en miniaturas/collage, alt descriptivo sin leyenda de demostración. No se modifica el caption guardado. API no aporta dimensiones, por lo que la altura se define al cargar; CLS/experiencia móvil real No verificado. Sin backend, dependencias o cambios de almacenamiento.
- **Resultados:** frontend 41/41, TypeScript/ESLint/build exit 0, un aviso previo de SiteNav; diff --check exit 0. Backend no repetido: sin cambios desde 391 OK/check sin cambios de esta sesión, sqlite confirmado entonces. PostgreSQL No ejecutado (DT-68). Visual/gestos/teléfono No verificado; validación humana Pendiente.
- **Siguiente paso:** Sebas revisa escritorio y móvil, fotos verticales/horizontales, navegación sin abrir collage, centrado de miniaturas y cierre/Escape/scroll. HU-11 en Pruebas, Anexo 2 POR CONFIRMAR y auditoría pendiente. Sin commit, push o PR.

#### HU-11 · proporciones y móvil · validación humana Pendiente

1. Escritorio: comprobar galería izquierda/datos derecha. Móvil: galería arriba, datos debajo y página sin desbordamiento horizontal.
2. Probar una foto vertical y otra horizontal: sin recorte o marco cuadrado en principal, miniaturas y collage. Confirmar ausencia de leyendas visibles, margen/relleno/separación entre imágenes del collage.
3. Cambiar principal con flechas, miniaturas y teclado sin abrir collage. En teléfono, deslizar horizontalmente para cambiar foto y verticalmente para recorrer la página; el gesto horizontal no debe abrir collage accidentalmente.
4. Con pocas fotos comprobar miniaturas centradas; con muchas, desplazamiento horizontal sin cortar el acceso a primera/última. Pulsar principal para abrir collage; recorrerlo, cerrar con Escape/Cerrar y comprobar foco y scroll.
5. Revisar carga lenta, foto fallida y cero/una foto. Evaluación visual/CLS y gestos reales Pendiente; no equivalen a aprobación de tipos/build.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación **Pendiente**, sin V nueva ni aprobación del agente.

### 2026-11-17 · Codex con Sebas · HU-11: disposición y collage · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** Fase 0 y ok de Sebas. Tarjeta completa abre ficha en nueva pestaña, con aviso accesible; datos a izquierda y fotos a derecha en escritorio, fotos primero en móvil. Debajo, descripción, características, interés y visitas en una columna. Volver al catálogo compacto; estado sobre foto con punto verde Disponible o ámbar Reservado, también en catálogo. Miniaturas 160×112/192×128 px. Clic abre collage blanco de dos columnas (una móvil), con scroll hacia foto seleccionada, sin botón Ampliar, contadores ni navegación una por una; Escape y foco nativo conservados.
- **Archivos:** PropertyCard, PropertyGallery y página pública de detalle, más seguimiento. Sin cambios de API, almacenamiento, modelos, dependencias ni permisos. Metadatos, contacto/visitas condicionales y borrado anterior conservados. Solo datos existentes, sin ampliar DT-19.
- **Resultados:** línea base sqlite 391 OK (530.749 s) y migraciones sin cambios, ambos exit 0; frontend 41/41 y TypeScript/ESLint/build exit 0, un aviso previo de SiteNav; detalle en Estándares §4. Backend no repetido tras presentación porque no cambió. Playwright/Puppeteer no disponibles; interacción visual **No verificado**, validación humana **Pendiente**. PostgreSQL No ejecutado (DT-68).
- **Falta y siguiente paso:** Sebas comprueba pestaña nueva, disposición escritorio/móvil, collage, scroll, cierre y foco. Anexo 2 POR CONFIRMAR, HU-11 en Pruebas sin puntos nuevos, auditoría en chat nuevo antes de PR. Sin commit, push o PR.

#### HU-11 · rediseño 2026-11-17 · validación humana Pendiente

1. En catálogo filtrado, pulsar tarjeta y comprobar ficha en nueva pestaña, manteniendo el catálogo abierto y un solo enlace por tarjeta; verificar anuncio accesible de nueva pestaña.
2. En escritorio comprobar datos izquierda/fotos derecha, link de regreso compacto, estado sobre esquina superior izquierda y punto verde/ámbar con texto en catálogo y ficha.
3. Comprobar que principal y miniaturas grandes abren collage blanco; varias fotos visibles en escritorio, scroll vertical y posicionamiento próximo a foto pulsada. Sin Ampliar, Foto X de Y o controles una por una.
4. Con teclado abrir, enfocar área de scroll, desplazar galería, cerrar con Escape y comprobar retorno de foco/scroll. Repetir en móvil; verificar ausencia de desbordamiento horizontal de página y miniaturas desplazables.
5. Revisar descripción y características inferiores, contacto/visitas solo Disponible, una/sin fotos y foto fallida. No enviar solicitudes reales para esta comprobación de presentación.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación **Pendiente**, sin V nueva ni aprobaciones del agente. Guardar evidencia local por criterio definitivo tras cotejar Anexo 2.

### 2026-11-16 · Codex con Sebas · HU-11: tarjeta completa como enlace · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** ajuste aprobado por Sebas: PropertyCard tiene un único Link que envuelve foto y datos hacia `/properties/<id>`; se eliminan los enlaces interiores y se conserva foco visible. Solo ese archivo de código y documentación de seguimiento. Cloudinary sin cambios adicionales.
- **Resultados:** npm test 41/41; TypeScript, ESLint y build exit 0; cero errores y un aviso previo de SiteNav; diff --check exit 0. No se repite backend ni migraciones al no haber cambios desde 391 OK y check sin cambios registrados en esta sesión. PostgreSQL No ejecutado (DT-68). Sin dependencias ni pruebas nuevas para este ajuste de estructura.
- **Pendiente:** revisión humana en `/properties`: pulsar foto, precio, título y espacio interior; comprobar mismo destino y una parada de Tab por tarjeta con Enter para abrir. Validación Pendiente, sin tabla humana completada ni V nueva. HU-11 en Pruebas; Anexo 2 POR CONFIRMAR.
- **Siguiente paso:** Sebas comprueba la tarjeta. Sin commit, push ni PR. Breakpoints Cloudinary, organización por inmueble y limpieza general de huérfanos siguen pendientes; no se amplía almacenamiento en este ajuste.

### 2026-11-16 · Codex con Sebas · HU-11: fixes de imágenes y nav · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** Fase 0 y ok de Sebas para enlace de foto del catálogo a ficha, ampliación nativa con teclado/Escape, retirada del nav repetido y eliminación de fotos guardadas con confirmación inmediata. Backend owner/admin, destino validado y última foto publicada protegida. Borrado local/remoto con manejo de fallo 503. DT-10 Resuelto en código; validación Pendiente. Sin dependencias ni migraciones nuevas.
- **Comprobado:** SQLite local registra foto Cloudinary 29 del inmueble 1; petición pública HTTP 200 image/png, muestra 1024 bytes (primer intento sin red URLError, repetido con red autorizada). Archivos locales: backend/media/properties/images, 42 al consultar; cero referencias compartidas entre filas. Sin leer `.env`, sin subir o borrar imágenes reales. Línea base 383 OK (300.514 s); focalizadas 17/17 (0.114 s), frontend 41/41, TypeScript/ESLint/build exit 0 y un aviso previo. Suite final en Estándares §4.
- **Resultado final:** motor sqlite confirmado; suite completa 391 OK en 258.814 s, exit 0; check de migraciones sin cambios, exit 0; diff --check exit 0. Sin aprobación visual del agente ni cambio a Listo. El bloqueo de fila del borrado coincide con el existente en PropertyPublishView; concurrencia PostgreSQL No verificado.
- **Falta:** revisión humana de los fixes y Anexo 2 POR CONFIRMAR; PostgreSQL No ejecutado. DT-69/DS-20 siguen vigentes. No se implementa transacción distribuida de archivo/BD ni limpieza general de huérfanos. Sin commit, push ni PR.
- **Siguiente paso:** Sebas prueba fotos de un inmueble de prueba: clic desde catálogo, ampliación/cierre, un solo nav y eliminación/reemplazo. No aprobar V ni sumar puntos automáticamente; auditoría de solo lectura en chat nuevo antes de PR.

#### HU-11 · fixes · validación humana Pendiente

1. En `/properties`, pulsar la foto de una tarjeta y comprobar apertura de `/properties/<id>` con un solo nav.
2. Ampliar foto, recorrer con botones/flechas, recorrer foco con Tab y cerrar con Escape; comprobar retorno de foco y scroll, también en móvil.
3. En Multimedia de un inmueble de prueba con varias fotos, cancelar una confirmación de borrado y comprobar conservación; confirmar otra y verificar desaparición tras recargar. La acción es inmediata, incluso si después se cancela la edición. Usar fotos descartables.
4. En Disponible/Reservado con una sola foto, comprobar rechazo; guardar reemplazo y luego borrar la equivocada. Probar cuenta de otro asesor sin acceso, propietario y admin.
5. Comprobar tanto foto local como Cloudinary con datos de prueba; fallo de almacenamiento no debe aparentar éxito ni quitar referencia. Los tests automáticos simulan este fallo sin alterar claves reales.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación: **Pendiente**. Interacción visual del agente **No verificado**. Evidencia humana local en evidence/, por criterio definitivo tras cotejar Anexo 2.

### 2026-11-16 · Codex con Sebas · HU-11: proveedor local/Cloudinary · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** Sebas autorizó ampliar HU-11 a almacenamiento configurable. `config/media_storage.py` y settings compartido agregan selección local/Cloudinary para nuevas fotos, conservando URLs de ambos proveedores y el storage documental privado. SDK cloudinary 1.47.0 + six 1.17.0, sin cambios de versiones previas. Sin modelos ni migraciones nuevas. Guía de variables en GPS; `.env` no leído ni editado y `.env.example` no recreado.
- **Pruebas:** nueve pruebas focalizadas OK en 0.060 s, con Cloudinary simulado. Primera ejecución 9 pruebas, un error por transacción de la prueba de fallo; corregida aislando la petición. Suite completa y check de migraciones registrados en Estándares §4 al terminar. Un intento de consultar versión desde la raíz terminó PackageNotFoundError por seleccionar otro entorno; repetido desde backend confirmó 1.47.0. Sin dependencias instaladas en el entorno raíz.
- **Resultado final:** motor sqlite confirmado; suite completa 383 OK en 154.942 s, exit 0; makemigrations --check --dry-run sin cambios, exit 0; diff --check exit 0. Frontend no se modificó en la ampliación, se conserva el registro de esta sesión sin repetirlo. PostgreSQL No ejecutado (DT-68). Mocks no acreditan funcionamiento de una cuenta real.
- **Falta:** configurar cuenta localmente, subida real y validación humana Pendiente; Anexo 2 POR CONFIRMAR. DT-69/INF-02 siguen abiertos (documentos Supabase, archivos locales existentes y despliegue). No se automatiza migración de fotos ni limpieza de huérfanos. Sin commit, push ni PR.
- **Siguiente paso:** Sebas configura las variables en su entorno y reinicia Django; sube una foto de prueba desde el registro/edición, abre catálogo/ficha y verifica HTTPS. Cambiar nuevamente a local y comprobar las fotos de ambos proveedores. Conservar fotos antiguas; no pedir ni compartir secretos.

#### HU-11 · ampliación Cloudinary · validación humana Pendiente

1. Con `MEDIA_PROVIDER=local`, subir una foto y comprobarla en catálogo/ficha.
2. Configurar Cloudinary localmente y reiniciar; subir otra foto y comprobar URL HTTPS y visualización en galería. Confirmar que las fotos locales anteriores siguen visibles.
3. Volver a local, reiniciar y comprobar que la foto remota continúa visible.
4. Comprobar que el expediente no se publicó en el proveedor de fotos. No ejecutar borrados remotos ni migraciones de archivos para esta validación.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación: **Pendiente**. No se asigna un nuevo V hasta cotejar criterios literales y disponibilidad del ID en ramas remotas.

### 2026-11-16 · Codex con Sebas · HU-11: ficha y galería · rama `feat/URB-14-HU-11-ficha-detalle`

- **Hecho:** rama creada desde `origin/develop` `6e0caca`, carpeta limpia antes de iniciar y Fase 0 aprobada por Sebas. Galería con miniaturas, teclado, leyendas, contador y errores; ficha con estado, precio referencial y parqueaderos. Dos regresiones backend agregadas. Se mantienen metadatos y controles existentes de contacto/visitas.
- **Falta:** criterios literales del Anexo 2 POR CONFIRMAR; validación humana Pendiente y auditoría en chat nuevo antes de PR. Cloudinary no está configurado: las fotos siguen en almacenamiento local. DT-19/DT-111 sin ampliar y DT-157 solo parcialmente atendido. Sin dependencias, migraciones, commit ni push.
- **Siguiente paso:** Sebas revisa la ficha y decide si Cloudinary se prepara como tarea separada o mediante ampliación explícita de Fase 0. Resultados técnicos de esta sesión en Estándares §4; no constituyen aprobación humana.
- **Resultados:** SQLite confirmado; línea base 372 OK y final 374 OK (199.814 s); check de migraciones sin cambios; frontend 41/41, TypeScript/ESLint/build exit 0, un aviso previo. PostgreSQL No ejecutado (DT-68). Build inicial de línea base falló por fuentes y se repitió con red. Después del build final solo se corrigieron tres textos; detalle en Estándares §4. Revisión visual No verificado.

#### HU-11 · Validación humana Pendiente (sin ID nuevo)

Pasos propuestos sobre el alcance provisional RF-01; cotejar con Anexo 2 antes de asignar evidencia final por criterio:

1. Desde el catálogo, abrir una propiedad Disponible con dos fotos; comprobar título, ubicación, precio referencial USD, descripción y cuatro características.
2. Seleccionar miniaturas y recorrer con botones/flechas de teclado; comprobar foto, leyenda, contador y foco visible, también en pantalla móvil.
3. Abrir una ficha sin fotos y una con URL de imagen fallida; comprobar avisos sin impedir leer los datos.
4. Abrir Reservado: comprobar badge y ausencia de contacto/visitas; no exigir HU-13 en este alcance.
5. Abrir un id inexistente/no público y detener la API para diferenciar no encontrado de fallo de conexión. Comprobar metadatos HU-12 y controles existentes sin completar solicitudes reales.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local |
|---|---|---|---|---|

Validación: **Pendiente**. Evidencia en `evidence/`, una por criterio definitivo; no se han realizado ni atribuido pruebas humanas.

### 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9` (lote 9: auditoría §11 del PR #34 y sus hallazgos)

**Hecho**
- **Auditoría §11** del PR #34 sobre `ea47cd6` (Claude Code, solo lectura): **Apto para PR**, 5 hallazgos que no bloquean. Registro y números en Estándares §4.
- Fase 0 de los hallazgos con el ok de Pablo (2026-12-16), sin cambiar el comportamiento del código:
  - (1) **DT-194** (P3, Potencial): posible carrera entre el rechazo de un documento y el cierre en PostgreSQL. Sin corregir por decisión de Pablo; se cierra con una prueba de concurrencia en PostgreSQL antes del despliegue.
  - (2) y (3) 4 pruebas nuevas en `backend/apps/opportunities/tests.py`: correo fallido que conserva el rechazo y queda en el log; oportunidades en Cierre y Perdida sin alertas; aprobar o rechazar sin sesión; bloqueo de 19:00 a 23:59 de Ecuador sin pasar `today`.
  - (4) Nota en **DS-57**: rechazado y vencido a la vez se muestra "Rechazado" (regla confirmada por Pablo).
  - (5) Constancia en DS-57 y GPS: según Pablo, avisó a Sebas por WhatsApp el 2026-12-13 que el lote 9 toca `backend/apps/documents/`.
- Primero las 4 pruebas nuevas (`Ran 4 tests`, OK); después la suite completa: `Ran 581 tests in 1213.612s`, **OK**; `makemigrations --check` sin cambios. Frontend sin cambios. PostgreSQL No ejecutado (Nivel 1, DT-68).
- Commits de pruebas y de documentación, push y 2 comentarios en el PR #34 por orden de Pablo (2026-12-16). El PR ya estaba listo: Pablo lo pasó de borrador a listo el 2026-12-16 a las 06:09 UTC (lo confirmó él; el comentario 2 del PR lo menciona como errata de esta nota, ya corregida).

**Falta**
- Avisar a Sebas de **DT-190** (pendiente, según Pablo).
- **DT-194** antes del despliegue (prueba de concurrencia en PostgreSQL).
- **Arriendo: No verificado** hasta el PR #30.

**Siguiente paso**
- Pablo revisa y fusiona el PR #34 hacia `develop` (el PR lo abre y lo fusiona la persona, `AGENTS.md` §5).

### 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9` (lote 9: registro de la Ronda 12, push y PR en borrador)

**Hecho**
- Fase 0 con el ok de Pablo (2026-12-16). `origin/develop` sigue en `ba1edaa`, ya integrado: sin merge nuevo.
- **Ronda 12** (V-133 a V-138) registrada: 6 de 6 **Aprobado** por Pablo (2026-12-15, 23:26–23:55), V-137 con nota (23 en lugar de 25, comprobado con los datos). Capturas en `evidencias\lote9\` (10, revisadas); lo que no tiene captura dice "observado por Pablo, sin captura". Las capturas complementarias del 2026-12-16 que mencionó Pablo no estaban en `evidencias\lote9\` ni en las carpetas de imágenes al registrar: no se citan.
- **DT-164** (venta) y **DT-172**: **Resuelto**. Nuevos **DT-191** (ancla en la URL al recargar I-06A), **DT-192** (aviso de Perdida bloqueada sin contexto) y **DT-193** (texto fijo "Vendido o Arrendado"), P3, sin corregir.
- Observación c de Pablo (acentos del correo en la consola): no es un defecto, sin DT. El aviso "1 Issue" de Next.js de las capturas fue un login con usuario equivocado (según Pablo, 2026-12-16).
- Push de la rama y PR en borrador hacia `develop` por orden de Pablo (2026-12-16), con un comentario sobre el riesgo de choque con los PR de Sebas.
- Suite y resultados: Estándares §4 (2026-12-16). PR de Nivel 1: PostgreSQL No ejecutado (DT-68), sin video.

**Falta**
- **Auditoría §11** en un chat nuevo de solo lectura.
- **Arriendo: No verificado** hasta el PR #30.
- Avisar a Sebas de DT-190 y de los cambios en `apps/documents`.
- Despliegue: según Pablo, el profesor Eddy dijo el 2026-12-14 que se puede revisar la primera semana de enero; por ahora se sigue en SQLite y Supabase queda pendiente.

**Siguiente paso**
- Auditoría §11 del PR; después, que Pablo decida si pasarlo a listo.

### 2026-12-14 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9` (lote 9: HU-37 y HU-39, DT-164 y DT-172; desde `develop` `985184b`, worktree `Urbanex-lote9`)

**Hecho**
- Fase 0 y el ok de Pablo con sus decisiones (2026-12-13), registradas como **DS-57**.
- HU-37: el admin aprueba o rechaza documentos, con motivo y correo al rechazar. Bloqueo documental para pasar a Pendiente de cierre (DT-164) y para cerrar o registrar la comisión (DT-172). Vigencia con el día de Ecuador.
- HU-39 (URB-43): alertas calculadas al consultar y página "Alertas de documentos".
- `setup_documents_demo` (5 casos) y `setup_closing_demo` con los 5 documentos aprobados (opción a de Pablo).
- Commits: `91dc12d` vigencia · `4ea9660` servicios y pruebas · `ec9a603` API de documentos · `a8884ae` API de oportunidades y comando demo · `81fa0e7` pantallas · `28744f7` merge de `develop` `ba1edaa` (motor, sin conflictos) · `75102bc` prueba de punta a punta · más este commit de documentos.
- Nuevos **DT-189** (enlace en el menú) y **DT-190** (fecha UTC al publicar; responsable Sebas). **Ronda 12** (V-133 a V-138) redactada en Pendiente.
- Suite y resultados: Estándares §4 (2026-12-14).

**Falta**
- **Ronda 12:** la hace Pablo.
- **Auditoría §11** en un chat nuevo de solo lectura. Push y PR en borrador solo con la orden de Pablo.
- **Arriendo: No verificado** hasta el PR #30. **PostgreSQL:** No ejecutado (Nivel 1, DT-68).
- Avisar a Sebas de DT-190 y de los cambios en `apps/documents` (sin dueño en `AGENTS.md` §4).

**Siguiente paso**
- Ronda 12 (Pablo); luego la auditoría §11 y la orden de push.

### 2026-12-13 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80` (correcciones de la auditoría §11 del PR #32)
- **Antes de la auditoría:** Pablo pasó el PR #32 a **listo** el 2026-12-13 a las 16:44 (evento `ready_for_review` de las 21:44:29 UTC, por `P4bl1t0ck`; `gh api …/issues/32/timeline`). Se queda así.
- **Auditoría §11** (chat nuevo de solo lectura, 2026-12-13, sobre `806ed38`): **Apto con correcciones**, todas de documentación; registrada en Estándares §4.
- **Hecho:** Pablo avisó a Sebas el 13-dic a las 23:30 por WhatsApp (GPS §1, esta nota y el checklist del PR dicen lo mismo). `backend/db.backup-2026-12-11.sqlite3` movido fuera del repo, a `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\` (por orden de Pablo). Filas de V-123 a V-129: tachado "sin captura guardada", con la hora de las capturas (20:20–20:27, después de cada validación) y una línea de qué muestra cada una; igual en Estado de procesos (HU-04, HU-06, HU-08). V-132 a las ~21:00–21:05 y "sin captura (Nivel 1)". Nota de DS-56 en el criterio de HU-04; DS-55 en la fila C-02 de Avance §6; errata del paréntesis de más corregida (aquí, Estado de procesos HU-53 y Avance §5G).
- **Hallazgos sin DT nueva** (en Estándares §4): `.gitignore` solo ignora `backend/db.sqlite3`, no otros `*.sqlite3` (la regla va en la rama `docs/` de Pablo); clave JWT de 26 bytes; la etiqueta de "Mis propiedades" trae toda la lista de `/api/appraisals/` (`frontend/app/dashboard/page.tsx:320`).
- **Falta:** el merge (lo hace Pablo; no se fusiona desde aquí); C-02 con el tutor; repreguntas de C-13; Anexo 2 (HU-53); PostgreSQL No ejecutado (Nivel 1, DT-68).
- **Siguiente paso:** Pablo revisa el PR #32 y decide el merge.

### 2026-12-13 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80` (ronda del motor e integración de `develop`)
- **Hecho:** ronda V-123 a V-132 **completa**: 10 de 10 **Aprobado** por Pablo (2026-12-13), V-131 con observación; V-130 y V-131 con captura. Observaciones de la base: el registro manual de V-130 quedó aprobado (#1, $120.000) y #46 se publicó con un registro manual aprobado de $1.750.000. Nueva **DT-199** (mapa de ubicación al registrar una propiedad). Clave de Jira de HU-53 corregida a **URB-13** (nota en DS-56 y DT-174; los commits viejos con URB-15 no se reescriben). Observaciones de Pablo para DT-181 y DT-187, que llegan con `develop`.
- **Hecho después:** `develop` (`985184b`) integrado por merge (`8c5be62`; conflictos solo de documentos, conservando las dos partes; la sección del motor en Avance pasa a §5G). Pruebas en SQLite: 531 OK, `makemigrations --check` sin cambios, `npm test` 58/58, `tsc`, `eslint` y `build` exit 0 (Estándares §4). Notas fechadas en DT-181 y DT-187.
- **Hecho al final:** V-131 repetida por Pablo con #47, sin avalúo: **Aprobado** (capturas `V-131-1.png` a `V-131-4.png`); rutas de las capturas de V-123 a V-129 agregadas.
- **Falta:** ~~auditoría §11 del PR #32~~ hecha: **Apto con correcciones** (ver la nota de arriba); ~~aviso a Sebas antes del merge~~ **Pablo avisó a Sebas el 13-dic a las 23:30 por WhatsApp**; C-02 con el tutor; repreguntas de C-13; Anexo 2 (HU-53); PostgreSQL No ejecutado (Nivel 1, DT-68).
- **Siguiente paso:** auditoría §11 del PR #32 en un chat nuevo de solo lectura; la rama queda al día con `develop`.

### 2026-12-13 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8` (correcciones de la auditoría §11 del PR #31)
- **Hecho:** auditoría §11 sobre `160337a` (2026-12-12): **Apto con correcciones**. Corregido solo en documentos, sin cambios de código: claves de Jira HU-40 = URB-44 … HU-43 = URB-47 (nota en DS-54, Estado de procesos y Avance §5F; los commits viejos y la rama conservan URB-43 a 46); Ronda 11 sin capturas guardadas (Pablo no las tomó; carpeta `evidencias\` revisada el 2026-12-13), anotado en V-113 a V-122; celda de Sebas en `AGENTS.md` §4 devuelta a `develop` (rango DT-200..229 propuesto, pendiente de su ok); notas en las cabeceras viejas; **DT-188** (orden de la cola de cierre, sin corregir); auditoría registrada en Estándares §4; descripción del PR #31 actualizada por orden de Pablo.
- **Falta:** ok de Sebas al rango DT-200..229; video o GIF de V-122 y suite contra PostgreSQL (Nivel 2, DT-68); arriendo No verificado hasta el PR #30.
- **Siguiente paso:** Pablo pasa el PR #31 a listo cuando lo decida. Orden de merge: #31, después #32 (motor) y al final #30. El PR sigue en borrador.

### 2026-12-11 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80` (publicación sin avalúo obligatorio, DS-56; worktree `Urbanex-motor`)
- **Hecho:** Fase 0 y respuestas de Pablo (P1 a P6). **DS-56:** publicar ya no exige avalúo aprobado; sin él, alerta no bloqueante en el diálogo "¿Publicar?", en el aviso verde, como etiqueta en "Mis propiedades" y en el Expediente (`backend/apps/users/views.py` y `tests.py`, `frontend/app/dashboard/page.tsx`, `frontend/types/appraisal.ts`, `frontend/lib/appraisalReference.ts`). θ v1 sin cambios de valores: fuentes y estados en el documento del motor y notas en C-13, N-02, N-03 y N-05. Re-avalúo: ya existe (DS-06), sin DT nueva. Base de demo respaldada (`backend/db.backup-2026-12-11.sqlite3`) y recreada, sin cambio de ids. Backend 479 OK, `npm test` 54 OK, build, `tsc` y `eslint` sin errores; PostgreSQL No ejecutado (DT-68).
- **Falta:** validación visual V-123 a V-132 (Pablo, Pendiente; V-131 y V-132 al final, después de V-128); Pablo avisa a Sebas del cambio en `apps/users` antes del push; repreguntar a la empresa γ y la antigüedad del dato (C-13); actualizar el Anexo 2 de la tesis (criterio de HU-53); auditoría §11 antes de pasar el PR #32 a listo.
- **Siguiente paso:** Pablo hace la ronda V-123 a V-132 desde este worktree.

### 2026-12-11 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8` (Ronda 11 completa)
- **Hecho:** Ronda 11 completa, **10 de 10 Aprobado** por Pablo: V-117 a V-122 el 2026-12-11, con observaciones en V-117, V-119, V-121 y V-122. Inmueble #49 y oportunidad #13 de V-122, leídos de la base en modo solo lectura. Nuevos **DT-178** a **DT-187** (sin corregir); notas en **DT-164** (evidencia y los 5 documentos obligatorios para cerrar una venta, Marco, 2026-12-10, según Pablo) y **DT-172**. Línea base registrada en Estándares §4 (516 OK, SQLite). Solo documentación, sin cambios de código.
- **Falta:** auditoría §11 en un chat nuevo de solo lectura; video o GIF de V-122 (Nivel 2); PostgreSQL No ejecutado (Nivel 1, DT-68); arriendo No verificado hasta el PR #30.
- **Siguiente paso:** auditoría §11 del PR #31. Si sale apta, Pablo pasa el PR a listo. El PR sigue en borrador.

### 2026-12-08 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80` (motor de avalúos: C-02 y DT-80; worktree `Urbanex-motor`, desde `develop` `a13e8ab`)
- **Hecho:** Fase 0 (2026-12-07) y decisiones de Pablo registradas en **DS-55** (modifica DS-21). Motor: con 1-2 comparables calcula con confianza media, aviso y rango ±20 %; con 3-5, idéntico a `develop` (prueba con huella del snapshot), con rango ±10/±15 %; con 0, manual; corregida la división por cero con 1 comparable. I-11 e I-12: avisos, rango, aviso suave fuera de rango, comparables por título y ubicación con leyenda (DT-80), textos sin códigos (DT-176). Datos de demo: Pifo (0), Conocoto (1) y Calderón (2). Documentos: DS-55, C-02, C-13, DT-174 a DT-176, notas en DT-80, DT-168, N-02, N-03 y N-05 (cerrada), DS-21 §6 y §10, Estado de procesos, Avance de épicas, GPS y Estándares §4. Commits locales `6edcf53` (backend), `cd57f92` (pantallas), `4a96b6c` (demo sin comparables), `061583c` (rango sin centavos) y el de documentos; **sin push**. Suite final: 476 OK en SQLite, `npm test` 50/50 (Estándares §4).
- **Falta:** validación visual V-123 a V-130 (Pablo, Pendiente); confirmar C-02 con el tutor el 2026-12-09; integrar `develop` cuando entre el PR #30 de Sebas (choque esperado en `compute()` y en `subject_blocker()`); push y PR en borrador solo con orden de Pablo; auditoría §11; suite contra PostgreSQL (Nivel 1: No ejecutado, DT-68).
- **Siguiente paso:** Pablo hace la demo del 2026-12-09 desde este worktree (guía de V-123 a V-130) y decide el push.

### 2026-12-08 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8` (Ronda 11 parcial)
- **Hecho:** Ronda 11 del 2026-12-08 registrada (4 de 10): V-113, V-114 y V-115 **Aprobado** con observación; V-116 **Aprobado**. Nuevo **DT-177** (precio final acordado tras el cierre, sin corregir; DT-174 a DT-176 reservados para la rama del motor). Paso para ver el inmueble corregido en V-115, V-119 y V-120. Orden de la cola y color del aviso: solo nota en V-113. Solo documentación, sin cambios de código.
- **Falta:** V-117 a V-122 (Pablo); auditoría §11; PostgreSQL No ejecutado (Nivel 1, DT-68); arriendo No verificado hasta el PR #30.
- **Siguiente paso:** terminar la Ronda 11. El PR #31 sigue en borrador.

### 2026-12-07 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8` (lote 8: HU-40 a HU-43, desde `develop` `a13e8ab`, worktree `Urbanex-lote8`)

**Hecho**
- Fase 0 y el ok de Pablo con sus decisiones, registradas como **DS-54**, más **C-12**.
- HU-40 (confirmar el cierre y devolver al asesor), HU-41 (acuerdo de comisión inmutable), HU-42 (revertir la reserva) y HU-43 (reabrir el cierre), con una sola migración: `opportunities/0005`.
- Recuadro "Cierre (administrador)" en I-06A y botón "Cola de cierre", ambos solo para el admin.
- Comando `setup_closing_demo` y **Ronda 11** (V-113 a V-122), en Pendiente.
- DT-168 parcial.
- Commits por capa: `ec19e21` modelo · `e0c42eb` API y pruebas · `5058971` comando demo · `a079a51` frontend · más este commit de documentos.
- Suite y resultados: Estándares §4 (2026-12-07).
- **IDs (ok de Pablo, 2026-12-07):** bloque DT-170..199 para Pablo y DT-200..229 para Sebas (después de su DT-127..139); DS y V siguen correlativos. H1 a H4 quedaron como DT-170 a DT-173, y la tabla de `AGENTS.md` §4 se actualizó en un commit aparte.
- Pruebas nuevas al final de `frontend/lib/opportunityPipeline.test.mjs` (autorizado por Pablo). Push de la rama y PR en **borrador** hacia `develop`, por orden de Pablo.

**Falta**
- **Arriendo: No verificado** hasta que el PR #30 entre a `develop`. Entonces hay que integrar, quitar el valor por defecto de `operation_of()` y añadir las pruebas de arriendo.
- **Ronda 11:** la hace Pablo.
- **Auditoría §11:** en un chat nuevo de solo lectura.
- **PostgreSQL:** No ejecutado (Nivel 1, DT-68). Falta revisar el orden de bloqueos de `finalize_closing()`.

**Siguiente paso**
- Ronda 11 (Pablo); luego la auditoría §11 y, si sale apta, Pablo pasa el PR a listo.

### 2026-12-02 (noche, después de la auditoría) · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7` (correcciones de la auditoría §11 del PR #29)
- **Hecho:** auditoría §11 (chat de solo lectura) sobre `4ea794e`: **Apto con correcciones**, ninguna bloqueante. Decisiones de Pablo como adenda de **DS-53** (Deuda §4). Aplicadas: (1) DT-31 Resuelto; (2) `register_reservation()` impide una segunda reserva aunque el inmueble se retire, se reactive y se publique (409 `property_reserved`); (3) reprogramar y pedir franjas para reprogramar con el inmueble Reservado responden 409 `property_reserved`, y la visita se puede cancelar; (4) descarga del frontend con `revokeObjectURL` diferido; (6) `db_respaldo_v110.sqlite3` sigue en `backend/` (Pablo lo deja ahí, ya tiene su respaldo) y nunca se commitea. Pendiente (5): concurrencia en la suite de PostgreSQL de Nivel 2 (DT-68). Pruebas nuevas: 3 (1 en `apps.opportunities.tests`, 2 en `apps.visits.tests`); con el código anterior fallan (5 fallos), salvo la de cancelar desde el enlace, que protege lo que ya funcionaba. Suite: Estándares §4 (2026-12-02). Commits `a3e15dd` (código) y el de documentación; push de esta rama; comentario de la auditoría publicado en el PR #29 (orden explícita de Pablo, solo ese comentario).
- **Pendiente de acordar con Sebas:** el nuevo rango DT de Pablo; ignorar los respaldos `*.sqlite3` en `.gitignore` (compartido).
- **Falta:** Pablo marca el PR #29 como listo y hace el merge en GitHub con "Create a merge commit". Después: HU-35 y HU-36 a **Listo** en los documentos y en Jira. Suite contra PostgreSQL: No ejecutado (Nivel 1, DT-68).
- **Siguiente paso:** merge del PR #29 (Pablo).

### 2026-12-02 (noche) · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7` (Ronda 10 completa, PR #29 en borrador)
- **Hecho:** Ronda 10 cerrada: V-104 a V-112 **Aprobado** por Pablo (V-107 en una fila nueva tras `51db8d2`; V-108 con una observación en (c)). DT-158 y DT-163 validados. Observación de V-108 (c) registrada **sin ID** en Deuda §3 (causa probable en `SiteNav.tsx`, Potencial; no bloquea el merge, decisión de Pablo). Suite sin cambios de código: 461 OK en SQLite, frontend 46/46 (Estándares §4). Commit solo de documentos, push de esta rama y cuerpo del PR #29 actualizado (sigue en borrador, sin revisores).
- **Falta:** auditoría §11 en un chat nuevo de solo lectura; luego Pablo marca el PR como listo y se hace el merge por PR. Acordar con Sebas el nuevo rango DT (para dar ID a la observación de V-108 (c)). Suite contra PostgreSQL: No ejecutado (Nivel 1, DT-68).
- **Siguiente paso:** auditoría §11 del PR #29.

### 2026-12-02 · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7` (Ronda 10 parcial y corrección de V-107)
- **Hecho:** Ronda 10 del 2026-12-01 registrada (7 de 9): V-104, V-105, V-106, V-110, V-111 y V-112 **Aprobado**; V-107 **Fallido** (rechazada por Pablo, parcial). Corrección de V-107 en `51db8d2`: la descarga de una versión reemplazada respondía 404 porque `get_queryset()` dejaba solo la vigente también en el detalle y la descarga; ahora ese filtro aplica solo al listado. Corrige también el expediente de HU-03, que usa el mismo código (decisión de Pablo). Pruebas nuevas: 2 (transacción y expediente; los ajenos siguen con 404). Suite: ver Estándares §4 (2026-12-02). Observaciones registradas: **DT-169** (colores de estado Disponible/Reservado, la parte del catálogo para Sebas, y control para adjuntar en I-06A); notas en DT-167 (la ficha ya oculta los formularios con el inmueble Reservado) y DT-168 (también "RF-07", "HU-37" y "HU-42" en avisos). Commits por orden de Pablo, push solo de esta rama y PR en **borrador** hacia `develop` (orden de Pablo, 2026-12-01).
- **Rango de DT agotado:** el rango de Pablo (DT-140..169, AGENTS §4, DS-33) quedó agotado con **DT-169**. Antes del siguiente DT hay que acordar con Sebas un rango nuevo (decisión DS) y agregarlo a la tabla de AGENTS §4.
- **Respaldo local:** `backend/db_respaldo_v110.sqlite3` (respaldo de Pablo tras V-110) no está en `.gitignore` y no entra en ningún commit; Pablo lo saca de la carpeta.
- **Falta:** V-108 y V-109, y repetir la descarga de la versión 1 en V-107 (Pablo, 2-dic); auditoría §11 antes de marcar el PR como listo; suite contra PostgreSQL (Nivel 1: No ejecutado, DT-68).
- **Siguiente paso:** completar la Ronda 10; luego la auditoría §11 en un chat nuevo de solo lectura y, si sale "Apto", Pablo marca el PR como listo.

### 2026-11-28 · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7` (lote 7, desde `develop` `0b846fa`)
- **Entorno:** worktree `C:\Users\Pablo\Desktop\Urbanex-lote7`; `backend/.env` copiado de la carpeta principal (`DB_ENGINE=sqlite`, correo `console`); base SQLite nueva con `migrate` y los datos de prueba; entorno Python ya instalado (mismo `Pipfile.lock`).
- **Hecho:** Fase 0 aprobada por Pablo con sus decisiones (DS-53). HU-35: `ReservationDeposit` (migración `opportunities.0004`), `register_reservation()` y `POST /api/opportunities/<id>/reservation/` (abono, oportunidad Reservada e inmueble Reservado en una transacción; 409 `property_reserved`), congeladas calculadas, 409 en las franjas, la solicitud y la visita coordinada, y la secuencia completa de RF-06 sin el atajo (C-09). HU-36: `Document.opportunity` con la regla "exactamente uno" (migración `documents.0003`), tipo "Comprobante de abono", `GET/POST /api/documents/?opportunity=` (ajeno 404), sección en I-06A. DT-158 (Perdida bloqueada con reserva) y DT-163 (correo al asesor de la visita) resueltos en código. Comando `setup_reservation_demo`. Nuevos DT-164 a DT-167.
- **Commits (orden de Pablo, 2026-11-28):** `b51f516` modelos y migraciones · `c3ed9c7` API y pruebas de HU-35, DT-158 y DT-163 · `1249ba8` API y pruebas de HU-36 · `2f4a8ae` comando `setup_reservation_demo` · `9ab5f37` I-06A · más este commit de documentación; push solo de esta rama (`git push -u origin feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7`). Antes de los commits, el historial del abono dejó de mostrar el código de HU (observación 7 de la Ronda 9). El PR lo abre Pablo después de la Ronda 10.
- **Falta:** Ronda 10 de Pablo (V-104 a V-112, Pendiente); auditoría §11 del PR; suite contra PostgreSQL (Nivel 1: No ejecutado, DT-68).
- **Siguiente paso:** Ronda 10 (30-nov o 1-dic); luego la auditoría §11 y el PR, que abre Pablo.

### 2026-11-25 · Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6` (PR #26) · Ronda 9 e integración de develop
- **Hecho:** Fase 0 aprobada por Pablo. Ronda 9 transcrita: V-96 a V-103 **Aprobado** por Pablo (2026-11-25, ~12:50–13:59), con la subsección de observaciones e ideas (sin IDs); notas aditivas en Estado de procesos (commit `acbd2f4`). Fusión de `origin/develop` `6e0caca` (PR #27, HU-10 de Sebas, DT-92): conflictos solo en 6 documentos (10 bloques, todos inserciones de ambos lados con base vacía); se conservaron ambas partes, sin reescribir filas de Sebas; el código se fusionó sin conflictos; sin IDs repetidos.
- **Evidencia:** línea base 384 OK; tras integrar, `Ran 414 tests`, **OK**; `makemigrations --check` sin cambios; frontend 42/42, build, tsc y eslint (0 errores, 1 aviso DT-24) en verde (Estándares §4). PostgreSQL: **No ejecutado** (DT-68).
- **Base de la demo (orden de Pablo):** respaldo `C:\Users\Pablo\Desktop\RONDA9_2026-11-23\db_respaldo_despues_ronda9.sqlite3` (fuera del repo); `migrate` de `documents.0002` (no-op en SQL) solo en la SQLite local; comprobación por la API en verde (4 documentos de PA1 presentes).
- **Falta:** auditoría §11 del PR #26 en un chat nuevo de solo lectura; revisión y merge del PR #26 (lo hace Pablo). HU-33, HU-31, HU-21 y HU-23 siguen en Pruebas hasta entonces.
- **Siguiente paso:** demo de Pablo (2026-11-25, 18:00) con este worktree; luego la auditoría §11.
- **(2026-11-25, después de la auditoría)** Auditoría §11 del PR #26 (`c63922d`): **apta con correcciones**, solo de documentación (informe de Pablo, `AUDITORIA_PR26_2026-11-25.txt`, fuera del repo). Correcciones C-1 a C-6 aplicadas en Avance de épicas, USM y Deuda técnica (DT-154 **Resuelto** con V-98, V-99 y `MarkLostApiTests`). Decisión de Pablo sobre O-1 registrada como **DT-163** (P2, aviso al asesor de la visita al marcar Perdida; en una rama posterior). Sin cambios de código; la suite no se repitió (orden de Pablo: código ya probado en `c63922d`, 414 OK).
- **Pendiente con Sebas (conflicto previsto, auditoría §11 sección 7):** al integrar `develop` después del merge del PR #26, la rama de HU-11 (`feat/URB-14-HU-11-ficha-detalle`, Sebas) tendrá un conflicto en `frontend/app/dashboard/agenda/page.tsx`. Hay que usar `PageLayout`/`PageHeader` y conservar el botón "Registrar visita coordinada" de este PR. Además, `PublicVisitView.tsx` lo tocan los dos sin conflicto: revisar P-08 en pantalla tras ese merge. Queda pendiente hasta que Sebas haga sus correcciones.
- **Siguiente paso (actualizado):** revisión y merge del PR #26 por Pablo; avisar a Sebas del conflicto de la agenda.

### 2026-11-13 · Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6` (lotes 5 y 6, desde `develop` `78b5187`)
- **Entorno:** worktree `C:\Users\Pablo\Desktop\Urbanex-lote5`; `backend/.env` copiado del lote 3 (`DB_ENGINE=sqlite`, `EMAIL_PROVIDER=console`), `pipenv sync --dev`, `migrate` en base nueva, `npm ci`. Sin datos de demo todavía.
- **Hecho:** Fase 0 aprobada por Pablo con cambios (DS-52). HU-33 (documentos de la propiedad en la línea de tiempo de I-06A), HU-31 (Perdida con motivo de lista cerrada, definitiva, cancela visitas programadas), HU-21 (cancelar: cliente por enlace hasta 1 h antes; asesor o admin desde la agenda con motivo) y HU-23 (visita coordinada con 30 min de antelación y reprogramación). Sin migraciones ni archivos compartidos. Una prueba del lote 4 cambia por DS-52 (Perdida ya no admite interacciones).
- **Evidencia:** suite → `Ran 374 tests`, **OK** (332 + 42); `makemigrations --check` → solo DT-92; `npm test` 23/23, build, tsc y eslint (0 errores, 2 avisos DT-24) en verde (Estándares §4). PostgreSQL: **No ejecutado** (DT-68, DT-143).
- **IDs:** DS-52, DT-158 (Perdida con reserva, HU-35), nota en DT-154 (resuelto en código; validación Pendiente). Ronda 9: V-96 a V-103 Pendiente.
- **Commits (orden de Pablo, 2026-11-13, uno por HU):** `744f062` HU-33 · `8cc4bd4` HU-31 · `eafc49d` HU-21 · `5b6a451` HU-23 · luego la documentación del lote, la fusión de `origin/develop` (PR #24) y un commit `docs` con DT-160, C-11 y HU-09 en Listo.
- **Falta:** datos de demo y Ronda 9 (V-96 a V-103); auditoría §11 del PR.
- **Siguiente paso:** Ronda 9 de Pablo; luego la auditoría §11.


### 2026-11-16 · Codex con Sebas · Fix HU-44/HU-46: publicación solicitada por Sebas

- **Hecho:** Sebas pidió publicar sin volver a inspeccionar imágenes. Se comprobó que existen evidence/HU-46/html-activacion.png y evidence/HU-46/html-recuperacion.png. Las aprobaciones y horarios de la tabla son declaraciones de Sebas; no una aprobación del agente.
- **Limitación y siguiente paso:** la inspección anterior encontró que la captura de activación mostraba el correo anterior sin el botón HTML descrito en la tabla. Esa discrepancia no se considera resuelta por comprobar la existencia del archivo; queda Pendiente antes del merge. No se volvieron a abrir las imágenes. El push publica el trabajo para PR, sin acreditar el cierre de esa validación. Se conserva fuera del commit el borrado local de backend/.env.example.

### 2026-11-16 · Codex con Sebas · Fix HU-44/HU-46: revisión de evidencia antes del push · rama `fix/URB-02-04-HU-44-46-correos`

- **Hecho:** Sebas añadió dos filas Aprobado de HTML con fecha/hora y pidió revisar antes de publicar. Se añadieron encabezado/separador de tabla y atribución, conservando exactamente las filas, horarios y resultados escritos por él.
- **Comprobación:** las rutas evidence/HU-46/html-activacion.png y html-recuperacion.png no existen al revisar; las capturas automáticas de previews ficticias no se usan como sustitución de correo recibido. No se cambian código, .env, datos o el borrado previo de .env.example.
- **Falta y siguiente paso:** localizar o guardar las dos capturas reales con las rutas registradas, comprobar el registro, crear el commit documental y hacer el push autorizado condicionado a que la revisión esté completa. Sin commit ni push en este paso. La revisión técnica previa reportada por Sebas fue Apto para PR sobre b69b9c1; no se emite una aprobación nueva del agente.

### 2026-11-16 · Codex con Sebas · Fix HU-44/HU-46: cierre documental e integración · rama `fix/URB-02-04-HU-44-46-correos`

- **Hecho:** Sebas autorizó los pasos 1 y 2: registrar el fix compartido posterior al merge y comprobar develop. Renombrado conservando commits; excepción puntual de nombre y alcance atribuida a Sebas, sin cambiar AGENTS. HU-44 corresponde a activación; HU-46 a recuperación y regresiones de autenticación. No se reabren estados ni se suman puntos.
- **Comprobación:** fetch y pull --ff-only origin develop → Already up to date; develop 6e0caca incluido, exit 0, HEAD sin cambios. Suite previa del mismo código: 383 OK, check sin cambios; no se repite por documentación. Diff y preservación de cambios locales comprobados antes de guardar el cierre. PostgreSQL No ejecutado (DT-68).
- **Falta y siguiente paso:** auditoría de solo lectura en chat nuevo contra origin/develop; después autorización de push y PR hacia develop abierto por la persona. Documentación guardada en commits separados, Trazabilidad en el suyo. Sin push ni PR en este paso. Borrado intencional local de backend/.env.example excluido del fix; no se modifica .env o la base habitual.

### 2026-11-16 · Codex con Sebas · HU-46: commits del fix y correos HTML · rama `feat/URB-04-HU-46-correo-consola`

- **Hecho:** Sebas informó que todo funciona y autorizó crear commits. Plantillas dff0eb6; envío/serializers compartido a9e0d1e; pruebas 3984e79. Documentación separada, con Trazabilidad en commit propio por ser compartida. La rama mantiene el prefijo feat conforme a AGENTS; los cambios de corrección usan fix(URB-04).
- **Comprobación:** sin cambios de código desde la suite final de 383 OK (293.867s), check sin cambios y diff --check exit 0; no se repiten las pruebas por crear commits. Frontend N/A; PostgreSQL No ejecutado (DT-68). El reporte de funcionamiento es de Sebas (2026-11-16); no se inventan hora de ejecución, cliente de correo o evidencia humana ni se modifica una V-xx por inferencia.
- **Falta y siguiente paso:** integrar develop si cambia antes del PR, auditoría de solo lectura en chat nuevo, autorización de push y PR abierto por la persona. Sin push, merge o PR en esta sesión. Borrado previo intencional de backend/.env.example conservado localmente y excluido de estos commits. .env, base habitual y cuentas sin modificar.

### 2026-11-16 · Codex con Sebas · HU-46: correos HTML de activación y recuperación · rama `feat/URB-04-HU-46-correo-consola`

- **Hecho:** ok explícito para tres plantillas HTML con base reutilizable Urbanex, texto alternativo y botones; envío Resend/Django conectado sin cambiar enlaces o tokens. Consola conserva línea copiable en activación y recuperación. Dos pruebas nuevas y aserciones HTML/URL en las dos rutas Resend. Datos y .env intactos; borrado previo de .env.example conservado aparte.
- **Comprobación:** 48 focalizadas OK (29.739s); suite final 383 OK (293.867s), exit 0; check de migraciones sin cambios, exit 0. Previews de datos ficticios y cuatro capturas locales; Edge a 720/375 px sin desbordamiento, dos enlaces exactos y sin scripts, exit 0. Activación en consola comprobada con creación de token simulada y hash coincidente, sin escritura de base ni envío externo. Navegador cerrado y perfil temporal propio retirado. Registro en Estándares §4. No se confunde vista de navegador con recepción en cliente de correo.
- **Falta y siguiente paso:** Sebas prueba correo HTML real en Resend y registra observaciones propias. Según Sebas, el texto anterior ya llegó; no acredita el HTML nuevo. Sin commit, push o PR. Políticas de reemisión y JWT conservadas; PostgreSQL No ejecutado (DT-68).

### 2026-11-16 · Codex con Sebas · HU-46: fix de enlace legible en consola · rama `feat/URB-04-HU-46-correo-consola`

- **Hecho:** rama desde develop 6e0caca. Línea de URL legible después del correo MIME solo en proveedor/backend de consola; Resend mantiene envío original sin imprimir token. Dos archivos de código dentro del alcance, sin nuevo backend ni settings compartidos. Nueve pruebas nuevas de correo, enlaces y JWT; política de reemisión conservada, sin cambios de views/modelos.
- **Pruebas:** línea base 372 OK (150.042s), check sin cambios. Regresiones previas al fix: 4 pruebas, 1 fallo y 1 error al faltar línea legible, exit 1. Tras fix: 21 focalizadas OK (7.149s); ampliadas a 23 OK (7.536s); suite completa final 381 OK (150.056s), exit 0. Check sin cambios, exit 0; diff --check exit 0 tras corregir espacios documentales. Registro completo en Estándares §4. PostgreSQL No ejecutado (DT-68).
- **Falta y siguiente paso:** Sebas prueba consola y luego Resend con su configuración; comprobación humana/entrega real Pendiente. Sin edición de .env, cuentas o base habitual. Se preserva borrado previo intencional de backend/.env.example. Sin commit, push o PR; no se alteran validaciones previas ni estados HU.

### 2026-11-13 · Codex con Sebas · HU-10: publicación de correcciones documentales PR #27 · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Sebas autorizó commit y push de las correcciones documentales preparadas. Solo siete .md: referencia aceptada por Pablo y Anexo 2 POR CONFIRMAR, Hora (Guayaquil), notas históricas aclaradas y DT-121..123. HU-10 continúa en Pruebas, sin puntos nuevos; nueve filas humanas conservadas. Trazabilidad se guarda en commit propio por ser compartida.
- **Comprobación:** diff --check exit 0; sin diferencias de backend/ o frontend/ respecto de 43b1e18. GitHub confirmó rama en 43b1e18 y develop en c420e56 antes de publicar. Se conservan suites previas 372 backend SQLite y 41 frontend, sin repetirlas por documentación. No se aplican migraciones ni se toca .env.
- **Siguiente paso:** publicar y comprobar coincidencia de HEAD con GitHub; compartir el hash nuevo con Pablo para revisar las correcciones. La descripción del PR está preparada en evidence/HU-10/pr-27.md y no se edita remotamente en este paso. Auditoría sin nueva declaración Apto del agente. Reservado humano pendiente con HU-35, DT-121..123 abiertos y PostgreSQL No ejecutado (DT-68). Base SQLite de trabajo pendiente de respaldo y actualización según lo acordado; no se borra la rama ni se fusiona develop.

### 2026-11-13 · Codex con Sebas · HU-10: correcciones documentales de auditoría PR #27 · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Fase 0 y ok para siete documentos y borrador local del PR. Decisión de Pablo atribuida al prompt de auditoría §11 del PR #27: contexto maestro/DS-16/ampliaciones, Anexo 2 POR CONFIRMAR; sin crear DS. V-46 con encabezado Hora (Guayaquil), horas y aprobaciones de Sebas conservadas; notas antiguas aclaradas sin borrarlas. DT-121..123 libres tras revisar 12 referencias remotas, registrados en Deuda. HU-10 en Pruebas, sin puntos nuevos.
- **Comprobación:** solo documentación; suites anteriores 372 backend SQLite, 41 frontend y controles exit 0 citados como anteriores, sin repetición ni nueva aprobación del agente. Consistencia documental 7/7, nueve filas humanas intactas, tres DT únicos y borrador local comprobados; diff --check exit 0. No se ejecutan migraciones ni se toca .env.
- **Falta y siguiente paso:** revisar el borrador evidence/HU-10/pr-27.md y autorizar por separado commit/push y, si corresponde según DS-31, edición del PR. No se envían mensajes a Pablo. Reservado humano diferido a HU-35; DT-121..123 abiertos; PostgreSQL No ejecutado (DT-68). SQLite de trabajo pendiente de actualización según lo acordado.

### 2026-11-13 · Codex con Sebas · HU-10: cierre documental y publicación autorizada · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** horas corregidas por Sebas conservadas; referencia de aceptación unificada y decisión de diferir Reservado a HU-35 documentada en Progress y Estado. Sebas autorizó los commits necesarios y el push de la rama. GitHub confirmó develop c420e56 ya integrado en 5a950b5; la rama HU-10 no existía todavía en remoto al consultar.
- **Comprobación:** nueve horas y rutas de evidencia correctas, referencia idéntica 2/2, sin conflictos y diff --check exit 0. Sin cambios de código; suite previa registrada de 372 backend y 41 frontend, no repetida por documentación. Sin pruebas humanas nuevas ni declaración Apto del agente.
- **Siguiente paso:** publicar y verificar que HEAD coincide con la rama remota; presentar las respuestas documentales en la revisión del PR, que abre la persona. HU-10 en Pruebas; Reservado diferido a HU-35. SQLite de trabajo pendiente de respaldo/migrate después del push por decisión de Sebas. PostgreSQL No ejecutado (DT-68). No se fusiona develop ni se abre PR desde el agente.

### 2026-11-13 · Codex con Sebas · HU-10: aclaraciones de auditoría · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** tras el ok de Fase 0, se añadió la misma aclaración de referencia de aceptación en Progress y Estado de procesos. Se registró la decisión expresa de Sebas de diferir Reservado humano hasta el flujo de HU-35, sin marcarlo realizado ni aprobado. Las nueve horas corregidas personalmente por Sebas y sus aprobaciones se conservaron.
- **Comprobación:** revisión del diff y estructura documental; sin cambios de código, dependencias, migraciones o datos. La suite integrada previa está registrada en Estándares §4 (372 backend y 41 frontend); no se repitió por esta actualización exclusivamente documental.
- **Falta y siguiente paso:** presentar las aclaraciones como respuesta a los hallazgos de auditoría; no se declara Apto ni se cierra HU-10 automáticamente. Actualización de SQLite de trabajo pospuesta por Sebas hasta después del push, con respaldo y verificación del motor antes de ejecutarla. Sin commit ni push en esta sesión.

### 2026-11-13 · Codex con Sebas · HU-10: cierre de commits e integración comprobada · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** DT-92 corregido en b2bb8d9; API 6c2ea1a; pruebas/demo c01a4f2; contrato 032edd0; cliente 0cfcd08; pantalla 28fe446; trazabilidad af9c24e; documentación 3fd87bf. Integración de develop c420e56 con siete conflictos documentales resueltos conservando ambas aportaciones y adaptación de cuatro lecturas de pruebas HU-09 a results. No cambia su implementación ni las aserciones de privacidad.
- **Resultados:** SQLite 372 OK (443.805s), exit 0; check No changes detected, exit 0. Documents 22 OK, sqlmigrate no-op. Frontend 41/41, TypeScript/ESLint/build exit 0; un aviso previo y fallo de descarga de fuentes resuelto al repetir con red. Resultados completos en Estándares §4. PostgreSQL No ejecutado (DT-68).
- **Falta y siguiente paso:** auditoría de solo lectura en chat nuevo antes de PR; Reservado humano sigue Pendiente y HU-10 en Pruebas. Antes de probar flujos entrantes con SQLite de trabajo, respaldar y coordinar migrate de documents.0002, visits.0003, opportunities.0002/0003. No se migró esa base ni Supabase. Sin push ni PR; no se eliminan ramas o worktrees.

### 2026-11-13 · Codex con Sebas · HU-10: integración de develop c420e56 · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** ocho commits previos guardaron DT-92, API, pruebas/demo, contrato, cliente, pantalla y docs. Integración de develop c420e56; siete conflictos documentales resueltos conservando develop y adiciones propias. Cuatro lecturas de pruebas HU-09 adaptadas a results sin reducir privacidad. Documentos y aprobaciones humanas preservados.
- **Pruebas:** DT-92: Documents 22 OK, check sin cambios y sqlmigrate no-op. HU-09 10 OK; frontend integrado 41/41, TypeScript/ESLint/build exit 0 (un aviso previo; build repetido con red por fuentes). Suite backend integrada en ejecución; resultado final se añadirá a Estándares §4. PostgreSQL No ejecutado (DT-68).
- **Falta y siguiente paso:** finalizar suite y merge, registrar resultado y verificar árbol limpio. SQLite de trabajo sin migrar: documents.0002, visits.0003, opportunities.0002/0003 pendientes; coordinar respaldo/aplicación antes de usar flujos entrantes. Reservado humano y auditoría en chat nuevo Pendiente. Sin push ni PR; HU-10 en Pruebas.

### 2026-11-13 · Codex con Sebas · HU-10: DT-92 y preparación de integración · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Fase 0 y ok explícito para corregir DT-92, commits por grupos e integración de develop. Storage privado serializado por función y migración nueva solo de estado, sin editar la inicial ni migrar la base de trabajo. Tres pruebas nuevas de Documents. Se conservan aprobaciones humanas de Sebas en V-46.
- **Línea base:** SQLite 270 OK (362.968s); frontend 36/36, TypeScript/ESLint/build exit 0, un aviso previo. Antes de la corrección, migraciones exit 1 DT-92; resultados posteriores e integración se registran en Estándares §4. PostgreSQL No ejecutado (DT-68).
- **Falta:** completar commits e integración y comprobar suite integrada. Reservado humano y auditoría en chat nuevo Pendiente. Sin push ni PR; HU-10 en Pruebas.

### 2026-11-13 · Codex con Sebas · HU-10: distribución de controles · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** grupos uniformes, Filtrar sin Cancelar, borrado global junto a etiquetas y nuevo CatalogResultsHeader con orden junto al conteo. Tres archivos frontend y siete documentos autorizados. Sin cambios de API/modelos/datos en esta ampliación.
- **Comprobación:** backend final 270 OK (422.326s), exit 0; check de migraciones exit 1 por DT-92, PostgreSQL No ejecutado (DT-68). Frontend 36/36, TypeScript/ESLint/build exit 0; ESLint conserva un aviso preexistente. Edge automático y capturas locales a 1600 y 320 px, Escape y retorno de foco; resultados técnicos en Estándares §4. No son aprobación humana.
- **Falta y siguiente paso:** Sebas realiza V-46, cotejo literal Anexo 2 y Reservado; luego revisión/auditoría de solo lectura. HU en Pruebas, validaciones humanas Pendiente. Sin commit, push ni PR.

### 2026-11-13 · Codex con Sebas · HU-10: orden por precio e interfaz limpia · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Fase 0 presentada para siete archivos de código y siete documentos. Sebas aclaró parqueaderos: no cero, todos mínimos con +; supersede exactos y Sin preferencia del 2026-11-12. API valida sort recent/price_asc/price_desc y ordena todo el inventario filtrado antes de paginar, con id como desempate; histograma sin cambio por orden. UI conserva filtros al ordenar y sort al cambiar/limpiar filtros, reiniciando página. Grupos numéricos inician sin selección; repetir el activo desmarca. Parqueaderos solo 1+/2+/3+; ceros heredados equivalen a sin restricción. Tooltip del importe al mover/enfocar/hover, ejemplos numéricos en inputs, explicaciones no visibles y accesibilidad/errores preservados. Sin modelos, migraciones, datos o dependencias nuevos.
- **Pruebas:** línea base SQLite 267 OK; focalizadas 21 OK; suite final **270 OK** (212.055s), exit 0. Frontend **36/36**, TypeScript/build exit 0, ESLint exit 0 con aviso preexistente; repetición frontend tras guardia del tooltip vacío también correcta. DT-92 conserva check exit 1; PostgreSQL No ejecutado (DT-68). Resultados reales en Estándares §4.
- **Navegador:** Edge aislado comprobó orden asc/desc, conservación de filtros, reinicio de página, desmarcado, parqueaderos 1+ con 14 resultados, ausencia de cero/preferencia, tooltip por foco y vista a 320 px sin desbordamiento. Caso sin precios sin tooltip inventado y recuperación de sort inválido comprobados. Tres capturas locales con sufijo 20261113 en evidence/HU-10; navegadores de prueba cerrados. No constituyen aprobación humana.
- **Falta:** V-46 humana vigente, cotejo literal Anexo 2 y Reservado humano; revisión del compañero/auditoría en chat nuevo. Pasos de 1000 renta/50000 venta quedan pendientes de operación (se conserva paso actual 100), además de modelos pospuestos. Sin cambios de porcentajes ni validaciones humanas.
- **Siguiente paso:** Sebas prueba orden, filtros numéricos sin selección, desmarcado y precio limpio en escritorio/móvil y registra observación/fecha/hora/evidencia reales en V-46. Después auditoría y autorización explícita para commit/push. No se hizo commit, push ni PR; worktrees conservados.

### 2026-11-12 · Codex con Sebas · HU-10: Sin preferencia y parqueaderos exactos · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Fase 0 de cinco archivos de código y siete documentos aprobada por Sebas, con compartido views.py avisado. Habitaciones/baños usan Sin preferencia y 1+/2+/3+/4+ conservando mínimos. Parqueaderos pasa a botones Sin preferencia/0/1/2/3+; 0/1/2 exactos y 3 mínimo, con valores heredados mayores aún como mínimos. Sin preferencia elimina la restricción, cero permanece en URL y chip Sin parqueadero. Opción inicial en fila propia y estilo activo reforzado. Cambio de significado de URLs antiguas 0/1/2 comunicado antes de editar. Sin modelos/migraciones/datos/dependencias nuevos.
- **Pruebas:** línea base SQLite 266 OK; focalizadas 18 OK; suite final **267 OK** (119.922s), exit 0. Frontend **33/33**, TypeScript/build exit 0 y ESLint exit 0 con aviso preexistente; repetición frontend tras refuerzo de estilos también correcta. DT-92 mantiene check de migraciones exit 1; PostgreSQL No ejecutado (DT-68). Comandos/salidas en Estándares §4.
- **Navegador:** Edge aislado comprobó selecciones iniciales, habitaciones como mínimos, parqueaderos cero con 12 resultados, chip y persistencia al reabrir; Sin preferencia restaura 26; 3+ sin resultados en la base actual y cubierto con tres/cuatro por pruebas aisladas. A 320 px los tres grupos usan Sin preferencia sin desbordamiento; fondo seleccionado distinto comprobado. Cuatro capturas preferencias-*-20261112.png locales en evidence/HU-10; navegadores de prueba cerrados. No son aprobación humana.
- **Falta:** V-46 humana de la versión vigente, cotejo literal Anexo 2 y Reservado humano; revisión del compañero y auditoría en chat nuevo. Sin cambios de porcentajes ni validaciones humanas.
- **Siguiente paso:** Sebas prueba Sin preferencia y cantidades, especialmente diferencia entre cero y ausencia de filtro, y registra quién/fecha/hora/observación/evidencia reales en V-46. Después auditoría y autorización explícita para commit/push. No se hizo commit, push ni PR; worktrees conservados.

### 2026-11-12 · Codex con Sebas · HU-10: slider doble, histograma y parqueaderos · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Fase 0 presentada y aprobada por Sebas para siete archivos de código y siete documentos; compartidos views.py y types/property.ts avisados. Una sola pista con dos controles accesibles, saltos de 100 USD y límites del inventario; inputs exactos y sin límite implícito. Histograma real agregado de todas las coincidencias, antes del propio precio y de paginar; respeta otros filtros/visibilidad. Parqueaderos mínimos usa el campo existente en Más filtros y se conserva en URL/chips/paginación. Chevrones SVG de 16 px con más separación. Sin cambios de modelos, migraciones, usuarios, propiedades o dependencias; ascensor/mascotas y decisiones de modelo quedan para después, según Sebas.
- **Pruebas:** línea base SQLite 259 OK (334.903s) y frontend 28/28. Focalizadas 17 OK; suite final **266 OK** (304.324s), exit 0; frontend **31/31**, TypeScript/build exit 0, ESLint exit 0 con el aviso previo. Migraciones exit 1 por DT-92; PostgreSQL No ejecutado (DT-68). Comandos y salidas en Estándares §4.
- **Navegador automático:** Edge aislado comprobó límites 85000–285000 e histograma de las 26 públicas, pasos de 100 por teclado/ratón/táctil, no cruce, Home/End y no desbordamiento a 375/320 px. Filtro 2+ parqueaderos → siete resultados y distribución de siete. Tres capturas locales en evidence/HU-10 con sufijo 20261112; navegador de prueba cerrado. Estas comprobaciones no llenan la tabla humana.
- **Falta:** V-46 humana de la versión actual, cotejo literal Anexo 2 y Reservado humano; auditoría en chat nuevo y revisión del compañero antes del PR. Sin cambio de porcentajes ni estados humanos.
- **Siguiente paso:** Sebas abre Precio y prueba ambos controles y gráfico, aplica parqueaderos en Más filtros y revisa teclado/celular. Registrar observación/fecha/hora/evidencia reales en V-46. No se hizo commit, push ni PR; worktrees conservados.

### 2026-11-11 · Codex con Sebas · HU-10: barra superior y tarjetas compactas · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** tercera Fase 0 presentada y aprobada por Sebas. Se sustituye el lateral por barra superior adherente debajo de SiteNav sin editar navegación compartida. Paneles de precio (slider visual ampliable e inputs), habitaciones/baños mínimos, tipos reales y superficie en Más filtros; móvil agrupa controles en diálogo nativo. Aplicar confirma solo el panel y actualiza URL/resultados, vuelve a página 1 y conserva otros filtros; Cancelar/Escape descartan borradores, con foco restaurado. Etiquetas permiten quitar o limpiar filtros. Grid de ancho completo hasta 1600 px con tarjetas flexibles de objetivo 280 px, imagen 4:3, precio/atributos compactos, título enlazado y ubicación.
- **Límites:** se conserva DS-16: operación deshabilitada, sin Suite/ascensor/mascotas ni parqueaderos como filtro. No se cambian backend, esquema, SQLite, usuarios, datos o dependencias en este rediseño. Las notas previas del panel lateral se conservan como historial y quedan supersedidas por esta presentación.
- **Pruebas:** línea base 259 backend OK y 21 frontend OK. Final: **259 backend OK**, **28 frontend OK**, TypeScript/build exit 0, ESLint exit 0 con un aviso preexistente. DT-92 mantiene migraciones exit 1; PostgreSQL No ejecutado (DT-68). Edge headless aislado comprobó cinco columnas a 1600 px, no desbordamiento a 375/320 px, diálogo móvil, Escape/foco, Cancelar, rango inválido, Aplicar con conservación/reinicio de página, limpieza y barra adherente. Cuatro capturas locales `evidence/HU-10/barra-superior-*.png`; no son aprobación humana. Se cerró el navegador de prueba. Reintentos/fallos del script y comandos reales registrados en Estándares §4.
- **Falta:** revisión humana V-46 del rediseño, cotejo literal Anexo 2 y caso humano Reservado. No se aprueban validaciones ni se recalculan porcentajes.
- **Siguiente paso:** Sebas revisa /properties en escritorio y celular, prueba paneles/aplicar/cancelar/Escape, rango de precio y paginación con ubicación DEMO HU10; registra quién/fecha/hora/observación y evidencia en V-46. Después auditoría en chat nuevo y autorización explícita para commit/push. No se hizo commit, push ni PR; worktrees conservados.

### 2026-11-11 · Codex con Sebas · HU-10: usabilidad, datos y disponibilidad SQLite · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Sebas reportó dos publicaciones y 500 de disponibilidad. Segunda Fase 0 presentada y aprobada con archivos nuevos. Se respaldó SQLite en `evidence/HU-10/sqlite-antes-visits-20261111.sqlite3` (integridad OK) y se aplicaron `visits.0001_initial` y `visits.0002_visit`: faltaban sus tablas, confirmado reproduciendo el error. Disponibilidad y excepciones responden 200 para admin/asesor mediante vistas autenticadas; no se modificó código de visits. Se conservan exactamente las filas de los dos usuarios y cuatro propiedades previas según comparación SQLite contra respaldo.
- **Catálogo:** `CatalogFilters.tsx` integra panel lateral en escritorio y desplegable en móvil; precios/superficie con teclado decimal, ejemplos y vista previa, rechazo de letras y selectores para dormitorios/baños. `catalogFilters.ts` y sus cuatro pruebas implementan y verifican la entrada. Sin nuevas dependencias. `setup_catalog_demo` creó 24 ejemplos en captación con requisitos demo y los publicó por la acción HU-53; sin crear usuarios, cambiar contraseñas ni tocar propiedades anteriores. Solo SQLite/DEBUG; al repetir no actualiza ejemplos existentes.
- **Pruebas:** línea base 253 OK; focalizadas finales 16 OK tras corregir correos ficticios duplicados en el setUp (primer intento: 6 errores); suite final **259 OK**, exit 0, SQLite. Frontend **21/21**, TypeScript/build exit 0, ESLint exit 0 con un aviso preexistente. Cuatro escenarios de renderizado simulado OK. Búsqueda local DEMO HU10: 24 resultados, 20+4 sin repetidos. Primer seed se rechazó por DEBUG=False y se repitió con DEBUG=True explícito. Resultados y fallos completos en Estándares §4. DT-92 sigue con migraciones exit 1; PostgreSQL No ejecutado (DT-68).
- **Falta:** validación humana V-46 del panel móvil, teclado, filtros/paginación y disponibilidad reparada; cotejo literal Anexo 2. Reservado sigue Pendiente de fixture aislada acordada o flujo de reserva; no se inventó una transición. No se cambian porcentajes ni se emiten aprobaciones humanas.
- **Siguiente paso:** Sebas recarga disponibilidad y catálogo, busca `DEMO HU10`, recorre las páginas y prueba ancho de celular (375 px) con el botón Filtros. Registrar evidencia local y observación con fecha/hora reales en V-46. Después auditoría en chat nuevo y autorización de commit/push. No se hizo commit, push ni PR; worktrees conservados.

### 2026-11-11 · Codex con Sebas · HU-10: filtros y paginación · rama `feat/URB-16-HU-10-catalogo-filtros`

- **Hecho:** Fase 0 presentada y aprobada por Sebas. Carpeta principal actualizada por avance directo de develop hasta `97f0e0c` (merge del PR #23 de cierre HU-46); rama HU-10 creada desde ese commit sin worktree nuevo. Se conservan worktrees y ramas de HU-09/HU-46. DS-16 implementada: filtros combinados en servidor, validación de parámetros, páginas de 20 y orden estable; búsqueda en URL, limpiar filtros, mensajes vacíos/errores, metadatos y etiqueta Reservado en P-02. Contrato GET cambia a `count/next/previous/results`; cliente y tipos actualizados. No hay cambios de modelo, migraciones o dependencias.
- **Alcance:** archivos compartidos avisados en Fase 0 (`users/views.py`, `lib/api.ts`, `types/property.ts`). Sebas autorizó expresamente ampliar a `apps/appraisals/tests.py` para una sola línea de adaptación a `results` después de que la primera suite completa detectara esa incompatibilidad. Se agregan diez pruebas de catálogo en users; sin cambiar el motor ni flujos de otras HU.
- **Pruebas:** línea base SQLite 243 OK; focalizadas 33 OK; primera suite con HU-10: 253 ejecutadas, 1 error en la prueba antigua de avalúos; suite final tras adaptarla: **253 OK**, exit 0. Frontend 17/17, TypeScript exit 0, ESLint exit 0 con un aviso preexistente; build exit 0 después de un intento fallido por red al descargar Google Fonts; siete escenarios de renderizado de servidor con API simulada OK. Detalles y fallos en Estándares §4. Migraciones exit 1 por DT-92; PostgreSQL **No ejecutado** (DT-68). No se generaron ni aplicaron migraciones.
- **Falta:** V-46 humana **Pendiente**, cotejo literal del Anexo 2 no disponible en esta copia, revisión del compañero y auditoría de solo lectura antes del PR. DT-118 resuelto en código, validación Pendiente; DT-19/N-03, DT-92 y DT-68 siguen abiertos. No se recalculan porcentajes ni se emiten aprobaciones humanas.
- **Siguiente paso:** Sebas prueba `/properties` con los pasos V-46 y registra su evidencia local; cotejar criterios literales. Después, auditoría en chat nuevo y autorización explícita para commit/push. No se hizo commit, push ni PR; documentación y código permanecen locales en esta rama.

### 2026-11-13 · Pablo (con Claude Code) · rama `feat/URB-09-HU-09-actualizar-propiedad` (PR #24, de Sebas) · integración de develop
- **Hecho:** con Sebas avisado (según Pablo, 2026-11-13), worktree nuevo `Urbanex-hu09` e integración de `origin/develop` `78b5187` (PR #21, #22 y #25) en `d7318db`. Conflictos solo en 7 documentos (filas "Última actualización" y notas de cierre); se conservaron ambas partes sin reescribir filas de Sebas; el código se fusionó sin conflictos. Suite: línea base 253 OK y, tras integrar, 342 OK en SQLite; frontend 22/22, build, tsc y eslint exit 0 (Estándares §4). Nuevo **DT-159** (`.pyc` versionados; responsable Sebas, PR aparte). Nota aditiva en la sección HU-09 de Estado de procesos (V-45 aprobada por Sebas el 2026-11-10); la fila resumen de Sebas no se toca. DT-158 no se usa: según Pablo, está reservada en otra rama (lotes 5 y 6).
- **Falta:** push de la rama (lo hace Pablo); auditoría §11 del PR #24 en un chat nuevo de solo lectura; aprobación de revisión en GitHub y merge del PR #24. Suite contra PostgreSQL: No ejecutado (DT-68, Nivel 1).
- **Siguiente paso:** Pablo hace el push de `feat/URB-09-HU-09-actualizar-propiedad` y lanza la auditoría §11; si es apta, HU-09 puede pasar a Listo al fusionarse.

### 2026-11-13 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo` (PR #25) · ajustes tras la auditoría
- **Hecho:** cita de la auditoría §11 del PR #22 como apta (comentario de Pablo en el PR #22, `c4125df`). HU-46: el criterio "solo los usuarios activos inician sesión" queda cubierto por la salida de `apps.users.tests.UserManagementApiTests.test_inactive_users_cannot_log_in` (`backend/apps/users/tests.py:1361`; "Ran 1 test … OK", exit 0, SQLite) según DS-35 (decisión de Pablo); EP-1 pasa a **2/3 HU · 5/8 pts (62,5 %)** y validado 4/6. DT-157 precisa que el punto (1) se corrigió con nota aditiva, no en la fila de Sebas. Fechas corregidas en las filas resumen de HU-15 (V-86 el 2026-11-11, V-87 el 2026-11-12) y HU-16 (V-88 a V-90 el 2026-11-11).
- **Falta:** lo mismo que en la nota del 2026-11-12 (DT-157 (3) y (4), HU-03/04/06/08, HU-44).
- **Siguiente paso:** Pablo fusiona el PR #25 en `develop` ("Create a merge commit"); después, el rebase del PR #24.

### 2026-11-12 · Pablo (con Claude Code) · rama `docs/DT-157-estados-hu-listo` (desde `develop` `c64b41a`) · estados tras los merges
- **Hecho:** nuevo **DT-157** (la documentación de estados no refleja lo fusionado) y nueva **DS-51** (las rondas 1 a 3 se aceptan sin hora ni captura). Pasan a **Listo**: HU-15, HU-16, HU-29 y HU-30 (PR #22), HU-46 (decisión de Pablo: auditoría del PR #20, V-44 y PR #23), HU-45 (según Pablo, Sebas confirmó que está terminada; DT-120 sigue abierto) y HU-12 (V-63 No aplicable hasta el despliegue, DT-110). Notas aditivas, sin reescribir filas de Sebas. Línea base: 332 OK en SQLite (Estándares §4).
- **Hallazgo:** con el método de Avance §2, HU-46 no cuenta como completa en puntos: su criterio "solo los usuarios activos inician sesión" no tiene validación humana propia (V-44 no lo prueba). **POR CONFIRMAR (Pablo).** **(2026-11-13) Cerrado:** Pablo acepta la prueba automática según DS-35 (ver la nota del 2026-11-13).
- **Falta:** DT-157 (3) y (4): secciones de HU-11 y HU-33 en Estado de procesos y actualizar el Checklist TO-BE (otro PR). HU-03 (probar la subida de una imagen), HU-04, HU-06 y HU-08 (decisión de Pablo), HU-44 (V-33 a V-42 y PostgreSQL, Sebas). Conflictos esperables con el PR #24 (mismos documentos).
- **Siguiente paso:** Pablo revisa los diffs, ordena el push y abre el PR hacia `develop`; auditoría de solo lectura (§11) en un chat nuevo.

### 2026-11-12 · Pablo (con Claude Code) · rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm` (PR #22) · cierre de la Ronda 8
- **Hecho:** transcripción de la validación visual de Pablo: V-86 y V-88 a V-94 desde su bitácora por correo del 2026-11-12; V-87 y V-95 dictadas en el chat. Las 10 **Aprobado** (V-87 y V-95 con observaciones). Decisión de Pablo en DT-117/SEC-20: el celular del asesor puede ser público si es el de trabajo. Estado de procesos, Avance (§5 y §5C), USM y Seguridad (SEC-20) actualizados; HU-15, HU-16, HU-29 y HU-30 siguen en **Pruebas** hasta la auditoría y el merge del PR #22.
- **Hallazgos:** DT-156 nuevo (I-06A redirige a `/dashboard` después de "no encontrada"); DT-147 visto otra vez en V-87; pregunta para Sebas sobre DT-94 (desactivar deja las propiedades sin asesor y A-01 no reactiva; HU-44/HU-47), sin ID nuevo.
- **Capturas:** asignadas por hora con el ok de Pablo, `evidencias\Lote4\Captura de pantalla (70)` a `(119)`; cada una de V-86 a V-95 tiene al menos una.
- **Correcciones de la auditoría del PR #22 (2026-11-12):** frontend registrado en Estándares §4 (build y tsc exit 0 según la auditoría; `npx eslint .` y `npm test` ejecutados en esta sesión). Sebas avisado (2026-11-12) del rango DS-50..69 en AGENTS.md y de DT-94.
- **Falta:** merge del PR #22.
- **Siguiente paso:** auditoría §11 del PR #22 y merge; luego el lote 5 según la respuesta del tutor.

### 2026-11-11 · Pablo (con Claude Code) · rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm` (lote 4) · fusión de develop tras el PR #21
- **Hecho:** `git fetch` y fusión de `origin/develop` `5ed0e3b` (PR #21, lote 3) por orden de Pablo. Dos conflictos solo documentales, resueltos según Pablo conservando las dos partes (Progress: develop arriba y lote 4 debajo; Estándares: orden cronológico); el código se fusionó sin conflictos. Nota añadida en DS-50 (excepción a `AGENTS.md` §5, cerrada). Lote 3 después del merge: HU-19, HU-20 y HU-25 pasan a **Listo** (PR #21 auditado en un chat aparte, "apto para fusionar", según Pablo, 2026-11-11, y fusionado) en Estado de procesos (filas nuevas en la tabla resumen), Avance §5B y USM.
- **Entorno:** el worktree no tenía virtualenv propio; `pipenv sync --dev` instaló el `Pipfile.lock` sin cambios. `migrate` (SQLite) aplicó solo `users.0009`.
- **Evidencia:** suite SQLite → `Ran 332 tests`, **OK** (318 + 14 de HU-46); `makemigrations --check` → solo `documents/0002` (DT-92). Frontend y PostgreSQL: **No ejecutado** (Estándares §4).
- **Falta:** frontend tras la fusión (build, tsc, eslint, `npm test`); validación visual de la Ronda 8 (V-86 a V-95); auditoría de solo lectura (§11) del PR del lote 4, que abre Pablo.
- **Siguiente paso:** Ronda 8; luego HU-31 (DT-154).

### 2026-11-11 · Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21) · cierre de la Ronda 7
- **Hecho:** Pablo repitió V-78, V-80 y V-81 (~15:46–15:55, incógnito) y las aprobó: las 8 de la Ronda 7 quedan **Aprobado**. Filas nuevas en Progress; validación registrada en Estado de procesos (HU-19, HU-20, HU-25), Avance de épicas §5B y USM (PROC-04). Las tres HU siguen en **Pruebas** (mismo criterio que el lote 2).
- **Capturas (ok de Pablo):** (66) V-80; (67) y (68) V-78; (69) V-81.
- **Falta:** capturas de V-79, V-82 y V-83; frontend tras la fusión (build, tsc, eslint, `npm test`); auditoría de solo lectura (§11); DT-143.
- **Siguiente paso:** auditoría §11 del PR #21 en un chat nuevo de solo lectura.

### 2026-11-11 · Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21) · registro de la Ronda 7
- **Hecho:** transcripción de la validación visual de Pablo (V-78 a V-83 desde sus bitácoras por correo del 2026-11-11, con la corrección de V-80; V-84 y V-85 dictadas en el chat). Según Pablo: V-79, V-82, V-83, V-84 y V-85 **Aprobado**; V-78, V-80 y V-81 **Pendiente (parcial)**. Capturas (57)–(65) asignadas a V-84 y V-85 por orden de Pablo.
- **Falta:** repetir V-78 (sin correo y la hora que desaparece de la lista), V-80 (celular fijo) y V-81 (mismo celular sobre la misma propiedad); capturas de V-79, V-82 y V-83; con las 8 aprobadas, actualizar Estado de procesos, Avance de épicas y USM (Pablo lo pospone hasta entonces); frontend tras la fusión, auditoría (§11) y DT-143.
- **Siguiente paso:** Pablo repite V-78, V-80 y V-81.

### 2026-11-11 · Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21) · integración de develop
- **Hecho:** `git fetch` y fusión de `origin/develop` `97f0e0c` (PR #20 HU-46 y PR #23 docs) por orden de Pablo. Tres conflictos solo documentales (Progress, Deuda, Estándares), resueltos según Pablo conservando las dos partes: en Progress la nota del lote 3 arriba; en Deuda y Estándares lo de develop primero. El código (`users/*`, `settings.py`, `config/urls.py`, `SiteNav.tsx`, `lib/api.ts`, `users.0009`) se fusionó sin conflictos.
- **Evidencia:** suite SQLite → `Ran 277 tests`, **OK** (263 + 14 de HU-46); `makemigrations --check` → solo DT-92. Las rutas públicas de visitas (solicitud y P-08 por token) no usan autenticación y responden igual con un JWT invalidado; la agenda lo rechaza con 401 `password_changed`. Detalle en Estándares §4. Frontend y PostgreSQL: **No ejecutado**.
- **Falta:** frontend tras la fusión (build, tsc, eslint, `npm test`); validación visual V-78 a V-85; auditoría de solo lectura (§11); DT-143.
- **Siguiente paso:** correr el frontend integrado y la auditoría antes de pasar el PR #21 a listo.

### 2026-11-11 · Codex con Sebas · verificación para publicar HU-09 · rama `feat/URB-09-HU-09-actualizar-propiedad`
- **Hecho:** Sebas autorizó continuar los pasos hasta el push y aclaró que este paso consiste en subir la rama, sin integrar ni fusionar ramas. `git status --short --branch` sobre `da8f12b` confirmó el árbol limpio; `git diff origin/develop...HEAD --check` y `git ls-files -u` no encontraron errores ni conflictos. El diff contiene 13 archivos, sin archivos prohibidos ni migraciones modificadas. La revisión de patrones de secretos en los 15 commits propios no encontró coincidencias; esta comprobación no constituye una auditoría exhaustiva de credenciales. `git ls-remote --heads origin refs/heads/feat/URB-09-HU-09-actualizar-propiedad` terminó exit 0 sin referencias: la rama aún no estaba publicada.
- **Pruebas:** resultado conservado de 253 pruebas backend OK, exit 0, SQLite; no se modificó código desde esa ejecución. DT-92 sigue pendiente con check de migraciones exit 1; PostgreSQL No ejecutado (DT-68). La revisión técnica y las correcciones anteriores quedan documentadas sin añadir aprobaciones humanas.
- **Falta y siguiente paso:** publicar únicamente la rama HU-09, sin force push; confirmar que su hash remoto coincide con HEAD. El resultado del push se informa en la respuesta de cierre. No se abre PR ni se modifica `develop` en este paso. Antes de pedir el PR siguen aplicando los requisitos de integración y auditoría de `AGENTS.md` §5 y §11.

### 2026-11-11 · Codex con Sebas · commits de correcciones HU-09 · rama `feat/URB-09-HU-09-actualizar-propiedad`
- **Hecho:** commits autorizados por Sebas en esta conversación, con rutas explícitas, comprobación y presentación del área preparada antes de cada commit y mensaje mediante `git commit -F`. Serializer compartido en `78ccc5b`; regresiones en `819d59d`; Avance en `7419238`; Deuda en `e9d2c40`; Estado en `634c654`; Estándares en `33e1484`; GPS en `c37d030`; Seguridad en `72596c0`. Cada archivo compartido quedó en su propio commit. Este registro y la preparación del PR quedan en el commit de Progress.
- **Pruebas:** se conserva la ejecución final de 253 pruebas OK, exit 0, SQLite, registrada en Estándares §4; no hubo cambios de código después de esa ejecución. `git diff --cached --check` sin errores antes de cada commit. DT-92 mantiene el check de migraciones en exit 1; PostgreSQL No ejecutado (DT-68).
- **Verificación remota previa:** la consulta GitHub `compare_commits(base=47d09ed, head=develop)` devolvió `ahead_by=2`, `behind_by=0`, con cambios en Deuda y USM; no se actualizó ni integró la referencia local en esta sesión. La búsqueda de PR por la rama no devolvió resultados. V-45 permanece sin modificaciones locales y las cuatro rutas de evidencia registradas existen.
- **Falta:** integrar el `develop` remoto actualizado antes de pedir el PR y comprobar cualquier conflicto. La revisión y las correcciones realizadas en este chat quedan como evidencia; el requisito de auditoría en un chat nuevo de solo lectura de `AGENTS.md` §11 sigue Pendiente. No se hizo push ni se abrió PR. No se añadió una aprobación humana.
- **Siguiente paso:** integrar `develop` y comprobar el contenido final; completar la auditoría formal y hacer push de la rama cuando Sebas lo ordene. El PR hacia `develop` lo abre la persona; propuesta y checklist en la preparación de revisión al final de este documento.

### 2026-11-11 · Codex con Sebas · correcciones de auditoría HU-09 · rama `feat/URB-09-HU-09-actualizar-propiedad`
- **Hecho:** corregida la representación pública del motivo de retiro en `PropertySerializer`: `null` para consultas anónimas o sin contexto, texto conservado en almacenamiento y en el acceso autenticado existente. Se agregaron dos pruebas y se amplió la de republicación. Restaurado literalmente desde `origin/develop` el bloque histórico de criterios, métricas y gráfico de EP-2; las cifras vigentes de HU-09 quedan en una sección aditiva. Fase 0 autorizada por Sebas en esta conversación. Sin nuevos IDs, dependencias, migraciones ni cambios de frontend.
- **Pruebas:** línea base sobre `f2312a5`: 251 pruebas OK. Focalizadas antes de corregir: 10 pruebas, 4 fallos; después: 10 OK. Suite final: `Ran 253 tests in 110.251s`, `OK`, exit 0, `connection.vendor=sqlite`. Migraciones exit 1 por DT-92; PostgreSQL No ejecutado (DT-68, Nivel 1). Frontend comprobado en la revisión previa de esta sesión: 17/17, build exit 0, TypeScript sin diagnósticos y ESLint exit 0 con 2 avisos DT-24. Detalle de comandos y salidas en Estándares §4. `git diff --check` sin errores; bloque histórico de EP-2 idéntico a la referencia y filas base conservadas.
- **Falta:** validación humana de esta corrección Pendiente; se conserva V-45 de Sebas sin añadir aprobaciones. DT-92 y la política de visitas/oportunidades al retirar siguen pendientes. Correcciones locales sin commit; no se hizo push ni se abrió un PR.
- **Siguiente paso:** revisar el diff y autorizar los commits por capa; antes de pedir el PR, integrar `develop` actualizado conforme a `AGENTS.md` §5 y completar la auditoría de solo lectura en un chat nuevo (§11). Si esa integración cambia código, repetir las comprobaciones afectadas. El PR lo abre la persona; título y descripción propuestos más abajo.

### 2026-11-11 · Codex con Sebas · cierre documental de V-45 · rama `feat/URB-09-HU-09-actualizar-propiedad`
- **Hecho:** Sebas completó y aprobó V-45 el 2026-11-10 a las 14:59 (Bogotá), con observación del recorrido de edición, retirada, reactivación y republicación, y cuatro evidencias locales en `C:/Users/mateo/Documents/Urbanex/evidence/HU-09/`. Los dos criterios de HU-09 quedan Implementados, Verificados y Validados; DT-44 queda Resuelto. HU-09 permanece en Pruebas hasta la auditoría y el merge.
- **Integración y pruebas:** `origin/develop` `47d09ed` integrado en `048341a`, conservando HU-09 y HU-46. `connection.vendor` = `sqlite`; suite completa de Estándares §4 → 251 pruebas, OK, exit 0. Frontend 17/17; TypeScript y ESLint exit 0, con dos avisos conocidos DT-24; build exit 0, 15/15 páginas. `makemigrations --check --dry-run` exit 1 solo por `documents/0002_alter_document_file.py` (DT-92), sin generar ni aplicar migraciones. PostgreSQL No ejecutado (DT-68, Nivel 1).
- **Documentación:** actualizados de forma aditiva Progress, Estado, Avance, Deuda, Estándares, GPS, USM y Seguridad. EP-2 pasa a 17/24 criterios implementados, 15/24 verificados y 12/24 validados; los puntos de HU completas no se suman antes de la auditoría y el merge.
- **Falta:** realizar la auditoría obligatoria en un chat nuevo de solo lectura. Push requiere orden de Sebas; el PR lo abre la persona. La política sobre oportunidades/visitas al retirar sigue pendiente.
- **Siguiente paso:** ejecutar la auditoría de `AGENTS.md` §11 y corregir cualquier hallazgo antes del push y el PR.

### 2026-11-09 (noche) · Pablo (con Claude Code) · rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm` (lote 4, sobre el lote 3)
- **Entorno:** worktree `C:\Users\Pablo\Desktop\Urbanex-lote4`. La rama se creó desde `origin/develop` y, por decisión de Pablo, se rebasó sin commits propios a la cabeza del lote 3 (`0c0f0a7`, PR #21) para heredar `opportunities.0002`; renombrada con las claves Jira correctas (HU-16 = URB-20, HU-15 = URB-21, HU-29 = URB-35, HU-30 = URB-36). `backend/.env` copiado de la carpeta principal (`DB_ENGINE=sqlite`; `EMAIL_PROVIDER` toma `console` por defecto), base nueva con `migrate` y `setup_demo_data`, `npm install`. Script de demo **fuera del repo** en `evidencias\Lote4\` (Ronda 8).
- **Commits (por capa, orden de Pablo):** `8d0b3b3` modelo `OpportunityInteraction` y `opportunities.0003` · `a073aa1` pruebas del modelo · `be8841f` API pública HU-15/HU-16 · `dbb49d7` sus pruebas · `9c11c73` tasas configurables · `b9ee341` API HU-29/HU-30 e I-06A · `7767f87` sus pruebas · `a1887d4` CIERRE sin interacciones y motivo de bloqueo · `1943bf4` sus pruebas · `f67c117` tipos, cliente y lógica pura · `9c59167` P-07 · `351a08a` I-06A · `9b83b4b` enlace desde I-06 · un commit por documento (Deuda, AGENTS §4, Seguridad, Estado, Avance, GPS, USM, DoD y este). Push: solo los dos primeros hasta ahora; el resto con la orden de Pablo de este cierre.
- **Hecho:** HU-15 (botón `wa.me` en P-07, oculto sin celular válido o asesor activo), HU-16 (formulario de interés con LOPDP, sin duplicar contacto ni oportunidad, interacción SISTEMA), HU-29 (un paso a la vez hasta Pendiente de cierre, con requisitos de visita y precio final) y HU-30 (NOTA y CONTRAOFERTA inmutables; Cierre sin interacciones), I-06A nueva y enlace desde I-06. Decisiones en DS-50.
- **Evidencia:** suite → `Ran 318 tests`, **OK** (263 + 55 nuevas); `makemigrations --check` → solo `documents/0002` (DT-92/DT-77); `npm test` 22/22, build, tsc (tras el build, DT-78) y eslint (0 errores, 2 avisos DT-24) en verde (Estándares §4). PostgreSQL: **No ejecutado** (DT-68).
- **Hallazgos y preguntas registradas:** DT-154 (PERDIDA, HU-31, siguiente bloque), DT-155 (tasas en las vistas; unificar en `settings.py` tras fusionar lote 3, lote 4 y HU-46), DT-117 con nota (celular del asesor en P-07: **Pendiente de revisión de GUI por Pablo**), SEC-20 y SEC-21, C-09 (corte de RF-06; Pablo citó "C-04", que ya es el plan de sprints) y C-10 (interés sin asesor activo). Rango nuevo DS-50..69 en `AGENTS.md` §4 (Pablo avisa a Sebas).
- **Falta:** validación visual de Pablo (Ronda 7 del lote 3 y Ronda 8, V-86 a V-95); auditoría de solo lectura (§11) de cada PR; el PR del lote 4 lo abre Pablo (hacia `develop`, después del PR #21 o marcado como dependiente); avisar a Sebas de `AGENTS.md` y DT-155.
- **Siguiente paso:** Pablo valida del lote 3 al lote 4; luego HU-31 (DT-154).

### 2026-11-09 · Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21, borrador)
- **Entorno:** worktree `C:\Users\Pablo\Desktop\Urbanex-lote3` (desde `58c917c`). `backend/.env` copiado de la carpeta principal (`Urbanex`), con `DB_ENGINE=sqlite` y `EMAIL_PROVIDER=console` (agregado en la copia). Entorno pipenv propio desde `Pipfile.lock`, `npm install`, `migrate` en una base nueva y `setup_demo_data`; `setup_visits_demo` → 0 visitas (no hay propiedades Disponibles; ver la preparación de la Ronda 7).
- **Commits (por capa, orden de Pablo):** `b37a8bc` modelos y migraciones · `dcb2241` API HU-19/HU-20 (estado intermedio probado: opportunities + visits 134 OK) · `90375d1` API HU-25 · `8878aa5` P-07 y P-08 · `b14ee34` I-08 · el commit de documentación (este registro). Sin push.
- **Hecho:** HU-19, HU-20 y HU-25 según DS-39. Migraciones nuevas `opportunities.0002` (`changed_by` opcional) y `visits.0003` (`confirmation_email`, `outcome_recorded_at`, `outcome_recorded_by`). Endpoints: `POST /api/visits/properties/<id>/request/`, `GET /api/visits/public/<token>/` y `POST /api/visits/<id>/outcome/`. Pantallas: formulario en P-07, P-08 nueva (`/visits/[token]`) y, en I-08, "Confirmar por WhatsApp" y el modal del resultado.
- **Evidencia:** suite → `Ran 263 tests`, **OK** (229 + 34 nuevas); `makemigrations --check` → solo `documents/0002` (DT-92/DT-77); `npm test` 17/17, build, tsc y eslint (0 errores, 2 avisos DT-24) en verde (detalle en Estándares §4). PostgreSQL: **No ejecutado** (DT-143).
- **Decisiones de Pablo (2026-11-09):** commits por capa (6). DT-149 y DT-151 se reparan desde el 2026-11-10, cada uno en un commit aislado; DT-150 pospuesto (antes, entender el proceso de oportunidades); DT-152 aplazado, se propone a Sebas. Seguridad: nueva §1.3 con **toda** la superficie pública sin sesión, SEC-17 a SEC-19 y DT-153 (DRF permite todo por defecto).
- **Falta:** validación visual de Pablo (V-78 a V-85); push (con orden de Pablo); auditoría de solo lectura (§11); DT-143 (restricción de exclusión y suite en PostgreSQL) en un commit o rama posterior; avisar a Sebas de DT-152 y DT-153 (`settings.py` es compartido).
- **Siguiente paso:** Ronda 7; desde el 2026-11-10, DT-149 y DT-151.

### 2026-11-09 · Codex con Sebas · HU-09 en rama independiente · rama `feat/URB-09-HU-09-actualizar-propiedad`
- **Hecho:** creada `.worktrees/hu09` desde develop `966cc50`; la carpeta principal conserva HU-46 `74d94c4` limpia, sin borrar ramas. Sebas autorizó Fase 0 y definió retiro Disponible/Reservado → No disponible con motivo, y reactivación No disponible → En captación. Nuevas acciones API con permisos y bloqueo transaccional; botones Retirar/Reactivar con Dialog y motivo, actualización de fila y mensaje de republicación; edición sin asignación manual de estados finales. Se conserva el último motivo al reactivar.
- **Pruebas:** línea base 229 OK; focalizadas finales 8 OK; suite final 237 OK, exit 0, SQLite. Frontend 17/17, build/TypeScript/ESLint exit 0, dos avisos preexistentes. Primer test focalizado falló por expectativa de código de error, corregido; primer build falló por descarga de fuentes, repetición con red terminó correctamente. Registro completo de comandos/resultados en Estándares §4. Migraciones exit 1 por DT-92; no se generan ni aplican. PostgreSQL No ejecutado (DT-68, Nivel 1).
- **Documentación:** Estado, Avance, Deuda, GPS, Seguridad, USM y Estándares actualizados de forma aditiva. V-45 preparada con tabla vacía y Pendiente, ID comprobado contra las referencias remotas tras fetch. No se aprueban validaciones humanas ni se recalculan porcentajes. HU-09 queda en Pruebas; DT-44 resuelto en código, validación Pendiente.
- **Falta:** Sebas realiza V-45; política de efectos del retiro sobre visitas/oportunidades sigue pendiente, sin inventar cancelaciones. DT-103, filtro de propiedades de I-06, queda fuera del alcance aprobado y requiere coordinación con Pablo. No se agregan dependencias, migraciones ni cambios en oportunidades. No se hace commit, push ni PR de HU-09: requieren su orden correspondiente.
- **Siguiente paso:** abrir la carpeta `.worktrees/hu09` en otra ventana y revisar el flujo con datos sintéticos locales; mantener HU-46 mientras Pablo revisa PR #20. Cuando HU-46 se fusione, incorporar develop a esta rama y comprobar cualquier conflicto antes del PR de HU-09. HU-10 se trabaja después en su propia rama.

### 2026-11-09 · Codex con Sebas · publicación de corrección PR #20 · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** Sebas autorizó revisión, commit y push a la rama del PR existente. Commits: `ff92374` (autenticación y pruebas), `c4e07b1` (solo el compartido `users/views.py`) y `e84c1f9` (handoff y resultados). `git fetch origin` completado: develop sigue en `966cc50` y la cabeza remota del PR antes del push en `00dd676`. Comentarios del PR: lista vacía mediante GitHub.
- **Registro humano:** Sebas agregó la fila del 2026-11-09, 16:13:56, sobre rechazo de la sesión anterior y acceso con la contraseña nueva. Indicó la captura `ResetPasswordUsuarioBloqueado` y sustituyó el marcador. Se completa únicamente el subdirectorio de su ruta para apuntar al archivo existente `evidence/HU-46/ResetPasswordUsuarioBloqueado.png`; se conservan su fecha, hora, observación y resultado. Los registros anteriores se conservan como historial. No se emite una aprobación del agente ni se atribuye a Sebas una comprobación de renovación que su fila no menciona.
- **Comprobaciones:** código sin cambios posteriores a la suite de 243 pruebas OK y 14 focalizadas; frontend 17/17. No se repiten suites por esta etapa documental y de Git. `git diff --check` sin errores y `git ls-files -u` sin entradas; no se preparan archivos prohibidos ni migraciones. DT-92 y PostgreSQL No ejecutado (DT-68, Nivel 1) continúan declarados.
- **Siguiente paso:** subir estos commits y este registro a `origin/feat/URB-04-HU-46-recuperar-contrasena` y comprobar la cabeza remota. Pablo debe revisar la corrección y publicar la descripción del PR (borrador local `evidence/PR20_descripcion.md`), conforme a DS-31. No se edita ni fusiona el PR ni se publica en develop/master. HU-46 permanece en Pruebas; el dictamen previo No apto no se sustituye por una aprobación nueva del agente.

### 2026-11-09 · Codex con Sebas · corrección de auditoría PR #20 · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** Fase 0 presentada y autorizada. `authentication.py` emite y comprueba `password_version`; `LoginView` usa esa emisión en el archivo compartido `users/views.py`. Se rechazan tokens anteriores dentro del mismo segundo y se permite iniciar sesión inmediatamente con la nueva contraseña. Los JWT heredados sin versión del segundo ambiguo requieren volver a iniciar sesión; los posteriores conservan compatibilidad. Dos regresiones nuevas en `users/tests.py`. Documentación actualizada de forma aditiva, sin cambiar registros humanos ni porcentajes.
- **Pruebas:** línea base SQLite 241 OK; pruebas focalizadas 14 OK; suite completa final 243 OK, exit 0. `makemigrations --check --dry-run` exit 1 por DT-92; no se crean ni aplican migraciones. Frontend `npm test` 17/17, exit 0; build/TypeScript/ESLint No ejecutados en esta corrección backend/documentación. PostgreSQL No ejecutado (DT-68, Nivel 1). Comandos y salidas reales en Estándares §4.
- **PR:** descripción y checklist preparados en `evidence/PR20_descripcion.md` (local, ignorado por Git). No se modifica el PR en GitHub ni se hace commit, push o merge. La auditoría previa concluyó No apto; esta implementación no cambia por sí sola aquel dictamen ni constituye una auditoría independiente nueva.
- **Falta y siguiente paso:** revisión humana de la corrección y del borrador; orden explícita de Pablo para editar el PR #20 hacia develop con ese contenido, conforme a DS-31. Comprobación visual sugerida, Pendiente: recuperar la contraseña con una sesión abierta, confirmar que la anterior deje de autorizar y que el nuevo login y su renovación funcionen. Se conserva la V-44 humana original; no se marca otra aprobación ni HU-46 Listo. DT-92 y DT-68 siguen pendientes.

### 2026-11-09 · Codex con Sebas · registro humano de ampliación V-44 · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** Sebas confirmó la fecha y hora y agregó personalmente la fila de la ampliación V-44: 2026-11-09, 15:13:56, recuperación válida con desbloqueo, contador cero e inicio de sesión con contraseña nueva. Evidencia local: `evidence/ResetPasswordUsuarioBloqueado.png`, excluida de Git. Se conserva su fila sin modificar el resultado humano.
- **Aclaración:** las notas anteriores que dejaban esta comprobación o su transcripción Pendiente quedan supersedidas por esa fila. Esta revisión del agente comprueba el registro y la existencia del archivo; no añade una aprobación ni pasa HU-46 a Listo.
- **Pruebas:** cambio exclusivamente documental; no se repiten las 241 pruebas SQLite ni las comprobaciones frontend ya registradas en Estándares §4. `git diff --check` sin errores. DT-92 y PostgreSQL No ejecutado (DT-68) siguen declarados.
- **Siguiente paso:** publicar el registro en la rama del PR #20 y realizar la auditoría de AGENTS §11 en un chat nuevo de solo lectura. HU-46 permanece en Pruebas; la revisión y el merge corresponden a las personas responsables.

### 2026-11-09 · Codex con Sebas · preparación de actualización del PR #20 · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** cierre de la fusión pendiente de `origin/develop` `966cc50` en `a39e72e`; cambio del archivo compartido `users/views.py` en `46f4ca3`; pruebas en `e3e2a35`. Se conserva el código comprobado con 241 pruebas OK en SQLite; la comparación SHA-256 confirma que los archivos de código coinciden con el worktree probado. No hay cambios funcionales posteriores que justifiquen repetir la suite.
- **Evidencia humana comunicada:** según Sebas en esta conversación, la nueva captura y comprobación del desbloqueo ya se completaron y el resultado es correcto. Existe `evidence/ResetPasswordUsuarioBloqueado.png`, excluida de Git; no se incorpora la imagen al repo. La hora de modificación del archivo es 15:13:56 del 2026-11-09; no se toma automáticamente como hora de la comprobación. La fila humana de la ampliación V-44 se deja para transcripción por Sebas conforme a §9.
- **GitHub:** PR existente #20 hacia `develop`; consulta de comentarios mediante la conexión GitHub devuelve lista vacía (`gh` no está instalado). Sebas autoriza el push a la rama HU-46 para actualizar ese PR; no se edita el PR ni se publica en `develop`/`master`.
- **Falta:** transcribir el registro humano con su fecha y hora confirmadas; auditoría en un chat nuevo de solo lectura antes de solicitar merge; DT-92 sigue pendiente y PostgreSQL No ejecutado (DT-68, Nivel 1). La HU permanece en Pruebas; el agente no emite aprobación humana ni declara la rama Apta para PR.
- **Siguiente paso:** publicar los commits y comprobar que origin/HU-46 coincida con HEAD; después, auditoría y revisión por Pablo. La autorización de push no incluye fusionar el PR.

### 2026-11-09 · Codex con Sebas · ampliación de recuperación · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Decisión:** Sebas indicó en esta conversación que completar la recuperación segura debe desbloquear automáticamente y limpiar los intentos. Supersede la pregunta de negocio de las notas anteriores; no se atribuye a Pablo.
- **Hecho:** `PasswordResetConfirmView` guarda contraseña, `is_locked=False` y `failed_attempts=0` en la transacción existente; no cambia solicitudes de correo, activación ni desbloqueo administrativo. Tres pruebas cubren recuperación e inicio de sesión de una cuenta bloqueada, rechazo de enlaces inválidos/vencidos/usados sin desbloqueo y reinicio de intentos de una cuenta aún no bloqueada. Se actualiza el handoff sin borrar el historial.
- **Evidencia humana:** según Sebas, 2026-11-09, las evidencias anteriores están bien. Se conserva V-44. La ampliación de desbloqueo tiene pasos adicionales debajo de V-44 y queda Pendiente de comprobación por una persona.
- **Evidencia técnica:** suite completa 241 pruebas OK, exit 0, SQLite; `makemigrations --check --dry-run` exit 1 solo por DT-92. Sin cambios de frontend en esta ampliación; se conservan sus resultados de esta sesión. Comandos completos en Estándares §4.
- **Falta y siguiente paso:** registrar esa comprobación visual, revisar el diff, autorizar el commit para cerrar la fusión pendiente y realizar la auditoría de solo lectura en un chat nuevo antes del PR. DT-92 sigue pendiente; PostgreSQL No ejecutado (DT-68, Nivel 1). No se hace commit, push ni PR en esta sesión. Resultados reales en Estándares §4.

### 2026-11-09 · Codex con Sebas · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** revisión del checklist actualizado en `.worktrees/hu46-review` (HEAD separado en `867159e` más copia de los archivos de la fusión pendiente con `origin/develop` `966cc50`). Se conservan los enlaces de visitas y oportunidades y la sesión de HU-46. Se agregan tres pruebas de D-05: cambio manual, activación y cookie Secure según DEBUG. Se sincroniza el handoff con el registro humano existente de V-44, sin emitir una aprobación del agente ni modificar las entradas de Pablo.
- **Evidencia técnica:** SQLite confirmado por `connection.vendor`; suite completa 238 pruebas OK, exit 0; frontend 17/17, build y TypeScript exit 0; ESLint exit 0 con dos avisos preexistentes. `makemigrations --check --dry-run` exit 1 por DT-92; no se crea ni aplica migración. Registro detallado de comandos e intentos fallidos en Estándares §4. PostgreSQL No ejecutado (DT-68; Nivel 1 según DS-35).
- **Evidencia humana:** Sebas registró V-44 el 2026-11-07 a las 16:19; existe `evidence/HU-46/Screenshot 2026-11-07 161628.png`. Esta sesión comprueba la existencia del archivo, no vuelve a validar visualmente el flujo ni modifica su fila humana. Revisar por persona la cobertura de evidencia por criterio según DS-35; conservar los archivos solo localmente.
- **Falta:** confirmar con Pablo la regla sobre recuperación de cuentas bloqueadas (se conserva el bloqueo); revisión humana de la integración y auditoría en un chat nuevo de solo lectura antes del PR. HU-46 permanece en Pruebas. SEC-05 no se cierra globalmente.
- **Siguiente paso:** revisar el diff y autorizar por separado el commit que concluya la fusión pendiente. No se hizo commit, push ni PR; la carpeta principal conserva MERGE_HEAD. PostgreSQL es obligatorio al cierre de lote/entrega, no bloquea por sí solo un PR de Nivel 1 con DT-68.

### 2026-11-07 · Copilot con Sebas · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** Sebas reportó haber completado los cinco pasos de V-44 en la interfaz. Se preparó el texto para que Sebas registre la evidencia en la tabla; la fila permanece pendiente hasta que la persona la copie allí. Se crearon ocho commits locales de HU-46; no se hizo push ni se abrió PR.
- **Evidencia:** suite backend 165/165 OK; `npm test` 9/9; TypeScript y build exit 0; ESLint exit 0 con 2 avisos preexistentes. `git diff --check origin/develop...HEAD` exit 0. La captura con token usado queda solo local, fuera de los commits.
- **Falta:** Sebas debe pegar y guardar la fila V-44, revisar la evidencia y realizar la suite contra PostgreSQL aislado antes del PR. No hacer push a `develop` ni `master`.
- **Siguiente paso:** completar el registro humano de V-44, crear un commit documental si corresponde y luego subir esta rama para que Sebas abra el PR hacia `develop`.

### 2026-11-06 · Copilot con Sebas · rama `feat/URB-04-HU-46-recuperar-contrasena`
- **Hecho:** implementación de HU-46 en backend y frontend: recuperación de contraseña con enlace de 60 minutos y uso único; refresh JWT en cookie HttpOnly, CSRF, logout e invalidación de tokens al cambiar contraseña. D-05 personalizado registrado como confirmado por Pablo, según Sebas.
- **Evidencia técnica:** suite backend integrada 165/165 OK en SQLite; `npm test` 9/9; TypeScript y build exit 0; ESLint exit 0 con 2 avisos preexistentes. `makemigrations --check --dry-run` exit 1 por la diferencia preexistente `documents/0002_alter_document_file.py` (DT-92); no se generó ni aplicó esa migración. PostgreSQL **No ejecutado**: el intento inicial encontró que `test_postgres` ya existía y se detuvo; no se borró ni reutilizó esa base.
- **Pendiente:** V-44 y validación visual por Sebas; revisar los dominios reales de producción para CORS/CSRF. No se hizo commit, push ni PR.
- **Siguiente paso:** Sebas ejecuta V-44 en la interfaz con una cuenta de prueba, registra quién/fecha/hora/resultado y guarda las capturas sin tokens ni datos personales.

### 2026-11-08 (noche, tarde) · Pablo (con Claude Code) · rama `docs/post-merge-pr15` (PR #18, solo documentación)
- **Hecho:** merge de `origin/develop` (`e19a5df`, PR #19) en `2d1ac9a`, conservando las filas de ambos lados. El merge lo había empezado otro asistente, que dejó texto reescrito (celda "Última actualización" de este archivo resumida y duplicada; "DS-35 sigue reservado" borrado en DS-36): restaurado en `3976508`. Comando de la DoD con `apps.visits.tests` y registro de ejecución en formato de párrafo (`f03d45a`); HU-22, HU-18 y HU-24 a **Listo** (`b8f2b16`); **DS-35** (definición de acabado en dos niveles, decisión aplicada por Pablo), **DS-38** (PR #19 sin revisión formal aprobada en GitHub) y **DT-148** (límite de 30/min por proceso) en `d6c0ed3`; DoD con historial al final (`0b2c9a8`); `AGENTS.md` §10, formato de los registros (`6bea04c`); plan de reparto como PLAN (`70ccf00`). DT-140..169 en `AGENTS.md` §4 (DS-33).
- **Evidencia:** con `connection.vendor` = `sqlite`, la suite de Estándares §4 → 229 pruebas, **OK** (exit 0); `makemigrations --check --dry-run` → exit 1 solo por `documents/0002` (DT-92). `git diff --name-only origin/develop...HEAD` → solo `.md`, más `.gitattributes` y `.gitignore` (de `b312737`, DS-36; se quedan por decisión de Pablo). Suite contra PostgreSQL: **No ejecutado** (DT-68). Sin cambios de código.
- **No aplicado:** el stash del 2026-11-06 (enlaces del USM): esos enlaces ya están en el USM §3. El stash se conserva.
- **Falta:** push de la rama (orden de Pablo), auditoría de solo lectura del PR #18 (`AGENTS.md` §11) y merge. Pablo avisa a Sebas cuando el PR #18 esté en `develop`. Pendientes vistos: el §5A de Avance de épicas sigue diciendo "0/3 HU · 0/8 pts, en Pruebas" aunque HU-22, HU-18 y HU-24 ya están en Listo (no se tocó, fuera del alcance); el "resultado esperado" del comando de Estándares §4 todavía cita 116/155 pruebas.
- **Siguiente paso:** Sebas, HU-09; Pablo, lote 3 (HU-19, HU-20, HU-25).

### 2026-11-08 (noche) · Pablo (con Claude) · rama `feat/URB-19-18-27-HU-22-HU-18-HU-24-visitas` (PR #19, ya no es borrador)
- **Auditoría de solo lectura (§11):** "Merge con correcciones menores". Suite 228/228 OK, `npm test` 17/17, build/tsc exit 0, eslint 0 errores (2 avisos DT-24), `makemigrations --check` solo `documents/0002` (DT-92).
- **Decisión (Pablo, 2026-11-08):** las capturas de V-65 a V-77 **no se recapturan**. Queda como evidencia el registro escrito de cada V (quién, cuándo, qué vio).
- **Corregido:** `clean()` de `AgentAvailability` y `Visit` ya no lanza `ValueError` sin horas (500 en el admin), con la prueba `CleanWithoutTimesTests`; nota en DS-37 (commit de la constante). La nota anterior decía "PR #19, borrador": el PR ya no está en borrador.
- **Observación sin ID (rango DT por definir):** el límite de 30/min del endpoint público usa la caché local (LocMemCache), así que cuenta por proceso; revisar caché compartida y `NUM_PROXIES` al desplegar.
- **Falta:** comando de la §4 del DoD con `apps.visits.tests` (228); filas del GPS para los archivos nuevos; decidir el rango de DT-140+ en `AGENTS.md` §4 (DT-143..147 ya usados); título y descripción del PR (orden explícita de Pablo, DS-31); avisar a Sebas del conflicto en `SiteNav.tsx` y `Project_Progress.md` con la rama HU-46; suite en PostgreSQL pendiente (DT-68).

### 2026-11-08 · Pablo (con Claude) · rama `feat/URB-19-18-27-HU-22-HU-18-HU-24-visitas` (PR #19, borrador)
- **Hecho:** validación visual del lote 2 (HU-22, HU-18, HU-24 y la barra por rol) en el worktree `Urbanex-lote2`, con SQLite local y `EMAIL_PROVIDER=console`: **V-65 a V-77 Aprobadas por Pablo** (2026-11-07, 20:55, a 2026-11-08, 00:28). Ver **Ronda 6**. Sin cambios de código.
- **Registrado:** DS-37 (antelación mínima de 2 h configurable), DT-143 (exclusión de visitas cruzadas en PostgreSQL, con HU-19) y DT-144 a DT-147 (observaciones de interfaz de la ronda, P3). La agenda (HU-24) muestra nombre, teléfono y correo del cliente al asesor: pregunta abierta para el tutor, anotada en DT-117/SEC-16.
- **Evidencia:** Pablo tomó las capturas de cada V, pero se guardaron en `Urbanex-lote2\capturas\` (dentro del worktree, sin rastrear) y un agente las borró por error con `Remove-Item -Recurse -Force` el 2026-11-08 durante la corrección de este commit. Queda el registro escrito de cada V (quién, cuándo, qué vio). **Pendiente (Pablo): decidir si se recapturan** con la misma BD del worktree; si se hace, se agrega una fila nueva en cada V con la fecha real.
- **Nota:** `admin.demo` no es staff de Django; en V-73 la visita se creó con `setup_visits_demo` y se canceló por shell.
- **Falta:** quitar el borrador del PR #19, auditoría de solo lectura (`AGENTS.md` §11) y merge. HU-22, HU-18 y HU-24 siguen en **Pruebas** hasta entonces.

### 2026-11-06 · rama `docs/post-merge-pr15`: merge de `origin/develop` en la worktree correcta
- **Hecho:** se conserva la información de la rama `feat/URB-30-34-HU-27-HU-34-oportunidades` y la de `origin/develop` (`5fb3910`, PR #14 y #16), dejando el handoff sin conflictos y sin tocar código. Se mantiene la nota del PR #15 (HU-27 y HU-34 ya no son "Rama sin fusionar"), la nueva `DS-33` y la resolución del merge en `Project_Progress.md` y `URBANEX_USM_TRAZABILIDAD.md`.
- **Evidencia:** `git status --short --branch` en `Urbanex-visitas` quedó limpio; `git diff --check` sin errores; `git log --oneline --decorate --graph --max-count=10` confirma `9aafb21` sobre `8f68e4e`.
- **Siguiente paso:** seguir con la verificación documental y dejar el branch en estado de resumen final, sin push ni rebase.

### 2026-11-06 · Copilot con Sebas · evidencia V-43 para PR #17
- **Hecho:** se registró la prueba manual de acceso como Asesor en V-43 para publicar la actualización de la bitácora en la rama `feat/URB-03-HU-45-desbloquear-cuenta`.
- **Evidencia:** commit `2bd4be8` publicado en la rama del PR; suite backend SQLite: 159 pruebas OK (exit 0). `makemigrations --check --dry-run`: exit 1 por la diferencia conocida `documents/0002_alter_document_file.py` (DT-92), sin generar ni aplicar migraciones. La ruta `evidence/HU-45/V-43-no-admin.png` no existe en este checkout; Sebas confirmó que la captura se adjuntará o ya está adjunta al PR por separado.
- **Pendiente:** confirmar que la captura esté adjunta al comentario del PR.
- **Siguiente paso:** confirmar que la captura esté adjunta al comentario del PR #17.

### 2026-11-05 · Copilot con Sebas · aclaración de PR #17
- **Hecho:** Sebas confirmó que el cambio en `backend/apps/users/views.py` se había coordinado antes; la pregunta pendiente queda resuelta. Texto preparado para Pablo, sin publicar: «Según Sebas, el cambio en `backend/apps/users/views.py` fue coordinado previamente. DT-111 (`slug` estable de HU-12) sigue pendiente y fuera de HU-45; DT-49 indica usar `git commit -F <archivo>` en PowerShell 5.1. La notificación persistente de HU-45 se sigue en DT-120. DT-92 (`documents/0002_alter_document_file.py`) es una diferencia conocida; no se generó ni aplicó migración. Suite contra PostgreSQL: **No ejecutado**; se coordinará más adelante con Pablo».
- **Evidencia:** PR #17 está abierto desde `feat/URB-03-HU-45-desbloquear-cuenta` con destino `develop`; `AGENTS.md` §5 indica integrar por PR a `develop`. Suite backend SQLite: 159 pruebas, OK (exit 0). `makemigrations --check --dry-run`: exit 1, detecta `documents/0002_alter_document_file.py` (DT-92). PostgreSQL: **No ejecutado**. No se publicó comentario ni se cambió el destino del PR.
- **Pendiente:** Pablo debe aclarar/corregir la nota y confirmar la evidencia visual. No se tocaron los otros archivos de documentación modificados previamente.
- **Siguiente paso:** coordinar con Pablo la corrección del destino y la captura humana antes de cerrar la revisión.

### 2026-11-04 (tras el merge del PR #15) · Pablo (con Claude Code) · rama `docs/post-merge-pr15` (desde `develop` `043cfb5`)
- **Hecho:** Fase 0 del lote 2 (visitas: HU-22, HU-18, HU-24) con el diseño aprobado por Pablo. Tareas posteriores al merge del PR #15: HU-27 y HU-34 a **Listo** (USM §4, Estado de procesos, Avance de épicas EP-5 2/9 HU · 6/32 pts) y **DS-32**, en `cc011c0`. Rango nuevo de DT (**DS-33**, DT-140..169 para Pablo) en `AGENTS.md` §4.
- **Evidencia (línea base sobre `043cfb5`, worktree `Urbanex-visitas`):** `connection.vendor` = `sqlite`; la suite de Estándares §4 → `Found 155 test(s)` · `OK`; `makemigrations --check --dry-run` → exit 1 por `documents/0002` (falso positivo del worktree, DT-77/DT-92); `npm test` → 9/9. Suite contra PostgreSQL: **No ejecutado** (DT-68).
- **Decidido por Pablo (para la rama de visitas, se registran allí):** hora de Ecuador explícita en visitas sin cambiar `TIME_ZONE` (DS-34); visitas de 60 min por defecto, editables por franja, mínimo 30; antelación de 2 h provisional en una constante (pregunta pendiente para la empresa, como C-02); el asesor ve solo su agenda y el admin elige un asesor; las visitas demo dejan la oportunidad en Contacto Inicial; enlaces de I-08 e I-09 en `SiteNav.tsx` en un commit aparte (Pablo avisa a Sebas).
- **Falta:** que Pablo abra el PR corto de `docs/post-merge-pr15` y lo fusione; que avise a Sebas de DS-33 y de la revisión pendiente del PR #15 (DS-32).
- **Siguiente paso:** con el PR fusionado, crear `feat/URB-19-18-27-HU-22-HU-18-HU-24-visitas` desde `develop` actualizado y empezar por HU-22.

---
 PostgreSQL queda **No ejecutado** hasta coordinar con Pablo un entorno autorizado. Confirmar con Pablo la coordinación previa sobre `backend/apps/users/views.py`; si no se avisó antes, avisar ahora y dejar constancia honesta.- **Siguiente paso:** incorporar esas notas en el PR cuando Pablo lo prepare y resolver con él la coordinación de `views.py` y el entorno PostgreSQL.

### 2026-11-04 · Copilot con Sebas · rama `feat/URB-03-HU-45-desbloquear-cuenta`
- **Hecho:** rama adelantada por fast-forward a `043cfb5` (PR #15 integrado en `develop`); se restauraron los cambios guardados sin borrar los stashes, se conservaron `PropertyOwnershipTests` y `AccountUnlockApiTests`, y se resolvieron los seis conflictos. Según Sebas, V-43 se ejecutó después del último ajuste e incluyó el bloqueo tras cinco intentos, el desbloqueo en A-01 y el login posterior.
- **Evidencia backend:** desde `backend/`, con `DB_ENGINE=sqlite` y `PIPENV_DONT_LOAD_ENV=1` (sin cargar `.env`; `EMAIL_PROVIDER` quedó en su valor por defecto `console`), `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests` → `Ran 159 tests`, **OK** (exit 0). La advertencia JWT y el rechazo de Resend corresponden a pruebas; el rechazo está simulado con `mock.patch` en `apps/users/tests.py`.
- **Evidencia adicional:** desde `backend/`, `pipenv run python manage.py makemigrations --check --dry-run` → exit 1; detecta `apps/documents/migrations/0002_alter_document_file.py` (DT-92). No se generó ni aplicó migración. Desde `frontend/`: `npm test` 9/9; `npx tsc --noEmit -p .` exit 0; `npx eslint .` exit 0 con 2 avisos de `SiteNav`; `npm run build` exit 0 (11/11 páginas).
- **Pendiente:** PostgreSQL no verificado. El intento con la configuración por defecto abortó antes de correr pruebas porque ya existe `test_postgres`; no se borró ni reutilizó esa base. Coordinar con Pablo el entorno PostgreSQL autorizado y DT-92; después, hacer la auditoría de solo lectura en un chat nuevo. No se hizo commit, push ni PR.
- **Siguiente paso:** coordinar con Pablo la base de pruebas PostgreSQL y el tratamiento de DT-92; cuando estén resueltos, completar la auditoría previa al PR.

### 2026-11-04 (noche) · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (PR #15, borrador)
- **Hecho:** auditoría de solo lectura sobre `105cfd6`: **No apto**, solo por documentación. Código, migraciones, IDs y merge sin problemas: de las 305 líneas que agregaron los PR #14 y #16 no se perdió ninguna; hay una sola sección de notas y no quedan marcadores de conflicto. `gh pr view 15` → `mergeable: MERGEABLE` (BLOCKED: borrador y sin revisión). Con el "ok" de Pablo: nota de cierre del merge al día (push ya hecho), V-26..V-32 del 2026-11-03 citadas en Estado de procesos y Avance de épicas, y nueva sección **Traza de la rama** (abajo). Cuerpo del PR y mensaje para Sebas redactados en un borrador de correo para Pablo; el PR lo edita Pablo en GitHub (DS-31).
- **Evidencia:** `connection.vendor` = `sqlite`; `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests` → `Ran 155 tests in 305.362s` · `OK`; `makemigrations --check --dry-run` → "No changes detected", exit 0. Frontend: `npx tsc --noEmit -p .` exit 0; `npx eslint .` 0 errores y 2 avisos (DT-24); `npm test` 9/9. `npm run build`: **No ejecutado** en esta sesión (escribe `.next`). Suite contra PostgreSQL: **No ejecutado** (DT-01).
- **Hallazgos sin arreglar:** `settings.py` y `urls.py` van en commits mezclados (`257ba1c`, `4282a87`), contra `AGENTS.md` §5; se explica en el PR, sin reescribir el historial. Las filas de V-26..V-32 del 2026-11-01 siguen como "Aprobado" sin captura; quedan como antecedente.
- **Falta:** ~~suite contra PostgreSQL o N/A con motivo (decisión de Pablo); `npm run build`; enviar el aviso a Sebas; pegar el cuerpo del PR; push de este commit (con la orden de Pablo);~~ nueva auditoría de solo lectura en un chat nuevo. **(2026-11-04, más tarde)** Push de `6cfdd53` hecho con la orden de Pablo. `npm run build` lo corrió Pablo en `frontend/`: "Compiled successfully", 11/11 páginas, incluidas `/dashboard/opportunities` y `/dashboard/opportunities/new` (Next.js 16.3.4). Pablo envió el aviso a Sebas. PostgreSQL: pendiente por decisión de Pablo (no hay PostgreSQL local), registrado como nota en DT-68. Pablo pega el cuerpo del PR (corregido por Pablo, 2026-11-04).
- **Siguiente paso:** PostgreSQL y build → aviso a Sebas → push → auditoría → PR #15 listo → merge → quitar "Rama sin fusionar" de HU-27 y HU-34 en el USM.

### 2026-11-04 · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (PR #15, borrador)
- **Hecho:** merge de `origin/develop` (`5fb3910`, con el PR #14 de HU-12 y el PR #16 de DS-31) en `2fac92d`, sin rebase ni squash. Hubo 13 conflictos, todos en los 7 `.md` del handoff. Se conservaron las filas y notas de ambos lados: en las celdas "Última actualización", la entrada del merge, el texto completo de `develop` y las entradas propias de la rama; una sola sección de notas de cierre, con las del mismo día ordenadas por la hora de sus commits; V-26..V-32 y V-60..V-64 sin tocar. Sin IDs repetidos entre los dos lados (DT, FX, DS, SEC y V). Un script comparó a tres bandas que no se perdiera ninguna línea. En `386fb45`, por decisión de Pablo: en la Deuda se quitaron la línea en blanco y el fragmento duplicado de DS-31 que dejó `23ae175` y que cortaban la tabla.
- **Evidencia:** `connection.vendor` = `sqlite`; `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests` → `Ran 155 tests` · `OK` (igual que la línea base antes del merge); `makemigrations --check --dry-run` → "No changes detected", exit 0. Frontend: `npm test` → 9/9; `npx tsc --noEmit -p .` exit 0; `npx eslint .` exit 0, 0 errores y los 2 avisos de `SiteNav` (DT-24); `npm run build` exit 0. No se corrió `migrate`. Suite contra PostgreSQL: **No ejecutado** (DT-01).
- **Falta:** ~~el push de estos 3 commits (con la orden de Pablo, sin force);~~ push hecho: `origin/feat/URB-30-34-HU-27-HU-34-oportunidades` = `105cfd6`, comprobado con `git ls-remote` (corregido por Pablo, 2026-11-04); la auditoría de solo lectura en un chat nuevo (`AGENTS.md` §11); el texto del PR; avisar a Sebas de `PropertyOwnershipTests`; que Pablo marque el PR #15 como listo y lo fusione.
- **Siguiente paso:** auditoría → PR #15 listo → merge → quitar "Rama sin fusionar" de HU-27 y HU-34 en el USM.

### 2026-11-03 (noche) · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (PR #15, borrador)
- **Hecho:** correcciones de la auditoría de solo lectura (`ceb4a70`); DT-117/SEC-16, datos personales de EP-5 (`0f7292b`); DT-109 resuelto: BD local reiniciada con respaldo en el Escritorio, `migrate` en SQLite y `setup_demo_data` (`c3cf5ed`). Pablo publicó A (Casa en Cumbayá) y B (Local en La Mariscal, con PDF de corretaje) y repitió **V-26 a V-32 con hora y captura** (22:51 a 23:49), todas **Aprobadas** por él. Hay una fila nueva en cada V, con las rutas de las capturas en OneDrive, fuera del repo.
- **Evidencia:** suite → `Ran 155 tests` · `OK` (SQLite); `makemigrations --check --dry-run` → "No changes detected". Suite contra PostgreSQL: **No ejecutado** (DT-01).
- **Observaciones:** el correo de Gemini del 2026-11-03 da por hechas la validación de fechas cruzadas y V-32 antes de que se hicieran (luego se hicieron, 23:46 y ~23:50) y menciona un merge que no se decidió. Se toma como fuente el dictado de Pablo y las capturas. ~~Pregunta abierta: ¿se registra como DT-118 que el catálogo vacío diga "No hay propiedades registradas aún" cuando sí hay propiedades, pero ninguna disponible?~~ Registrado como **DT-118** (P3) por decisión de Pablo (corregido por Pablo, 2026-11-03).
- **Falta:** ~~push de los commits locales (con orden de Pablo);~~ push hecho con la orden de Pablo, sin auditoría nueva por su decisión (corregido por Pablo, 2026-11-03); el texto del PR (nota sobre `settings.py` y `urls.py` en `257ba1c` y `4282a87`); avisar a Sebas de `PropertyOwnershipTests`; una nueva auditoría de solo lectura si Pablo la pide; marcar el PR como listo y fusionarlo (decisión de Pablo).
- **Siguiente paso:** Pablo autoriza el push → PR #15 listo → merge → quitar "Rama sin fusionar" de HU-27 y HU-34 en el USM.

### 2026-11-03 (tarde) · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`
- **Hecho:** correcciones de la auditoría de solo lectura (No apto por documentación), sin tocar código. (1) Las rutas de las 6 capturas de V-60 a V-62 apuntan a `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\HU-12\Pruebas anteriores (cambiar)\`, donde están ahora (no se movió ningún archivo). (2) DT-111 y "Fuera de alcance" de HU-12: el PR #9 ya se fusionó (`d71c7f2`); la migración del `slug` en `apps/users` se coordina con Sebas (HU-45). (3) Seguridad §3.1: el payload RSC se cita como `\u003c/script\u003e`. Decidido por Pablo: no se reordena el texto de `develop` en las cabeceras; la regla de `gh` va en la rama aparte `docs/regla-gh-solo-consultas` (DS-31).
- **Evidencia (en `ed396fd`; el código no cambió después):** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → `Found 116 test(s)`, **OK**; `makemigrations --check --dry-run` → exit 1, propone `documents/0002_alter_document_file.py` (DT-77/DT-92, no se creó); `npm test` → `tests 9 · pass 9 · fail 0`.
- **PostgreSQL (N/A decidido por Pablo, 2026-11-03; texto para el checklist DoD del PR, lo pega Pablo):** "Suite contra PostgreSQL: N/A. Motivo: cambio solo de frontend (`frontend/app/properties/[id]/page.tsx`, `frontend/lib/propertyMetadata.ts`, su prueba y `frontend/package.json`); no hay modelos, migraciones, vistas ni consultas nuevas en el backend. Suite en SQLite: 116 OK; `npm test`: 9/9."
- **PR (consultado con `gh pr list` y `gh pr view 14`, sin modificarlo):** #14, borrador, abierto, base `master`, cabeza `294358a`. Su descripción es una sola línea ("PR that it just for test and draft…"): **no tiene checklist DoD** ni el texto de PostgreSQL. La base `master` no coincide con `AGENTS.md` §5 (se vuelve a `develop` por PR); hallazgo para Pablo, no se tocó.
- **Falta:** V-63 (DT-110, al desplegar), DT-111 (`slug`, con Sebas), pegar el texto de PostgreSQL en el PR, nueva auditoría de solo lectura y pasar el PR a listo (Pablo).
- **Siguiente paso:** auditoría de solo lectura → Pablo pasa el PR a listo.

### 2026-11-03 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`
- **Hecho:** merge de `origin/develop` (`a071b97`, trae los PR #9 y #13) en `40dd147`. Hubo 7 conflictos, todos de documentación; se resolvieron sumando filas, sin reescribir las ajenas, y un script comprobó a tres bandas que no se perdió ninguna línea editada. **BD del worktree reiniciada** (DT-109; la BD de la carpeta principal la reinicia Pablo aparte): el `db.sqlite3` del worktree estaba vacío (0 bytes, respaldo en el Escritorio), `pipenv sync`, `migrate` (SQLite local, comprobado antes) y `setup_demo_data`. **V-64 aprobada por Pablo**: un título malicioso sale escapado en `<title>`, Open Graph y Twitter (Seguridad §3.1). En Seguridad se restauraron, por decisión de Pablo, dos frases de la celda "Fecha" que `develop` había perdido.
- **Evidencia:** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **116 OK**; `makemigrations --check --dry-run` propone `documents/0002_alter_document_file.py` (síntoma del worktree, DT-77/DT-92; no se creó). Frontend: `npm test` 9/9, `tsc` exit 0, `eslint` 0 errores y 2 avisos previos, `next build` exit 0. Línea base antes del merge: backend no ejecutable (Django sin instalar en el entorno del worktree); `npm test` 9/9.
- **Falta:** V-63 (al desplegar, DT-110), DT-111 (`slug`), suite contra PostgreSQL (No ejecutada), auditoría de solo lectura (`AGENTS.md` §11), push y PR (lo abre Pablo).
- **Siguiente paso:** auditoría en un chat nuevo → corregir → push (cuando Pablo lo diga) → PR.

### 2026-11-03 (tarde) · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (PR en borrador)
- **Hecho:** merge de `origin/develop` (`a071b97`, con los PR #9 y #13) en `46033df`. Hubo conflictos solo en documentación; se conservaron las filas de ambos lados, quedó una sola sección de notas de cierre y C-08 tiene el texto de `develop`, con una nota añadida. `frontend/CLAUDE.md` deja de versionarse (FX-21); la copia local sigue ignorada. En `bc53be6`: notas en DT-14 y DT-39 (C-08 confirmada, DS-30; SEC-01 sigue abierto) y DT-105/FX-23 resueltos, comprobados con HU-44 fusionada. En `36d1cec`: DT-106, dos pruebas del 403 de `IsInternalUser` con el rol heredado `cliente`. En `1ee3c1b`: DT-107, `PropertyOwnershipTests` en `users/tests.py` (asesor A dueño, 200; asesor B, 403 en PATCH, publish y requisitos), sin renombrar `client_user`. Registro: FX-25.
- **Evidencia:** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests` → `Ran 155 tests` · `OK` (SQLite, `connection.vendor` = `sqlite`); `makemigrations --check --dry-run` → "No changes detected", exit 0. Frontend: `npx tsc --noEmit -p .` exit 0; `npx eslint .` exit 0 con los 2 avisos de `SiteNav` (DT-24); `npm run build` exit 0. No se corrió `migrate` (ni local ni contra Supabase). Suite contra PostgreSQL: **No ejecutado** (DT-01).
- **Falta:** la auditoría de solo lectura en un chat nuevo (`AGENTS.md` §11); ~~que Pablo confirme cómo leer el criterio de cierre de DT-107 (POR CONFIRMAR, ver su fila);~~ DT-107 Resuelto: el criterio se lee como "ninguna prueba usa `cliente` como rol válido" (corregido por Pablo, 2026-11-03); el commit 4 (enlace en el menú, DT-101) solo con su orden; avisar a Sebas de que `users/tests.py` tiene una clase nueva al final (choca con HU-45 si él también agrega al final). No hay V-xx nuevas: no cambia la interfaz.
- **Siguiente paso:** auditoría en un chat nuevo → Pablo marca el PR como listo y lo fusiona → quitar "Rama sin fusionar" de HU-27 y HU-34 en el §4 del USM.

### 2026-11-03 · Pablo (con Claude Code) · rama `docs/user-story-mapping` (PR #13, borrador)
- **Hecho:** merge de `origin/develop` (`d71c7f2`, trae el PR #9) en `77d68cd`, sin conflictos. En [`URBANEX_USM_TRAZABILIDAD.md`](docs/handoff/URBANEX_USM_TRAZABILIDAD.md) (`2347fa2`), §4: la columna **Código** quedó completa con archivos y endpoints de `develop` (Parcial, Rama sin fusionar o No implementado), y HU-12, HU-27 y HU-34 se citan con su rama sin fusionar. Las anclas `#hu-xx` se comprobaron: 13 existen y las de HU-27 y HU-34 no existían. Las HU de EP-3 a EP-6 sin sección en ningún documento quedan con "—", por decisión de Pablo. HU-44 ya no figura como "sin fusionar". En el §6, la fila 7 dice que C-08 está confirmada (DS-30). Fila del USM en el GPS §3 (`10d2ccc`). Suite después del merge: `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **116 OK** (SQLite); `makemigrations --check --dry-run` → "No changes detected", exit 0. Antes del merge, la línea base dio 90 OK.
- **Falta:** el corte del 60 % (§2) y el §6 siguen como **PROPUESTA**, y el recálculo va aparte. Entre lo que queda está la fila 8 del §6: D-05 solo cubre JWT y sesión. Avance de épicas cubre solo EP-1 y EP-2; por decisión de Pablo no se abre DT. También falta la auditoría de solo lectura (`AGENTS.md` §11) y agregar la tarjeta de HU-05 en Miro.
- **Siguiente paso:** auditoría en un chat nuevo → Pablo marca el PR #13 como listo y lo fusiona. Cuando se fusionen HU-12 o la rama de oportunidades, quitar la marca "Rama sin fusionar" en el §4 del USM.

### 2026-11-03 · Pablo (con Claude Code) · rama `feat/URB-02-HU-44-gestion-usuarios`
- **Hecho:** corrección de la documentación según la auditoría del PR #9, solo en `.md` (sin código ni migraciones). Filas de `develop` restauradas con su texto exacto: FX-05, FX-17, DT-12, DT-14 (a su lugar), DT-15, DT-21, DT-24, DT-26, DT-39, DT-43, DT-65, DT-68, DT-82, DS-13, DS-24 y DS-25; lo nuevo de Sebas pasó a notas añadidas con autor y fecha. DT-13 sin contradicción y **no resuelto**. El reinicio de Supabase (DT-96) queda como **propuesta POR CONFIRMAR** en Deuda, Progress, Seguridad, GPS y Guía. Nuevos **DT-115** (desactivar un asesor borra el captador; aceptado por ahora, se corrige en HU-02) y **DT-116** (riesgos de `users.0007`). Restaurados el historial de "Última actualización" y tres puntos de "Pendiente ahora" (PR #11, ronda 3, DT-65).
- **Falta:** la decisión sobre DT-96. (Los pasos 1 y 6 del protocolo de inicio, que Sebas había cambiado, los combinó Pablo en un commit aparte.) La PR #11 ya se fusionó (`3748e7f`), pero su punto se restauró con el texto de `develop`.
- **Siguiente paso:** Sebas hace pull de esta rama antes de volver a escribir en ella.

### 2026-11-02 · Sebas · rama `feat/URB-02-HU-44-gestion-usuarios`
- **Hecho:** se añadió el registro histórico reportado del cambio de `717d55b` a `3f8bed8` mediante rebase/force push, con aprobación posterior atribuida a Pablo el 2026-10-31. Git confirma ambos commits y sus metadatos, pero no demuestra por sí solo el force push ni esa aprobación. Se conserva `2c07f7d8` como referencia histórica de GPS y FX-05/DS-13.
- **Falta:** el texto íntegro del prompt original no está en el repositorio; este registro se limita a los datos compartidos en la conversación. Siguen pendientes V-33..V-42 y la suite local contra PostgreSQL.
- **Siguiente paso:** conservar los cambios locales restaurados del stash; coordinar la evidencia humana y la validación PostgreSQL según los pendientes ya documentados.

### 2026-11-02 · Sebas · rama `feat/URB-02-HU-44-gestion-usuarios`
- **Hecho:** merge de `origin/develop` en `8ff1e9f`; stash aplicado sin conflictos. Se conserva sin incluir en commits el cambio local de `.vscode/settings.json` y un archivo sin seguimiento con nombre anómalo. Documentación de HU-44, ambiente, deuda y decisiones actualizada en `27724a8`; commit y push normales completados. Suite backend: 116/116 OK; `npm run build` y `npx tsc --noEmit -p .` exit 0; `npx eslint .` exit 0 con 2 avisos; `makemigrations --check --dry-run` exit 1 por la diferencia preexistente `documents/0002_alter_document_file.py`.
- **Falta:** validación humana V-33..V-42 y suite local contra PostgreSQL (**No ejecutado**); no resolver la diferencia de migración en este alcance.
- **Siguiente paso:** coordinar con Pablo la evidencia humana pendiente y la propuesta DT-96 (POR CONFIRMAR) (corregido por Pablo, 2026-11-03); confirmar respaldo y ambiente antes de cualquier restablecimiento o migración.

### 2026-11-02 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`
- **Hecho:** Pablo validó HU-12 en local (incógnito, `localhost:3001`): **V-60, V-61 y V-62 aprobadas**. V-63 sigue Pendiente (DT-110: necesita una URL pública). Registrado **DT-112**: la ficha inexistente dice "Verifica la conexión con el servidor".
- **Observaciones de la validación:** la primera vez fue sin hora ni capturas (`AGENTS.md` §9 pide ambas). **Pablo repitió V-60 a V-62 el mismo día con hora y captura** (6 capturas en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\HU-12\Pruebas anteriores (cambiar)\`, ruta actualizada el 2026-11-03; revisadas por Claude Code). V-60 se hizo con `/properties/1` y V-61 con `/properties/7`, no con `#33` y `#35`. La #1 tiene `property_type` = `"no_disponible"` (dato local, DT-109, registrada en la rama de oportunidades, sin fusionar; revisar en HU-05).
- **Falta:** V-63 (al desplegar), DT-111 (`slug`, tras el PR #9), auditoría de solo lectura (`AGENTS.md` §11), push y PR (lo abre Pablo).
- **Siguiente paso:** auditoría en un chat nuevo → corregir lo que reporte → push → PR.
- **Correcciones de la auditoría (mismo día, sin tocar código):** el párrafo "Validación funcional pendiente" vuelve a HU-53 en Estado de procesos; las primeras filas de V-60 a V-62 quedan como "Reemplazada por la repetición con captura"; DT-109 se cita como registrada en la rama de oportunidades, sin fusionar; Pablo confirma "Técnica: Aprobado" de HU-12; nuevos **DT-113** (el mismo patrón en 9 HU anteriores, sin tocarlas) y **DT-114** (Progress y Deuda fuera de GPS §3). **Pendiente:** la prueba de escape de las metaetiquetas (XSS), que hace Pablo; el resultado va en Seguridad §3.1. **Aplazada al 2026-11-03:** la #1 pertenece a un usuario borrado y no se puede editar; Pablo reiniciará la BD local (DT-109) con `migrate` y el seeder y hará la prueba con una ficha pública de `asesor.demo`. Queda anotada como Pendiente en Seguridad §3.1. Nota: el frontend del worktree debe correr en el puerto 3000 para iniciar sesión (CORS solo permite 3000 en `backend/config/settings.py`). **El PR se abre después de fusionar el #9.**

### 2026-11-01 · Pablo (con Claude Code) · rama `feat/URB-17-HU-12-compartir-ficha`
- **Hecho:** HU-12 / URB-17, solo frontend. `generateMetadata` en la ficha P-03 con título, descripción (precio referencial), imagen principal, Open Graph y Twitter, solo para fichas Disponibles o Reservadas. Las demás dan "Propiedad no disponible \| Urbanex" con `noindex` (FX-24). 9 pruebas con `npm test` (`node --test`, sin dependencias). Commits `2305868` y `d690286`, más el de documentación.
- **Cómo se trabajó:** en un worktree aparte (`../Urbanex-hu12`, desde `develop` `3748e7f`), por decisión de Pablo, para no tocar su carpeta ni su `db.sqlite3`. La rama no tiene upstream; **no se hizo push**.
- **Evidencia:** backend 90/90 OK (línea base, sin cambios); `npm test` 9/9; `next build` y `tsc` exit 0; `eslint` con los mismos 6 problemas previos. El backend de Pablo no estaba corriendo, así que el HTML se comprobó con un backend falso: disponible con foto, reservada sin foto y 404.
- **Falta:** V-60 a V-63 (Pablo); la previsualización real necesita una URL pública (DT-110); `slug` tras el PR #9 (DT-111); auditoría de solo lectura (`AGENTS.md` §11) y PR.
- **Observación de la línea base:** en el worktree, `makemigrations --check` propone `documents/0002_alter_document_file.py`. Es el síntoma de DT-77 (ruta absoluta en `documents.0001`), que aparece porque el worktree vive en otra carpeta. No se creó ninguna migración.
- **Siguiente paso:** Pablo hace V-60 a V-63 → auditoría → push y PR.

### 2026-11-01 (noche) · Pablo (con Claude Code) · `feat/URB-30-34-HU-27-HU-34-oportunidades`

- **Hecho:** ronda 4 validada por Pablo en el navegador (sin capturas): **V-26 a V-32 Aprobadas**. Antes se aplicó `migrate` en la BD local (`opportunities.0001`, y además `appraisals.0002` y `0003`, que estaban pendientes) y se corrió `setup_demo_data` (propiedades #32 a #35 en captación). Quedaron en la BD local las oportunidades #1 a #3.
- **Hallazgos nuevos:** DT-108 (la #1 y la #2 tienen el mismo título y la misma dirección, y no se distinguen en I-06 ni en I-07) y DT-109 (BD local con datos basura). No se corrigen ahora.
- **Falta:** que Pablo decida si HU-27 y HU-34 pasan de **Pruebas** a **Listo** (Estado de procesos, FX-19 y Avance de épicas siguen diciendo "validación Pendiente"); el commit 4 (enlace en el menú, DT-101) solo con su orden; la PR (la abre Pablo).
- **Siguiente paso:** decidir el estado de HU-27 y HU-34 y actualizar esos documentos.
- **Auditoría del PR #9 (HU-44), punto obligatorio:** el commit `906cc0d` hace que `users.0007` también **desactive** a los usuarios `cliente` que no son superusuarios. Hay que comprobar qué pasa con los usuarios creados con `createsuperuser` (rol por defecto `cliente`) y que ningún admin quede desactivado. Detalle en DT-105.

### 2026-11-01 · Pablo (con Claude Code) · `feat/URB-30-34-HU-27-HU-34-oportunidades`

- **Hecho:** DT-105 resuelto en código (FX-23). Las dos pruebas de oportunidades que usaban `role='cliente'` ahora comprueban el 401 de un visitante anónimo (`test_anonymous_cannot_open`, `test_anonymous_cannot_list`). C-08 confirmada por Pablo: solo hay roles `admin` y `asesor`, y el cliente es anónimo. Regla nueva en Estándares §4. Suite **125/125 OK**; `makemigrations --check` sin cambios.
- **Sin tocar (reportado):** `backend/apps/users/models.py:11-14` sigue con `cliente` en `ROLE_CHOICES` y como valor por defecto (lo quita HU-44, PR #9, con `users.0007`). `backend/apps/users/tests.py` sigue usando `client_user` (DT-107, carpeta de Sebas).
- **Falta:** comprobar DT-105 con HU-44 fusionada; DT-106 (el 403 de `IsInternalUser` sin prueba) y DT-107, ambos después del PR #9. DT-14 y DT-39 todavía citan C-08 como abierta.
- **Siguiente paso:** commit local sin push (orden de Pablo); luego seguir con V-26 a V-32.

### 2026-10-31 · Pablo (con Claude Code) · rama `docs/reglas-ia-y-deuda`
- **Hecho:** `AGENTS.md` en la raíz como única fuente de reglas para la IA (DS-25); `CLAUDE.md` y `.github/copilot-instructions.md` apuntan a él; ficha `docs/handoff/PLANTILLA_TAREA.md` y plantilla de PR; `backend/db.sqlite3` y `frontend/CLAUDE.md` ya no se versionan (DT-45 resuelto, FX-21); Guía, pasos 5 y 6; registrados DT-77, DT-78 y DT-79.
- **⚠️ Antes de hacer pull de develop con este cambio, copia tu `backend/db.sqlite3` fuera del repo; Git lo va a borrar de tu carpeta.**
- **Correcciones de auditoría (mismo día):** FX-22 (`db.sqlite3`, `9872e98`); DT-02, DT-65/SEC-09, DT-70, N-04 y Seguridad §5.3 alineados; DS-24 → DS-25; DT-79 = SEC-15; Estándares §4/§5, directiva GPS y contexto maestro §13.3 remiten a `AGENTS.md`; excepción de ramas `docs/…` en `AGENTS.md` §5.
- **Falta:** el PR a `develop` (lo abre Pablo), con la auditoría de solo lectura de `AGENTS.md` §11 antes; la rotación de credenciales de DT-79 (POR CONFIRMAR); DT-77 y DT-78 sin corregir.
- **Siguiente paso:** auditoría de solo lectura → PR de `docs/reglas-ia-y-deuda` → avisar a Sebas del respaldo de `db.sqlite3` antes de su pull.

---

## 🧾 Traza de la rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (PR #15)

> Para revisiones futuras: qué hizo la rama, dónde y con qué IDs. Comparada con `origin/develop` `5fb3910` (2026-11-04). Cabeza al redactarla: `105cfd6`, más el commit de correcciones de esta misma sesión. Si la rama recibe más commits, se agregan filas; no se reescriben estas.

**Historias:** HU-27 (URB-30, apertura manual, pantalla I-07) y HU-34 (URB-34, cartera con filtros, pantalla I-06), EP-5, adelantadas por DS-26. Estado: **Pruebas**, hasta el merge en `develop`.

**Commits** (de los más antiguos a los más recientes; 25 sobre `develop` antes de las correcciones):

| Capa | Commits |
|---|---|
| Modelo | `257ba1c` modelos `Contact`, `Opportunity` y `OpportunityStatusHistory`, más `opportunities.0001` (incluye la línea de `settings.py`) |
| API y pruebas | `4282a87` API de apertura y cartera (incluye la línea de `urls.py`) · `033b845` DT-105, fuera el rol `cliente` · `36d1cec` DT-106 (403 de `IsInternalUser`) · `1ee3c1b` DT-107 (`PropertyOwnershipTests` en `users/tests.py`, de Sebas, en commit propio) |
| Pantallas | `199294a` I-07 e I-06 |
| Merges de `develop` | `46033df` (PR #9 y #13) · `2fac92d` (`5fb3910`, PR #14 y #16) |
| Documentación | `9254a26`, `2982406`, `5a3f71f`, `cd5e7c1`, `04fc6c8`, `6264780`, `bc53be6`, `f2cb2fc`, `6d30093`, `0f7292b`, `ceb4a70`, `c3cf5ed`, `b59290d`, `ce90537`, `386fb45`, `105cfd6` y el commit de correcciones del 2026-11-04 (noche) |
| Otros | `a6cde69` `frontend/CLAUDE.md` (sigue ignorado, `.gitignore:34`; no queda en el diff neto) |

**Archivos** (28 en `git diff origin/develop...HEAD --name-only`):
- **Backend, app nueva** (de Pablo): `backend/apps/opportunities/` → `__init__.py`, `admin.py`, `apps.py`, `models.py`, `validators.py`, `services.py`, `serializers.py`, `views.py`, `urls.py`, `tests.py` (37 pruebas), `migrations/__init__.py` y `migrations/0001_initial.py` (depende de `users.0006`).
- **Compartidos:** `backend/config/settings.py` (+1 línea, `INSTALLED_APPS`) y `backend/config/urls.py` (+1 línea, `api/opportunities/`).
- **De Sebas:** `backend/apps/users/tests.py` (clase `PropertyOwnershipTests` al final y un comentario en `setUp`).
- **Frontend** (de Pablo): `frontend/types/opportunity.ts`, `frontend/lib/opportunities.ts`, `frontend/app/dashboard/opportunities/page.tsx` (I-06) y `frontend/app/dashboard/opportunities/new/page.tsx` (I-07).
- **Documentación:** `Project_Progress.md` y, en `docs/handoff/`: `URBANEX_AVANCE_EPICAS.md`, `URBANEX_DEUDA_TECNICA.md`, `URBANEX_ESTADO_PROCESOS.md`, `URBANEX_ESTANDARES_DOD.md`, `URBANEX_GPS_ARCHIVOS.md`, `URBANEX_GUIA_CONTINUIDAD.md`, `URBANEX_MASTER_CONTEXT.md` y `URBANEX_SEGURIDAD_Y_DEUDA.md`.

**Endpoints nuevos:** `GET` y `POST /api/opportunities/`, `GET /api/opportunities/eligible-properties/` y `GET /api/opportunities/agents/` (solo admin).

**IDs nuevos** (todos del rango de Pablo, `AGENTS.md` §4; sin repetidos en `develop` ni en las ramas remotas, comprobado el 2026-11-04):

| Tipo | IDs |
|---|---|
| FX | FX-19 (primer corte de EP-5) · FX-23 (DT-105) · FX-25 (DT-106 y DT-107) |
| DS | DS-26 (EP-5 antes de la tarea 4) · DS-27 (`apps.opportunities`, no `apps.crm`) · DS-28 (reglas del primer corte: celular de Ecuador, LOPDP, solo propiedades disponibles…) |
| DT abiertos | DT-100 (copia vieja del contexto maestro en la raíz) · DT-101 (sin enlace en el menú) · DT-102 ("sector" = `location`) · DT-103 (el filtro solo ofrece propiedades disponibles, Potencial) · DT-104 (sin auditoría RF-14) · DT-108 (propiedades indistinguibles) · DT-117 / SEC-16 (datos personales, LOPDP) · DT-118 (texto del catálogo vacío) |
| DT resueltos | DT-105 · DT-106 · DT-107 · DT-109 (BD local reiniciada) |
| SEC | SEC-16 (= DT-117) |
| V | V-26 a V-32 (Ronda 4): Aprobadas por Pablo el 2026-11-01 sin captura y repetidas con hora y captura el 2026-11-03, 22:50 a 23:49 |

**Filas existentes con notas añadidas** (sin borrar el texto original): DT-14, DT-31 y DT-39 (Deuda); C-08 (Estado de procesos); filas de `settings.py` y `urls.py` (GPS §3); cabeceras "Última actualización" de todos los documentos del handoff.

**Pruebas al cierre de la traza:** 155 OK (55 users, 19 documents, 44 appraisals y 37 opportunities), en SQLite. PostgreSQL: No ejecutado.

---

## 🧭 Pendiente ahora (2026-11-03)

> (corregido por Pablo, 2026-11-03: antes el título decía "2026-11-02"; los puntos de ese día se conservan.)

> - **HU-44, PR #9 existente:** merge con `origin/develop` guardado en `8ff1e9f`; el stash se aplicó sin conflictos. No abrir otra PR.
> - **Validación humana pendiente:** V-33..V-39 quedan en **Pendiente**; las observaciones reportadas previamente por Sebas se conservan, pero no sustituyen la evidencia requerida por `AGENTS.md` §9. V-40..V-42 también quedan **Pendiente**.
> - **Pruebas (2026-11-02):** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **116 tests, OK** (55.180 s, exit 0), SQLite + `EMAIL_PROVIDER=console`. `makemigrations --check --dry-run` → exit 1; detecta `documents/0002_alter_document_file.py` (DT-92), no se generó ni aplicó migración. Suite local contra PostgreSQL **No ejecutado**. No ejecutar migraciones contra Supabase en esta tarea.
> - **Frontend (2026-11-02):** `npm run build` exit 0; `npx tsc --noEmit -p .` exit 0; `npx eslint .` exit 0 con 2 avisos preexistentes de `SiteNav` sin usar (`app/page.tsx` y `app/properties/page.tsx`).
> - **DT-96:** el restablecimiento de la base de desarrollo y la migración desde `develop` con Pablo son una **propuesta de Sebas, POR CONFIRMAR** por Pablo; no se ha ejecutado. Si se aprueba, documentarla con respaldo y confirmación de ambiente (corregido por Pablo, 2026-11-03).
> - ~~**(2026-11-01) 🧪 HU-12 (URB-17):** validaciones **V-60 a V-63**~~ **(2026-11-02) V-60 a V-62 aprobadas por Pablo; V-63 Pendiente (DT-110).** **(2026-11-03) Merge de `develop` (`40dd147`) y V-64 (escape de metaetiquetas) aprobada por Pablo.** **Siguiente:** auditoría de solo lectura (`AGENTS.md` §11), push y PR de `feat/URB-17-HU-12-compartir-ficha` (worktree `../Urbanex-hu12`).
> - **(2026-10-31) PR de `docs/reglas-ia-y-deuda` → `develop`** (lo abre Pablo): `AGENTS.md` como única fuente de reglas (DS-25), plantillas, `db.sqlite3` y `frontend/CLAUDE.md` fuera del repositorio (FX-22, FX-21), DT-77 a DT-79. **⚠️ Antes de hacer pull de develop con este cambio, copia tu `backend/db.sqlite3` fuera del repo; Git lo va a borrar de tu carpeta.**
> - **🧪 Ronda 4 (EP-5, primer corte):** validaciones **V-26 a V-32** ~~todas **Pendientes (Pablo)**. Rama `feat/URB-30-34-HU-27-HU-34-oportunidades`, **con push** (`origin/feat/URB-30-34-HU-27-HU-34-oportunidades`, 2026-10-30) y **sin PR todavía** (la abre Pablo).~~ **Aprobadas el 2026-11-01, sin captura;** ~~falta repetirlas con hora y captura (AGENTS §9).~~ **repetidas y Aprobadas con hora y captura el 2026-11-03 (corregido por Pablo, 2026-11-03).** La PR existe en borrador y la rama ya trae `develop`. El commit 4 (enlace en el menú, DT-101) espera la orden de Pablo (corregido por Pablo, 2026-11-03).
> - ~~**🧪 Ronda 3 (motor DS-21):** validaciones V-20 a V-25~~ **Hechas el 2026-10-29 y el 2026-10-30: las 6 aprobadas**. V-25 pasó tras la corrección FX-18. ~~**Siguiente:** la PR de `feat/URB-10-11-motor-avaluos` a `develop`.~~ **Fusionada (PR #7, `9801bc9`).**
> - **POR CONFIRMAR (Pablo / tutor):** si HU-04, HU-06 y HU-08 cuentan como completas (C-02 y θ v1 siguen provisionales). Pregunta para la empresa: N-05 (¿el avalúo aprobado actualiza el precio?), ampliada el 2026-10-30.
> - **DT-65:** falta la copia de Sebas.
> - Los pendientes anteriores ya resueltos están archivados en [Historial](#historial).

---

## D-04 — FÓRMULA DEL MOTOR DE AVALÚOS: PLAN B ACTIVADO (2026-10-28)

> **Registro del 2026-10-28.** El plazo (08:00) **venció sin respuesta** del compañero responsable. **Pablo activó el plan B** y decidió la arquitectura: y = f(x; θ) en tres capas.
> - **Estructura:** método comparativo de mercado, de 3 a 5 comparables del mismo tipo y zona, combinados con pesos y con una confianza que depende de la cantidad y la dispersión de los comparables. Es determinista.
> - **Factores:** piezas intercambiables, registradas por nombre y cada una con su referencia.
> - **Parámetros θ:** versionados y editables por un admin; cada avalúo guarda la versión que usó. Quedan EN OBSERVACIÓN.
>
> La propuesta, con las fuentes (COOTAD arts. 495–496, Superintendencia de Bancos SB-2020-0573, Código Municipal del DMQ Libro III.5, Ordenanza Metropolitana 108-2025 y la Norma Técnica de Valoración DMQ 2025), está en [`URBANEX_DS-21_MOTOR_AVALUOS.md`](docs/handoff/URBANEX_DS-21_MOTOR_AVALUOS.md).
>
> **✅ Aprobada por Pablo el 2026-10-28, con carácter provisional. D-04 queda resuelta provisionalmente con DS-21.**
> - C-02: manual con 1–2 comparables, hasta que lo confirme el tutor.
> - `zone`: lista controlada como destino y radio entre coordenadas como provisional.
> - Comparables: `disponible`, `reservador` y `vendido`.
> - θ v1: EN OBSERVACIÓN.
> - F4 y F5: las confirma Pablo.
>
> Ajustes de Pablo: factores por tipo de propiedad, comparables sintéticos antes de I-11 y valor mostrado redondeado a cientos. DS-02 (registro manual) sigue vigente cuando no hay comparables suficientes.
>
> El texto de abajo es la directiva original, que se conserva como historial.

### Directiva original (2026-10-27)

> **¡ATENCIÓN! EL MOTOR DE CÁLCULO ES PARTE VITAL DEL CORE DE URBANEX (RF-11, HU-04, HU-06, HU-08).**
>
> - **Situación (2026-10-27):** Pablo pidió la fórmula al compañero responsable el **jueves 2026-10-22** y **aún no hay respuesta**.
> - **PLAZO: MIÉRCOLES 2026-10-28, 08:00 (hora de Ecuador).**
> - **Si llega la respuesta:** se registra como decisión de D-04 (fórmula, factores ponderados, umbrales de confianza) en Deuda técnica §4 y en el contexto maestro, y se implementa tal cual.
> - **SI NO LLEGA:** Pablo pedirá a la IA **diseñar el motor de cálculo a partir de las fórmulas de valoración del municipio (Quito) y de la normativa de Ecuador**. Aun así, **no se programa nada sin antes documentar las fuentes** (ordenanza o norma, artículo y fecha) y sin que Pablo apruebe la fórmula propuesta como decisión DS-xx.
> - **HASTA ENTONCES:** HU-08 se queda como **POR CONFIRMAR** respecto a si cuenta como completa (sus 2 criterios están validados con el registro manual, DS-02). **¡No inventar la fórmula ni valores sugeridos!**

---

## 🧪 Validaciones pendientes de Pablo

> **Resultado de la ronda del 2026-10-27:** Pablo, con `asesor.demo@urbanex.test` y los datos de `setup_demo_data` (propiedades #32 Cumbayá, #33 La Carolina, #35 Tumbaco). **Las 12 pruebas quedaron aprobadas** (V-03 en el segundo intento). **DT-40 se cerró** con V-11 y V-12. Los 8 hallazgos de la ronda están registrados en [Deuda técnica](docs/handoff/URBANEX_DEUDA_TECNICA.md): DT-25 (actualizado), DT-55 a DT-60 y la pregunta de negocio N-05.
>
> **Por qué existe esta sección:** el DoD del equipo exige que cada flujo se compruebe **en la interfaz** ("no basta con Postman"). Estas pruebas se acumularon desde el 2026-10-22 sin hacerse. Mientras sigan en **Pendiente**, DT-40 no se cierra y HU-01, HU-03, HU-05, HU-08 y HU-53 no pueden marcarse como validadas en la parte funcional ni en la visual.
>
> **Cómo usarla:** sigue los pasos de cada prueba y responde la pregunta del resultado esperado. Después llena la fila: **quién** la hizo, **cuándo** (fecha y hora), **qué viste** (textos, estados, capturas si las hay) y el resultado (**Aprobado** / **Fallido**). Si algo falla, anota exactamente qué apareció; con eso se abre o actualiza el DT correspondiente. Ninguna fila se marca como Aprobada por inferencia.
>
> **HU-44:** implementación registrada; la suite automatizada se ejecutó en SQLite (resultado vigente en "Estado actual"). La validación manual V-33..V-39 queda **Pendiente**. Se conservan como observaciones atribuidas a Sebas los reportes previos; V-37 fue parcial (motivo, baja y propiedad presente) y falta comprobar visualmente `agent: null`.

**Preparación (antes de empezar):**
1. Desde `backend/`, configura el entorno local de pruebas para SQLite y correo `console`, confirma el motor con `settings.DATABASES['default']['ENGINE']` y luego inicia `pipenv run python manage.py runserver`. No ejecutes `migrate` si el motor es PostgreSQL/Supabase.
2. Desde `frontend/`: `npm run dev` y abrir `http://localhost:3000`.
3. Carga los datos demo (DT-14, FX-15). Agrega a `backend/.env` (no se versiona) la línea `DEMO_PASSWORD=<una contraseña de 8+ caracteres, no solo números>` y ejecuta desde `backend/`: `pipenv run python manage.py setup_demo_data`. El comando imprime el id de cada propiedad y lo que le falta para publicar. Se puede repetir sin duplicar nada.
   - Inicia sesión como **`asesor.demo@urbanex.test`** con esa contraseña (el admin es `admin.demo@urbanex.test`).
   - `[DEMO] Terreno en Tumbaco - sin requisitos` → **V-02** (faltan los 3 requisitos). En **V-01** registra una propiedad nueva, como dicen sus pasos; el terreno sirve de alternativa (tampoco debe verse sin sesión).
   - `[DEMO] Departamento en La Carolina - sin avalúo` (tiene foto y corretaje) → **V-05 a V-11** (iniciar, calibrar y aprobar en I-12 y después publicar) y **V-12**.
   - `[DEMO] Local en La Mariscal - sin corretaje` → **V-03** (sube ahí el corretaje v1 y v2).
   - `[DEMO] Casa en Cumbayá - lista para publicar` → atajo de **V-11/V-12** si quieres probar la publicación sin pasar por I-12.
   - **Ojo:** los avalúos y documentos demo son inmutables y **no se pueden borrar** de tu BD local. Tu `db.sqlite3` cambiará: **no la incluyas en ningún commit** (DT-02).
4. Para V-03 ten a mano un PDF cualquiera; para V-04, ninguna preparación extra.

**Pruebas que cierran DT-40:** V-11 y V-12 (requieren antes V-05 a V-08).

### V-01 · HU-01 / DT-07 — Una propiedad en captación no es pública
1. Inicia sesión como asesor y registra una propiedad nueva con "+ Registrar propiedad" (título: `Prueba V-01`). Anota su id (aparece en la URL al pulsar "Avalúo").
2. Cierra sesión, o abre una ventana privada.
3. Abre `http://localhost:3000/properties`.
4. Abre `http://localhost:3000/properties/<id>`.

**Resultado esperado:** ¿`Prueba V-01` **no** aparece en el catálogo y su ficha **no** se abre? Hoy la ficha muestra "No se pudo cargar esta propiedad" con el aviso "Verifica la conexión con el servidor", aunque el servidor sí responde (404). Ese mensaje engañoso está registrado como DT-52: para esta prueba cuenta como **Aprobado** si no ves los datos de la propiedad.

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | Al registrar la propiedad nueva, el formulario no dejó guardarla sin foto (la foto es la única exigencia del formulario, DT-34; el corretaje no lo exige). Sin sesión, la propiedad en captación no aparece en `/properties` y su ficha no muestra datos | **Aprobado** |

### V-02 · HU-53 — Publicar sin requisitos muestra lo que falta
1. Como asesor, en el dashboard, busca una propiedad **En captación** sin fotos, sin corretaje y sin avalúo (por ejemplo `Prueba V-01`).
2. Pulsa "Publicar" y acepta la confirmación.

**Resultado esperado:** ¿aparece sobre la tabla un aviso rojo con el texto `"<título>": No se puede publicar todavía. Falta:` y la lista de los 3 requisitos (foto, contrato de corretaje y avalúo), el del avalúo con el enlace "Ir al avalúo", y la propiedad **sigue En captación**?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | Se usó `#35 [DEMO] Terreno en Tumbaco - sin requisitos`, porque la propiedad de V-01 ya tenía foto. Aviso: `"[DEMO] Terreno en Tumbaco - sin requisitos": No se puede publicar todavía. Falta:` con foto, contrato de corretaje y avalúo (resumen de Pablo en la conversación; su nota escrita a mano copiaba solo las dos primeras líneas). La propiedad sigue "En captación" | **Aprobado** |

### V-03 · HU-03 — El expediente versiona el contrato de corretaje
1. En el dashboard, pulsa "Editar" en una propiedad tuya y ve a la pestaña **Expediente**.
2. Sube un PDF como contrato de corretaje con fechas de emisión y de vigencia (vigencia posterior a hoy) y pulsa Guardar.
3. Vuelve a abrir "Editar" → Expediente.
4. Sube otro PDF como contrato de corretaje y guarda. Vuelve a abrir.

**Resultado esperado:** ¿tras el paso 3 el contrato aparece como **v1**, estado "Pendiente" y **sin** opción de borrar? ¿Tras el paso 4 ves **v2** como vigente, y la v1 ya no figura como vigente?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27, 1.er intento | Subió un segundo PDF y solo seguía la v1. Causa: eligió el archivo y pulsó "Guardar cambios" **sin** pulsar "+ Agregar al expediente"; el archivo se descartó sin aviso (registrado como DT-60) | (repetido) |
| Pablo (`asesor.demo`) | 2026-10-27, 2.º intento | En `#32 [DEMO] Casa en Cumbayá`, pulsando "+ Agregar al expediente": aparece la **v2** como vigente (hasta 2026-10-31, con el aviso "vence pronto") y la v1 ya no figura como vigente | **Aprobado** |

### V-04 · HU-05 — La ubicación del mapa se guarda
1. "Editar" en una propiedad → pestaña **Ubicación**.
2. Busca un sector en el buscador (por ejemplo, `Cumbayá`) y haz clic en un punto del mapa.
3. Guarda, cierra el modal y vuelve a abrir "Editar" → Ubicación.

**Resultado esperado:** ¿el marcador aparece en el **mismo punto** que elegiste (y no en el centro por defecto de Quito)?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | Al volver a abrir Ubicación, el marcador está en el punto elegido | **Aprobado** |

### V-05 · HU-08 (I-12, paso 1) — Iniciar el avalúo es una acción explícita
1. En el dashboard, pulsa "Avalúo" en una propiedad en captación que nunca tuvo avalúo.

**Resultado esperado:** ¿ves el **"Precio actual de publicación"** en un campo gris que no se puede editar, el botón **"Iniciar avalúo"** y **ningún** avalúo creado todavía? Al pulsar "Iniciar avalúo", ¿aparece un folio con el formato `AV-AAAAMMDD-XXXXXX` y el formulario de calibración?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | En `#33 [DEMO] Departamento en La Carolina`: precio en el campo gris y botón "Iniciar avalúo"; al pulsarlo aparecen el folio y el formulario. La fecha del folio sale en UTC (registrado como DT-55) | **Aprobado** |

### V-06 · HU-08 (I-12, paso 2) — No se aprueba sin guardar
1. En el borrador recién iniciado, no escribas nada todavía.
2. Escribe un valor y una justificación, pero **no** pulses "Guardar borrador".

**Resultado esperado:** ¿"Aprobar avalúo" está **desactivado** en los dos casos y solo se activa después de "Guardar borrador" con un valor y una justificación?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | "Aprobar avalúo" desactivado con el borrador vacío y con cambios sin guardar | **Aprobado** |

### V-07 · HU-08 (I-12, paso 3) — Validación del valor calibrado
1. Escribe `0` como valor calibrado y pulsa "Guardar borrador".
2. Escribe `12,5` y pulsa "Guardar borrador".
3. Escribe `150000.50` y una justificación, y pulsa "Guardar borrador". Recarga la página.

**Resultado esperado:** ¿en los pasos 1 y 2 aparece bajo el campo el mensaje "Ingresa un valor mayor a 0, con máximo 2 decimales y sin separadores de miles."? ¿Tras el paso 3, al recargar, siguen el valor `150000.50` y la justificación?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | `0` y `12,5` muestran el error del campo; un valor válido se guarda. Observación: la UI muestra los montos como `$148.000,00` pero el campo exige `148000.00` (registrado como DT-56) | **Aprobado** |

### V-08 · HU-08 (I-12, paso 4) — La aprobación es irreversible
1. Pulsa "Aprobar avalúo".
2. Lee la confirmación y acéptala. Recarga la página.

**Resultado esperado:** ¿la confirmación dice que la acción es **irreversible**? Tras aceptar, ¿desaparece el formulario, queda una vista de **solo lectura** y el avalúo aparece en "Historial de avalúos aprobados", también después de recargar?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | Confirmación de irreversibilidad; después, vista de solo lectura y avalúo en el historial | **Aprobado** |

### V-09 · HU-08 (I-12, paso 5) — Reevaluar no borra el aprobado
1. En la misma pantalla, pulsa "Crear reevaluación".

**Resultado esperado:** ¿aparece un borrador **nuevo con otro folio**, y el avalúo aprobado de V-08 **sigue** en el historial?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | Borrador nuevo con otro folio; el historial conserva el aprobado | **Aprobado** |

### V-10 · HU-08 / HU-53 (I-12, paso 6) — El expediente refleja el avalúo
1. Vuelve al dashboard, pulsa "Editar" en esa propiedad y ve a la pestaña **Expediente**.

**Resultado esperado:** ¿la fila "Avalúo aprobado" dice **"Aprobado"** en verde y tiene el enlace "Abrir avalúo", que lleva a I-12?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | Fila "Avalúo aprobado" en verde con "Abrir avalúo" | **Aprobado** |

### V-11 · HU-53 / DT-46 — Publicar con todos los requisitos (cierra DT-40, parte 1)
1. Con la propiedad de V-05 a V-10: en "Editar", sube al menos **una foto** (Multimedia) y un **contrato de corretaje vigente** (Expediente, como en V-03). Guarda.
2. En el dashboard, pulsa "Publicar" y acepta la confirmación.

**Resultado esperado:** ¿aparece el aviso verde `"<título>" se publicó y ya está disponible en el catálogo.`, el estado pasa a **"Disponible"** y el botón "Publicar" **desaparece** de esa fila?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-27 | `#33` se publicó: aviso verde, estado "Disponible" y sin botón "Publicar". Observación: la tabla necesita scroll horizontal y "Publicar" queda cortado (registrado como DT-58) | **Aprobado** |

### V-12 · HU-53 / HU-01 — La propiedad publicada es pública (cierra DT-40, parte 2)
1. Cierra sesión, o abre una ventana privada.
2. Abre `http://localhost:3000/properties` y luego la ficha de la propiedad de V-11.

**Resultado esperado:** ¿la propiedad de V-11 **aparece** en el catálogo y su ficha **se abre** sin sesión?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (sin sesión) | 2026-10-27 | `#33` aparece en `/properties` y su ficha se abre. Observaciones: barra de navegación duplicada en la ficha (DT-25) y la etiqueta del catálogo dice "disponible" en minúscula (DT-57) | **Aprobado** |

### Ronda 2 — Tarea 3: modales y requisitos (rama `feat/URB-15-HU-53-modales-requisitos`)

> **Resultado de la ronda del 2026-10-28 (aprox. 15:30–16:05, hora de Ecuador):** Pablo, con `asesor.demo`. **Las 6 pruebas quedaron aprobadas**; V-14 y V-15 con datos distintos de los previstos y V-15 con un desvío (ver abajo). **DT-58 y DT-60 se cierran** con V-18 y V-17. Hallazgos nuevos: **DT-72** (el seeder no restaura el estado de las propiedades demo) y **DT-73** (se aprueban avalúos con valores no plausibles); N-05 suma evidencia. Queda una comprobación corta, **V-19**, para los mensajes que esta ronda no pudo ver.
>
> **Corrección del estado esperado (escrito el 2026-10-27 sin consultar la BD).** La consulta de solo lectura a `backend/db.sqlite3` del 2026-10-28 muestra que la ronda 1 ya había cambiado más datos de lo anotado:
> - `#34 La Mariscal` recibió el corretaje v1 (20:34 del 27-10, vigente hasta el 2026-11-29) y **se publicó a las 21:10 del 27-10**.
> - `#35 Tumbaco` tiene **2 avalúos aprobados**, creados a mano en I-12 por `asesor.demo` (20:47 y 21:26 del 27-10; $12,50 y $111,00). No vienen de `setup_demo_data`, que nunca da avalúo a Tumbaco.
> - `#32 Cumbayá` tiene, además del avalúo del seeder ($285.000), uno aprobado a las 21:23 del 27-10 por $123,99.
>
> Las horas de la BD están en UTC (DT-01) y aquí se pasan a la hora de Ecuador (UTC−5).

Preparación: la misma de arriba (`setup_demo_data` ya ejecutado; sesión como `asesor.demo`). Estado esperado de las propiedades demo tras la ronda 1 (tal como se escribió el 2026-10-27; ver la corrección de arriba): `#32 Cumbayá` en captación con todo; `#33 La Carolina` disponible; `#34 La Mariscal` sin corretaje; `#35 Tumbaco` sin requisitos.

### V-13 · HU-53 / DS-15 — Publicar pide confirmación en un modal
1. En el dashboard, pulsa "Publicar" en `#35 Tumbaco`.
2. Pulsa "Cancelar". Vuelve a pulsar "Publicar" y esta vez pulsa la tecla **Escape**.

**Resultado esperado:** ¿aparece un modal (no la ventana gris del navegador) titulado "¿Publicar esta propiedad?", que explica que pasará a Disponible y será pública? ¿"Cancelar" y Escape lo cierran **sin** publicar?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-28, aprox. 15:30–16:05 | Modal "¿Publicar esta propiedad?", no la ventana del navegador. "Cancelar" y Escape lo cierran sin publicar | **Aprobado** |

### V-14 · HU-53 / DS-15 — Lo que falta se explica en un modal con enlaces
1. Pulsa "Publicar" en `#35 Tumbaco` y confirma con "Publicar".
2. En el modal, pulsa "Abrir Multimedia".

**Resultado esperado:** ¿aparece el modal "No se puede publicar todavía" con los 3 requisitos (foto, corretaje, avalúo), cada uno con su enlace ("Abrir Multimedia", "Abrir Expediente", "Ir al avalúo")? ¿"Abrir Multimedia" abre la ficha de Tumbaco **directamente en la pestaña Multimedia**? ¿La propiedad sigue "En captación"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-28, aprox. 15:30–16:05 | Modal "No se puede publicar todavía" con **2** requisitos, no 3: foto y corretaje, con "Abrir Multimedia" y "Abrir Expediente". El avalúo ya estaba cumplido por los 2 avalúos aprobados a mano en la ronda 1 (ver la corrección de arriba), así que el enlace "Ir al avalúo" del modal **no se vio** (queda en V-19). "Abrir Multimedia" abrió la ficha en la pestaña Multimedia (confirmado por Pablo en la conversación). Tumbaco sigue "En captación" (BD) | **Aprobado** (con datos distintos) |

### V-15 · HU-53 / DS-15 — El Expediente muestra los requisitos del servidor
1. "Editar" en `#34 La Mariscal` → pestaña Expediente.
2. "Editar" en `#32 Cumbayá` → pestaña Expediente.
3. "Editar" en `#33 La Carolina` → pestaña Expediente.

**Resultado esperado:** en el paso 1, ¿la fila "Contrato de corretaje" dice "Falta el contrato de corretaje." y el resumen dice "Según el servidor faltan 1 requisito(s)…"? En el paso 2, ¿el resumen en verde dice "Según el servidor está lista para publicar"? En el paso 3, ¿dice "Esta propiedad ya no está en captación (Disponible)"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-28, aprox. 15:30–16:05 | **Paso 1 (La Mariscal):** "Esta propiedad ya no está en captación (Disponible)". Pablo lo anotó primero como "bloqueada por falta del contrato de corretaje" y lo corrigió en la conversación tras ver la consulta a la BD: `#34` está publicada desde el 27-10. Es el comportamiento correcto para una propiedad disponible, pero el mensaje "Según el servidor faltan N requisito(s)…" **no se vio** (queda en V-19). **Paso 2 (Cumbayá):** todos los requisitos en verde, "lista para publicar". **Paso 3 (La Carolina):** "ya no está en captación (Disponible)" | **Aprobado** (paso 1 con otros datos) |

> **⚠️ Desvío de V-15:** después de la prueba, Pablo **publicó `#32 Cumbayá`**, aunque la indicación era no hacerlo. Pasó a Disponible sin problemas (BD: `updated_at` 16:01 del 28-10). Con eso **ya no queda ninguna propiedad demo "lista para publicar" en captación**, y `setup_demo_data` **no la restaura**: registrado como **DT-72**. Cumbayá se publicó con un avalúo aprobado de $123,99 frente a un precio de $285.000: más evidencia para **N-05** y **DT-73**.

### V-16 · DS-15 — Los errores al guardar no cierran el modal
1. "Editar" en cualquier propiedad; en Datos generales, pega un **título de más de 200 caracteres** y pulsa "Guardar cambios".
2. Corrige el título (corto) y vuelve a guardar.

**Resultado esperado:** en el paso 1, ¿aparece **dentro del modal** un recuadro rojo "No se pudo guardar la propiedad:" con el mensaje del servidor sobre el título, y el modal sigue abierto con tus datos? En el paso 2, ¿se cierra el modal y aparece sobre la tabla un aviso verde `"<título>" se actualizó.`, sin ventanas del navegador?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-28, aprox. 15:30–16:05 | Con un título de 220 caracteres: recuadro rojo de error en "Datos generales" y el modal sigue abierto. Al restaurar el título: guarda, cierra y aparece el aviso verde | **Aprobado** |

### V-17 · DT-60 — Un archivo no agregado ya no se pierde en silencio
1. "Editar" en `#34 La Mariscal` → Expediente; elige un PDF en "Archivo" pero **no** pulses "+ Agregar al expediente".
2. Pulsa "Guardar cambios".
3. Pulsa "Quitar archivo".

**Resultado esperado:** en el paso 2, ¿el guardado se detiene en la pestaña Expediente con el mensaje `Elegiste "<archivo>" pero no lo agregaste…`? En el paso 3, ¿desaparecen el archivo elegido y el mensaje?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-28, aprox. 15:30–16:05 | Con el PDF elegido y sin agregar, el guardado se detiene con el aviso de agregarlo primero. "Quitar archivo" borra el archivo y el aviso. No pide confirmación; Pablo lo da por bueno porque el cambio se ve | **Aprobado** → **DT-60 cerrado** |

### V-18 · DT-58 — La tabla cabe sin scroll horizontal
1. Abre el dashboard en tu portátil, con la ventana del navegador maximizada. Anota el ancho aproximado de la pantalla.

**Resultado esperado:** ¿se ven los botones "Editar", "Avalúo" y "Publicar" completos **sin** scroll horizontal? (Si la pantalla es más estrecha que unos 1280 px, la columna "Asesor a cargo" se oculta a propósito.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-28, aprox. 15:30–16:05 | Navegador maximizado, viewport de **1868×884 px** (DevTools): "Editar", "Avalúo" y "Publicar" completos, sin scroll horizontal. **Solo se probó a ese tamaño**: no se vio la tabla por debajo de 1280 px, donde se oculta "Asesor a cargo" | **Aprobado** → **DT-58 cerrado** (a 1868 px) |

### V-19 · HU-53 / DS-15 — Mensajes que la ronda 2 no pudo ver (pendiente, corta)
Depende de **DT-72**: hoy ninguna propiedad demo en captación tiene foto y le falta solo un requisito, y ninguna está sin avalúo. Con lo que hay:
1. "Editar" en `#35 Tumbaco` → pestaña Expediente.

**Resultado esperado:** ¿el resumen dice "Según el servidor faltan 2 requisito(s) para publicar…" (foto y corretaje)?

El enlace "Ir al avalúo" **dentro del modal** de requisitos y el caso "falta solo el corretaje" se prueban cuando se resuelva DT-72 (una propiedad nueva en captación sin avalúo). Opcional: repetir V-18 con la ventana a menos de 1280 px de ancho.

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| | | | Pendiente |

### Ronda 3 — Motor de avalúos DS-21 (rama `feat/URB-10-11-motor-avaluos`; validada el 2026-10-29 y el 2026-10-30)

> **Resultado:** las 6 aprobadas (V-25, tras FX-18). Hallazgos de la ronda: V-25 falló en el primer intento (corregido con **FX-18**); **DT-80** (I-12 identifica los comparables solo por id), **DT-81** (el registro manual tarda unos 3,5 s), **DT-82** (un admin creado desde A-01 no podrá entrar al admin de Django para gestionar θ), **N-05 ampliada** (¿el avalúo aprobado actualiza el precio? Ahora también es pregunta para la empresa), DT-01 con evidencia nueva (fechas del admin en UTC) y DT-74 con evidencia nueva (un borrador previo impidió repetir V-21).

**Preparación (en este orden, desde `backend/`):**
> **Hecho el 2026-10-28 en la copia de Pablo:** las migraciones ya estaban aplicadas y `setup_comparables_demo` creó los 11 comparables (La Carolina 1–6 = #40–#45; casas de Cumbayá = #46–#48). Verificado por consola contra la BD: V-21 da $143.861,35 (≈ $143.900, ALTO, CV 1,63 %), V-22 da MEDIO (CV 21,27 %), La Mariscal tiene 2 candidatos y Tumbaco 0, y #32 a #35 no tienen borradores abiertos. Puedes saltar los pasos 1 y 2.

1. Solo si estás trabajando en una base local de desarrollo y verificaste que el motor activo es SQLite: `pipenv run python manage.py migrate` aplica `appraisals.0002` y `0003` (θ v1). La BD local cambia: **no la incluyas en ningún commit** (DT-02). Nunca ejecutar contra Supabase.
2. `pipenv run python manage.py setup_comparables_demo`: crea 11 comparables sintéticos en "Vendido" (no salen en el catálogo ni en "Mis propiedades").
3. Reinicia `runserver` y `npm run dev`. Inicia sesión como `asesor.demo`.

Todas las propiedades demo ya tienen avalúos aprobados y ninguna tiene borrador, así que se entra por **"Avalúo" → "Crear reevaluación"** (DS-06), que ahora lleva a la pantalla I-11. Ojo: cada prueba deja un borrador que no se puede descartar (DT-74).

### V-20 · HU-04 — I-11 propone comparables del mismo tipo y zona
1. Dashboard → "Avalúo" en `#33 La Carolina` → "Crear reevaluación".
2. Desmarca "La Carolina 2" y marca y desmarca otros, hasta tener 2 y luego 6.

**Resultado esperado:** ¿aparecen **7** departamentos con su precio, m², USD/m² y distancia: los 6 "[COMP-SINT]" y, **al final**, tu `#36 [DEMO] Departamento de 2 pisos - Carolina Norte` (Disponible, 37 m², a 0,41 km)? ¿Vienen **5 marcados**: todos los "[COMP-SINT]" menos el de 120 m² ("La Carolina 3"), y el #36 sin marcar? (El #36 sale porque es un departamento de la misma zona; queda último por su superficie, muy distinta. Verificado contra la BD el 2026-10-28.) ¿Con 2 o con 6 marcados, "Calcular y crear borrador" queda **desactivado** y el contador lo indica?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-30 | En I-11 de `#33` (tras aprobar el borrador previo `AV-20261028-965538` y crear la reevaluación) aparecen **7 filas**, con la `#36 [DEMO] Departamento de 2 pisos - Carolina Norte` al final. Con 6 marcadas, "Calcular y crear borrador" se bloquea; con 5 se habilita; con menos de 3 tampoco deja calcular. En el primer intento (2026-10-29) se contaron 6 y se vio un borrador previo de `#33`, creado el 2026-10-28 a las 18:26 hora de Ecuador, que bloqueaba la reevaluación (DT-74) | **Aprobado** |

### V-21 · HU-06 — El motor calcula, redondea a cientos y explica
1. En la misma pantalla, marca exactamente "La Carolina 1, 2, 3, 4 y 5 (atípico)" (desmarca la 6).
2. "Calcular y crear borrador" → confirma en el modal.

**Resultado esperado:** ¿en I-12 el "Valor sugerido" muestra **≈ $143.900,00** y debajo "Exacto: $143.861,35"? ¿La confianza es **Alto**, con "Dispersión (CV): 1,63 %", y el origen "Motor paramétrico · parámetros v1"? ¿En la tabla, la fila de "La Carolina 5" aparece **en gris como atípico descartado**? (Son los números del ejemplo de DS-21 §8: la propiedad #33 tiene 95 m², como el ejemplo.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-30 | Primero se aprobó el borrador previo `AV-20261028-965538` en $144.000. Ese borrador se había calculado con la preselección de I-11 (`#40`, `#41`, `#43`, `#44`, `#45`: exacto $144.113,10, CV 1,05 %, `#44` en gris), lo que coincide con el motor para esa selección. Después, en una reevaluación con La Carolina 1 a 5: valor sugerido **$143.900**, exacto **$143.861,35**, CV **1,63 %**, confianza **Alto**; `#40` a `#43` usados y `#44` en gris ("vendido, atípico, descartado"). Son los números del ejemplo de DS-21 §8 | **Aprobado** |

### V-22 · HU-06 — Dispersión alta da confianza media
1. "Avalúo" en `#32 Cumbayá` → "Crear reevaluación" → con las 3 casas marcadas, "Calcular y crear borrador".

**Resultado esperado:** ¿la confianza es **Medio**, con un CV mayor que 15 %?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-29 | `#32` Cumbayá con las 3 casas sugeridas: confianza **Medio**, CV **21,27 %** (> 15 %); se ven el valor sugerido y el exacto | **Aprobado** |

### V-23 · HU-04 / C-02 — Con 2 comparables no se calcula
1. "Avalúo" en `#34 La Mariscal` → "Crear reevaluación".
2. Con los 2 locales marcados, pulsa "Registrar avalúo manual" y confirma.

**Resultado esperado:** en el paso 1, ¿aparece el aviso "Hay 2 comparable(s)… se necesitan 3. Registra el avalúo manual (C-02)" y "Calcular" queda desactivado? En el paso 2, ¿I-12 muestra "No disponible (registro manual)", confianza **Bajo** y el motivo "Menos de 3 comparables", con los 2 locales en la tabla como referencia?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-29 | `#34` La Mariscal con 2 comparables: "Registrar avalúo manual" (tardó unos 3,5 s, DT-81). En I-12, el valor sugerido dice "No disponible", la confianza es **Bajo** y las columnas factor, ajustado y peso salen vacías. Calibrado en $123.000 con justificación, guardado, aprobado y confirmado: quedó aprobado. No se anotó el texto del aviso de I-11 ni el motivo del registro manual | **Aprobado** |

### V-24 · HU-04 — Sin comparables
1. "Avalúo" en `#35 Tumbaco` → "Crear reevaluación".

**Resultado esperado:** ¿dice "No hay comparables del mismo tipo en la zona", con "Calcular" desactivado y "Registrar avalúo manual" activo? (No hace falta crear el avalúo.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`) | 2026-10-29 | `#35` Tumbaco, sin comparables en la zona: "Calcular" desactivado y "Registrar avalúo manual" activo | **Aprobado** |

### V-25 · DS-21 capa 3 — θ versionado desde el admin
1. Abre `http://127.0.0.1:8000/admin/` como `admin.demo` → "Parámetros del motor (θ)".
2. "Agregar": el formulario viene precargado con la versión activa. Cambia `"alfa": "5"` por `"alfa": "0"`, escribe una nota y guarda.
3. Selecciona la versión 1 → acción "Activar la versión seleccionada".

**Resultado esperado:** ¿tras el paso 2 hay una **versión 2 activa** y la 1 sigue en la lista, ya inactiva? ¿Al abrir la versión 1, todos sus campos son de **solo lectura**? ¿Tras el paso 3 vuelve a estar **activa la 1**? (Déjala activa al terminar.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`admin.demo`) | 2026-10-29 / 2026-10-30 | **Primer intento (2026-10-29): Fallido.** Django decía que `admin.demo` no tenía permiso para ver ni editar nada, y "Parámetros del motor" no aparecía. Causa: el admin de θ solo daba por rol el permiso de agregar (FX-18). **Tras FX-18 (2026-10-30):** `admin.demo` ve "Parámetros del motor" y creó la **v2** (`alfa` = 0), que quedó activa con `created_by = admin.demo`; la v1 se desactivó. Después reactivó la v1. Observación: el admin muestra las fechas en UTC (DT-01). No se anotó si la v1 se ve de solo lectura | **Aprobado** (tras FX-18) |

### Ronda 4 — EP-5, primer corte: HU-27 (I-07) y HU-34 (I-06) (rama `feat/URB-30-34-HU-27-HU-34-oportunidades`)

> **(2026-11-03) Repetida con hora y captura** tras reiniciar la BD (DT-109): las 7 **Aprobadas por Pablo** (fila nueva en cada V; capturas en `OneDrive\Documentos\Urbanex\evidencias\HU-27_34\`, fuera del repo). Propiedades: A = [DEMO] Casa en Cumbayá y B = [DEMO] Local en La Mariscal, publicadas por Pablo antes de la ronda.
>
> **Estado (2026-11-01): las 7 pruebas Aprobadas por Pablo** en el navegador, sin capturas. Observaciones registradas como DT-108 (propiedades #1 y #2 indistinguibles) y DT-109 (BD local con datos basura). ~~Las 7 pruebas están Pendientes (Pablo).~~

**Preparación (desde `backend/`):**
1. `pipenv run python manage.py migrate`: aplica `opportunities.0001`. Tu `db.sqlite3` cambia: **no la incluyas en ningún commit** (DT-02).
2. Reinicia `runserver` y `npm run dev`. Inicia sesión como `asesor.demo`.
3. Las pantallas aún **no tienen enlace en el menú** (DT-101): entra escribiendo la URL `http://localhost:3000/dashboard/opportunities`.
4. Usa datos ficticios (los celulares de abajo). **Ojo:** las oportunidades y su historial **no se pueden borrar** (el historial es inmutable y la oportunidad está protegida); quedan en tu BD local.

### V-26 · HU-27 — Abrir una oportunidad manual (asesor)
1. En I-06 pulsa "+ Abrir oportunidad".
2. Nombre `Prueba Uno`, celular `0991112233`, sin correo; elige `#33 La Carolina` (o cualquier tarjeta disponible); marca la casilla de la política de privacidad.
3. "Abrir oportunidad" → confirma en el modal.

**Resultado esperado:** ¿el modal pide confirmar y avisa que la apertura no se puede eliminar? ¿Vuelve a I-06 con el aviso verde "Oportunidad #N abierta en Contacto inicial" y la fila resaltada, con el celular `+593991112233`, el estado **Contacto inicial**, el canal **Captación manual** y la fecha y hora de Ecuador?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01, 19:56 (hora de la fila creada) | Como `asesor.demo`: "Prueba Uno", `0991112233`, sin correo, propiedad #1 (Departamento Moderno en La Carolina). El modal avisa que la apertura no se puede eliminar. Aviso verde "Oportunidad #1 abierta en Contacto inicial". Fila: `+593991112233`, Contacto inicial, Captación manual, "1 nov 2026 7:56 p. m." | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 22:51 (captura); apertura 22:50 | Como `asesor.demo`, BD nueva: "PruebaUno", `0991112233`, sin correo, propiedad **[DEMO] Casa en Cumbayá** (A). El modal avisó que la apertura no se puede eliminar. Aviso verde "Oportunidad #1 abierta en Contacto inicial". Fila: `+593991112233`, Contacto inicial, Captación manual, "3 nov 2026, 10:50 p. m.". Captura: `OneDrive\Documentos\Urbanex\evidencias\HU-27_34\V26.png` (fuera del repo) | **Aprobado** (Pablo, dictado y bitácora del 2026-11-03) |

### V-27 · HU-27 — Celular inválido y política de privacidad
1. En I-07, con otra propiedad, escribe el fijo `022345678` → "Abrir oportunidad" → confirma.
2. Corrige el celular a `0994445566`, desmarca la casilla de privacidad y pulsa "Abrir oportunidad".

**Resultado esperado:** en el paso 1, ¿aparece bajo "Celular" el error "Ingrese un celular de Ecuador válido: 09XXXXXXXX o +5939XXXXXXXX."? En el paso 2, ¿aparece el error bajo la casilla **sin abrir el modal**? ¿En I-06 no aparece ninguna oportunidad nueva?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01 (hora no indicada) | Con el fijo `022345678` (propiedad #31 Casa de 4 pisos), bajo "Celular" salió el error de celular de Ecuador válido. Con `0994445566` y la privacidad desmarcada, el error salió bajo la casilla sin abrir el modal. No se creó ninguna fila | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 22:54 | Como `asesor.demo`, "PruebaDos", propiedad [DEMO] Local en La Mariscal (B). Con el fijo `022345678` y la privacidad marcada salió bajo "Celular": "Ingrese un celular de Ecuador válido: 09XXXXXXXX o +5939XXXXXXXX.". Con `0994445566` y la privacidad desmarcada salió bajo la casilla: "Confirme que el interesado aceptó la política de privacidad (LOPDP).", sin abrir el modal. No se creó ninguna fila. Capturas: `…\HU-27_34\V-27_1_celular_2_.png` y `…\HU-27_34\V-27_2_privacidad.png`. Extra (2026-11-03, 23:37, como `admin.demo`): el mismo error de privacidad con un asesor elegido, `…\HU-27_34\V32_privacidad.png` | **Aprobado** (Pablo, dictado y bitácora del 2026-11-03) |

### V-28 · HU-27 — Reutiliza el contacto existente
1. En I-07: nombre `Otro Nombre`, celular `+593 99 111 2233` (el de V-26 con otro formato), correo `otro@correo.ec`, **otra propiedad** (no la de V-26), privacidad marcada → confirma.

**Resultado esperado:** ¿aparece el modal "Se usó un contacto existente" con los datos guardados (`Prueba Uno`, `+593991112233`, sin correo)? Al pulsar "Ver oportunidades", ¿la fila nueva muestra **Prueba Uno**, no "Otro Nombre"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01 (hora no indicada) | "Otro Nombre", `+593 99 111 2233`, `otro@correo.ec`, propiedad #2. Modal "Se usó un contacto existente" con Prueba Uno, `+593991112233`, sin correo. La oportunidad #2 quedó con el contacto Prueba Uno. Pablo lo comprobó también en la BD: la #1 tiene `property_id` 1 y la #2, `property_id` 2 | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 23:02 (captura); apertura 23:01 | "Otro Nombre", `0991112233`, `otro@correo.ec`, propiedad B (Local en La Mariscal). Tras confirmar, aviso naranja "Se usó un contacto existente" (según el dictado de Pablo; no está en la captura): datos guardados PruebaUno `+593991112233`, sin cambios. En "Ver oportunidades", la #2 (Local en La Mariscal, 3 nov 2026, 11:01 p. m.) quedó con el contacto **PruebaUno**, no "Otro Nombre". Captura: `…\HU-27_34\V-28_contacto_existente.png` | **Aprobado** (Pablo, dictado y bitácora del 2026-11-03) |

### V-29 · RF-05 — Una sola oportunidad activa por contacto e inmueble
1. En I-07 repite el celular `0991112233` con **la misma propiedad de V-26** → confirma.

**Resultado esperado:** ¿aparece el aviso ámbar "El contacto ya tiene una oportunidad activa sobre este inmueble. (oportunidad #N)" con el número de V-26? ¿"Ver oportunidades" abre I-06 filtrada por esa propiedad? ¿No se creó otra fila?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01 (hora no indicada) | `0991112233` con la propiedad #1: aviso "El contacto ya tiene una oportunidad activa sobre este inmueble (oportunidad #1)". "Ver oportunidades" abrió I-06 filtrada por esa propiedad. No se creó otra fila | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 23:06 | "PRUEBA TRES", `0991112233`, propiedad A (Casa en Cumbayá). Aviso ámbar "El contacto ya tiene una oportunidad activa sobre este inmueble. (oportunidad #1)" (según el dictado de Pablo). "Ver oportunidades" abrió I-06 con la propiedad A ya en el filtro: 1 oportunidad (#1 PruebaUno, 10:50 p. m.), sin duplicado. Captura: `…\HU-27_34\V-29_oportunidad_activa_duplicada.png` | **Aprobado** (Pablo, dictado y bitácora del 2026-11-03) |

### V-30 · HU-34 — Los filtros se combinan
1. En I-06 elige la propiedad de V-26 y el estado "Contacto inicial" → "Filtrar".
2. "Abierta desde" y "Abierta hasta" = **hoy** → "Filtrar". Luego "Abierta desde" = **mañana** → "Filtrar".
3. "Abierta desde" = mañana y "Abierta hasta" = hoy → "Filtrar". Al final, "Limpiar".

**Resultado esperado:** ¿en el paso 1 solo quedan las filas de esa propiedad? En el paso 2, ¿con hoy aparecen y con mañana sale "No hay oportunidades con estos filtros."? En el paso 3, ¿aparece bajo "Abierta hasta" el error "La fecha final no puede ser anterior a la inicial."? ¿"Limpiar" vuelve a la lista completa?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01 (hora no indicada) | Propiedad #1 + Contacto inicial + desde 01/11: solo la #1. Desde 02/11: "No hay oportunidades con estos filtros." (el enlace para abrir una oportunidad funciona). Desde 02/11 hasta 01/11: error "La fecha final no puede ser anterior a la inicial." "Limpiar" restaura la lista | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 23:13 a 23:49 | Como `asesor.demo`: propiedad A + Contacto inicial → solo las filas de A. Con 03/11 a 03/11 aparecen (a las 23:45: PRUEBA TRES 11:15 p. m. y PruebaUno 10:50 p. m.). Con 04/11 a 05/11: "No hay oportunidades con estos filtros." y el enlace "Abrir una oportunidad". Con 04/11 a 03/11: bajo "Abierta hasta", "La fecha final no puede ser anterior a la inicial." y el aviso "Revisa los filtros marcados.". "Limpiar" vuelve a las 3 oportunidades. Capturas: `…\HU-27_34\V32_Filtro.png` (23:46, fechas cruzadas; Pablo la nombró V32, pero es de V-30), `…\HU-27_34\V32_Filtro2.png` (23:49, después de Limpiar) y `…\HU-27_34\V-30_filtros.png` (23:13) | **Aprobado** (Pablo, dictado del 2026-11-03) |

### V-31 · HU-34 / DS-28 — El asesor ve su cartera y el admin ve todas
1. Cierra sesión e inicia como `admin.demo`. Abre `/dashboard/opportunities`.
2. "+ Abrir oportunidad": llena los datos con el celular `0997778899`, sin elegir asesor → "Abrir oportunidad". Después elige `asesor.demo` como responsable → confirma.
3. Vuelve a entrar como `asesor.demo` y abre `/dashboard/opportunities`.

**Resultado esperado:** como admin, ¿el título dice "Oportunidades del equipo", hay una columna "Asesor" y un filtro "Asesor"? En el paso 2, ¿sin asesor sale el error "Elija el asesor responsable." y, con él, la oportunidad se abre a cargo de `asesor.demo`? En el paso 3, ¿el título dice "Mi cartera de oportunidades", sin columna ni filtro de asesor, y la oportunidad del paso 2 aparece en su lista?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01, 21:14 (hora de la fila creada) | Como `admin.demo`: título "Oportunidades del equipo", filtro y columna "Asesor". Sin asesor: "Elija el asesor responsable.". Con `asesor.demo` se abrió la #3 (Prueba 3, `0997778899`, propiedad #31, 9:14 p. m.). Como `asesor.demo`: "Mi cartera de oportunidades", sin columna ni filtro de asesor, y la #3 aparece | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 23:15 (apertura) a 23:37 | Como `admin.demo`: "Oportunidades del equipo", filtro de 5 campos (con "Asesor") y columna "Asesor". "PRUEBA TRES", `0997778899`, propiedad A, sin asesor → bajo el campo "Elija el asesor responsable." (según el dictado de Pablo; en `V32_Asesor.png` se ve el selector vacío, pero el error no). Con `asesor.demo` elegido se abrió la #3 (11:15 p. m.). Como `asesor.demo`: "Mi cartera de oportunidades", filtro de 4 campos sin asesor, y la #3 PRUEBA TRES arriba de las otras dos. Capturas: `…\HU-27_34\V-31_roles_admin_asesor.png` (23:17, vista del asesor) y `…\HU-27_34\V32_Asesor.png` (23:37, formulario del admin) | **Aprobado** (Pablo, dictado y bitácora del 2026-11-03) |

### V-32 · DS-28 — El selector de I-07 solo muestra datos públicos
1. En I-07 (como `asesor.demo`), revisa las tarjetas de "Propiedad de interés".

**Resultado esperado:** ¿cada tarjeta muestra solo la foto (o "Sin foto"), el título, el sector, el tipo y el precio, **sin** el nombre del asesor ni datos internos? ¿Solo aparecen propiedades **disponibles** (una en captación, por ejemplo una nueva que registres, no sale)?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, sin captura) | 2026-11-01 (hora no indicada) | Las tarjetas muestran solo foto, título, sector, tipo y precio, sin asesor. Son 8 tarjetas (las 8 disponibles de la BD local) y ninguna `[DEMO]` (las #32 a #35 están en captación). Observación: la #1 y la #2 no se distinguen (DT-108) | **Aprobado** |
| Pablo (navegador, con captura; repetición tras DT-109) | 2026-11-03, 22:54 (asesor) y 23:37 (admin) | Pablo confirma (dictado del 2026-11-03, ~23:50): el selector de I-07 muestra **solo las 2 propiedades disponibles**, A (Casa en Cumbayá, Casa, $285.000,00) y B (Local en La Mariscal, Local Comercial, $120.000,00). Cada tarjeta tiene foto, título, sector, tipo y precio, **sin el asesor**. Las dos [DEMO] en captación (Departamento en La Carolina y Terreno en Tumbaco) no aparecen. Capturas: `…\HU-27_34\V-27_2_privacidad.png` (como asesor) y `…\HU-27_34\V32_privacidad.png` (como admin) | **Aprobado** (Pablo, dictado del 2026-11-03) |

### Ronda HU-12 — Compartir la ficha (rama `feat/URB-17-HU-12-compartir-ficha`; validada en local el 2026-11-02: V-60 a V-62 aprobadas, V-63 Pendiente por DT-110; 2026-11-03: V-64, escape de metaetiquetas, aprobada)

> **Preparación.** Esta ronda usa tu backend de siempre (`http://127.0.0.1:8000`, en tu carpeta) y el frontend del worktree:
> 1. Arranca el backend como siempre, desde tu carpeta principal.
> 2. En otra terminal: `cd ..\Urbanex-hu12\frontend` y `npm run dev -- -p 3001` (el puerto 3001 evita chocar con tu frontend).
> 3. Usa una **ventana de incógnito sin sesión**: así ves la ficha como un cliente.
>
> Para ver las etiquetas: abre la ficha y pulsa **Ctrl+U** (código fuente); luego **Ctrl+F** y busca `og:`. Las pruebas automáticas ya cubren la ficha Reservada y la ficha sin fotos; si tienes una a mano, puedes comprobarla también en V-60.

### V-60 · HU-12 — La ficha publicada tiene sus metaetiquetas
1. Abre `http://localhost:3001/properties/33` (La Carolina, Disponible, con foto). Si no está disponible, usa cualquier ficha que salga en `/properties`.
2. Mira el título de la pestaña y luego el código fuente (Ctrl+U).

**Resultado esperado:** ¿la pestaña dice **"<título de la propiedad> | Urbanex"**? ¿En el código fuente aparecen `og:title`, `og:description` (tipo, ubicación, precio y "(precio referencial)"), `og:image` con la URL de la foto principal, `og:url` con `http://localhost:3000/properties/33` (dice 3000 aunque abras en 3001: sale del valor por defecto de `NEXT_PUBLIC_SITE_URL`), y `twitter:card` con `summary_large_image`? ¿Hay `<link rel="canonical">`?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (incógnito, `localhost:3001`) | 2026-11-02 (hora no anotada; sin captura) | Usó `/properties/1` en lugar de `#33`. Vio `og:title`, `og:description`, `og:image`, `og:image:alt`, `og:type`, `og:locale`, `twitter:card` = `summary_large_image`, `twitter:title`, `twitter:description` y `twitter:image`. No se anotó si vio `og:url`, `og:site_name` ni la canónica | Reemplazada por la repetición con captura (ver fila siguiente) |
| Pablo (incógnito, `localhost:3001`), repetición con captura | 2026-11-02, 22:12 | Código fuente de `/properties/1`, búsqueda `og:` → "1 de 16": `<title>` "Departamento Moderno en La Carolina \| Urbanex", descripción, canónica, `og:title`, `og:description`, `og:url`, `og:site_name`, `og:locale` (`es_EC`), `og:image`, `og:image:alt`, `og:type` (`website`), `twitter:card` = `summary_large_image`, `twitter:title`, `twitter:description` y `twitter:image`. **Observaciones:** (1) la #1 tiene `property_type` = `"no_disponible"`, por eso la ficha y la descripción dicen "no_disponible". Es un dato basura local (DT-109, registrada en la rama de oportunidades, sin fusionar): el modelo sí limita los valores (`choices` en `backend/apps/users/models.py:21,26`) y DRF los valida, así que el valor no entró por la API normal (origen No verificado); revisarlo en HU-05. (2) Su foto principal es `/media/properties/images/Error.png`, también un dato local. (3) `og:url` y la canónica apuntan a `localhost:3000` por el valor por defecto de `NEXT_PUBLIC_SITE_URL` (esperado en local). Captura: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\HU-12\Pruebas anteriores (cambiar)\OG_1_HU12_New.png` (ruta actualizada el 2026-11-03: la captura está en esa subcarpeta) | **Aprobado** |

### V-61 · HU-12 — Una ficha que no es pública no muestra datos
1. Sin sesión, abre `http://localhost:3001/properties/35` (Tumbaco, en captación). Si ya no está en captación, usa cualquier propiedad en captación o no disponible del dashboard.
2. Abre también `http://localhost:3001/properties/99999` (no existe).
3. En cada una, mira la pestaña y el código fuente (Ctrl+U).

**Resultado esperado:** ¿las dos dicen **"Propiedad no disponible | Urbanex"** en la pestaña, con `<meta name="robots" content="noindex, nofollow">`? ¿**No** hay ninguna etiqueta `og:` ni `twitter:`, ni el título, la ubicación o el precio de la propiedad? ¿La página muestra "No se pudo cargar esta propiedad"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (incógnito, `localhost:3001`) | 2026-11-02 (hora no anotada; sin captura) | `/properties/99999` (no existe) y `/properties/7` (en captación): solo `noindex`, sin etiquetas `og:` ni `twitter:`. **Observación:** en `/properties/99999` la pantalla dice "No se pudo cargar esta propiedad. Verifica la conexión con el servidor", lo que confunde cuando la propiedad no existe → **DT-112**. La navbar duplicada ya es DT-25 | Reemplazada por la repetición con captura (ver fila siguiente) |
| Pablo (incógnito, `localhost:3001`), repetición con captura | 2026-11-02: `/properties/99999` a las 21:31 y 21:34 y `/properties/7` a las 21:32 (horas del log del backend: `404` en ambas); capturas a las 21:51 y 21:54 | En las dos: `<title>` "Propiedad no disponible \| Urbanex", `<meta name="robots" content="noindex, nofollow">` y búsqueda `og:` → "Sin coincidencias". Capturas en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\HU-12\Pruebas anteriores (cambiar)\` (ruta actualizada el 2026-11-03): `noindex_99999_hu12.png` y `og_99999_hu12.png` (21:51); `noindex_7_hu12.png` y `og_7_hu12_.png` (21:54) | **Aprobado** |

### V-62 · HU-12 — La ficha se ve igual y consulta la API una sola vez
1. Abre `http://localhost:3001/properties/33` y recarga la página una vez.
2. Mira la terminal del backend (`runserver`).

**Resultado esperado:** ¿la ficha se ve igual que antes (foto, precio, características, descripción)? ¿Cada recarga produce **una sola** línea `GET /api/auth/properties/33/` en el backend, y no dos? (El modo de desarrollo puede repetir la petición la primera vez que compila la página; cuenta la de la recarga.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (incógnito, `localhost:3001`) | 2026-11-02 (hora no anotada; sin captura) | La ficha se ve igual que antes; cada recarga hace un solo `GET` en el backend | Reemplazada por la repetición con captura (ver fila siguiente) |
| Pablo (incógnito, `localhost:3001`), repetición con captura | 2026-11-02, 21:35 (captura a las 21:54) | La ficha `/properties/1` se ve normal; el log del backend muestra un solo `GET /api/auth/properties/1/` por recarga (21:35:02, 21:35:35, 21:50:41 y 21:54:05, todos `200`). En la captura también se ve la navbar duplicada (DT-25). Captura: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\HU-12\Pruebas anteriores (cambiar)\Get_1_HU12.png` (ruta actualizada el 2026-11-03) | **Aprobado** |

### V-63 · HU-12 / DT-110 — La previsualización real en una red (Pendiente hasta tener una URL pública)
1. Con la aplicación desplegada en una URL pública y `NEXT_PUBLIC_SITE_URL` con ese dominio, pega el enlace de una ficha Disponible en un chat de WhatsApp (o en el depurador de enlaces de Facebook).

**Resultado esperado:** ¿la tarjeta muestra el título, el resumen con el precio referencial y la foto principal? **No se puede hacer en local** (DT-110): WhatsApp no llega a `localhost` ni a las fotos de `127.0.0.1:8000`. Queda Pendiente hasta el despliegue (DS-20).

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| — | — | No se puede hacer en local (DT-110); confirmado por Pablo el 2026-11-02 | Pendiente |

> **Nota (2026-11-12, decisión de Pablo, DT-157):** V-63 queda **No aplicable hasta el despliegue (DT-110)**. No es una validación aprobada: la tabla de arriba sigue sin fila humana. Cuando exista una URL pública, una persona ejecuta V-63 y agrega su fila. Con esta decisión, HU-12 pasa a **Listo**.

### V-64 · HU-12 / Seguridad §3.1 — Un título malicioso sale escapado en las metaetiquetas
> **Preparación (2026-11-03, Claude Code, solo SQLite local):** worktree `../Urbanex-hu12` en `40dd147` (merge de `develop`), BD recién creada con `migrate` + `setup_demo_data`, `next build` + `next start` en `localhost:3000` y `runserver` en `127.0.0.1:8000`. El título de la #1 ("[DEMO] Casa en Cumbayá - lista para publicar") se cambió con `manage.py shell` y se restauró al terminar.

1. Como `asesor.demo`, publica la #1, que tiene el título `XSS-HU12 </title><script>alert('titulo')</script> "><img src=x onerror=alert('atributo')> & 'fin'`.
2. Sin sesión (incógnito), abre `http://localhost:3000/properties/1`.
3. Abre el código fuente (Ctrl+U) y busca `XSS-HU12`.
4. En PowerShell: `curl.exe -s -A "facebookexternalhit/1.1" http://localhost:3000/properties/1 | Select-String -Pattern 'og:title' -AllMatches`.

**Resultado esperado:** ¿no aparece ninguna alerta? ¿El título se ve como texto literal en el dashboard, en la pestaña y en la ficha? ¿En el código fuente `<title>`, `og:title`, `og:image:alt` y `twitter:title` tienen `&lt;`, `&gt;`, `&quot;` y `&amp;`, sin `<script>` ni `<img src=x` literales? ¿Hay **un solo** `og:title` y su `content="…"` se cierra al final del título?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (incógnito, `localhost:3000`), guiado por Gemini | 2026-11-03: pasos 1 y 2 a las 13:33 y 13:37; pasos 3 y 4 a las 13:50–13:53 (hora del reloj de las capturas) (corregido por Pablo, 2026-11-03: hora aproximada, vale la de las capturas) | Paso 1: dashboard con la #1 Disponible y el título como texto plano, sin alerta (`Prueba 1.2.png`, 13:33); catálogo con sesión (`Prueba 1.png`, 13:33). Paso 2: ficha `/properties/1` con el título literal en la pestaña y en el encabezado, sin alerta (`Captura de pantalla (11).png`, 13:37); catálogo sin sesión (`Captura de pantalla (12).png`, 13:37). Paso 3: código fuente de `/properties/1`, búsqueda `XSS-HU12` → 12 coincidencias, título escapado (`&lt;/title&gt;&lt;script&gt;…`) en `<title>`, `og:title`, `og:image:alt`, `twitter:title`, `alt` de la imagen y `<h1>`, sin `<script>` literal (`Captura de pantalla (14).png`, 13:50, y `(15)`, 13:51). Paso 4: `curl` como `facebookexternalhit/1.1` → una sola etiqueta `og:title`, con el `content` escapado y cerrado al final (`Captura de pantalla (16).png`, 13:53). **Observación:** el primer intento del paso 3 se hizo sobre `/properties` (catálogo) y no sobre la ficha (`Captura de pantalla (13).png`, 13:38); se repitió sobre `/properties/1`. Capturas en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\HU-12\`, revisadas por Claude Code | **Aprobado** (Pablo, 2026-11-03) |

> **Comprobación técnica complementaria (Claude Code, 2026-11-03 13:45:08; no sustituye la validación de Pablo):** `Invoke-WebRequest` a `/properties/1` con agente de navegador y con `facebookexternalhit/1.1`. En los dos: `<script>alert` literal = 0, `<img src=x` literal = 0, `og:title` = 1 (dentro de `<head>`). `<title>`, `og:title`, `og:image:alt` y `twitter:title` salen como `XSS-HU12 &lt;/title&gt;&lt;script&gt;alert(&#x27;titulo&#x27;)&lt;/script&gt; &quot;&gt;&lt;img src=x onerror=alert(&#x27;atributo&#x27;)&gt; &amp; &#x27;fin&#x27;`, y en `self.__next_f` como `\u003c/title\u003e\u003cscript\u003e…`.

---

### Ronda 5 — HU-44 · Invitaciones y administración de usuarios

> **Antes de repetir la ronda:** usa `EMAIL_PROVIDER=console` con SQLite local. Los enlaces aparecen en la consola del backend; no uses Resend ni Supabase para estas pruebas. La ejecución manual reportada por Sebas el 2026-10-30 fue en Supabase PostgreSQL; no se verificó en esta sesión. La suite automatizada registrada se ejecutó con SQLite.
>
> **Capturas:** no se encontraron imágenes de esta ronda en el repositorio. Las rutas indicadas son destinos para guardar las capturas al repetir la prueba, no archivos ya existentes.

### V-33 · HU-44 — Crear usuario y localizar el enlace de activación
1. Inicia sesión como administrador y abre `/dashboard/users`.
2. Crea un asesor con un correo nuevo de prueba.
3. Busca en la consola el correo de activación y el enlace `/activate#...`.

**Resultado esperado:** A-01 confirma la creación y la cuenta queda pendiente/inactiva; el enlace aparece en consola sin contraseña temporal ni correo externo.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-30 17:41:23 | `POST /api/auth/users/` respondió 201; el correo "Activa tu cuenta de Urbanex" y el enlace local aparecieron en la consola con proveedor `console` | No aportada; destino: `evidence/HU-44/V-33.png` | **Pendiente** |

### V-34 · HU-44 — Activar la cuenta e iniciar sesión
1. Desde el enlace de V-33, establece una contraseña válida.
2. Inicia sesión con el correo y la contraseña recién establecida.
3. Comprueba en A-01 que la cuenta figura activa.

**Resultado esperado:** la activación concluye, el usuario inicia sesión y A-01 refleja su estado activo.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-30 17:41:55; 17:43:14 | `POST /api/auth/users/activate/` respondió 200 y después `POST /api/auth/login/` respondió 200 | No aportada; destino: `evidence/HU-44/V-34.png` | **Pendiente** |

### V-35 · HU-44 — Rechazar un enlace de activación usado
1. Activa una cuenta desde su invitación.
2. Abre de nuevo el mismo enlace e intenta enviar otra vez la contraseña.

**Resultado esperado:** el segundo uso se rechaza como inválido o vencido y no cambia la contraseña ya establecida. La expiración de 24 horas se cubre en pruebas automatizadas.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-30; hora no registrada | Sebas informó que, después de activar la cuenta, el enlace usado fue rechazado al volver a abrirlo; no se aportó el detalle visual ni una hora verificable | No aportada; destino: `evidence/HU-44/V-35.png` | **Pendiente** |

### V-36 · HU-44 — Reenviar una invitación
1. Crea un asesor de prueba y conserva el enlace original de la consola.
2. Desde A-01, reenvía la invitación y copia el enlace nuevo.
3. Abre primero el enlace antiguo y confirma que se rechaza.
4. Abre después el enlace nuevo, establece la contraseña y confirma la activación.

**Resultado esperado:** el enlace antiguo no sirve; el nuevo permite activar la cuenta.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-31, 01:31 (hora del reporte) | Confirma que probó el enlace antiguo y fue rechazado, y que el enlace nuevo permitió activar la cuenta | Sin captura adjunta | **Pendiente** |

### V-37 · HU-44 — Desactivar un asesor, ver el motivo y liberar sus propiedades (**Verificación manual parcial; comportamiento cubierto por prueba automática**)
1. Con datos locales de prueba, crea y activa un asesor con una propiedad asignada.
2. Como administrador, desactívalo indicando un motivo.
3. En A-01, vuelve a abrir el usuario y verifica que el motivo se muestra.
4. Comprueba que la propiedad sigue existiendo y su responsable queda vacío (`agent: null`). La tabla del frontend no muestra a qué asesor está asociada. Sebas no necesita usar herramientas técnicas para esta comprobación: la prueba automática `test_deactivation_keeps_user_and_unassigns_properties` verifica que la propiedad queda sin asesor; si se exige evidencia manual adicional, debe revisarla alguien con acceso a una vista técnica adecuada.
5. Intenta iniciar sesión con el asesor y confirma que se rechaza.

**Resultado esperado:** se ve el motivo; la propiedad persiste sin responsable; el asesor inactivo no inicia sesión.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-31 01:26–01:27 | `POST /api/auth/users/2/deactivate/` respondió 200; confirmó que el asesor quedó inactivo y no pudo iniciar sesión, que A-01 muestra el motivo y que la propiedad sigue apareciendo. No pudo confirmar desde la interfaz si `agent: null`; la prueba automática `test_deactivation_keeps_user_and_unassigns_properties` sí verifica que el asesor queda desasignado en la base de pruebas | Sin captura | **Pendiente; observación manual parcial** |

### V-38 · HU-44 — Bloquear A-01 incluso mediante URL directa
1. Inicia sesión con un asesor.
2. Escribe directamente `/dashboard/users` en la barra del navegador.
3. Confirma que la página no permite ver ni gestionar usuarios.
4. Comprueba que `GET /api/auth/users/` responde 403.

**Resultado esperado:** el asesor no accede a A-01 por navegación ni URL directa; la API responde 403.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-31, 01:31 (hora del reporte) | Confirma que abrió directamente `/dashboard/users` con rol asesor y que el acceso quedó bloqueado; confirma también la respuesta 403 de la API | Sin captura adjunta | **Pendiente** |

### V-39 · A-01 — Rechazar celulares inválidos
1. En `/dashboard/users`, edita un usuario de prueba y confirma un celular válido de 10 dígitos que empiece con `09`.
2. Prueba un número de 10 dígitos que no empiece con `09`.
3. Prueba una entrada con letras y otra con prefijo `+593`.
4. Guarda cada valor inválido y comprueba el mensaje de validación.

**Resultado esperado:** el número válido se acepta; el que no empieza en `09`, el que contiene letras y el internacional `+593` se rechazan con un mensaje claro.

| Quién | Fecha y hora | Qué se observó exactamente | Captura | Resultado |
|---|---|---|---|---|
| Sebas | 2026-10-31, 01:31 (hora del reporte) | Confirma que el celular válido se aceptó y que se rechazaron los tres casos inválidos: sin prefijo `09`, con letras y con `+593` | Sin captura adjunta | **Pendiente** |

### V-40 · HU-44 — Acceso a A-01 desde el dashboard
1. Inicia sesión con un administrador y abre el dashboard.
2. Comprueba que el botón **Administrar usuarios** aparece y abre `/dashboard/users`.
3. Inicia sesión con un asesor y comprueba que el botón no aparece.

**Resultado esperado:** solo el administrador ve el acceso a A-01 y llega a la pantalla de gestión.

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|

**Estado: Pendiente.**

### V-41 · HU-44 — Cierre de sesión desde la navegación global
1. Inicia sesión y abre A-01.
2. Usa la acción de cierre de sesión de `SiteNav`.
3. Comprueba que se cierra la sesión y que una ruta protegida ya no muestra información de usuarios.

**Resultado esperado:** la navegación global cierra la sesión de forma consistente y la ruta protegida requiere volver a iniciar sesión.

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|

**Estado: Pendiente.**

### V-42 · HU-44 — Mensaje de sesión vencida en pantallas autenticadas
1. En un entorno de prueba, invalida o deja vencer el token de sesión.
2. Abre una pantalla autenticada que use `authFetch` (I-06, I-07, I-11 o I-12).
3. Registra el mensaje que aparece y si la persona puede volver a iniciar sesión.

**Resultado esperado:** la persona recibe un mensaje comprensible y un camino claro para recuperar la sesión; registra cualquier confusión entre un token vencido y otros errores 401 (DT-97).

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|

**Estado: Pendiente.**

---

### V-43 · HU-45 — Un administrador desbloquea una cuenta bloqueada
1. Inicia sesión con una cuenta de administrador y abre A-01 (`/dashboard/users`).
2. En un usuario de prueba activo, provoca el bloqueo con cinco intentos de inicio de sesión incorrectos.
3. Comprueba que A-01 muestra el estado bloqueado y los intentos fallidos.
4. Pulsa **Desbloquear** y comprueba que desaparece el estado bloqueado y la acción.
5. Inicia sesión con la contraseña correcta de la cuenta de prueba.

**Resultado esperado:** solo el administrador puede desbloquear desde A-01; el desbloqueo reinicia el contador a 0 y permite el acceso. El texto del login no distingue una cuenta bloqueada de credenciales incorrectas.

**Comprobaciones adicionales de interfaz (2026-11-04):** al fallar el login, la contraseña debe borrarse y el correo conservarse. El mensaje debe ser breve y neutral, sin explicar la regla de bloqueo ni confirmar el estado de una cuenta. Probar que el mensaje se mantiene igual para una contraseña incorrecta y para una cuenta bloqueada.

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Sebas | 2026-11-04, 18:59 | Probé el inicio de sesión con contraseña incorrecta y con la cuenta bloqueada: apareció el mismo mensaje, se borró la contraseña y el correo permaneció. Desbloqueé la cuenta en `/dashboard/users` y pude iniciar sesión con la contraseña correcta. | [Captura V-43](evidence/HU-45/V-43.png) — Aprobado |

| Sebas | 2026-11-06, 14:03 | Inicié sesión como Asesor, abrí `/dashboard/users` y comprobé que no pude acceder a la gestión de usuarios ni al desbloqueo. | `evidence/HU-45/V-43-no-admin.png` — Aprobado |

---

### V-44 · HU-46 — Recuperación de contraseña y sesión

**Ampliación del 2026-11-09 — recuperación con desbloqueo (Pendiente):** Sebas confirmó en la conversación que las evidencias anteriores están bien; se conserva su registro sin atribuirle la comprobación de este comportamiento nuevo. En una cuenta de prueba activa, bloquear con cinco intentos incorrectos; solicitar recuperación y comprobar que solicitar el correo todavía no permite iniciar sesión; completar el enlace válido, iniciar sesión con la contraseña nueva y comprobar `is_locked=False` y `failed_attempts=0`. Guardar evidencia local sin tokens ni datos reales y registrar quién, fecha, hora y lo observado. Los casos de enlace inválido, vencido y usado tienen pruebas automáticas y no requieren esperar una hora en la interfaz.

| Quién | Cuándo | Qué vi | Resultado y ruta de evidencia |
|---|---|---|---|
| Sebas | 2026-11-09, 15:13:56 | Comprobé que la recuperación válida de contraseña desbloquea la cuenta, reinicia los intentos fallidos a cero y permite iniciar sesión con la contraseña nueva. | Aprobado — evidence/ResetPasswordUsuarioBloqueado.png |
| Sebas | 2026-11-09, 16:13:56 | Dejé una sesión abierta y recuperé la contraseña desde otra ventana. Al volver a la sesión anterior e intentar acceder a una pantalla protegida, se me pidió iniciar sesión nuevamente. Después pude entrar con la contraseña nueva. | Aprobado — evidence/HU-46/ResetPasswordUsuarioBloqueado.png |
**Actualización documental (2026-11-09):** Sebas incorporó la fila anterior y confirmó su fecha y hora en la conversación. Supersede las menciones previas a esta comprobación o su transcripción como Pendiente; el agente conserva el resultado escrito por la persona. HU-46 continúa en Pruebas hasta la revisión correspondiente.

Los pasos y el registro originales de V-44 se conservan a continuación:

1. En un entorno de prueba, solicita recuperar la contraseña de una cuenta activa y luego de un correo sin cuenta; comprueba que la respuesta visible sea la misma.
2. Abre el enlace recibido, comprueba que la pantalla I-02 permita definir y confirmar una nueva contraseña y que el token no permanezca en la barra de direcciones.
3. Usa el enlace una segunda vez y comprueba que el servidor lo rechace. La expiración de 60 minutos está cubierta también por prueba automatizada; no es necesario esperar una hora en la validación visual.
4. Inicia sesión con la nueva contraseña y confirma que una sesión anterior ya no autoriza peticiones. Comprueba en Network/Application que el refresh se transmite solo como cookie HttpOnly, el refresh no aparece en el JSON y el refresh requiere `csrftoken` más `X-CSRFToken`.
5. Cierra sesión desde la navegación y comprueba que la cookie refresh se elimine y una ruta protegida vuelva a requerir inicio de sesión.

**Correo local de consola:** Django imprime el mensaje en formato quoted-printable. Al reconstruir el enlace, `=3D` representa `=` y un `=` al final de una línea indica que la línea continúa; quita ese salto de línea y une el texto siguiente. No copies el marcador `=3D` literalmente en el enlace. El token es secreto temporal: no lo pegues en capturas, commits ni mensajes.

**Resultado esperado:** solo la cuenta activa recibe instrucciones; el enlace expira, se usa una sola vez, restablece la contraseña y las sesiones emitidas antes del cambio dejan de funcionar. El refresh queda protegido por cookie HttpOnly y CSRF.

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Sebas | 2026-11-07, 16:19 | Completé los cinco pasos de V-44: comprobé que la respuesta sea igual para un correo registrado y uno no registrado; restablecí la contraseña con el enlace y confirmé que el token desaparece de la URL; el segundo uso del enlace fue rechazado; comprobé la invalidación de la sesión anterior, el refresh en cookie HttpOnly con CSRF y que el logout elimine la cookie y proteja nuevamente la ruta. | [Captura local](evidence/HU-46/Screenshot%202026-11-07%20161628.png) — Aprobado |
**Aclaración aditiva (2026-11-09):** la fila anterior es el registro humano de Sebas del 2026-11-07, 16:19; supersede la nota previa que decía que faltaba registrar V-44. La captura enlazada existe localmente. Esta revisión del agente no constituye una validación visual nueva ni cambia el resultado escrito por Sebas. La revisión humana de cobertura por criterio e integración permanece Pendiente; HU-46 continúa en Pruebas.

### Evidencia técnica HU-45 (2026-11-03)

- **Suite backend (desde `backend/`):** `pipenv run python -c "import os, sys; os.environ['DB_ENGINE']='sqlite'; os.environ['EMAIL_PROVIDER']='console'; import config.settings as settings; print('Engine aislado:', settings.DATABASES['default']['ENGINE']); print('Correo:', os.environ['EMAIL_PROVIDER']); settings.DATABASES['default']['NAME']=':memory:'; sys.modules['urbanex_test_settings']=settings; from django.core.management import execute_from_command_line; execute_from_command_line(['manage.py','test','--settings=urbanex_test_settings','apps.users.tests','apps.documents.tests','apps.appraisals.tests'])"` → `Engine aislado: django.db.backends.sqlite3`; `Correo: console`; `Found 120 test(s)`; `Ran 120 tests in 58.160s`; `OK`; exit 0. El registro de rechazo de Resend corresponde a `test_resend_failure_returns_gateway_error_and_rolls_back_user_creation`, que simula el error con `mock.patch`; no hubo envío externo confirmado.
- **Migraciones (desde `backend/`):** `pipenv run python -c "import os, sys; os.environ['DB_ENGINE']='sqlite'; import config.settings as settings; settings.DATABASES['default']['NAME']=':memory:'; sys.modules['urbanex_test_settings']=settings; from django.core.management import execute_from_command_line; execute_from_command_line(['manage.py','makemigrations','--check','--dry-run','--settings=urbanex_test_settings'])"` → detecta `apps\documents\migrations\0002_alter_document_file.py`; exit 1. No genera ni aplica migraciones.
- **Frontend (desde `frontend/`):** `npm run build` → exit 0; `npx tsc --noEmit -p .` → exit 0; `npx eslint .` → exit 0, 2 avisos preexistentes en `app/page.tsx` y `app/properties/page.tsx` por `SiteNav` sin usar.

### Ronda 6 — Lote 2: HU-22 (I-09), HU-18 (P-07), HU-24 (I-08) y barra por rol (rama `feat/URB-19-18-27-HU-22-HU-18-HU-24-visitas`, PR #19)

> **Estado (2026-11-08): las 13 pruebas Aprobadas por Pablo** (2026-11-07, 20:55, a 2026-11-08, 00:28). Entorno: worktree `Urbanex-lote2`, `backend/db.sqlite3` local migrada (`visits.0001` y `visits.0002`), `EMAIL_PROVIDER=console`; nunca contra Supabase. Usuarios: `asesor.demo` (A), `asesor.b@urbanex.test` (B, creado y activado en la ronda) y `admin.demo`. Guía de pasos fuera del repo: `Urbanex-lote2-validacion\GUIA_VALIDACION_LOTE2.md`. Observaciones registradas como DT-144 a DT-147. Capturas: ver la nota de cierre del 2026-11-08.

**Preparación de V-77 (2026-11-07, ~21:40–21:49):** el admin creó al asesor B en A-01 (estado "Pendiente de activación"); la terminal del backend imprimió el correo "Activa tu cuenta de Urbanex" con el enlace `/activate/#<token>` (POST de creación → 201). La página de activación rechazó una contraseña de menos de 8 caracteres y otra demasiado común, y con una válida mostró "Cuenta activada, ya puedes iniciar sesión". B entra con los 5 enlaces de asesor, sin administración de usuarios, y todo vacío.

### V-65 · SiteNav — Barra sin sesión

**Resultado esperado:** ¿Sin sesión, la barra muestra solo "Propiedades" y "Panel del agente"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, 20:55–21:04 | Incógnito, `/properties`: solo "Propiedades" y "Panel del agente", con la marca Urbanex al otro extremo; catálogo con las 2 propiedades Disponibles de demo (Casa en Cumbayá, Local en La Mariscal). capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-66 · SiteNav — Barra del asesor y ventana angosta

**Resultado esperado:** ¿El asesor ve Propiedades · Panel del agente · Oportunidades · Disponibilidad · Agenda, con una sola pestaña resaltada, y en ventana angosta la fila se desplaza de lado sin romperse?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~21:05–21:16 | Como `asesor.demo`: los 5 enlaces, el nombre y "Cerrar sesión"; en cada enlace solo esa pestaña resaltada (recuadro celeste y subrayado azul). Oportunidades con la cartera y "Abrir oportunidad"; Disponibilidad (I-09) con franjas de lunes a domingo y Excepciones; Agenda (I-08) con la semana del 2 al 8-nov y el sábado 7 como "Hoy". Vista de teléfono (Opera GX, DevTools): la fila de enlaces se desplaza de lado con barra horizontal sin romperse; catálogo, Oportunidades, Disponibilidad y Agenda responsive. Observaciones: el formulario de login sigue visible ~0,5 s tras iniciar sesión (DT-144); en el Panel angosto las acciones requieren desplazamiento horizontal (DT-145, pantalla fuera del lote). capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-67 · SiteNav — Barra del admin

**Resultado esperado:** ¿El admin ve los mismos 5 enlaces, sin "Usuarios" en la barra, y el botón de Usuarios sigue en el Panel?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~21:20–21:40 | Como `admin.demo`: los 5 enlaces; "Usuarios" no está en la barra; en el Panel, "Administrar usuarios" junto a "Registrar propiedad". Disponibilidad y Agenda piden elegir asesor. A-01 lista `admin.demo` y `asesor.demo` activas con Editar y Desactivar. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-68 · HU-22 — Agregar una franja (I-09)

**Resultado esperado:** ¿Lunes 09:00–12:00 con la duración por defecto aparece en "Lunes" con "visitas de 60 min" y el aviso "Franja agregada"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~21:52–21:54 | Como asesor A: aviso verde "Franja agregada"; la franja "09:00–12:00 · visitas de 60 min" en la fila Lunes, con Editar y Eliminar. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-69 · HU-22 — Errores, edición y eliminación (I-09)

**Resultado esperado:** ¿09:00–09:20 da el error de 30 minutos y Lunes 11:00–13:00 el de cruce, en rojo junto al campo? ¿Editar marca la franja en azul y Eliminar pide confirmación?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~21:55–22:00 | (a) 09:00–09:20: error en rojo por el mínimo de 30 min, no se guarda. (b) 11:00–13:00: error en rojo por cruce con otra franja del mismo día, no se guarda. (c) Editar: franja en azul y botones "Guardar cambios" y "Cancelar"; Eliminar: modal de confirmación (se canceló para conservar la franja). capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-70 · HU-22 — Excepciones (I-09)

**Resultado esperado:** ¿Una excepción de día completo y otra de 10:00–11:00 aparecen en la lista, y el calendario no deja elegir fechas pasadas?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~22:02–22:10 | "martes 10 de noviembre · Día completo" y "lunes 16 de noviembre · 10:00–11:00", cada una con Eliminar. El calendario no permitió elegir el 6-nov ni otras fechas pasadas. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-71 · HU-22 — Disponibilidad desde el admin (I-09)

**Resultado esperado:** ¿Sin asesor dice "Elija un asesor…" y la franja que agrega el admin queda a nombre del asesor elegido?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~22:11–22:16 | Sin asesor: "Elija un asesor…". Con A: su franja del lunes y sus dos excepciones. El admin agregó una franja el miércoles → "Franja agregada" en la fila Miércoles de A; B no la tiene. La franja quedó guardada como 14:00–16:00 por error al cargarla y en V-72 se editó a 12:00–16:00. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-72 · HU-18 — Franjas libres en la ficha (P-07)

**Resultado esperado:** ¿Sin sesión, la ficha de una propiedad Disponible muestra "Horarios disponibles para visitas" en hora de Ecuador, sin horas seleccionables, sin datos del asesor, sin nada antes de 2 h y sin las horas de las excepciones?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~22:20–22:30 | Ficha de [DEMO] Casa en Cumbayá: sección con Actualizar, próximos 14 días, pestañas por día y la nota "Pronto podrás solicitar tu visita aquí"; horas no seleccionables; sin nombre, foto, correo ni teléfono del asesor. Lun 9: 09:00, 10:00, 11:00; lun 16: 09:00 y 11:00 (sin 10:00 por la excepción); ningún martes ni nada de hoy. Los miércoles salían 14:00 y 15:00 porque la franja era 14:00–16:00; tras editarla a 12:00–16:00 y pulsar Actualizar: 12:00 a 15:00 el mié 11 y el mié 18. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-73 · HU-18 — Una visita ocupa la hora y al cancelarla la libera

**Resultado esperado:** ¿Tras crear una visita y pulsar Actualizar, esa hora desaparece; y al cancelarla, vuelve?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-07, ~22:50 – 2026-11-08, 00:05 | `admin.demo` no es staff de Django, así que las visitas se crearon con `setup_visits_demo`: lun 9 a las 09:00 (Cumbayá), 10:00 (Local La Mariscal) y 11:00 (Cumbayá), y mié 11 a las 12:00 (Cumbayá), todas del asesor A; las oportunidades siguieron en Contacto Inicial. Actualizar: el lun 9 desapareció (A ocupado de 09 a 12, también por la visita en otra propiedad: la ocupación es por asesor) y el mié 11 quedó con 13:00 a 15:00. Visita #1 cancelada por shell (lun 9, 09:00 Ecuador = 14:00 UTC) → Actualizar: el lun 9 volvió solo con 09:00. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-74 · HU-18 — Propiedad no disponible

**Resultado esperado:** ¿La ficha de una propiedad en captación no muestra la sección de horarios?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-08, ~00:08–00:12 | Propiedades #2 y #4 en captación (shell). Incógnito, `/properties/<id>`: la ficha no carga ("No se pudo cargar esta propiedad. Verifica la conexión con el servidor" y "Volver al catálogo"); no aparece la sección de horarios. Observación: el mensaje sugiere un fallo de conexión (DT-147). capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-75 · HU-24 — Agenda del asesor (I-08)

**Resultado esperado:** ¿"Mi agenda" muestra la semana de lunes a domingo con "Hoy", cada visita con hora, propiedad, ubicación, cliente, teléfono (enlace para llamar), correo y estado, y "Sin visitas." en los días vacíos?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-08, ~00:13–00:16 | Como asesor A: semana del 2 al 8-nov con el domingo 8 como "Hoy", todo "Sin visitas.". Siguiente (9–15-nov): lun 9 con 10:00–11:00 (Local La Mariscal) y 11:00–12:00 (Casa Cumbayá); mié 11 con 12:00–13:00 (Casa Cumbayá); la de las 09:00, cancelada, no aparece. Cada visita con hora, propiedad, ubicación, nombre del cliente, teléfono (enlace `tel:`), correo y la etiqueta "Programada". "Esta semana" vuelve al 2–8-nov. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-76 · HU-24 — Filtro de estado (I-08)

**Resultado esperado:** ¿Por defecto no aparecen las canceladas; con "Cancelada" solo esas; con "Todas", todas?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-08, ~00:17–00:22 | Semana 9–15-nov. Por defecto ("Activas, sin canceladas"): las 3 programadas. "Cancelada": solo lun 9, 09:00–10:00, Casa Cumbayá, con la etiqueta Cancelada. "Todas": las 4. "Programada": las 3 activas. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### V-77 · HU-24 — Agenda aislada por asesor y vista del admin (I-08)

**Resultado esperado:** ¿B no ve las visitas de A; el admin ve "Elija un asesor para ver su agenda." y, al elegir a A, la agenda de A?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote2`, SQLite) | 2026-11-08, ~00:23–00:28 | Asesor B, semana 9–15-nov con "Todas": ninguna visita. Admin sin asesor: "Elija un asesor para ver su agenda."; con A: sus 4 visitas; con B: ninguna. capturas borradas por error (ver nota de cierre 2026-11-08). | **Aprobado** |

### Ronda 7 — Lote 3: HU-19 (P-07), HU-20 (P-08) y HU-25 (I-08) (rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas`, PR #21)

> **Estado (2026-11-11, cierre): Ronda 7 cerrada, las 8 Aprobado por Pablo.** V-78, V-80 y V-81 se repitieron ese día (~15:46–15:55, incógnito) y quedaron Aprobado (fila nueva en cada tabla; la fila anterior se conserva como antecedente). V-79, V-82 y V-83 tienen como evidencia la bitácora por correo. HU-19, HU-20 y HU-25 siguen en **Pruebas** hasta la auditoría (§11) y el merge del PR #21.
>
> *Estado intermedio (2026-11-11), según Pablo: 5 Aprobado (V-79, V-82, V-83, V-84, V-85) y 3 Pendiente (parcial) (V-78, V-80, V-81, se repiten).** Pruebas del 2026-11-11 en el worktree `Urbanex-lote3` (SQLite, `EMAIL_PROVIDER=console`). V-78 a V-83 se transcriben de sus bitácoras enviadas por correo ese día (para V-80 manda la corrección de las 13:43); V-84 y V-85, de lo que Pablo dictó en el chat. Capturas en `evidencias\Lote3\`: (57)–(61) V-84 y (62)–(65) V-85; V-79, V-82 y V-83 tienen la captura pendiente.
>
> *Estado anterior (2026-11-09): las 8 pruebas Pendiente.* Las llena solo Pablo (quién, fecha, hora, qué vio y ruta de la captura; DS-35 Nivel 1: una evidencia por criterio, en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`, fuera del repo).
>
> **Preparación** (worktree `C:\Users\Pablo\Desktop\Urbanex-lote3`, `backend/.env` con `DB_ENGINE=sqlite` y `EMAIL_PROVIDER=console`; nunca Supabase ni Resend). La base del worktree ya tiene `migrate` (con `opportunities.0002` y `visits.0003`) y `setup_demo_data` (2026-11-09); `setup_visits_demo` creó 0 visitas porque las 4 propiedades están en captación:
> 1. Como `asesor.demo`, publicar "[DEMO] Casa en Cumbayá - lista para publicar" (I-10B) y crear en I-09 una franja para los próximos días (por ejemplo, lunes a viernes 09:00–13:00).
> 2. Opcional para P-08: poner un teléfono al asesor en A-01 (si no, P-08 dice "Teléfono no registrado").
> 3. Los correos salen en la **terminal del backend** (`EMAIL_PROVIDER=console`).

### V-78 · HU-19 — Solicitar una visita sin correo (P-07)

**Resultado esperado:** ¿Sin sesión, en la ficha, al pulsar una hora se abre "Solicitar visita" con la fecha y la hora elegidas; con nombre, un celular `09XXXXXXXX` y la casilla LOPDP, "Confirmar solicitud" muestra "Tu solicitud de visita quedó registrada." y "El asesor te confirmará la visita por WhatsApp", y esa hora desaparece de la lista? ¿En I-06 la oportunidad nueva está en Visita Programada, con el canal Catálogo web?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador sin sesión; worktree `Urbanex-lote3`, SQLite, `EMAIL_PROVIDER=console`) | 2026-11-11 (bitácora por correo, 13:10) | Ficha "[DEMO] Casa en Cumbayá…", franja miércoles 18-nov 16:00; cliente Julián, celular Ecuador, casillas WhatsApp y LOPDP marcadas y un correo de prueba. Mensaje verde: "Tu solicitud de visita quedó registrada…" (la bitácora transcribe "Miércoles 11 de noviembre a las 4" y "Te enviaremos la confirmación a tu correo…"). En I-06: oportunidad nueva de Julián, Visita Programada, canal Catálogo web. Terminal: correo al cliente (enlace P-08) y al asesor. Evidencia: bitácora por correo; captura no localizada. **Falta (según Pablo):** el caso sin correo (mensaje "El asesor te confirmará la visita por WhatsApp") y comprobar que la hora desaparece de la lista; se repite. | Pendiente (parcial) |
| Pablo (navegador en incógnito; worktree `Urbanex-lote3`, SQLite) | 2026-11-11, ~15:46–15:55 (repetición) | "Cliente Prueba", 0991111111, LOPDP marcada, sin correo y sin la casilla de confirmación, franja 18-nov 09:00: aviso verde "Tu solicitud de visita quedó registrada." y "El asesor te confirmará la visita por WhatsApp"; la hora desapareció de la lista. En I-06 (asesor.demo): Visita Programada, canal Catálogo web. Capturas: `evidencias\Lote3\Captura de pantalla (67)` y `(68).png`. | **Aprobado** |

### V-79 · HU-19 / HU-20 — Solicitar con correo y casilla

**Resultado esperado:** ¿Con correo y la casilla "Quiero recibir la confirmación…", el mensaje dice "Te enviamos la confirmación a tu correo…"; la terminal muestra un correo al cliente con el enlace `http://localhost:3000/visits/<token>` y otro al asesor ("Se envió la confirmación por correo al cliente."), y la respuesta de la API (pestaña Red) no trae el token ni datos del asesor?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote3`, SQLite, `EMAIL_PROVIDER=console`) | 2026-11-11 (bitácora por correo, 13:15) | Pantalla: "Te enviamos la confirmación a tu correo con el enlace para ver los datos de tu visita." Terminal: correo al cliente (Julián) desde `Urbanex <noreply@localhost>`, "tu visita está programada…", con `http://localhost:3000/visits/<token>` y "Para cancelar o cambiar la visita comunícate con tu asesor Urbanex." Pestaña Red: la respuesta del POST público no trae el token ni datos del asesor ni de otros clientes. Evidencia: bitácora por correo; captura pendiente. | **Aprobado** |

### V-80 · HU-19 — Errores del formulario

**Resultado esperado:** ¿Sin la casilla LOPDP, con un celular fijo (por ejemplo `022345678`) o con la casilla de correo marcada y el correo vacío, se muestra el error junto al campo y no se crea la visita?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote3`, SQLite, `EMAIL_PROVIDER=console`) | 2026-11-11 (bitácora 13:20; corrección 13:43, que manda) | Sin LOPDP: "Debes aceptar la política de privacidad…". Casilla de correo marcada y correo vacío: "Para recibir la confirmación por correo indica tu correo". Sin teléfono: "Ingresa tu número de teléfono". Varios envíos seguidos: "Hiciste varias solicitudes seguidas" (3/min por IP). En ningún error se creó visita ni oportunidad. Según la corrección, esta bitácora es solo de V-80; la mención de V-81 fue un error. Evidencia: bitácoras por correo; captura no localizada. **Falta (según Pablo):** el celular fijo (`022345678`); se repite. | Pendiente (parcial) |
| Pablo (navegador en incógnito; worktree `Urbanex-lote3`, SQLite) | 2026-11-11, ~15:46–15:55 (repetición) | Celular fijo 022345678, LOPDP marcada, sin correo, franja 18-nov 09:00: error junto al campo del celular (tipo de número no válido); no se creó la visita (esa franja se usó después en V-78). Captura: `evidencias\Lote3\Captura de pantalla (66).png`. | **Aprobado** |

### V-81 · HU-19 — Hora ocupada y visita repetida

**Resultado esperado:** ¿Con dos pestañas en la misma hora, la segunda solicitud dice "Ese horario se ocupó hace un momento…" y la lista se actualiza? ¿El mismo celular, otra vez sobre la misma propiedad, dice "Ya tienes una visita programada para esta propiedad…"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador, dos pestañas; worktree `Urbanex-lote3`, SQLite, `EMAIL_PROVIDER=console`) | 2026-11-11 (bitácora por correo, 13:43) | Misma ficha y franja (miércoles 11-nov 17:00) en dos pestañas, cliente "otro". Pestaña 1: registro correcto. Pestaña 2: error de horario ya no disponible (la bitácora transcribe "…ya no está disponible, escoge otro horario."). En I-06: una sola oportunidad de "otro" en Visita Programada, sin visita duplicada. Evidencia: bitácora por correo; captura no localizada. **Falta (según Pablo):** el mismo celular otra vez sobre la misma propiedad ("Ya tienes una visita programada…"); se repite. | Pendiente (parcial) |
| Pablo (navegador en incógnito; worktree `Urbanex-lote3`, SQLite) | 2026-11-11, ~15:46–15:55 (repetición, segundo caso) | Mismo celular 0991111111 (el de V-78), misma propiedad, franja 18-nov 10:00: "Ya tienes una visita programada para esta propiedad…". El primer caso (dos pestañas) queda en la fila anterior. Captura: `evidencias\Lote3\Captura de pantalla (69).png`. | **Aprobado** |

### V-82 · HU-20 — Confirmación por enlace (P-08)

**Resultado esperado:** ¿El enlace del correo de V-79 abre "Tu visita" con la propiedad (enlace a la ficha), la fecha y hora en hora de Ecuador, el estado "Programada", el asesor de la visita (nombre, apellido y teléfono) y "Para cancelar o cambiar tu visita, comunícate con tu asesor.", sin botón Cancelar? ¿Un enlace con otro token muestra "Este enlace no es válido o la visita ya comenzó."?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote3`, SQLite, `EMAIL_PROVIDER=console`) | 2026-11-11 (bitácora por correo, 13:47) | Enlace del correo: "[DEMO] Casa en Cumbayá…" con enlace a la ficha, miércoles 11-nov 17:00–18:00 hora de Ecuador, "Programada", asesor con nombre y apellido y teléfono "No registrado" (el demo no tiene celular en A-01), "Para cancelar o cambiar tu visita comunícate con tu asesor."; sin botón Cancelar. Token alterado (último carácter): "Este enlace no es válido o la visita ya comenzó…" y botón "Ver catálogo". Evidencia: bitácora por correo; captura pendiente. | **Aprobado** |

### V-83 · HU-20 — "Confirmar por WhatsApp" en la agenda (I-08)

**Resultado esperado:** ¿En "Mi agenda", la visita de V-78 (sin correo) tiene el botón "Confirmar por WhatsApp" que abre `wa.me` con el celular del cliente, y la de V-79 (con correo) no lo tiene?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote3`, SQLite, `EMAIL_PROVIDER=console`) | 2026-11-11 (bitácora por correo, 13:55) | Solicitud nueva de "another" a las 19:00 con correo, LOPDP marcada y WhatsApp desmarcado: terminal con correo al cliente (P-08) y aviso al asesor; en I-06, Visita Programada. En "Mi agenda": la visita con WhatsApp/sin correo (la de V-78) tiene "Confirmar por WhatsApp" con el celular del cliente; la de "another" (con correo) no lo tiene. Evidencia: bitácora por correo; captura pendiente. | **Aprobado** |

### V-84 · HU-25 — Registrar el resultado (modal en I-08)

**Resultado esperado:** ¿Una visita futura no tiene "Registrar resultado"? ¿Una visita cuya hora ya pasó sí lo tiene; el modal no guarda sin resultado u observación, y con "Realizada" y una observación la visita queda Realizada, muestra "Resultado: …" con el nombre de quien registró y el botón desaparece? ¿La oportunidad sigue en Visita Programada (no pasa a En Negociación)?

Para tener una visita pasada sin esperar: en el worktree, `pipenv run python manage.py shell` y mover una visita de prueba una semana atrás (`Visit.objects.filter(pk=<id>).update(scheduled_start=..., scheduled_end=...)`).

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote3`, SQLite) | 2026-11-11, ~15:20–15:30 | Preparación en el shell: visitas 1 y 2 movidas una semana atrás con `update()`; visita 4 creada en el pasado (28-oct) para la oportunidad 3. La visita futura (hoy 19:00, "Another") solo muestra "Programada", sin "Registrar resultado". La del 4-nov 16:00 (Julián) sí lo tiene. Sin resultado ni observación, el modal dice "Elige resultado" y "Escribe la observación" y no guarda. Con "Realizada" y "Cliente interesado": queda Realizada, desaparece el botón y muestra "Resultado: Cliente interesado · asesor.demo". En I-06 la oportunidad de Julián sigue en Visita Programada. Capturas: `evidencias\Lote3\Captura de pantalla (57)` a `(61).png`. | **Aprobado** |

### V-85 · HU-25 — No asistida devuelve la oportunidad a Contacto Inicial

**Resultado esperado:** ¿Con "No asistida" (o "Cancelada") en la única visita activa de una oportunidad, en I-06 la oportunidad vuelve a Contacto Inicial? ¿Si la oportunidad tiene otra visita Programada, sigue en Visita Programada?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote3`, SQLite) | 2026-11-11, ~15:30–15:36 | Caso A: visita del 4-nov 17:00, única activa de su oportunidad, "No asistida" con "Cliente no llegó": muestra No asistida y el resultado con asesor.demo; en I-06 la oportunidad volvió a Contacto Inicial (Catálogo web). Caso B: visita 4 (28-oct 19:00, cliente "Another", con otra visita Programada hoy 19:00) → No asistida; en I-06 "Another" sigue en Visita Programada. Capturas: caso A `evidencias\Lote3\Captura de pantalla (62)` y `(63).png`; caso B `(64)` y `(65).png`. | **Aprobado** |

### Ronda 8 — Lote 4: HU-15, HU-16 (P-07), HU-29 y HU-30 (I-06A) (rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm`)

> **(2026-11-12) Ronda 8 cerrada: las 10 Aprobado por Pablo** (V-86 y V-88 a V-94 desde su bitácora por correo del 2026-11-12; V-87 y V-95 dictadas en el chat). Capturas asignadas por hora (ok de Pablo): las 10.
>
> **Estado (2026-11-09): las 10 pruebas Pendiente.** Las llena solo Pablo (quién, fecha, hora, qué vio y ruta de la captura; DS-35 Nivel 1: una evidencia por criterio, en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\Lote4\`, fuera del repo).
>
> **Preparación** (worktree `C:\Users\Pablo\Desktop\Urbanex-lote4`, `backend/.env` con `DB_ENGINE=sqlite` y `EMAIL_PROVIDER=console` por defecto; nunca Supabase ni Resend). La base del worktree ya tiene `migrate` (hasta `opportunities.0003`), `setup_demo_data` y el script **fuera del repo** `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\Lote4\preparar_demo_lote4.py` (ejecutado el 2026-11-09; las instrucciones están en su cabecera). El script deja:
> 1. "[DEMO] Casa en Cumbayá - lista para publicar" (#1) en **Disponible** (atajo de demo) y `asesor.demo` con el celular ficticio `0990000001` (cámbialo en el script si quieres ver llegar el mensaje) y disponibilidad de lunes a viernes 09:00–13:00.
> 2. Oportunidades de ejemplo sobre esa propiedad: **Demo A** (Contacto inicial, sin visitas), **Demo B** (Contacto inicial + visita Programada), **Demo C** (Visita programada + visita Realizada) y **Demo D** (Cierre).
> 3. Para probar con otro asesor (V-95), crear un asesor B desde A-01.

### V-86 · HU-15 — Botón de WhatsApp con el mensaje prellenado (P-07)

**Resultado esperado:** ¿Sin sesión, en la ficha #1, debajo del precio aparece el botón verde "Escribir al asesor por WhatsApp"; al pulsarlo se abre `wa.me/593990000001` en otra pestaña con el texto "Hola, me interesa la propiedad "[DEMO] Casa en Cumbayá - lista para publicar" (código #1) que vi en Urbanex."? **Decisión pendiente (DT-117, SEC-20):** ¿te parece bien que el celular del asesor quede visible para cualquier visitante?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-11, ~17:05 | Sin sesión, en la ficha #1 aparece el botón verde "Escribir al asesor por WhatsApp" bajo el precio; abre `wa.me` (redirige a `api.whatsapp.com`) con el número del asesor y el texto prellenado "Hola, me interesa la propiedad "[DEMO] Casa en Cumbayá - lista para publicar" (código #1) que vi en Urbanex.". **Decisión DT-117/SEC-20:** Pablo acepta que el celular del asesor sea público, siempre que sea el celular de trabajo. Capturas: `evidencias\Lote4\Captura de pantalla (70)`, `(71)` y `(72).png`. | **Aprobado** |

### V-87 · HU-15 — El botón se oculta sin celular válido o con el asesor inactivo

**Resultado esperado:** ¿Si el asesor no tiene celular, o tiene un fijo (por ejemplo `022345678`), o está desactivado, la ficha #1 ya no muestra el botón (sin mensaje de error)? ¿Una propiedad en captación tampoco lo muestra? (El celular se cambia en A-01 o en el admin de Django; luego volver a `0990000001`.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-12, ~00:45–01:04 | Sin celular → sin botón. A-01 no permite guardar un fijo (valida el celular), así que el fijo `022345678` se puso por el shell → sin botón; con `0990000001` vuelve el botón. Asesor desactivado → sin botón. Propiedad en captación → la ficha no se muestra. Hallazgos: (i) al desactivar el asesor, `UserDeactivateView` pone `agent=None` en todas sus propiedades (`backend/apps/users/views.py:367`) y A-01 no permite reactivar: se reactivó y se reasignaron las 4 propiedades por el shell (pregunta para Sebas, DT-94); (ii) la ficha no pública dice "No se pudo cargar… verifica la conexión con el servidor" en vez de "no encontrada" (DT-147, ya registrado). Capturas: `evidencias\Lote4\Captura de pantalla (105)` a `(119).png`. | **Aprobado** (con observaciones) |

### V-88 · HU-16 — Enviar el interés desde la ficha (P-07)

**Resultado esperado:** ¿Sin sesión, en "¿Te interesa esta propiedad?", con nombre, un celular nuevo `09XXXXXXXX`, un mensaje y la casilla LOPDP, "Enviar mi interés" muestra "¡Gracias!" y "Tu interés quedó registrado. Un asesor se comunicará contigo."? ¿En I-06 (como `asesor.demo`) aparece la oportunidad nueva en Contacto inicial con el canal Catálogo web?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-11, ~17:11 | "Interesado Prueba", `0992222222`, "Quiero más información" y LOPDP → "¡Gracias!" y "Tu interés quedó registrado…"; en I-06 la oportunidad en Contacto inicial, canal Catálogo web; I-06A muestra la barra de 4 etapas, el avance deshabilitado sin visita y el historial inmutable. Capturas: `evidencias\Lote4\Captura de pantalla (73)`, `(74)` y `(75).png`. | **Aprobado** |

### V-89 · HU-16 — Errores del formulario y campo de mensaje responsivo

**Resultado esperado:** ¿Sin la casilla LOPDP, con un celular fijo o con la casilla de novedades marcada y el correo vacío, se muestra el error junto al campo y no se crea nada? ¿El campo "Mensaje" crece al escribir varias líneas, luego hace scroll, muestra el contador "n/1000" y no deja pasar de 1000 caracteres? ¿En vista de teléfono (DevTools) el formulario ocupa todo el ancho sin desplazamiento lateral?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-11, ~17:18–17:24 | Sin LOPDP, con el fijo `022345678` y con la casilla de correo marcada y el correo vacío, cada error aparece junto a su campo y no se crea nada. "Mensaje" crece, hace scroll, muestra n/1000 y no deja pasar de 1000. En vista de teléfono (Opera GX) no hay desplazamiento lateral. Capturas: `evidencias\Lote4\Captura de pantalla (76)` a `(81)`, `(83)` y `(84).png`. | **Aprobado** |

### V-90 · HU-16 — Un visitante repetido no duplica y su mensaje llega a I-06A

**Resultado esperado:** ¿Enviando otra vez con el mismo celular de V-88 (y otro nombre), la respuesta es la misma, en I-06 sigue habiendo **una sola** oportunidad para ese contacto con el nombre original, y en su detalle (I-06A) el historial muestra dos entradas "Sistema" con los mensajes ("Interés desde el formulario web: …" o "Interés registrado desde el formulario web (sin mensaje)")?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-11, ~17:23 | Mismo celular, "Otro Nombre", "Segundo mensaje" → misma respuesta; en I-06 una sola oportunidad con el nombre original; en I-06A dos entradas "Sistema" (17:11 y 17:23). Capturas: `evidencias\Lote4\Captura de pantalla (82).png`. | **Aprobado** |

### V-91 · HU-29 — Barra de progreso y avance de un paso (I-06A)

**Resultado esperado:** ¿Desde I-06, "Ver detalle" de **Demo B** abre I-06A con la barra de 4 etapas (Contacto inicial actual); "Avanzar a Visita programada" pide confirmación en un modal y, al aceptar, la barra marca Contacto inicial como hecha, el estado cambia y el historial muestra el cambio con tu usuario, fecha y hora? ¿No hay forma de volver atrás desde la pantalla?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-11, ~17:26 | Demo B: la barra muestra Contacto inicial; "Avanzar a Visita programada" abre un modal de confirmación; al aceptar pasa a Visita programada y el historial registra el cambio con usuario y hora; no hay botón para volver atrás. Capturas: `evidencias\Lote4\Captura de pantalla (85)` a `(88).png`. | **Aprobado** |

### V-92 · HU-29 — Avance bloqueado si falta la visita

**Resultado esperado:** ¿En **Demo A** (sin visitas) el botón "Avanzar a Visita programada" está deshabilitado y muestra "Para pasar a "Visita programada" la oportunidad necesita una visita programada o realizada." con el enlace a la agenda? ¿En **Demo B**, ya en Visita programada (V-91), "Avanzar a En negociación" está deshabilitado porque falta una visita Realizada?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-11, ~17:29 | Demo A: avance deshabilitado con el mensaje de que necesita una visita y el enlace a la agenda. Demo B, en Visita programada: "Avanzar a En negociación" deshabilitado por falta de una visita Realizada. Capturas: `evidencias\Lote4\Captura de pantalla (89)` y `(90).png`. | **Aprobado** |

### V-93 · HU-29 — Pendiente de cierre con precio final acordado

**Resultado esperado:** ¿En **Demo C** se puede avanzar a En negociación y luego aparece el campo "Precio final acordado (USD)"; el botón sigue deshabilitado con 0 o con un texto inválido y, con `142500`, el modal muestra el precio y al confirmar la oportunidad queda en Pendiente de cierre con "Precio final acordado: $142.500,00", sin botón de avance y con el aviso de que el cierre lo confirma el administrador? ¿El precio público de la ficha #1 no cambió?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-12, ~00:15 | Precio de la ficha #1 = $285.000. Demo C → En negociación (confirmado); "Precio final acordado" con 0 y con "abc" deja el botón deshabilitado; con 142500 el modal muestra el precio; queda en Pendiente de cierre con "Precio final acordado: $142.500,00", sin botón de avance y con el aviso de que el cierre lo confirma el administrador; la ficha sigue en $285.000. Capturas: `evidencias\Lote4\Captura de pantalla (91)` a `(95).png`. | **Aprobado** |

### V-94 · HU-30 — Contraoferta sin cambiar el precio público

**Resultado esperado:** ¿En I-06A, "Contraoferta" pide el precio ofrecido; sin precio (o con 0) muestra el error y no guarda; con observaciones y `140000` se registra y aparece arriba en el historial con la etiqueta "Contraoferta", "Precio ofrecido: $140.000,00" y tu nombre? ¿El precio de la ficha #1 sigue igual?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-12, ~00:23 | Demo B: Contraoferta sin precio o con 0 → no guarda (debe ser mayor a 0); con observación y 140000 → aparece en el historial con la etiqueta Contraoferta, "Precio ofrecido: $140.000,00" y `asesor.demo`; la ficha sigue en $285.000. Capturas: `evidencias\Lote4\Captura de pantalla (96)` a `(99).png`. | **Aprobado** |

### V-95 · HU-30 — Nota con visita, Cierre sin interacciones e historial inmutable

**Resultado esperado:** ¿Una "Nota" con la visita relacionada elegida muestra en el historial "Visita del …"; el historial no tiene botones para editar ni borrar? ¿En **Demo D** (Cierre) el formulario se reemplaza por "La oportunidad está cerrada: no se registran interacciones nuevas." y la barra avisa que el estado está fuera de la secuencia? ¿Con un asesor B, abrir `/dashboard/opportunities/<id de Demo A>` muestra "Oportunidad no encontrada"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador; worktree `Urbanex-lote4`, SQLite) | 2026-11-12, ~00:30–00:42 | (a) Demo B: Nota con visita relacionada → en el historial "Visita del …"; el historial no tiene botones de editar ni borrar. (b) Demo D: "La oportunidad está cerrada: no se registran interacciones nuevas." y la barra avisa que el estado está fuera de la secuencia. (c) Con un asesor B creado en A-01, `/dashboard/opportunities/<id de Demo A>` → pantalla de carga y "no encontrada" (404) sin mostrar ningún dato de Demo A; a los segundos redirige a `/dashboard`. Observación: I-06A debería quedarse en el mensaje de no encontrada (DT-156). Capturas: `evidencias\Lote4\Captura de pantalla (100)` a `(104).png`. | **Aprobado** (con observación) |

### Ronda 9 — Lotes 5 y 6: HU-33, HU-31 (I-06A), HU-21 (P-08, I-08) y HU-23 (I-08) (rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6`)

> **Actualización (2026-11-25): Ronda 9 cerrada, las 8 Aprobado por Pablo** (V-96 a V-103, ~12:50–13:59; capturas en `evidencias\Lote5\`, fuera del repo). HU-33, HU-31, HU-21 y HU-23 siguen en Pruebas hasta la auditoría §11 y el merge del PR #26.
>
> **Estado (2026-11-13): las 8 pruebas Pendiente.** Una por criterio (DS-35). Las llena solo Pablo (quién, fecha, hora, qué vio y ruta de la captura en `evidence/` o en su carpeta de evidencias, fuera del repo).
>
> **Preparación** (worktree `C:\Users\Pablo\Desktop\Urbanex-lote5`, `backend/.env` con `DB_ENGINE=sqlite` y `EMAIL_PROVIDER=console`; nunca Supabase ni Resend). La base del worktree tiene `migrate` aplicado y **aún no tiene datos de demo**: falta `setup_demo_data` y una propiedad Disponible con disponibilidad del asesor y oportunidades de ejemplo (como el script del lote 4, **No verificado** en este worktree). Los correos salen en la consola del backend. Para HU-33 hace falta al menos un documento subido en el expediente de la propiedad.

### V-96 · HU-33 — La línea de tiempo muestra estado, interacciones y documentos (I-06A)

**Resultado esperado:** ¿En I-06A de una oportunidad cuya propiedad tiene documentos en el expediente, el historial muestra, además de los cambios de estado y las interacciones (notas, contraofertas, entradas "Sistema"), una entrada **"Documento"** por cada versión subida (tipo, "versión n", "(reemplazada)" si no es la vigente, estado de validación y quién la subió), **sin enlace** de descarga?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, ~12:50 | En I-06A de la oportunidad 6 (Hugo Negocia), el historial muestra 4 entradas "Documento": Contrato de corretaje v1, Escrituras v1 "(reemplazada)", Escrituras v2 y Comprobante predial tributario v1; todas con "Validación pendiente" y "subido por Laura Ríos (asesor A)", sin enlace de descarga (el único enlace es a la ficha `/properties/1`). También aparecen estados, notas y la contraoferta de 235.000. Observación: iniciar sesión y abrir la oportunidad tarda unos 2-3 s. Captura: `evidencias\Lote5\V-96.png`. | **Aprobado** |

### V-97 · HU-33 — El historial va en orden cronológico

**Resultado esperado:** ¿Las entradas van de la más reciente (arriba) a la más antigua (abajo), mezclando estados, interacciones y documentos según su fecha y hora? (Por ejemplo: registrar una nota después de subir un documento; la nota queda encima.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, 12:58 | En la oportunidad 6, registré una Nota ("Se realizó la nueva nota", sin visita relacionada): quedó primera en el historial (25-nov 12:58, Laura Ríos), encima de la contraoferta, el cambio de estado y la nota anterior; los documentos quedan más abajo. Orden de la más reciente a la más antigua. Observación: guardar la nota tardó unos 2-3 s. Captura: `evidencias\Lote5\V-97.png`. | **Aprobado** |

### V-98 · HU-31 — Marcar como perdida exige un motivo (I-06A)

**Resultado esperado:** ¿"Marcar como perdida" abre un modal con la lista de motivos (Precio, Eligió otra propiedad, No responde, Sin financiamiento, Desistió, Otro) y una observación opcional; sin elegir motivo muestra "Elige el motivo de la pérdida." y no cambia nada; con motivo (y observación) la oportunidad pasa a **Perdida**, se ve "Oportunidad perdida (definitiva). Motivo: …" y el historial registra el cambio con tu usuario, fecha, hora y el motivo?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, 13:50 | En I-06A de Gina Perdida (Visita programada), "Marcar como perdida" abre un modal con advertencia (definitiva, queda en el historial y cancela sus visitas programadas) y la lista de motivos; sin motivo pide "Elige el motivo de la pérdida" y no cambia nada. Con el motivo "No responde" pasa a Perdida, aparece en rojo "Oportunidad perdida (definitiva). Motivo: No responde" y el historial registra "Visita programada → Perdida, Laura Ríos (asesor A), motivo No responde, 25-nov-2026 13:50". En I-06 la oportunidad sale con estado Perdida. Captura: `evidencias\Lote5\V-98.png`. | **Aprobado** |

### V-99 · HU-31 — Se puede marcar desde cualquier estado activo y es definitiva

**Resultado esperado:** ¿Se puede marcar como perdida desde Contacto inicial, Visita programada, En negociación y Pendiente de cierre? ¿Una vez Perdida, ya no aparece el botón, el formulario de interacciones dice que no se registran nuevas y no hay botón de avance? ¿Si tenía una visita Programada, en la agenda (filtro "Todas") aparece Cancelada y su hora vuelve a estar libre en la ficha?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, ~13:55 y 13:59 | Una vez Perdida (Gina), los estados salen en gris y ya no hay botón de avance ni de "Marcar como perdida". En I-08 con el filtro "Todas", la visita de Gina de las 16:00 aparece Cancelada ("cancelada automáticamente: la oportunidad se marcó como perdida"), sin botones de reprogramar ni cancelar; en la ficha `/properties/1` las 16:00 vuelven a ofrecerse. Probado desde Visita programada (Gina) y, a las 13:59, desde En negociación: marqué como perdida la oportunidad 6 (Hugo Negocia) con el motivo "Precio"; todos los estados salieron en gris, apareció "Oportunidad perdida (definitiva). Motivo: Precio", el historial registró "En negociación → Perdida" y el formulario dice "La oportunidad está perdida: no se registran interacciones nuevas". Contacto inicial y Pendiente de cierre los cubre la prueba automática (`test_can_be_marked_from_every_active_status`). Captura: `evidencias\Lote5\V-99.png`. | **Aprobado** |

### V-100 · HU-21 — Cancelar antes de la hora (cliente por enlace y asesor desde la agenda)

**Resultado esperado:** (a) Cliente: ¿en P-08 (enlace del correo de consola) aparece "Cancelar visita" con la hora límite (1 hora antes); al confirmar se ve "Tu visita quedó cancelada" y el estado Cancelada; si faltan menos de 60 minutos, en lugar del botón aparece "Falta menos de 1 hora: … comunícate con tu asesor"? (b) Asesor: ¿en I-08, "Cancelar" pide confirmación y un motivo obligatorio (sin motivo, error); al confirmar la visita queda Cancelada y, si el cliente dio correo, la consola muestra el aviso al cliente?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, ~13:45 | (a) Cliente: el enlace P-08 de Fabián (visita reprogramada a las 17:00), abierto sin sesión, mostró "Cancelar visita" con límite a las 16:00; al confirmar se vio "Tu visita quedó cancelada, tu asesor ya fue avisado" y el estado Cancelada. (a') En una visita coordinada a las 14:00 ("Nombre de pila"), abierta a las ~13:35, en vez del botón salió "Falta menos de una hora para cancelar o cambiar tu visita, comunícate con tu asesor". (b) Asesor: en I-08, "Cancelar" sin motivo dio el error "Escribe el motivo de la cancelación"; con el motivo "No se podrá presentar a la visita" la visita quedó Cancelada, sin más botones, y la consola del backend mostró el aviso al cliente (otro correo de prueba) indicando que su asesor la canceló. Nota: las visitas R9 de las 10:00 y 11:00 ya habían pasado, por eso se usaron visitas nuevas. Capturas: `evidencias\Lote5\V-100a.png` y `evidencias\Lote5\V-100b.png`. | **Aprobado** |

### V-101 · HU-21 — La franja queda libre y la oportunidad retrocede si aplica

**Resultado esperado:** ¿Después de cancelar, la hora vuelve a ofrecerse en la ficha (P-07) y en la agenda ya no aparece la visita (salvo con el filtro "Canceladas" o "Todas")? ¿Si era la única visita activa, la oportunidad pasa de Visita programada a Contacto inicial y su historial (I-06A) muestra la entrada "Sistema" de la cancelación? ¿Cancelar dos veces la misma visita da "Esta visita ya no está programada."?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, ~13:50 | Tras cancelar, la ficha `/properties/1` vuelve a ofrecer las 17:00 (las 10:00, 11:00 y 14:00 ya no se ofrecen por ser pasadas o demasiado próximas). En I-08 con "Programadas" ya no aparecen las dos canceladas. La oportunidad de "Nombre de pila" pasó de Visita programada a Contacto inicial y su historial muestra "Sistema: Laura Ríos canceló la visita del 25-nov a las 14:00, motivo: No se podrá presentar" y el cambio de estado "visita 8 cancelada, no quedan visitas activas". La doble cancelación ("Esta visita ya no está programada.") no se probó en pantalla (el botón ya no aparece); la cubren las pruebas automáticas. Observación: el historial muestra textos técnicos (p. ej. "RF04", "HU31"). Captura: `evidencias\Lote5\V-101.png`. | **Aprobado** |

### V-102 · HU-23 — Registrar una visita coordinada por WhatsApp (I-08)

**Resultado esperado:** ¿"Registrar visita coordinada" abre un formulario que, para el asesor, solo lista sus propiedades Disponibles y ofrece franjas libres con 30 minutos de antelación; pide nombre, celular y la casilla LOPDP; con un celular ya registrado usa ese contacto sin cambiar su nombre; la visita aparece en la agenda y la oportunidad queda en Visita programada? ¿Una hora ya ocupada no se ofrece (o da error si se ocupó mientras tanto)? ¿Sin correo, el historial de la oportunidad dice que el asesor le avisa por WhatsApp; con correo y casilla, la consola muestra la confirmación con el enlace?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, ~13:28 | "Registrar visita coordinada" (mín. 30 min de antelación) solo lista las propiedades Disponibles del asesor A (Casa en Cumbayá y Depto. La Carolina; no la del asesor B); ofrece franjas libres y no las ocupadas (las 15:00 aparecen libres tras reprogramar a Fabián). Pide nombre, celular y la casilla LOPDP. Con el celular 0981000108 y el nombre "Rosa Cambiada", sin correo, usó el contacto existente "Rosa Existente" sin cambiarle el nombre; la visita quedó en la agenda y la oportunidad nueva en Visita programada (canal WhatsApp); el historial dice "Laura Ríos registró la visita coordinada por WhatsApp para el 25-nov a las 15:00. El cliente no dio correo: el asesor le avisa por WhatsApp." Con un celular nuevo (0981000120), correo y la casilla de confirmación, la consola mostró "Tu visita queda programada" con el enlace P-08. Captura: `evidencias\Lote5\V-102.png`. | **Aprobado** |

### V-103 · HU-23 — Reprogramar sin solapes y con aviso

**Resultado esperado:** ¿"Reprogramar" en una visita futura muestra solo franjas libres del mismo asesor (sin la hora actual ni horas ocupadas); al elegir otra la visita se mueve, la hora anterior queda libre, el enlace P-08 del cliente sigue sirviendo con la hora nueva y la consola muestra el aviso al cliente (si dio correo); sin correo, el historial dice que el asesor le avisa por WhatsApp?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (navegador Opera GX; worktree `Urbanex-lote5`, SQLite, datos R9 de la guía del 23-nov) | 2026-11-25, ~13:10 | En I-08, "Reprogramar" en la visita de Fabián (15:00) solo ofreció franjas libres del asesor A, sin la hora actual ni las 16:00 ocupada. Elegí las 17:00: la visita se movió, la consola mostró "Tu visita fue reprogramada" (de las 15:00 a las 17:00, hora de Ecuador) con el enlace, y el P-08 abierto sin sesión muestra la hora nueva, el asesor, estado Programada y "Cancelar visita" hasta las 16:00. El caso sin correo (aviso por WhatsApp) se comprobó en V-102 con Rosa. Captura: `evidencias\Lote5\V-103.png`. | **Aprobado** |

### Observaciones e ideas de la Ronda 9 (Pablo, 2026-11-25)

> Son ideas y observaciones de Pablo durante la Ronda 9, **no** hallazgos DT: no tienen ID ni cambian el resultado de ninguna V.

1. **Lentitud de 2-3 s** al iniciar sesión, abrir I-06A y guardar una nota. Revisar en un fix aparte (posible caché).
2. En el formulario de **visita coordinada** y en el de **reprogramar**, mostrar las franjas como un calendario o agenda del asesor (tipo Teams) en vez de una lista pequeña.
3. Al elegir la propiedad en ese formulario, mostrar una **vista previa** con fotos en carrusel, características y precio.
4. En **P-08**, mostrar la hora en una línea de tiempo y añadir un pie de página (contacto, cómo trabajamos).
5. En **P-08 sin sesión**, revisar que el navbar no muestre "Panel del agente" sino "Iniciar sesión" (pendiente de comprobar en incógnito).
6. En el **correo de cancelación por el asesor**, añadir el enlace a la ficha para reagendar.
7. El **historial muestra códigos internos** (RF04, HU31) al usuario.
8. Los **asuntos con tildes salen codificados** en la consola (normal en modo `console`; no es fallo).

### Ronda 10 — Lote 7: HU-35 (abono de reserva), HU-36 (documentos de la transacción), DT-158 y DT-163, más la repetición de V-91 a V-93 (rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7`)

> **Estado (2026-12-02, cierre): Ronda 10 completa, las 9 Aprobado por Pablo** (V-108 con una observación en (c), sin ID). V-107 Aprobado al repetir la descarga de la versión 1 tras `51db8d2` (~18:35; fila nueva, la fila Fallido del 1-dic se conserva); V-108 (18:59) y V-109 (19:02) Aprobado. DT-158 (V-106) y DT-163 (V-109) validados. HU-35 y HU-36 siguen en **Pruebas** hasta la auditoría §11 y el merge del PR #29. **Nota de contexto (según Pablo, 2026-12-02):** en la reunión del 2-dic con el profe Eddy, Pablo registró en vivo un abono para Elena (#5); Elena no se usa en la ronda.
>
> **Estado (2026-12-01, parcial): 7 de 9 hechas por Pablo.** V-104, V-105, V-106, V-110, V-111 y V-112 **Aprobado**; V-107 **Fallido** (rechazada por Pablo, parcial: la versión 1 reemplazada no se descargaba, 404 "No Document matches the given query"); corregido en `51db8d2` (2026-12-02), hay que repetir la descarga de la versión 1. V-108 y V-109 **Pendiente** (Pablo las hace el 2-dic, junto con la repetición de V-107). Entorno de Pablo: worktree `Urbanex-lote7`, SQLite; evidencias en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). Observaciones de la ronda: DT-169 (interfaz), notas en DT-167 y DT-168. HU-35 y HU-36 siguen en **Pruebas**.
>
> **Estado (2026-11-28): las 9 pruebas Pendiente.** Redactadas por Claude Code; las llena solo Pablo (quién, fecha, hora, qué vio y ruta de la captura en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`, fuera del repo). Una por criterio (DS-35). Fechas previstas: lunes 30-nov o martes 1-dic.
>
> **Preparación** (worktree `C:\Users\Pablo\Desktop\Urbanex-lote7`; `backend/.env` con `DB_ENGINE=sqlite` y sin `EMAIL_PROVIDER`, que vale `console`; nunca Supabase ni Resend). La base del worktree ya tiene `migrate` (incluidas `opportunities.0004` y `documents.0003`) y los datos de `setup_demo_data`, `setup_catalog_demo --agent-id 2`, `setup_comparables_demo` y `setup_reservation_demo --agent-id 2` (2026-11-28). Arranque: en `backend/`, `pipenv run python manage.py runserver` (los correos salen en esta consola); en `frontend/`, `npm run dev`.
>
> **Usuarios** (contraseña: la de `DEMO_PASSWORD` de tu `.env`; no se escribe aquí): admin `admin.demo@urbanex.test` (id 1) y asesor A `asesor.demo@urbanex.test` (id 2). Para V-108 y V-109 hace falta un **asesor B**: créalo como admin en A-01 (`/dashboard/users`), actívalo con el enlace que sale en la consola del backend y luego corre `pipenv run python manage.py setup_reservation_demo --agent-id 2 --other-agent-id <id del asesor B>` (crea solo el escenario F; lo demás ya existe).
>
> **Datos** (todos del asesor A salvo F; contactos ficticios; los ids son los de la base del worktree al 2026-11-28):
>
> | Oportunidad | Contacto | Inmueble | Estado inicial | Para |
> |---|---|---|---|---|
> | #1 | Demo Reserva Ana | #40 Casa para reservar | En negociación | V-104, V-106, V-107 |
> | #2 | Demo Reserva Bruno | #40 | Visita programada (visita en 7 días) | V-105 (congelada, visita se mantiene) |
> | #3 | Demo Reserva Carla | #40 | En negociación | V-105 (segunda reserva bloqueada) |
> | #4 | Demo Flujo Diego | #41 Departamento flujo completo | En negociación | V-108, V-112 |
> | #5 | Demo Secuencia Elena | #42 Casa repetir V-91 a V-93 | Contacto inicial (visita de ayer a las 09:00, Programada) | V-110, V-111 |
> | #6 (tras crear el asesor B) | Demo Aviso Fabián | #43 Local aviso al asesor de la visita | Visita programada, asignada al asesor B; la visita la atiende el asesor A | V-109 |
>
> Orden sugerido: V-110 → V-111 → V-104 → V-105 → V-106 → V-107 → V-112 → V-108 → V-109. Los inmuebles #40 a #43 cuestan $180.000 (precio público).

### V-104 · HU-35 — El abono cambia el inmueble a Reservado (criterio 1)

**Pasos:** como asesor A, abre I-06A de **#1 (Ana)**. En "Siguiente paso: Reservada (registro del abono)" prueba primero monto `0` y una fecha de mañana (el formulario debe marcar los errores y no abrir la confirmación). Luego: monto `5000`, fecha de hoy, método Transferencia, referencia `TRX-001` → "Registrar abono y reservar" → confirma en el modal.

**Resultado esperado:** ¿La oportunidad queda en "Reservada" (la barra de 6 etapas marca Reservada como actual), aparece el recuadro "Abono de reserva" con $5.000,00, la fecha, Transferencia, TRX-001, tu nombre y la hora, sin botones para editarlo? ¿El historial muestra "En negociación → Reservada" con el texto del abono? ¿En `/dashboard` (lista de propiedades) el inmueble #40 aparece como "Reservado" y en el catálogo público su tarjeta muestra "Reservado"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 22:32 | Con monto 0, fecha de mañana y sin método, el formulario marcó los tres errores y no abrió la confirmación. Con 5000, 1-dic, Transferencia y TRX-001: modal explicativo; Ana quedó Reservada (barra en la etapa 4), recuadro del abono sin edición, registrado por asesor.demo 22:32. Historial En negociación → Reservada con el texto del abono, usuario y hora. Inmueble #40 "Reservado" en el panel y en la tarjeta del catálogo público; su ficha pública no muestra los formularios de agendar ni de interés. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

### V-105 · HU-35 — Bloquea nuevas reservas y el contacto directo desde el portal (criterio 2)

**Pasos:** después de V-104, abre I-06A de **#3 (Carla)** y de **#2 (Bruno)**. Luego, sin sesión, abre en el navegador `http://localhost:8000/api/visits/properties/40/free-slots/`.

**Resultado esperado:** ¿Carla muestra el aviso amarillo "Congelada…" y en lugar del formulario del abono dice que el inmueble está reservado por otra oportunidad (no hay forma de registrar un segundo abono)? ¿Bruno también aparece congelado, sin botón de avance habilitado, y su visita sigue "Programada" en la lista de visitas? ¿La dirección de franjas libres responde con `"code": "property_reserved"` (409) en vez de mostrar horas? (La ficha pública `/properties/40` es de Sebas y todavía no lee ese código, DT-167: anota lo que veas, pero no cuenta para este resultado.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 22:48 | Carla (#3, En negociación) y Bruno (#2, Visita programada) con el aviso "Congelada"; el siguiente paso dice que el inmueble está reservado por otra oportunidad, sin formulario de abono y con el avance deshabilitado. La visita de Bruno del 8-dic 10:00 sigue Programada. Sin sesión, `GET /api/visits/properties/40/free-slots/` responde HTTP 409 con `code` `property_reserved`. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

### V-106 · DT-158 — Perdida bloqueada con la reserva; la congelada sí se marca

**Pasos:** en I-06A de **#1 (Ana, Reservada)** busca "Marcar como perdida". Luego, en **#3 (Carla, congelada)**, registra una nota y márcala como perdida con el motivo "Eligió otra propiedad".

**Resultado esperado:** ¿En Ana no aparece el botón y se lee "La oportunidad está en "Reservada": requiere la reversión de la reserva por el admin (HU-42)."? ¿Carla acepta la nota y queda "Perdida" con su motivo? ¿El inmueble #40 sigue Reservado?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 22:55 | Ana (Reservada) no muestra "Marcar como perdida"; en su lugar dice que requiere la reversión de la reserva por el admin. Carla (congelada) aceptó una nota (asesor.demo, 22:54) y quedó Perdida con el motivo "Eligió otra propiedad"; sus botones de avance siguen deshabilitados y el botón de Perdida sí estaba. El inmueble #40 sigue Reservado. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

### V-107 · HU-36 — Los documentos se versionan, no se eliminan, y la vigente es la más reciente

**Pasos:** en I-06A de **#1 (Ana, Reservada)**, sección "Documentos de la transacción". Abre la lista "Tipo" (no debe estar "Contrato de corretaje"; sí "Comprobante de abono"). Sube un PDF como **Escrituras** (emisión hoy, vigencia dentro de un año). Vuelve a subir otro PDF como **Escrituras**. Intenta subir un `.docx` o un archivo de más de 20 MB. Descarga la versión vigente y la anterior. Opcional: sube el comprobante como "Comprobante de abono".

**Resultado esperado:** ¿Escrituras muestra "Vigente: versión 2 · Pendiente" y "Versiones anteriores (1)" con la versión 1 "(reemplazada)"; nada se borra y las dos se descargan con su archivo? ¿El archivo no permitido muestra el error y no se guarda? ¿La línea de tiempo suma "Documento de la transacción" para cada carga? ¿No hay botones de aprobar o rechazar (HU-37)?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 23:08 | La lista Tipo no tiene "Contrato de corretaje" y sí "Comprobante de abono". Subí Escrituras (emisión 1-dic, vigencia 31-dic) y luego otra Escrituras: "Vigente: versión 2", y en "Versiones anteriores (1)" la versión 1 "(reemplazada)"; nada se borró. El .doc fue rechazado y no se guardó. La versión 2 se descarga bien, pero al descargar la **versión 1 (reemplazada)** aparece "No Document matches the given query" y no descarga. No probé un archivo de más de 20 MB. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Fallido** (rechazada por Pablo, parcial) |
| Pablo (worktree `Urbanex-lote7`, SQLite; repetición de la descarga tras `51db8d2`) | 2026-12-02, ~18:35 | Recargué I-06A de Ana (#1) con Ctrl+F5; en Escrituras → Versiones anteriores descargué la versión 1 (reemplazada) y se descargó el archivo, sin el error "No Document matches". Con esto V-107 queda Aprobada (la corrección es `51db8d2`). Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

> **(2026-12-02, nota añadida, Claude Code)** Corregido en `51db8d2`, repetir la descarga de la versión 1. Causa: `DocumentViewSet.get_queryset()` (`backend/apps/documents/views.py`) dejaba solo la versión vigente también en el detalle y en la descarga; ahora ese filtro aplica solo al listado. La privacidad no cambia: la versión anterior la descargan solo el asesor de la oportunidad y el admin; un ajeno sigue con 404 (pruebas `test_replaced_version_is_downloadable_by_deal_agent_and_admin_only` y, para el expediente de HU-03, `test_replaced_version_is_downloadable_by_owner_and_admin_only`). Al repetir, agrega una fila nueva (esta se conserva).

### V-108 · HU-36 — Privacidad y estado de carga

**Pasos:** (a) en I-06A de **#4 (Diego, En negociación)** comprueba que no aparece la sección de documentos. (b) Como **admin**, abre I-06A de **#1** y descarga un documento. (c) Como **asesor B**, abre `/dashboard/opportunities/1`.

**Resultado esperado:** ¿(a) Diego no tiene la sección (se carga desde Reservada)? ¿(b) el admin ve los documentos de Ana y los descarga? ¿(c) el asesor B ve "Oportunidad no encontrada", sin ningún dato de Ana ni de sus documentos?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-02, 18:59 | (a) Diego (#4) ya no servía porque pasó a Pendiente de cierre en V-112; usé Bruno (#2, Visita programada, congelado) como asesor A: no aparece la sección de documentos de la transacción. (b) Como admin abrí Ana (#1) y descargué el comprobante de abono: se descargó. (c) Como asesor B abrí `/dashboard/opportunities/1`: no vi ningún dato de Ana ni de sus documentos, pero **no** apareció "Oportunidad no encontrada": la página cargó, pasó por `/login` y terminó en `/dashboard` ("Mis propiedades", sin propiedades). El backend sí respondió bien. Consola del backend: `Not Found: /api/opportunities/1/` · `"GET /api/opportunities/1/ HTTP/1.1" 404 52` · `"OPTIONS /api/auth/properties/mine/ HTTP/1.1" 200 0` · `"GET /api/auth/properties/mine/ HTTP/1.1" 200 2` (18:59:26). Consola del frontend: `GET /dashboard/opportunities/1 200` · `GET /login 200` · `GET /dashboard 200`. **Observación (c):** registrada sin ID (ver la nota de abajo). Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** (con observación en (c)) |

> **(2026-12-02, nota añadida, Claude Code) Observación de V-108 (c), sin ID** (el rango DT de Pablo está agotado en DT-169; se asigna cuando se acuerde el nuevo rango con Sebas). La privacidad se cumple (el backend respondió 404 y la pantalla no mostró datos), pero en lugar de "Oportunidad no encontrada" la navegación terminó en `/dashboard`. Causa probable (**Potencial**, sin reproducir): no es I-06A ni `authFetch`/DT-165 (fue un 404, no un 401, y no hubo renovación de token); sería la redirección de `frontend/components/SiteNav.tsx:54-58` (compartido), que lee la sesión antes de tenerla en la primera carga. Detalle, prueba para confirmarla y riesgo en Deuda §3. No bloquea el merge (decisión de Pablo, 2026-12-02); se corrige en otra rama coordinada con Sebas.

### V-109 · DT-163 — Aviso al asesor de la visita al marcar Perdida

**Pasos:** con el escenario F creado (ver Preparación), entra como **asesor B**, abre I-06A de **#6 (Fabián)** y márcala como perdida (motivo "Desistió"). Mira la consola del backend. Luego entra como asesor A y abre la agenda (`/dashboard/agenda`).

**Resultado esperado:** ¿La consola muestra **un** correo "Urbanex: se canceló una visita de tu agenda" dirigido a `asesor.demo@urbanex.test`, con la propiedad, la hora, el cliente, el asesor de la oportunidad y "Marcada por" el asesor B, y **ningún** correo para el asesor B? ¿En la agenda del asesor A esa visita aparece "Cancelada"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-02, 19:02 | Como asesor B marqué a Fabián (#6) como Perdida con el motivo "Desistió". En la consola salió **un** correo "Urbanex: se canceló una visita de tu agenda" para `asesor.demo@urbanex.test` (propiedad, hora de Ecuador, cliente Fabián, asesor de la oportunidad asesor B, marcada por asesor B) y **ninguno** para el asesor B. Como asesor A, en la agenda (filtro Todas/Canceladas) la visita del miércoles 9-dic aparece Cancelada. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

### V-110 · HU-29 (repetición de V-91, DS-53) — Barra de 6 etapas y avance de un paso

**Pasos:** como asesor A, abre I-06A de **#5 (Elena, Contacto inicial)** → "Avanzar a Visita programada" → confirma.

**Resultado esperado:** ¿La barra tiene 6 etapas (Contacto inicial, Visita programada, En negociación, Reservada, Evaluación documental, Pendiente de cierre); el avance pide confirmación y al aceptar el historial muestra el cambio con tu usuario, fecha y hora? ¿No hay forma de volver atrás?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 21:51 | Barra con 6 etapas. "Avanzar a Visita programada" pidió confirmación; historial Contacto inicial → Visita programada con asesor.demo, fecha y hora. Sin forma de retroceder; el siguiente paso pide una visita realizada con enlace a la agenda. Nota: después marqué a Elena como Perdida por error y reinicié la base del worktree (`db.sqlite3` renombrada a `db_respaldo_v110.sqlite3`, `migrate` y los comandos de datos de prueba) antes de V-111. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

### V-111 · HU-29 (repetición de V-92, DS-53) — Avance bloqueado si falta la visita; a Reservada solo con el abono

**Pasos:** en **#5 (Elena, Visita programada)** mira "Avanzar a En negociación". Ve a la agenda y registra el resultado **Realizada** de la visita de ayer a las 09:00. Vuelve a I-06A y avanza a En negociación.

**Resultado esperado:** ¿Antes del resultado el botón está deshabilitado con el mensaje de que falta una visita realizada y el enlace a la agenda? ¿Después avanza a En negociación y el siguiente paso ya no es un botón de avance sino el formulario del abono ("Siguiente paso: Reservada (registro del abono)")? (No hace falta registrar el abono aquí.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 22:20 | Avance a En negociación bloqueado con aviso de visita realizada y enlace a la agenda. Registré la visita del 30-nov 09:00 como Realizada; Elena avanzó a En negociación y el siguiente paso pasó a ser el formulario del abono. Historial con asesor.demo, fecha y hora. No registré el abono. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |

### V-112 · HU-29 (repetición de V-93, DS-53) — Reservada → Evaluación documental → Pendiente de cierre con precio final

**Pasos:** en **#4 (Diego, En negociación)** registra un abono (por ejemplo `3000`, hoy, Efectivo, sin referencia). Luego "Avanzar a Evaluación documental" → confirma. En "Precio final acordado (USD)" prueba `0` y `abc`, y luego `142500` → confirma.

**Resultado esperado:** ¿Tras el abono queda Reservada (sin referencia se muestra "—")? ¿Avanza a Evaluación documental sin pedir documentos? ¿Con 0 o "abc" el botón sigue deshabilitado; con 142500 el modal muestra el precio y queda en "Pendiente de cierre" con "Precio final acordado: $142.500,00", sin botón de avance y con el aviso de que el cierre lo confirma el administrador? ¿La nota dice que la comprobación de documentos críticos llega con HU-37? ¿El precio público del inmueble #41 sigue en $180.000?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote7`, SQLite) | 2026-12-01, 23:25 | Abono de 3000, efectivo, sin referencia (se muestra "—"); Diego quedó Reservada. Avanzó a Evaluación documental sin pedir documentos. Con 0 y "abc" el botón siguió deshabilitado; con 142500 el modal mostró el precio y quedó Pendiente de cierre con "Precio final acordado: $142.500,00", sin botón de avance y con el aviso de que el cierre lo confirma el administrador. La sección de documentos dice que la aprobación del administrador llega con HU-37. El precio público del #41 sigue en $180.000, con la etiqueta Reservado y sin formularios en la ficha. Evidencia en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (fuera del repo). | **Aprobado** |


### Ronda 11 — Lote 8: HU-40 (confirmar cierre), HU-41 (acuerdo de comisión), HU-42 (revertir reserva caída) y HU-43 (reabrir cierre) (rama `feat/URB-43-46-HU-40-43-cierre-lote8`)

> **Estado (2026-12-11): Completa: 10 de 10 Aprobado (con observaciones en V-113, V-114, V-115, V-117, V-119, V-121 y V-122).** V-117 a V-122 los hizo Pablo el 2026-12-11 (de ~14:30 a ~18:10; horas aproximadas, según sus notas). Observaciones nuevas registradas como **DT-178** a **DT-187** (sin corregir; ninguna bloquea el PR #31) y evidencia en **DT-164** (paso a Pendiente de cierre sin documentos; lista de los 5 documentos obligatorios de Marco, 2026-12-10, según Pablo). HU-40 a HU-43 siguen en **Pruebas** hasta la auditoría §11 y el merge. **Arriendo: No verificado** hasta el PR #30 (DS-54 punto 1). Video o GIF del flujo completo (Nivel 2): pendiente.
>
> **Evidencias (2026-12-13, auditoría §11):** la carpeta `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` no tiene capturas de V-113 a V-122 (ningún archivo del 2026-12-07 en adelante; Pablo no las tomó). Es Nivel 1: cada prueba queda con la validación de Pablo registrada con fecha y hora. El video o GIF de V-122 sigue para el Nivel 2.
>
> **Datos ya usados (2026-12-11):** Julia (#9) y Marta (#12) quedaron Perdida, Luis (#11) volvió a Pendiente de cierre con un precio de prueba de 15.000, Iván (#8) quedó en Cierre, y la oportunidad #13 (Chuchito) y el inmueble #49 son los de V-122. Para repetir pruebas hay que correr `setup_closing_demo`. **Ojo:** sobre esta misma base el comando no las recrea, porque omite las oportunidades que ya existen para el mismo contacto e inmueble (`setup_closing_demo.py:119-124`) y reutiliza los inmuebles por título (`:177`). Hay que correrlo sobre una base nueva o recreada.
>
> **Estado (2026-12-08, parcial): 4 de 10 Aprobado por Pablo.** V-113, V-114 y V-115 Aprobado con observación; V-116 Aprobado (22:05 a 22:52). Quedan **V-117 a V-122** Pendiente. Observaciones: DT-177 (precio final acordado tras el cierre, V-114, sin corregir); el paso de la guía para ver el inmueble se corrigió en V-115, V-119 y V-120 (el admin no ve esos inmuebles en `/dashboard`); en V-113, orden de la cola y color del aviso solo como nota. Ninguna HU cambia de estado: siguen en **Pruebas**.
>
> **Estado (2026-12-07): las 10 pruebas Pendiente.** Las redactó Claude Code y solo Pablo las llena: quién, fecha, hora, qué vio y la ruta de la captura en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`, fuera del repo. Hay una por criterio (DS-35) y una prueba de punta a punta (V-122). Reglas: DS-54. **Arriendo: No verificado** hasta que el PR #30 de Sebas entre a `develop`, porque hoy todo inmueble se trata como venta (DS-54 punto 1).
>
> **Preparación** (worktree `C:\Users\Pablo\Desktop\Urbanex-lote8`):
> - `backend/.env` con `DB_ENGINE=sqlite` y correo `console`. Nunca Supabase ni Resend.
> - La base del worktree ya tiene `migrate`, incluida `opportunities.0005`.
> - Ya tiene los datos de `setup_demo_data`, `setup_catalog_demo --agent-id 2`, `setup_reservation_demo --agent-id 2` y `setup_closing_demo --agent-id 2 --admin-id 1`.
> - Para empezar de cero, vuelve a correr `pipenv run python manage.py setup_closing_demo --agent-id 2 --admin-id 1`. Es idempotente: crea oportunidades nuevas solo si faltan, así que los ids pueden cambiar; el comando los imprime.
> - Los correos (devolución, reapertura y aviso de visitas) se ven en la consola del backend.
>
> **Usuarios** (contraseña: la de `DEMO_PASSWORD` de tu `.env`; no se escribe aquí):
> - admin `admin.demo@urbanex.test` (id 1);
> - asesor `asesor.demo@urbanex.test` (id 2), que lleva todas las oportunidades;
> - captador `asesor.captador.demo@urbanex.test` (id 3), que lo crea el comando y es el captador del inmueble #45.
>
> **Datos** (contactos ficticios; ids de la base del worktree al 2026-12-07):
>
> | Oportunidad | Contacto | Inmueble | Estado inicial | Para |
> |---|---|---|---|---|
> | #6 | Demo Cierre Gabriela | #44 Casa cierre directo | Pendiente de cierre, $182.000 | V-114, V-115 |
> | #7 | Demo Congelada Hugo | #44 | En negociación (congelada) | V-115 |
> | #8 | Demo Comisión Iván | #45 Departamento co-intermediación (captador id 3) | Pendiente de cierre, $140.000 | V-113, V-116, V-117 |
> | #9 | Demo Reversión Julia | #46 Casa reserva para revertir | Reservada (abono de $5.000) | V-119 |
> | #10 | Demo Congelada Karen | #46 | En negociación (congelada) | V-119 |
> | #11 | Demo Devolución Luis | #47 Local para devolver | Pendiente de cierre, $95.000 | V-118 |
> | #12 | Demo Reapertura Marta | #48 Casa cerrada para reabrir | Cierre (inmueble Vendido), $255.000 | V-120, V-121 |
>
> **Orden sugerido:** V-113 → V-114 → V-115 → V-116 → V-117 → V-118 → V-119 → V-120 → V-121 → V-122.

### V-113 · HU-40 a HU-43 — Solo el administrador ve y usa la cola y el panel de cierre (dos capas)

**Pasos:**
1. Como **asesor** abre `/dashboard/opportunities` y luego I-06A de **#8 (Iván)**.
2. Cierra sesión. Como **admin** abre `/dashboard/opportunities` y pulsa "Cola de cierre".
3. Luego pulsa "Ver todas". 
4. La segunda capa (el servidor responde 403 si un asesor llama a las acciones) la cubre la prueba automática `ClosingPermissionTests` de `apps/opportunities/tests.py`. Basta su salida (Estándares §4).

**Resultado esperado:**
- ¿El asesor **no** ve el botón "Cola de cierre" ni el recuadro "Cierre (administrador)" en #8, solo el estado "Pendiente de cierre"?
- ¿El admin ve "Cola de cierre", y al pulsarlo la lista muestra solo oportunidades en "Pendiente de cierre" o "Pendiente de comisión" (#6, #8 y #11), la que más tiempo lleva primero, con el aviso azul?
- ¿"Ver todas" vuelve a la lista completa?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-08, 22:05 | Como asesor no aparecen "Cola de cierre" ni el recuadro de cierre en Iván (#8). Como admin aparece "Cola de cierre", con el aviso de la cola, y la lista muestra solo #6 Gabriela, #8 Iván y #11 Luis; "Ver todas" vuelve a la lista completa. La capa 403 la cubre la prueba automática (`ClosingPermissionTests`). **Nota (sin ID, decisión de Pablo):** el orden por antigüedad no se pudo comprobar (las tres se crearon el 2026-12-07 a las 16:42 y salen por id), y el aviso de la cola se ve morado, no azul como decía la guía. **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observación) |

### V-114 · HU-40 — Confirmar el cierre: precio final y motivo si se corrige

**Pasos:**
1. Como **admin** abre I-06A de **#6 (Gabriela)**. En el recuadro "Cierre (administrador)", "Precio final confirmado (USD)" viene con `182000`.
2. Escribe `0` y luego `abc`, y pulsa "Confirmar el cierre" las dos veces.
3. Cambia el precio a `180000`, deja vacío el motivo y pulsa "Confirmar el cierre".
4. Escribe el motivo `Descuento acordado por reparaciones` → "Confirmar el cierre" → confirma en el modal.

**Resultado esperado:**
- ¿Con `0` y `abc` aparece "Indica el precio final (mayor que 0, hasta 2 decimales)." y no se abre el modal?
- ¿Con 180000 aparece el campo del motivo, y sin motivo sale "El precio cambió: indica el motivo de la corrección."?
- Con el motivo: ¿el modal explica el cierre, y al confirmar la oportunidad queda en "Cierre"?
- ¿El recuadro muestra el precio del asesor ($182.000), el precio confirmado ($180.000), el motivo de la corrección y "Cerrada el" con fecha y hora?
- ¿Al ser el mismo asesor captador, **no** pasa por "Pendiente de comisión"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-08, 22:29 | En Gabriela (#6), con 0 y con "abc" sale el aviso de precio y no abre el modal; con 180000 pide motivo y sin motivo no deja confirmar; con "Descuento acordado por reparaciones" confirma el cierre: aviso verde, barra en gris, cerrada el 8-dic 22:29, abono conservado, recuadro con precio del asesor 182.000, confirmado 180.000, motivo, co-intermediación "no" y botón "Reabrir cierre"; historial "Pendiente de cierre → Cierre", cierre directo. El asesor la ve cerrada. **Observación:** después del cierre, "Precio final acordado" sigue mostrando 182.000 (el del asesor) y no el confirmado (180.000): **DT-177**. **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observación) |
 
### V-115 · HU-40 — Efecto del cierre: inmueble Vendido y las demás oportunidades cerradas con motivo

**Pasos:** después de V-114:
1. Como **asesor**, abre `/dashboard` ("Mis propiedades") y busca el inmueble **#44**. El admin no lo ve en su lista. *(Paso corregido el 2026-12-08, observación de Pablo en V-115.)*
2. Abre I-06A de **#7 (Hugo)**.

**Resultado esperado:**
- ¿El inmueble #44 aparece "Vendido"?
- ¿Hugo quedó "Perdida", con el motivo "Cerrada automáticamente: el inmueble se vendió por otra oportunidad…", sin aviso de congelada y sin botones de avance?
- ¿El historial de Gabriela muestra el paso a Cierre con el precio?
- (Si Hugo tenía visitas programadas, quedan Canceladas.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-08, 22:45 | El inmueble #44 aparece Vendido (visto desde el panel del asesor). Hugo (#7, congelada) quedó Perdida con el motivo automático y sin botones de avance. El historial de Gabriela muestra el cierre con el precio y el motivo. Visitas: Hugo solo tenía una visita Realizada y ninguna Programada, así que la cancelación no aplica con estos datos. **Observación:** el paso 1 de la guía ("lista de propiedades del admin") no correspondía, porque el admin no ve el inmueble en su lista; paso corregido el 2026-12-08. **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observación) |

### V-116 · HU-41 — Co-intermediación: pasa a Pendiente de comisión

**Pasos:** como **admin** abre I-06A de **#8 (Iván)** y confirma el cierre con `140000`, sin cambiarlo → confirma en el modal.

**Resultado esperado:**
- ¿Antes de confirmar, el recuadro muestra "Captador del inmueble: asesor.captador.demo…", "Asesor de la oportunidad: asesor.demo…" y "Co-intermediación: Sí (requiere acuerdo de comisión)"?
- ¿El modal avisa que pasará a "Pendiente de comisión"?
- ¿Tras confirmar, la oportunidad queda en "Pendiente de comisión" con el formulario "Acuerdo de comisión por co-intermediación"?
- ¿El inmueble #45 sigue **Reservado**, no Vendido?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-08, 22:52 | En Iván (#8), el recuadro muestra captador asesor.captador.demo, asesor asesor.demo y "Co-intermediación: sí". Confirmé 140.000 y el modal avisó del paso a Pendiente de comisión; quedó en ese estado, con el formulario del acuerdo; historial "Pendiente de cierre → Pendiente de comisión". El inmueble #45 sigue Reservado (letrero "Reservada", ficha sin botones de contacto ni visita). El texto de Perdida bloqueada sale sin código de HU. **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** |

### V-117 · HU-41 — Registrar el acuerdo de comisión (inmutable) y cerrar

**Pasos:**
1. En **#8 (Iván)**, en "Comisión total (% del precio confirmado)" prueba `0`, `101` y `abc`. En "Parte del captador (% de la comisión)" prueba `150`.
2. Luego escribe comisión `3`, parte del captador `50` y la nota `Acuerdo verbal del 7-dic`.
3. Revisa la vista previa → "Registrar el acuerdo y cerrar" → confirma en el modal.

**Resultado esperado:**
- ¿Con los valores inválidos salen los errores "Mayor que 0 y como máximo 100, hasta 2 decimales." y "Entre 0 y 100, hasta 2 decimales.", sin abrir el modal?
- ¿Con 3 % y 50 % la vista previa muestra comisión $4.200,00, captador $2.100,00 y asesor $2.100,00?
- ¿Al confirmar, la oportunidad queda en "Cierre" y el inmueble #45 "Vendido"?
- ¿El recuadro "Acuerdo de comisión" muestra los montos, la nota, quién lo registró y "El acuerdo no se puede editar ni borrar.", sin botones de edición?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-11, ~14:30 a 14:40 (horas aproximadas, según las notas de Pablo) | Con el admin, en Iván (#8, Pendiente de comisión): en "Comisión total" probé 0, 101 y abc, y en "Parte del captador" 150; salen "Mayor que 0 y como máximo 100, hasta 2 decimales." y "Entre 0 y 100, hasta 2 decimales." y no se abre el modal. Con comisión 3, captador 50 y nota "Acuerdo verbal del 7-dic", la vista previa muestra comisión $4.200,00, captador $2.100,00 y asesor $2.100,00. Confirmé en el modal: la oportunidad quedó en Cierre (cerrada el 11-dic-2026 a las 14:35). El recuadro "Acuerdo de comisión" de I-06A muestra 3 % de $140.000 = $4.200, captador (asesor.captador.demo) 50 % = $2.100, asesor (asesor.demo) 50 % = $2.100, la nota, "registrado por admin.demo el 11-dic-2026 14:35" y "No se edita ni se borra", sin botones de edición. Como asesor.captador.demo, en "Mis propiedades", el inmueble #45 (Departamento co-intermediación de Iván, precio publicado $142.000) aparece Vendido, con asesor a cargo asesor.captador.demo ($142.000 publicado y $140.000 de precio final es correcto: N-05). **Observación:** la vista previa del acuerdo es pequeña; debería verse más grande y parecida a como la verán los asesores (**DT-178**). ~~Capturas: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`~~ **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observación) |

### V-118 · HU-40 — Devolver al asesor con motivo

**Pasos:**
1. Como **admin** abre I-06A de **#11 (Luis)** → "Devolver al asesor".
2. En el modal deja el motivo vacío y pulsa "Devolver".
3. Escribe `Falta la escritura firmada` → "Devolver".
4. Mira la consola del backend.
5. Entra como **asesor** y abre #11.

**Resultado esperado:**
- ¿Sin motivo sale "Indica el motivo." y no se guarda?
- ¿Con motivo la oportunidad vuelve a "Evaluación documental", el historial dice "Devuelta al asesor por el administrador. Motivo: Falta la escritura firmada" y el inmueble #47 sigue Reservado con el mismo abono?
- ¿En la consola del backend aparece el correo "Urbanex: el administrador te devolvió una oportunidad" para asesor.demo?
- ¿El asesor puede volver a avanzar a "Pendiente de cierre" e indicar un nuevo precio?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-11, ~16:00 a 16:10 (horas aproximadas, según las notas de Pablo) | Con el admin, en Luis (#11), "Devolver al asesor": sin motivo sale "Indica el motivo." y no se guarda. Con "Falta la escritura firmada" la oportunidad vuelve a Evaluación documental y el historial dice "Devuelta al asesor por el administrador. Motivo: Falta la escritura firmada" (Pendiente de cierre → Evaluación documental). En la consola del backend aparece el correo para asesor.demo@urbanex.test ("el administrador revisó la oportunidad y te la devolvió… volvió a Evaluación documental"), con #11, el inmueble "Demo L8 local para devolver", el motivo y "Completa lo que falta y vuelve a pasar a Pendiente de cierre con el precio final acordado". Las tildes se ven mal en la consola de Git Bash (codificación de la terminal, no es una falla). Como asesor, el inmueble #47 sigue Reservado con el mismo abono. Como asesor volví a avanzar #11 a Pendiente de cierre con un precio nuevo (15.000, solo de prueba): el historial lo registra el 11-dic a las 16:09 y la barra de etapas se actualiza. ~~Capturas: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`~~ **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** |

### V-119 · HU-42 — Revertir una reserva caída: Perdida, inmueble Disponible y se descongelan las demás

**Pasos:**
1. Como **admin** abre I-06A de **#9 (Julia)** → "Revertir la reserva".
2. Prueba sin motivo; luego escribe `El cliente desistió de la compra` → "Revertir reserva".
3. Abre I-06A de **#10 (Karen)**. Luego, como **asesor**, busca el inmueble #46 en `/dashboard` ("Mis propiedades"). *(Corregido el 2026-12-08, como en V-115.)*

**Resultado esperado:**
- ¿Sin motivo sale "Indica el motivo."?
- ¿Con motivo Julia queda "Perdida" con "Reserva revertida. Motivo: El cliente desistió de la compra"?
- ¿El recuadro del abono ya no aparece? El abono no se borra: queda guardado como no vigente, y eso lo cubre la prueba automática `RevertReservationApiTests`.
- ¿El inmueble #46 aparece "Disponible"?
- ¿Karen ya **no** muestra el aviso de congelada y puede retomar su negociación?
- (El aviso a la Lista de interesados no se envía todavía: queda listo para HU-14.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-11, ~16:10 a 16:16 (horas aproximadas, según las notas de Pablo) | Con el admin, en Julia (#9, Reservada), "Revertir reserva": sale el modal con la advertencia. Sin motivo sale "Indica el motivo.". Con "El cliente desistió de la compra" queda Perdida; el aviso dice "Oportunidad perdida definitiva. Motivo: Reserva revertida. Motivo: El cliente desistió de la compra"; el recuadro del abono ya no aparece; historial Negociación → Reservada → Perdida. Como asesor, el inmueble #46 ("Casa reserva para revertir") aparece Disponible. Karen (#10) ya no está congelada: está En negociación y permite registrar el abono y reservar. Aparece el texto de que el aviso a la Lista de interesados todavía no se envía (queda listo para HU-14). **Observaciones:** (1) la oportunidad de Julia se ve con datos incompletos (por ejemplo, sin precio). El precio final vacío es **correcto según DS-53** (solo se pide al pasar a Pendiente de cierre; `setup_closing_demo.py:69` la crea Reservada sin precio) y **no es un error de los datos de demo**; lo que falta es un precio de referencia en I-06A (**DT-180**). (2) El aviso repite "Motivo" dos veces (**DT-179**). ~~Capturas: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`~~ **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observación) |

### V-120 · HU-43 — Reabrir un cierre con motivo: vuelve a Reservada sin duplicar el abono

**Pasos:**
1. Como **admin** abre I-06A de **#12 (Marta, Cierre)**. Comprueba que **no** aparece "Revertir la reserva".
2. Pulsa "Reabrir el cierre". Prueba sin motivo; luego escribe `El banco negó el crédito` → "Reabrir".
3. Mira la consola del backend. Luego, como **asesor**, busca el inmueble #48 en `/dashboard` ("Mis propiedades"). *(Corregido el 2026-12-08, como en V-115.)*

**Resultado esperado:**
- ¿Sin motivo sale "Indica el motivo."?
- ¿Con motivo Marta vuelve a "Reservada", el historial conserva el paso a Cierre anterior y añade la reapertura con el motivo? ¿El recuadro del abono muestra el mismo abono del cierre, sin uno nuevo?
- ¿El inmueble #48 pasa de "Vendido" a "Reservado"?
- ¿En la consola aparece el correo "Urbanex: se reabrió el cierre de una oportunidad" para asesor.demo y ningún aviso a interesados?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-11, ~16:17 a 16:22 (horas aproximadas, según las notas de Pablo) | Con el admin, en Marta (#12, Cierre, cerrada el 7-dic 16:42, precio final $255.000, abono $5.000 por transferencia del 7-dic, referencia Demo L8): no aparece "Revertir reserva". "Reabrir cierre": sin motivo sale "Indica el motivo."; con "El banco negó el crédito" sale "Cierre reabierto": la oportunidad vuelve a Reservada y el inmueble a Reservado; el recuadro del abono muestra el mismo abono, sin uno nuevo; el historial conserva Pendiente de cierre → Cierre y añade Cierre → Reservada "Cierre reabierto por el administrador. Motivo: El banco negó el crédito". En la consola, el correo "reabrió el cierre de una oportunidad" solo para asesor.demo (oportunidad #12, inmueble "Demo L8 casa cerrada para reabrir", motivo); ningún aviso a interesados. Como asesor, el inmueble #48 pasó de Vendido a Reservado. ~~Capturas: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`~~ **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** |

### V-121 · HU-42 y HU-43 — Tras reabrir, la reversión definitiva libera el inmueble

**Pasos:** después de V-120, en **#12 (Marta, Reservada)** pulsa "Revertir la reserva", escribe `La operación se cayó definitivamente` → "Revertir reserva".

**Resultado esperado:**
- ¿Marta queda "Perdida" con el motivo y el inmueble #48 "Disponible"?
- ¿Ya no hay botones de cierre ("No hay acciones de cierre para este estado.")?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-11, ~16:22 a 16:25 (horas aproximadas, según las notas de Pablo) | Con el admin, en Marta (#12, Reservada tras V-120), "Revertir reserva" con "La operación se cayó definitivamente": queda Perdida, con "Oportunidad perdida definitiva. Motivo: Reserva revertida. Motivo: La operación se cayó definitivamente"; ya no hay acciones de cierre, ni registrar interacción ni visitas, solo el historial; la barra de etapas pasa a gris; historial Cierre → Reservada → Perdida (16:23, admin.demo). Como asesor (tras recargar), el inmueble #48 aparece Disponible. **Observación:** la misma redacción con "Motivo" repetido que en V-119 (**DT-179**). ~~Capturas: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`~~ **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observación) |

### V-122 · Punta a punta — De la captación al cierre, luego reapertura y reversión

**Pasos** (con un inmueble nuevo, como en las rondas anteriores):
1. **Captación:** como **asesor** registra un inmueble de venta con sus documentos.
2. **Publicación:** completa el avalúo y publícalo.
3. **Visita:** sin sesión, solicita una visita desde su ficha pública con un contacto ficticio. Como asesor, confírmala y márcala como realizada.
4. **Negociación:** desde I-06A avanza a "En negociación".
5. **Reserva:** registra el abono (queda Reservada y el inmueble Reservado).
6. **Evaluación documental:** sube un documento de la transacción y avanza.
7. **Pendiente de cierre:** indica el precio final.
8. **Cierre:** como **admin**, en "Cola de cierre", confirma el cierre (queda Cierre y el inmueble Vendido).
9. **Reapertura:** reabre con motivo (Reservada e inmueble Reservado).
10. **Reversión:** revierte con motivo (Perdida e inmueble Disponible).

**Resultado esperado:**
- ¿Cada paso deja el estado indicado, la barra de etapas avanza sin saltos y el historial registra cada cambio con su motivo?
- ¿Tras la reversión el inmueble vuelve a verse Disponible en el catálogo público?
- Anota el id del inmueble y de la oportunidad.
- Para la entrega (Nivel 2), aquí va el video o GIF corto del flujo (DS-35).

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (worktree `Urbanex-lote8`, SQLite) | 2026-12-11, ~16:30 a 18:10 (horas aproximadas, según las notas de Pablo) | **Inmueble #49** "Casa Demo Punta a Punta" (La Carolina, departamento de 20 m², venta, precio publicado $12.000). **Oportunidad #13**, contacto ficticio "Chuchito" (contacto #13), canal catálogo web. Ids leídos de la base del worktree, en modo solo lectura, el 2026-12-11. (1) **Captación** (asesor): registré el inmueble de venta con sus documentos. (2) **Publicación:** inicié el avalúo; el motor propuso más de 12 comparables en La Carolina y elegí 5. Resultado: valor sugerido ≈ $33.900, confianza Alta, dispersión 15,56 % (tal como lo vi en pantalla), origen motor paramétrico, θ v1. Calibré con el mismo valor y una justificación, guardé el borrador, aprobé el avalúo y publiqué. (3) **Visita:** en incógnito, la ficha pública muestra los datos y la imagen. Al principio salía "el asesor no tiene horarios libres en los próximos 14 días"; agregué una franja semanal (viernes de 9 a 18, visitas de 90 min). Pedí una visita para el viernes 18-dic a las 9:00 con el contacto ficticio "Chuchito"; en la consola llegaron los dos correos (al contacto y "nueva cita" a asesor.demo). El sistema solo permite registrar el resultado después de la hora de inicio (regla correcta), así que cambié la franja del viernes a 9-20 con visitas de 30 min, reprogramé la visita a hoy a las 18:00 y a esa hora la registré como Realizada ("Visitó el departamento, le interesó y quiere negociar el precio"). (4) **Negociación:** avancé a En negociación desde I-06A. (5) **Reserva:** abono de $6.000, fecha de hoy, depósito, referencia "JIO Carolina": quedó Reservada y el inmueble Reservado (también en la ficha pública). (6) **Evaluación documental:** avancé y subí un documento de la transacción. (7) **Pendiente de cierre:** puse por error $145.000 como precio final (publicado $12.000, avalúo $33.900) y el sistema no avisó. (8) **Cierre** (admin, cola de cierre): corregí el precio final con el motivo "El asesor se equivocó con el precio final confirmado" y confirmé: Cierre (11-dic, ~18:00) e inmueble Vendido (vista del asesor). (9) **Reapertura** (admin), motivo "No está contemplado el valor del motor de avalúos": volvió a Reservada y el inmueble a Reservado (ficha pública, asesor y admin). (10) **Reversión** (admin), motivo "El cliente perdió los fondos" (dato de prueba; texto completo en la base): Perdida e inmueble Disponible en el catálogo público, en la vista del asesor y en la del admin. **Resultado:** cada paso dejó el estado indicado, la barra avanzó sin saltos y el historial registró cada cambio con su motivo. **Observaciones:** "Mis propiedades" sin búsqueda ni filtro (**DT-181**); el valor calibrado no acepta separador de miles (**DT-182**, rama del motor); Disponibilidad difícil de entender (**DT-183**); etiquetas y mensajes de "Registrar visita coordinada" (**DT-184**); formato del celular en la solicitud pública (**DT-185**); I-06A no muestra la visita que falta para En negociación (**DT-186**); sin alerta de coherencia del precio final (**DT-187**); paso a Pendiente de cierre sin documentos (evidencia en **DT-164**). **Video o GIF para el Nivel 2: pendiente.** ~~Capturas: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`~~ **(2026-12-13, nota añadida)** Sin captura guardada (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** (con observaciones) |

### Validación del motor de avalúos — C-02 y DT-80 (V-123 a V-130, DS-55; rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80`)

> **Estado (2026-12-08): las 8 Pendiente.** Redactadas por Claude Code; las llena solo Pablo (quién, fecha, hora, qué vio y ruta de la captura en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`, fuera del repo). Una por criterio (DS-35). Pensadas para mostrárselas al tutor el 2026-12-09. **C-02 es una propuesta de Pablo** que el tutor debe confirmar.
>
> **Preparación** (ya hecha en el worktree `C:\Users\Pablo\Desktop\Urbanex-motor`; `backend/.env` con `DB_ENGINE=sqlite` y sin `EMAIL_PROVIDER`, que vale `console`; nunca Supabase ni Resend): `migrate`, `setup_demo_data`, `setup_catalog_demo` y `setup_comparables_demo` (este último crea los sujetos de 0, 1 y 2 comparables). Para arrancar: `pipenv run python manage.py runserver` en `backend\` y `npm run dev` en `frontend\`. Entra como asesor `asesor.demo@urbanex.test` (contraseña: la de `DEMO_PASSWORD` de tu `.env`). El avalúo se abre desde "Mis propiedades" (`/dashboard/properties/<id>/appraisal`).
>
> **Datos** (ids de la base del worktree al 2026-12-08; valores calculados por Claude Code con el motor, sin escribir en la base):
>
> | Propiedad | Candidatos | Para | Resultado esperado del motor |
> |---|---|---|---|
> | #45 Terreno en Pifo | 0 | V-123 | Sin cálculo: registro manual |
> | #43 Casa en Conocoto | 1 | V-124, V-128 | ≈ $169.600, confianza Media, rango $135.700 – $203.600 (±20 %) |
> | #44 Departamento en Calderón | 2 | V-125, V-127 | ≈ $94.300, confianza Media, CV 1,77 %, rango $75.400 – $113.200 (±20 %) |
> | #2 Departamento en La Carolina | 12 (5 preseleccionados) | V-126, V-127 | ≈ $136.600 (exacto $136.615,70), confianza Alta, CV 10,79 %, rango $123.000 – $150.300 (±10 %); igual que en `develop` |
> | #1 Casa en Cumbayá | 9 | V-130 | Registro manual aunque haya comparables |
>
> **Orden sugerido para el tutor (unos 10 minutos):** V-126 → V-124 → V-125 → V-127 → V-128 → V-123 → V-130 → V-129. Cada propiedad admite un solo borrador: si quieres repetir, aprueba el borrador o usa otra propiedad.
>
> **(2026-12-11) Base de demo recreada (Claude Code, a pedido de Pablo).** La base del worktree ya no estaba como al 2026-12-08: tras la demo del 2026-12-09 quedaban un avalúo **aprobado** en #2 La Carolina (`AV-20261209-5CDB85`, 23:09) y un **borrador** en #43 Conocoto, que impedía crear otro en V-124 (DT-74). Se copió `backend\db.sqlite3` a `backend\db.backup-2026-12-11.sqlite3` (respaldo local, fuera del repo; misma huella SHA-256 que el original) y se creó una base nueva con `migrate`, `setup_demo_data`, `setup_catalog_demo` y `setup_comparables_demo`, en ese orden. **Ningún id cambió:** las 45 propiedades coinciden en id, título, estado, tipo y precio, y θ v1 es igual; solo faltan los 2 avalúos del 2026-12-09 (26 en lugar de 28). Recalculado en memoria, sin escribir: #45 con 0 candidatos; #43 ≈ $169.600 (Media, $135.700 – $203.600); #44 ≈ $94.300 (Media, CV 1,77 %); #2 $136.615,70 (Alta, CV 10,79 %, 12 candidatos y 5 preseleccionados); #1 con 9 candidatos. La tabla de arriba sigue valiendo.
>
> **(2026-12-11) Dos V nuevas, V-131 y V-132 (DS-56: publicar sin avalúo aprobado), al final de la ronda.** Hazlas **después de V-128**, que **aprueba un avalúo irreversible** (y después de V-130 y V-129): publicar vuelve Disponible a la propiedad, que pasa a ser comparable para otras. Con la base recreada, "Mis propiedades" muestra la etiqueta "Sin avalúo aprobado" en #2, #4, #43, #44 y #45, y no en #1 ni #3 (las 24 del catálogo demo tienen avalúo aprobado).
>
> **(2026-12-13) Ronda: 10 de 10, completa.** V-123 a V-132 **Aprobado** por Pablo (`asesor.demo`, 2026-12-13; transcrito por Claude Code); V-131 con observación. Horas según las notas de Pablo (~18:05 a ~20:00); la base registra horas más tardías en V-126, V-128 y V-130 a V-132, anotadas en cada fila. Evidencia: V-123 a V-129 con el texto dictado por Pablo (~~sin captura guardada, Nivel 1~~ con captura: ver la nota de las 22:25); V-130 y V-131 con su captura; V-132 sin captura (Nivel 1). En la carpeta de evidencias de Pablo también hay `V-123.png` a `V-129.png` (guardadas entre las 20:20 y las 20:27), que esas filas no citan: **POR CONFIRMAR** con Pablo si se agregan. Estado de la base después de la ronda (consulta de solo lectura, horas de Ecuador): avalúo **aprobado** en #45 Pifo (18:08), #43 Conocoto (19:39), #1 Cumbayá (registro manual de V-130, 20:29, además del del seeder) y #46 Local en Calderón (registro manual, 20:54, $1.750.000); borradores abiertos en #44 Calderón (18:24) y #2 La Carolina (19:29). #1 y #46 están **Disponible**; el resto de la demo, en captación. La etiqueta "Sin avalúo aprobado" sale hoy solo en #2, #4 y #44. HU-04, HU-06, HU-08 y el cambio de HU-53 (DS-56) siguen en **Pruebas** hasta la auditoría §11 y el merge (Pablo, 2026-12-13). **(2026-12-13, 22:25, nota añadida)** V-131 **repetida** por Pablo con #47 ("[DEMO-DS56] Local Calderón 2 - sin avalúo"), sin ningún avalúo: **Aprobado**, con 4 capturas; la fila con observación (#46) queda como historial. Por pedido de Pablo, las filas de V-123 a V-129 ya citan sus capturas (`V-123.png` a `V-129.png`): queda resuelto el POR CONFIRMAR de arriba. #47 queda **Disponible** con la etiqueta "Sin avalúo aprobado". **(2026-12-13, nota añadida tras la auditoría §11)** Las capturas `V-123.png` a `V-129.png` se tomaron entre las 20:20 y las 20:27, **después** de cada validación: muestran las pantallas a esa hora (por ejemplo, `V-124.png` ya incluye la aprobación de V-128), y cada fila dice en una línea qué muestra la suya. V-132 fue hacia las **21:00–21:05**, no a las ~19:55–20:00 (ver su fila).

### V-123 · HU-04 — Sin comparables: solo el registro manual

**Pasos:** abre el avalúo de **#45 (Pifo)** → "Iniciar avalúo". Luego "Registrar avalúo manual" → confirma.

**Resultado esperado:** ¿I-11 muestra "No hay propiedades comparables del mismo tipo en la zona. Registra el avalúo manual.", la tabla dice que no hay comparables y "Calcular y crear borrador" está deshabilitado? ¿El registro manual crea el borrador y I-12 muestra "No disponible (registro manual)", confianza Baja y el motivo sin códigos?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~18:05–18:10 | En #45 Pifo, antes de iniciar, el aviso amarillo de que la propiedad no tiene avalúo. I-11: "No hay propiedades comparables del mismo tipo en la zona. Registra el avalúo manual.", tabla sin comparables y "Calcular y crear borrador" deshabilitado. "Registrar avalúo manual" creó el borrador; I-12: valor sugerido "No disponible (registro manual)", confianza Baja, origen registro manual, motivo sin códigos, precio actual de publicación $60.000. Fuera de la guía: calibró $61.000 ("No se encuentra en otras propiedades") y lo aprobó (~18:08; base: `AV-20261213-FD163B`): "Diferencia con el motor: no aplica, sin valor de motor"; aparece en el historial. Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-123.png` (archivo guardado a las 20:20). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: I-12 de #45 Pifo (`AV-20261213-FD163B`): valor sugerido "No disponible (registro manual)", confianza Bajo, origen Registro manual; el avalúo aprobado de $61.000 con "No aplica (sin valor del motor)" (6:08 p. m.) y el historial. | **Aprobado** |

### V-124 · HU-04 y HU-06 — Con 1 comparable el motor calcula con confianza media

**Pasos:** abre el avalúo de **#43 (Conocoto)** → "Iniciar avalúo". Revisa el aviso y el contador; deja marcado el único comparable → "Calcular y crear borrador" → lee el diálogo → "Calcular".

**Resultado esperado:** ¿I-11 muestra el aviso "Solo hay 1 comparable(s) del mismo tipo en la zona…" y "1 seleccionado(s) · elige de 1 a 5"? ¿El diálogo dice que calculará "un valor orientativo… con confianza media y un margen más amplio"? ¿I-12 muestra ≈ $169.600, el rango "$135.700 – $203.600 (±20 %)", la confianza **Media**, el aviso "Confianza media: el valor se calculó con solo 1 comparable(s)…" y **no** muestra dispersión (CV)?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~18:15 | En #43 Conocoto: I-11 con el aviso de un solo comparable ("con 1 o 2 comparables el motor calcula un valor orientativo con confianza media y un margen más amplio… si no te convence, registra el avalúo manual") y "1 seleccionado(s) · elige de 1 a 5"; el diálogo, lo esperado. I-12: ≈ $169.600 (exacto $169.640), rango $135.700 – $203.600 (±20 %), confianza Media, aviso "Confianza media: el valor se calculó con solo 1 comparable…", sin CV. Comparable "Casa Av. Conocoto", 210 m². Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-124.png` (archivo guardado a las 20:21). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: I-12 de #43 Conocoto: ≈ $169.600 (exacto $169.640), confianza Medio, rango $135.700 – $203.600 (±20 %), el aviso de 1 comparable y la tabla con ese comparable; debajo, el avalúo que se aprobó después en V-128 ($170.000, 7:39 p. m., diferencia $360, 0,21 %). | **Aprobado** |

### V-125 · HU-06 — Con 2 comparables, siempre confianza media aunque los precios se parezcan

**Pasos:** abre el avalúo de **#44 (Calderón)** → "Iniciar avalúo" → deja los 2 marcados → calcula.

**Resultado esperado:** ¿I-12 muestra ≈ $94.300, confianza **Media** aunque la dispersión sea solo 1,77 %, el aviso de pocos comparables y el rango "$75.400 – $113.200 (±20 %)"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~18:25 | En #44 Calderón: I-11 con el aviso de 2 comparables (amarillo, letras café) y los dos (Departamento vendido Calderón 1 y 2) marcados. I-12: ≈ $94.300 (exacto $94.309), confianza Media con CV 1,77 %, aviso de pocos comparables, rango $75.400 – $113.200 (±20 %), explicación de columnas debajo de la tabla. El CV se muestra con 2 comparables (la guía no lo prohíbe). Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-125.png` (archivo guardado a las 20:21). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: I-12 de #44 Calderón: ≈ $94.300 (exacto $94.309,20), confianza Medio, CV 1,77 %, rango $75.400 – $113.200 (±20 %), el aviso de 2 comparables, la tabla con los 2 y la leyenda de columnas; la calibración, vacía. | **Aprobado** |

### V-126 · HU-04 y HU-06 — Con 3 a 5 todo sigue igual y no se puede elegir 1-2

**Pasos:** abre el avalúo de **#2 (La Carolina)** → "Iniciar avalúo". Desmarca comparables hasta dejar 2 y mira el botón; vuelve a marcar los 5 sugeridos → calcula.

**Resultado esperado:** ¿Con 2 marcados el contador dice "elige de 3 a 5" y "Calcular y crear borrador" está deshabilitado, sin aviso de pocos comparables? ¿Con los 5, I-12 muestra ≈ $136.600 (exacto $136.615,70), confianza **Alta**, CV 10,79 %, el rango "$123.000 – $150.300 (±10 %)" y ningún aviso de confianza?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~18:35 (nota de Pablo; la base registra el borrador a las 19:29) | En #2 La Carolina: con 2 marcados, el contador dice "elige de 3 a 5" y "Calcular y crear borrador" queda deshabilitado, sin aviso de pocos comparables. Con los 5 sugeridos: ≈ $136.600 (exacto $136.615,70), confianza Alta, CV 10,79 %, rango $123.000 – $150.300 (±10 %), sin aviso de confianza; tabla con los 5 comparables. Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-126.png` (archivo guardado a las 20:21). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: I-12 de #2 La Carolina (`AV-20261214-677B8A`): ≈ $136.600 (exacto $136.615,70), confianza Alto, CV 10,79 %, rango $123.000 – $150.300 (±10 %), sin aviso de confianza; tabla con 5 comparables, uno en gris "(atípico, descartado)". No muestra I-11 ni el contador "elige de 3 a 5". | **Aprobado** |

### V-127 · DT-80 — Comparables legibles en I-12, con ayuda por columna

**Pasos:** en el I-12 de **#2** (V-126) y de **#44** (V-125), revisa la tabla de comparables y el texto que va debajo.

**Resultado esperado:** ¿Cada fila muestra el **título** del comparable y debajo la ubicación, el estado y la distancia ("a 0,xx km"), en vez de "#40 · vendido"? ¿Si hay un atípico aparece en gris con "(atípico, descartado)"? ¿Debajo de la tabla hay una explicación breve de USD/m², Factor, USD/m² ajustado y Peso?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~18:40 | En el I-12 de #2 y de #44, cada fila muestra el título y debajo ubicación, estado y distancia ("Calderón, Quito · vendido · a 0,7 km"; en #2 "Sector Demo… Quito · disponible · a 0,0 km") en vez de "#40 · vendido". Debajo de la tabla, la explicación de USD/m², Factor, USD/m² ajustado y Peso. No hubo atípicos en esos cálculos: la fila gris no se pudo ver. Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-127.png` (archivo guardado a las 20:25). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: I-12 de #44: cada comparable con su título y debajo "Calderón, Quito · Vendido · a 0.17 km" (y 0.19 km), y la leyenda de USD/m², Factor, USD/m² ajustado y Peso. Observación: la captura de V-126 sí muestra una fila gris de atípico en #2 (La Carolina 5), que en la ronda no se vio. | **Aprobado** |

### V-128 · HU-08 — Aviso suave si el valor calibrado queda fuera del rango

**Pasos:** en el borrador de **#43** (V-124), escribe `250000` en "Valor calibrado". Luego `170000`. Con `170000` y una justificación, "Guardar borrador" y "Aprobar avalúo".

**Resultado esperado:** ¿Con 250000 aparece el aviso ámbar "El valor calibrado está fuera del rango orientativo del motor ($135.700 – $203.600). Puedes aprobarlo igual…" sin bloquear los botones? ¿Con 170000 el aviso desaparece? ¿Se aprueba normalmente y "Diferencia con el motor" muestra la diferencia con el valor sugerido?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~18:50 (nota de Pablo; la base registra la aprobación a las 19:39) | En el borrador de #43, con un valor fuera del rango, el aviso ámbar "El valor calibrado está fuera del rango orientativo del motor ($135.700 – $203.600). Puedes aprobarlo igual…" sin bloquear los botones (primero escribió 25.000 por error, también fuera del rango, y el aviso salió igual). Con $170.000 el aviso desaparece. Guardó con justificación y aprobó: "Diferencia con el motor: $360 (0,21 %)" frente al sugerido exacto $169.640, y el aviso de que un avalúo aprobado no se modifica (para cambiarlo, una reevaluación). **Irreversible:** #43 queda con avalúo aprobado (`AV-20261213-7F7249`). Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-128.png` (archivo guardado a las 20:27). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: I-12 de #43 con el rango del motor ($135.700 – $203.600, ±20 %); **no** muestra el aviso ámbar ni la calibración: la aprobación con diferencia de $360 (0,21 %) se ve en `V-124.png`. | **Aprobado** |

### V-129 · DT-176 — Textos sin códigos en I-11 e I-12

**Pasos:** durante V-123 a V-128, lee los avisos, los mensajes de bloqueo, el texto bajo el título de la tabla de I-11 ("Zona provisional: hasta 1,5 km de distancia…") y el pie de I-12.

**Resultado esperado:** ¿Ningún texto de I-11 ni de I-12 muestra códigos como "HU-07", "DS-21 §7", "C-02" o "RF-11"? (Los avalúos creados antes de este cambio pueden conservar el motivo antiguo: es historial inmutable).

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~19:00 | Leyó avisos, bloqueos, el texto bajo la tabla de I-11 y el pie de I-12 durante V-123 a V-128: ningún código como HU-07, DS-21 §7, C-02 o RF-11. Evidencia: ~~sin captura guardada (Nivel 1)~~; validación de Pablo registrada con fecha y hora. **(2026-12-13, nota añadida)** Captura de Pablo: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-129.png` (archivo guardado a las 20:27). **(2026-12-13, nota añadida tras la auditoría §11)** Se tomó después de la validación, como todas las de V-123 a V-129 (entre las 20:20 y las 20:27). Muestra: la misma pantalla de #43 con el texto "Solo referencia. No es el valor sugerido…" seleccionado; en lo visible (avisos, leyenda y pie de la tabla) no hay códigos como HU-07, DS-21, C-02 o RF-11. | **Aprobado** |

### V-130 · HU-08 — El registro manual siempre está disponible

**Pasos:** abre el avalúo de **#1 (Cumbayá, con 9 candidatos)** → "Iniciar avalúo" → "Registrar avalúo manual" → confirma.

**Resultado esperado:** ¿El botón está activo aunque haya comparables, el diálogo dice "Se creará un borrador sin valor sugerido y con confianza baja" y I-12 muestra un registro manual sin tabla de comparables?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~19:30 (nota de Pablo; la base registra el borrador a las 19:53) | En #1 Cumbayá (9 candidatos), sin seleccionar comparables, "Registrar avalúo manual" está activo aunque hay comparables; el diálogo dice "Se creará un borrador sin valor sugerido y con confianza baja"; I-12 muestra el registro manual sin tabla de comparables. Según la nota de Pablo, el borrador no se aprobó, para no afectar V-132. **Observación (Claude Code, consulta de solo lectura y captura, 2026-12-13):** la base y la captura muestran que el registro manual `AV-20261214-B6E3A6` de #1 **sí quedó aprobado**, a las 20:29, con valor calibrado $120.000 y justificación "Criterio Bajo Prueba-130" (la captura lo muestra en "Avalúo aprobado" y en "Historial de avalúos aprobados", junto al del seeder). Es inmutable y queda en el historial de #1. No cambia lo que comprueba V-130 (botón activo, diálogo e I-12 sin tabla) ni el resultado de V-132 (#1 tiene avalúo aprobado de todos modos); el precio publicado de #1 sigue en $285.000 (DS-56, N-05). Evidencia: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-130.png` (archivo guardado a las 20:31: I-12 de #1 con el registro manual). | **Aprobado** |

### V-131 · HU-53 (DS-56) — Sin avalúo aprobado: aparece la alerta y se publica igual

**Pasos:** después de V-128. En "Mis propiedades" → "Nueva propiedad": título `[DEMO-DS56] Local en Calderón - sin avalúo`, tipo **Local comercial**, precio `180000`, área `80`, ubicación `Calderón, Quito` con el pin en Calderón (un local lejos de La Mariscal no cambia los comparables de la ronda). En **Multimedia** agrega 1 foto; en **Expediente**, un PDF como **contrato de corretaje** con vencimiento futuro. Guarda. Mira la fila en la tabla, vuelve a abrir **Expediente** y después pulsa **"Publicar"** y confirma.

**Resultado esperado:** ¿La fila nueva muestra la etiqueta ámbar **"Sin avalúo aprobado"** junto a "En captación"? ¿En Expediente la fila dice "Avalúo aprobado (referencia, no obligatorio)" con "Sin avalúo aprobado: se puede publicar igual", y el aviso de abajo dice que está lista para publicar y que "se publicará sin avalúo aprobado"? ¿El diálogo "¿Publicar esta propiedad?" muestra el aviso ámbar **"Esta propiedad se publicará sin avalúo aprobado. El avalúo es una referencia comercial y no fija el precio publicado."** con el botón "Publicar" activo? Tras confirmar, ¿el aviso verde dice que se publicó y agrega "Se publicó sin avalúo aprobado…", el estado pasa a **Disponible** y el precio sigue en **$180.000**?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~19:40–20:00 (nota de Pablo; la base registra la creación de #46 a las 20:35 y su última modificación a las 20:56) | Creó "[DEMO-DS56] Local en Calderón - sin avalúo" (**#46**): Local comercial, $180.000, 80 m², Calderón con el pin, 1 foto y contrato de corretaje (PDF) con vencimiento futuro. La fila mostró la etiqueta ámbar "Sin avalúo aprobado" junto a "En captación". En Expediente: "Avalúo aprobado (referencia, no obligatorio)", "Sin avalúo aprobado: se puede publicar igual" y el aviso de que está lista para publicar. El diálogo "¿Publicar esta propiedad?" mostró el aviso ámbar "Esta propiedad se publicará sin avalúo aprobado. El avalúo es una referencia comercial y no fija el precio publicado." con "Publicar" activo. Tras confirmar, el aviso verde dijo que se publicó y que está disponible en el catálogo. Aparte, una propiedad sin foto ni expediente mostró el modal "No se puede publicar todavía" con lo que faltaba. Estado **Disponible** y precio **$180.000**: verificado en la base (consulta de solo lectura, 2026-12-13). Frase extra "Se publicó sin avalúo aprobado…" del aviso verde: no anotada por Pablo. **Observación de Pablo:** sus notas no dicen si el aviso verde agregaba esa frase ni si el precio siguió en $180.000. **Observación (Claude Code, consulta de solo lectura y captura, 2026-12-13):** #46 tiene un registro manual `AV-20261214-6EB5CE` **aprobado** a las 20:54, con valor calibrado **$1.750.000** (justificación "Justificacion final de la prueba 131"), antes de su última modificación (20:56, probablemente la publicación; la base no guarda la hora de publicar). La captura (21:00) muestra el aviso verde "…se publicó y ya está disponible en el catálogo." **sin** la frase "Se publicó sin avalúo aprobado…", coherente con que al publicar ya hubiera un avalúo aprobado. La base no permite saber si el diálogo con el aviso ámbar se vio antes o después de aprobar ese avalúo. El precio publicado no cambió con el avalúo, como pide DS-56. Evidencia: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-131.png` (archivo guardado a las 21:00: "Mis propiedades" con el aviso verde de #46; la fila de #46 no entra en la captura). | **Aprobado** con observación |
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, 22:20–22:25 (horas de las capturas; la base registra la creación de #47 a las 22:20:20 y su última modificación a las 22:25:01) | **Repetición** de V-131 con una propiedad nueva sin ningún avalúo: "[DEMO-DS56] Local Calderón 2 - sin avalúo" (**#47**), Local comercial, $180.000, 1 foto y contrato de corretaje vigente. Según Pablo, salió todo como dice el resultado esperado. Lo muestran las capturas (revisadas por Claude Code): la fila en "En captación" con la etiqueta ámbar "Sin avalúo aprobado" (1); en Expediente, foto y corretaje en verde, "Avalúo aprobado (referencia, no obligatorio)" con "Sin avalúo aprobado: se puede publicar igual" y el aviso "Según el servidor está lista para publicar… Se publicará sin avalúo aprobado; el avalúo es solo una referencia" (2); el diálogo "¿Publicar esta propiedad?" con el aviso ámbar "Esta propiedad se publicará sin avalúo aprobado. El avalúo es una referencia comercial y no fija el precio publicado." y "Publicar" activo (3); tras confirmar, el aviso verde "…se publicó y ya está disponible en el catálogo." con la línea "Se publicó sin avalúo aprobado. El avalúo es una referencia comercial y no fija el precio publicado.", y la fila en **Disponible**, a $180.000 y con la etiqueta (4). Base (consulta de solo lectura, Claude Code): #47 **Disponible**, $180.000, 1 foto y **0 avalúos**. Esta repetición deja resuelta la observación de la fila anterior, que queda como historial. Evidencia: `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\motor\V-131-1.png` a `V-131-4.png` (archivos guardados entre las 22:20 y las 22:25). | **Aprobado** (repetición) |

### V-132 · HU-53 (DS-56) — Con avalúo aprobado no hay alerta; los demás requisitos siguen igual

**Pasos:** después de V-131. En "Mis propiedades", mira **#1 Cumbayá** (tiene el avalúo aprobado del seeder) y pulsa **"Publicar"** → confirma. Después pulsa **"Publicar"** en **#4 Tumbaco** (sin foto ni corretaje).

**Resultado esperado:** ¿#1 **no** tiene la etiqueta "Sin avalúo aprobado"? ¿El diálogo de #1 no muestra el aviso ámbar y, tras confirmar, el aviso verde no menciona el avalúo y el estado pasa a **Disponible**, igual que antes? En #4, ¿el modal "No se puede publicar todavía" lista **solo** la fotografía y el contrato de corretaje (sin el avalúo ni "Ir al avalúo") y Tumbaco sigue **En captación**?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo (`asesor.demo`; transcrito por Claude Code) | 2026-12-13, ~~~19:55–20:00 (nota de Pablo; la base registra la última modificación de #1 a las 21:05)~~ **~21:00–21:05** (corregida el 2026-12-13 tras la auditoría §11: la captura de V-131, de las 21:00, todavía muestra #1 en captación, y la base registra la última modificación de #1 a las 21:05) | #1 Cumbayá no tiene la etiqueta "Sin avalúo aprobado"; en Expediente el avalúo aprobado está; el diálogo no muestra el aviso ámbar; tras publicar, el aviso verde ("lista para publicar… se publicó y está disponible en el catálogo") no menciona el avalúo y pasa a Disponible. #4 Tumbaco: el modal "No se puede publicar todavía" lista solo la fotografía y el contrato de corretaje, sin el avalúo ni "Ir al avalúo", y sigue En captación. Base (solo lectura, Claude Code): #1 **Disponible** a $285.000 (su avalúo aprobado vigente es el manual de V-130); #4 En captación a $90.000, sin avalúos. La captura de V-131 (21:00) también muestra #1 en captación sin la etiqueta y #2 y #4 con ella. Evidencia: sin captura (Nivel 1); validación de Pablo registrada con fecha y hora. | **Aprobado** |


### Ronda 12 — Lote 9: HU-37 (validar un documento), HU-39 (alertas documentales), DT-164 y DT-172 (rama `feat/URB-41-43-HU-37-39-documentos-lote9`)

> **Estado (2026-12-16): las 6 Aprobado.** Ronda hecha por Pablo el 2026-12-15, de 23:26 a 23:55 (hora de Ecuador), y dictada a Claude Code el 2026-12-16. Capturas en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\lote9\` (10 archivos, revisados por Claude Code el 2026-12-16); lo que no tiene captura dice "observado por Pablo, sin captura". PR de Nivel 1 (decisión de Pablo, 2026-12-16): sin video y PostgreSQL No ejecutado (DT-68).
>
> **Estado anterior (2026-12-14): las 6 Pendiente.** Las redactó Claude Code y solo Pablo las llena: quién, fecha, hora, qué vio y la ruta de la captura en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\`, fuera del repo. Hay una por criterio (DS-35). Reglas: DS-57. **Arriendo: No verificado** hasta el PR #30. Video o GIF del flujo completo (Nivel 2): pendiente.
>
> **Preparación** (ya hecha por Claude Code el 2026-12-14 en el worktree `C:\Users\Pablo\Desktop\Urbanex-lote9`):
> - `backend/.env` copiado de la carpeta principal, con `DB_ENGINE=sqlite` y sin `EMAIL_PROVIDER` (vale `console`). Nunca Supabase ni Resend.
> - La base del worktree tiene todas las migraciones y los datos de las rondas anteriores, más `setup_documents_demo --agent-id 2 --admin-id 1`.
> - Para arrancar, cierra antes los servidores de los otros worktrees (puertos 8000 y 3000). En PowerShell:
>   - backend: `cd C:\Users\Pablo\Desktop\Urbanex-lote9\backend`, luego `$env:PIPENV_PIPFILE = 'C:\Users\Pablo\Desktop\Urbanex\backend\Pipfile'` y `pipenv run python manage.py runserver`;
>   - frontend: `cd C:\Users\Pablo\Desktop\Urbanex-lote9\frontend` y `npm run dev`; abre `http://localhost:3000`.
> - El correo del rechazo se ve en la consola del backend.
> - Los días que faltan para vencer se cuentan desde hoy: si haces la ronda después del 2026-12-14, "vence en 20 días" baja un día por cada día que pase.
>
> **Usuarios** (contraseña: la de `DEMO_PASSWORD` de tu `.env`; no se escribe aquí):
> - admin `admin.demo@urbanex.test` (id 1);
> - asesor `asesor.demo@urbanex.test` (id 2), que lleva todas las oportunidades;
> - captador `asesor.captador.demo@urbanex.test` (id 3), captador del inmueble #45.
>
> **Datos** (contactos ficticios; ids de la base del worktree al 2026-12-14). Las 5 están en Evaluación documental, con abono e inmueble Reservado:
>
> | Oportunidad | Contacto | Inmueble | Documentos | Para |
> |---|---|---|---|---|
> | #13 | Demo Documentos Ana | #49 Casa documentos en regla | Los 5 aprobados; el corretaje vence en 20 días | V-134, V-135, V-137 |
> | #14 | Demo Documentos Bruno | #50 Casa falta la cédula catastral | Falta la cédula catastral | V-135, V-137 |
> | #15 | Demo Documentos Carla | #51 Departamento predial rechazado | Predial rechazado (con motivo) | V-135, V-137 |
> | #16 | Demo Documentos Diego | #52 Casa gravámenes vencido | Gravámenes vencido el 13/12/2026 | V-135, V-137 |
> | #17 | Demo Documentos Elena | #53 Departamento escritura pendiente | Escritura pendiente de aprobación | V-133, V-137 |
> | #6, #8, #9, #11 | Gabriela, Iván, Julia y Luis (Ronda 11) | #44 a #47 | Creadas antes del lote 9: sin documentos de la transacción y con el corretaje pendiente | V-136, V-137 |
>
> **Orden sugerido:** V-137 → V-138 → V-133 → V-134 → V-135 → V-136. Las alertas van primero porque las demás pruebas cambian los datos.

### V-133 · HU-37 — Solo el administrador aprueba o rechaza (dos capas)

**Pasos:**
1. Como **asesor** abre I-06A de **#17 (Elena)** y mira la sección "Documentos para el cierre".
2. Cierra sesión. Como **admin** abre **#17** y pulsa **"Aprobar"** en "Escritura con razón de inscripción".
3. La segunda capa (el servidor responde 403 si un asesor llama a la API) la cubre la prueba automática `test_the_agent_who_sees_the_document_gets_403` de `DocumentValidationApiTests`. Basta su salida (Estándares §4).

**Resultado esperado:**
- ¿El asesor ve los 5 documentos con su estado (la escritura en ámbar, "Pendiente de aprobación") y la nota de que la escritura debe incluir la razón de inscripción, pero **no** ve "Aprobar" ni "Rechazar"?
- ¿El admin ve "Aprobar" y "Rechazar" en los documentos cargados?
- Al aprobar, ¿la escritura pasa a "Aprobado y vigente" con "Decidido por … el …", y arriba sale "Los 5 documentos están aprobados y vigentes."?
- ¿Ningún texto visible lleva códigos como HU-37 o RF-10?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-15, aprobación a las 23:28; capturas 23:30 | #17 (Elena). **Asesor:** los 5 documentos, la escritura "Pendiente de aprobación" y ningún botón (observado por Pablo, sin captura del estado previo). **Admin:** ve "Aprobar" y "Rechazar"; al aprobar la escritura queda "Aprobado y vigente" con "Decidido por admin.demo el 15 dic 2026, 11:28 p. m.", arriba "Los 5 documentos están aprobados y vigentes." y sigue igual al recargar (`evidencias\lote9\V-133A.png`, admin, con "Rechazar" en cada documento). Después, el asesor ve los 5 aprobados y ningún botón (`evidencias\lote9\V-133B.png`). Sin códigos HU ni RF visibles. Ejemplo de un documento pendiente con "Aprobar" y "Rechazar" para el admin: el corretaje de #6 en `evidencias\lote9\V-136.png` (otra oportunidad; no es el estado previo de #17). El 403 lo cubre `test_the_agent_who_sees_the_document_gets_403` (Estándares §4); no se probó a mano | Aprobado |

### V-134 · HU-37 — Rechazar exige motivo; el asesor lo ve y recibe un correo

**Pasos:**
1. Como **admin** abre **#13 (Ana)**. En "Comprobante del predial" pulsa **"Rechazar"**, deja el motivo vacío y pulsa "Rechazar" en el diálogo.
2. Escribe `Es del año pasado` y pulsa "Rechazar".
3. Mira la consola del backend.
4. Cierra sesión y abre **#13** como **asesor**.
5. Vuelve como **admin** y pulsa **"Aprobar"** en el predial (cambiar la decisión).

**Resultado esperado:**
- ¿Sin motivo sale "Indica el motivo del rechazo." y el documento no cambia?
- Con el motivo, ¿el predial queda en rojo, "Rechazado", con "Motivo del rechazo: Es del año pasado", y arriba el aviso "Faltan documentos aprobados y vigentes para el cierre: Comprobante del predial (el administrador lo rechazó)."?
- ¿En la consola aparece el correo "Urbanex: el administrador rechazó un documento" para `asesor.demo@urbanex.test`, con la oportunidad #13 y el motivo?
- ¿El asesor ve el motivo y no ve botones?
- Al aprobar otra vez, ¿vuelve a "Aprobado y vigente" y **no** llega otro correo?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-15, rechazo a las 23:33 (hora del correo en la consola) y nueva aprobación a las 23:35; capturas 23:36 | #13 (Ana), comprobante del predial. Sin motivo no deja rechazar (observado por Pablo, sin captura). Motivo usado, distinto al de la guía (texto literal de la captura): "NO esta correcta la fecha del comprobande". Queda "Rechazado", con el aviso arriba y el motivo (observado por Pablo, sin captura). En la consola del backend llega el correo para `asesor.demo@urbanex.test`, "Urbanex: el administrador rechazó un documento", con la oportunidad #13 y el motivo (`evidencias\lote9\V-134A.png`; los acentos salen como `=C3=B3` porque la consola muestra el mensaje en quoted-printable sin decodificar: no es un defecto, sin DT, decisión de Pablo, 2026-12-16). El asesor ve el motivo y no ve botones (observado por Pablo, sin captura). El admin vuelve a aprobar: "Aprobado y vigente", "Decidido por admin.demo el 15 dic 2026, 11:35 p. m." (`evidencias\lote9\V-134B.png`), sin correo nuevo (observado por Pablo) | Aprobado |

### V-135 · HU-37 y DT-164 — Un documento faltante, rechazado, vencido o pendiente impide pasar a Pendiente de cierre; con los 5 en regla se avanza y se cierra

**Pasos:**
1. Como **asesor** abre **#14 (Bruno)**, **#15 (Carla)** y **#16 (Diego)**. En cada una mira el paso "Avanzar a Pendiente de cierre" y pulsa "Ver documentos para el cierre".
2. Abre **#13 (Ana)**, escribe el precio final `150000` y avanza a Pendiente de cierre.
3. Como **admin** abre **#13** y confirma el cierre con el mismo precio.
4. La respuesta 400 de la API cuando se intenta avanzar igual la cubre `AdvanceWithDocumentsApiTests`; el flujo completo por la API, `ClosingDocumentsEndToEndTests` (Estándares §4).

**Resultado esperado:**
- En #14, #15 y #16, ¿el botón "Avanzar a Pendiente de cierre" está desactivado y el aviso dice qué falta (la cédula catastral no se ha cargado; el predial lo rechazó el administrador; el certificado de gravámenes venció el 13/12/2026)?
- ¿"Ver documentos para el cierre" lleva a la sección, con el documento marcado en su color y dónde subirlo?
- En #13, ¿sale "Los documentos para el cierre están aprobados y vigentes.", el corretaje en ámbar "Vence en 20 días" y deja avanzar?
- ¿El admin confirma el cierre y la oportunidad queda en "Cierre", con el inmueble #49 Vendido?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-15, cierre confirmado a las 23:43; capturas 23:45 | #14 (Bruno): falta la cédula catastral. #15 (Carla): predial rechazado. #16 (Diego): gravámenes vencido el 13/12/2026. En las tres no se puede avanzar y "Ver documentos para el cierre" lleva a la sección (observado por Pablo, sin captura; confirmado por Pablo el 2026-12-16). #13 (Ana): el corretaje decía "Vence en 19 días" (la guía dice 20 porque se redactó el 14-dic; se ve en `evidencias\lote9\V-134B.png`); el asesor avanzó con el precio final 150.000 y el admin confirmó el cierre: "Oportunidad cerrada el 15 dic 2026, 11:43 p. m.", precio final $150.000,00 (`evidencias\lote9\V-135A.png`), y el inmueble "[DEMO-L9] Casa documentos en regla" queda Vendido en el panel del agente (`evidencias\lote9\V-135B.png`). Observación: el texto del cierre dice "Vendido o Arrendado" (DT-193) | Aprobado |

### V-136 · DT-172 — El cierre se detiene si faltan documentos; "Devolver al asesor" sigue disponible

**Pasos:**
1. Como **admin** abre **#6 (Gabriela)**, que está en Pendiente de cierre desde la Ronda 11, sin documentos de la transacción.
2. Mira el recuadro "Cierre (administrador)" y pulsa "Ver documentos para el cierre".
3. No la devuelvas: basta con ver el botón. La respuesta 400 al confirmar el cierre o registrar la comisión la cubre `ClosingDocumentsBlockTests` (Estándares §4).

**Resultado esperado:**
- ¿El recuadro muestra el aviso ámbar "Faltan documentos aprobados y vigentes para el cierre: …" con los 5 documentos, y **no** muestra "Confirmar el cierre"?
- ¿"Devolver al asesor" sigue disponible?
- ¿El enlace lleva a la sección con los 4 documentos de la transacción en "Falta" y el corretaje "Pendiente de aprobación"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-15; captura 23:49 | #6 (Gabriela), como admin: aviso ámbar con los 5 documentos, 4 "Falta" (sin cargar) y el corretaje "Pendiente de aprobación"; el enlace "Ver documentos para el cierre" lleva a la sección (`evidencias\lote9\V-136.png`, URL con `#closing-docs-title`). No aparece "Confirmar cierre"; sí "Devolver al asesor" y "Revertir reserva" (observado por Pablo, sin captura). La respuesta 400 la cubre `ClosingDocumentsBlockTests` (Estándares §4) | Aprobado |

### V-137 · HU-39 — Alertas del asesor: faltantes, pendientes, rechazados, vencidos y por vencer

**Pasos:**
1. Como **asesor** abre `/dashboard/opportunities` y pulsa **"Alertas de documentos"**.
2. Pulsa cada filtro y luego "Todas".
3. Pulsa el enlace "Oportunidad #16 · Demo Documentos Diego".
4. En I-06A de #16, pulsa "Ver alertas de documentos".

**Resultado esperado** (cifras del 2026-12-14, antes de V-133 a V-136):
- ¿El texto dice "Tus oportunidades en curso y los inmuebles que captaste." y "Todas" muestra **25**?
- ¿Los filtros muestran: Vencidos 1 (gravámenes de Diego, "venció el 13/12/2026"), Rechazados 1 (predial de Carla), Faltan 17 (la cédula de Bruno y 4 documentos por cada oportunidad de la Ronda 11: #6, #8, #9 y #11), Pendientes de aprobación 5 (la escritura de Elena y el corretaje de #6, #8, #9 y #11) y Por vencer 1 (el corretaje de Ana, "vence en 20 días")?
- ¿Las vencidas salen primero y las por vencer al final, cada una con su etiqueta de color y su vigencia?
- ¿El enlace abre I-06A de #16, y "Ver alertas de documentos" vuelve a la página?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-15; captura 23:54 | Como asesor: "Tus oportunidades en curso y los inmuebles que captaste.", **Todas 23**, Vencidos 1, Rechazados 1, Faltan 17, Pendientes de aprobación 4 y Por vencer 0 (`evidencias\lote9\V-137.png`). **Nota:** la guía dice 25 porque son las cifras de antes de V-133 a V-136: al aprobar la escritura de Elena baja un pendiente (5 → 4), y al cerrar #13 sale el corretaje de Ana por vencer (1 → 0), porque #13 ya está en Cierre y su inmueble #49 Vendido. Explicación de Pablo, comprobada por Claude Code el 2026-12-16 con `document_alerts()` sobre la base del worktree (solo lectura): 23 = 1 + 1 + 17 + 4; los pendientes son los corretajes de #6, #8, #9 y #11. Orden (vencidas primero), filtros, enlace a #16 y vuelta a la página: bien (observado por Pablo) | Aprobado, con nota |

### V-138 · HU-39 — Cada rol ve sus alertas

**Pasos:**
1. Como **captador** (`asesor.captador.demo`) abre `/dashboard/opportunities` y pulsa "Alertas de documentos".
2. Como **admin** abre la misma página.
3. Que sin sesión no se ven y que el corretaje de un inmueble en venta avisa al captador lo cubren `DocumentAlertsApiTests` y `test_brokerage_of_properties_on_the_market` (Estándares §4); los datos de la demo no tienen ese caso.

**Resultado esperado:**
- ¿El captador ve "No hay documentos con problemas ni por vencer." (no lleva oportunidades y el corretaje de #45 no vence en 30 días)?
- ¿El admin ve "Todas las oportunidades en curso y todos los inmuebles activos.", las mismas 25 alertas y, en cada una, "Asesor: asesor.demo"?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-15; capturas 23:55 | Captador (`asesor.captador.demo`): "No hay documentos con problemas ni por vencer." y todos los filtros en 0 (`evidencias\lote9\V-138_a (1).png`). Admin: "Todas las oportunidades en curso y todos los inmuebles activos.", las mismas 23 (la guía dice 25: ver la nota de V-137) y, en cada una, "Asesor: asesor.demo" (`evidencias\lote9\V-138_B.png`) | Aprobado |

### Ronda 13 — Lote 10: HU-32 (recibir y atender recordatorios) y D-06 (rama `feat/URB-36-HU-32-recordatorios-lote10`)

> **Estado (2026-12-22): Completa: 7 de 7 Aprobado (con observación en V-144).** Ronda hecha por Pablo el 2026-12-22, de ~17:51 a ~18:25 (hora de Ecuador; horas aproximadas, según sus notas), en el worktree `Urbanex-lote10` con la base rehecha ese día (D = 22/12/2026), y dictada a Claude Code ese mismo día. Capturas en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\lote10\` (12 archivos, revisados por Claude Code el 2026-12-22); lo que no tiene captura dice "observado por Pablo, sin captura". La observación de V-144 ya estaba registrada (DT-156 y el hallazgo V-108 (c)). HU-32 sigue en **Pruebas** hasta la Ronda 14 y la auditoría §11.
>
> *Texto original (2026-12-16):* las 7 Pendiente. Las redactó Claude Code y solo Pablo las llena: quién, fecha, hora, qué vio y la ruta de la captura en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (sugerido: `evidencias\lote10\`), fuera del repo. Hay una por criterio (DS-35). Reglas: DS-58. Video o GIF del flujo completo (Nivel 2): pendiente.
>
> **Preparación** (corregida el 2026-12-21: los datos del 2026-12-16 solo valían ese día). Las fechas de la guía son relativas al **día D**, el día en que haces la ronda (de 00:00 a 23:59 de Ecuador). Hay que **rehacer la base del worktree el mismo día D**, antes de empezar; la misma base sirve después para la Ronda 14.
> - `backend/.env` del worktree con `DB_ENGINE=sqlite` y sin `EMAIL_PROVIDER` (vale `console`). Nunca Supabase ni Resend.
> - **Rehacer la base** (la corre Pablo; Claude Code no borra ninguna base sin su "ok"). Cierra antes el `runserver` del worktree. En PowerShell, desde `C:\Users\Pablo\Desktop\Urbanex-lote10\backend`, con `$env:PIPENV_PIPFILE = 'C:\Users\Pablo\Desktop\Urbanex\backend\Pipfile'`:
>   1. Aparta la base vieja sin borrarla: `Rename-Item db.sqlite3 db.sqlite3.antes-ronda13` (si ya existe una con ese nombre, usa otro sufijo).
>   2. `pipenv run python manage.py migrate` (incluye `opportunities.0006_reminder` y `0007_opportunity_release_notice`).
>   3. `pipenv run python manage.py setup_demo_data` (crea el admin id 1 y el asesor id 2 con la contraseña de `DEMO_PASSWORD`).
>   4. `pipenv run python manage.py setup_comparables_demo`, luego `setup_catalog_demo --agent-id 2` y `setup_visits_demo`.
>   5. `pipenv run python manage.py setup_reservation_demo --agent-id 2`, luego `setup_closing_demo --agent-id 2 --admin-id 1` (crea el captador id 3 con `DEMO_PASSWORD`) y `setup_documents_demo --agent-id 2 --admin-id 1`.
>   6. `pipenv run python manage.py setup_reminders_demo --agent-id 2 --admin-id 1`. El de la Ronda 14 (`setup_interest_list_demo`) va **después** de terminar esta ronda: sus "Nueva asignación" cambiarían los conteos de V-139 y V-140.
>   7. Anota los ids que imprime cada comando: con la base nueva pueden no coincidir con los de abajo (los del 2026-12-16).
>   8. **No corras `generate_reminders` todavía:** la primera corrida es la de V-139.
> - Para arrancar, cierra antes los servidores de los otros worktrees (puertos 8000 y 3000). En PowerShell:
>   - backend: `cd C:\Users\Pablo\Desktop\Urbanex-lote10\backend`, luego `$env:PIPENV_PIPFILE = 'C:\Users\Pablo\Desktop\Urbanex\backend\Pipfile'` y `pipenv run python manage.py runserver`;
>   - el comando, en otra terminal con el mismo `cd` y `$env:PIPENV_PIPFILE`: `pipenv run python manage.py generate_reminders`;
>   - frontend: `cd C:\Users\Pablo\Desktop\Urbanex-lote10\frontend` y `npm run dev`; abre `http://localhost:3000`.
>
> **Usuarios** (contraseña: la de `DEMO_PASSWORD` de tu `.env`; no se escribe aquí):
> - admin `admin.demo@urbanex.test` (id 1);
> - asesor `asesor.demo@urbanex.test` (id 2), que lleva todas las oportunidades de la tabla;
> - captador `asesor.captador.demo@urbanex.test` (id 3), que no lleva ninguna de ellas.
>
> **Datos** (contactos ficticios; ids de la base del 2026-12-16, solo de referencia: usa los que imprime `setup_reminders_demo`; D = el día de la ronda):
>
> | Oportunidad | Contacto | Inmueble | Situación | Qué debe pasar | Para |
> |---|---|---|---|---|---|
> | #18 | Demo Recordatorio Andrea | #60 Casa oportunidad inactiva | Contacto inicial, sin actividad desde D−10 | Inactividad | V-139, V-140, V-145 |
> | #19 | Demo Recordatorio Bernardo | #61 Departamento visita mañana | Visita programada; visita Programada en D+1 a las 10:00 | Visita mañana | V-139, V-140 |
> | #20 | Demo Recordatorio Camila | #62 Casa predial por vencer | Evaluación documental; el predial vence en D+10 | Documento por vencer | V-139, V-141 |
> | #21 | Demo Recordatorio Daniel | #63 Departamento recién asignado | Contacto inicial, abierta por el admin para el asesor | Nueva asignación (ya existe) | V-140 |
> | #22 | Demo Recordatorio Elisa | #64 Casa ya cerrada | Cierre, sin actividad desde hace 30 días | Nada | V-139, V-142 |
> | #23 | Demo Recordatorio Fernando | #65 Local oportunidad perdida | Perdida, sin actividad desde hace 30 días | Nada | V-139, V-142 |
> | #13 y #16 | Ana y Diego (lote 9) | #55 y #58 | Corretaje que vence en D+20; gravámenes vencido en D−1 | Documento por vencer (también aparecen) | V-139 |
>
> **Orden sugerido:** V-139 → V-140 → V-141 → V-142 → V-144 → V-143 → V-145.

### V-139 · HU-32 — El comando crea solo lo que aplica y no duplica

**Pasos:**
1. Con el backend apagado o encendido, corre `pipenv run python manage.py generate_reminders` (preparación).
2. Córrelo otra vez.

**Resultado esperado:**
- ¿La primera corrida dice "Recordatorios creados: Inactividad 1, Visita mañana 1, Documento por vencer 3. Actualizados: 0. Cerrados automáticamente: 0."? (Los 3 de documentos son #20, #13 y #16.)
- ¿La segunda dice "Inactividad 0, Visita mañana 0, Documento por vencer 0" y nada actualizado ni cerrado?
- ¿#22 (Cierre) y #23 (Perdida) no tienen recordatorios? (se ve en V-142)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~17:51 (horas aproximadas, según sus notas) | Desde `backend/` del worktree, en PowerShell. 1ª corrida de `generate_reminders`: "Recordatorios creados: Inactividad 1, Visita mañana 1, Documento por vencer 3. Actualizados: 0. Cerrados automáticamente: 0." (`evidencias\lote10\V-139-corrida2.png`, 17:51). 2ª corrida: todo en 0 (`evidencias\lote10\V-139-corrida1.png`, 17:53). **Nota:** los nombres de los dos archivos están cruzados respecto al orden de las corridas; se citan por lo que muestran. #22 y #23 sin recordatorios: se ve en V-142 | Aprobado |

### V-140 · HU-32 — El panel del asesor (I-03) muestra los recordatorios con su tipo, fecha, enlace y contador

**Pasos:**
1. Entra como **asesor** a `http://localhost:3000/dashboard` ("Mis propiedades").
2. Mira la sección "Recordatorios", arriba de la lista.
3. Pulsa "Ver oportunidad #18 (Contacto inicial)".

**Resultado esperado:**
- ¿Ves 6 recordatorios y el contador "6" con "6 recordatorios pendientes"?
- ¿Cada uno trae el tipo en palabras (Inactividad, Visita mañana, Documento por vencer, Nueva asignación), la fecha y hora de creación en hora de Ecuador y el mensaje con **fechas** ("Sin actividad desde el <D−10>…", "Visita programada el <D+1> a las 10:00…", "…Comprobante del predial vence el <D+10>…", escritas como dd/mm/aaaa), nunca "en N días"?
- ¿Los de documentos traen además "Ver alertas de documentos"?
- ¿El enlace abre I-06A de #18?
- ¿Ningún texto lleva códigos como HU-32 o RF-16?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~17:55; captura 18:01 | Como asesor.demo en `/dashboard`: "Recordatorios 6", "6 recordatorios pendientes" y el botón Actualizar. Tipos en palabras (Inactividad, Visita mañana, Documento por vencer, Nueva asignación), creados el 22 dic 2026 a las 5:51 p. m., hora de Ecuador (el de #21, de `setup_reminders_demo`, a las 5:14 p. m.). Mensajes con fechas, nunca "en N días": gravámenes "venció el 21/12/2026", predial "vence el 01/01/2027", visita "el 23/12/2026 a las 10:00", Andrea "Sin actividad desde el 12/12/2026". Solo los de documentos traen "Ver alertas de documentos". El enlace de #18 abre I-06A. Ningún texto con códigos de HU ni RF (`evidencias\lote10\V-140.png`; el enlace de #18 y la ausencia de códigos, observados por Pablo) | Aprobado |

### V-141 · HU-32 — Atender: desaparece, baja el contador y no vuelve al correr el comando

**Pasos:**
1. Como **asesor**, en el panel de "Mis propiedades", pulsa **"Atender"** en el recordatorio de **#20 (Camila, Documento por vencer)**.
2. Recarga la página.
3. Corre `generate_reminders` otra vez y recarga.

**Resultado esperado:**
- ¿El recordatorio desaparece y el contador baja a 5?
- ¿Tras recargar sigue sin aparecer?
- ¿Tras correr el comando sigue sin aparecer (el predial es la misma versión: no se repite)?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:00; captura 18:05 | "Atender" en el de #20 (Camila, predial): desaparece y el contador baja a 5. Sigue en 5 con Actualizar, con Ctrl+R y después de correr el comando otra vez (todo en 0) (`evidencias\lote10\V-141.png`: panel con 5, sin el de #20, y la terminal con las corridas en 0) | Aprobado |

### V-142 · HU-32 — I-06A muestra los recordatorios de esa oportunidad; Cierre y Perdida no tienen

**Pasos:**
1. Como **asesor** abre I-06A de **#19 (Bernardo)**: sección "Recordatorios", debajo de los datos del contacto.
2. Abre **#22 (Elisa, Cierre)** y **#23 (Fernando, Perdida)**.
3. Como **admin** abre **#19**.

**Resultado esperado:**
- ¿En #19 ves solo "Visita mañana", con "1 recordatorio pendiente en esta oportunidad" y el botón "Atender"?
- ¿En #22 y #23 dice "Esta oportunidad no tiene recordatorios pendientes."?
- ¿El admin también ve el de #19 en I-06A?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:05; captura 18:09 | #19 (Bernardo): solo "Visita mañana", "1 recordatorio pendiente en esta oportunidad" y el botón Atender. #22 (Cierre) y #23 (Perdida): "Esta oportunidad no tiene recordatorios pendientes." Como admin, #19 muestra el mismo recordatorio (no se pulsó Atender). Captura de #23 (`evidencias\lote10\V-142.png`); #19, #22 y la vista del admin, observados por Pablo, sin captura | Aprobado |

### V-143 · HU-32 — "Nueva asignación" al momento, salvo que el asesor la abra para sí mismo

**Pasos:**
1. Como **admin**, abre una oportunidad nueva ("+ Abrir oportunidad" en la cartera) con un contacto inventado, sobre un inmueble disponible del asesor demo y con responsable **asesor.demo**.
2. Cierra sesión y entra como **asesor**: mira el panel de "Mis propiedades".
3. Como **asesor**, abre otra oportunidad para ti mismo y vuelve al panel.

**Resultado esperado:**
- ¿Tras el paso 1, el asesor ve al momento (sin correr el comando) un "Nueva asignación" con "…abierta por admin.demo, el <D>." (la fecha de hoy, dd/mm/aaaa)?
- ¿La que abrió el asesor para sí mismo **no** crea un aviso?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:18; capturas 18:19 y 18:21 | El admin abrió #24 (contacto "PRUEBA RECORDATORIO", inmueble "[CAT-HU10] Ejemplo 01") para asesor.demo; el asesor ve al momento "Nueva asignación" con "…abierta por admin.demo, el 22/12/2026.", el enlace a #24 y el contador en 6 (`evidencias\lote10\V-143-admin.png`). Luego el asesor abrió #25 ("PRUEBA DOS", "[CAT-HU10] Ejemplo 02") para sí mismo: no se creó aviso y el contador siguió en 6 (`evidencias\lote10\V-143- propia.png`: cartera con #25; el contador, observado por Pablo) | Aprobado |

### V-144 · HU-32 — Cada uno ve lo suyo; lo ajeno no se ve (dos capas)

**Pasos:**
1. Entra como **captador** (`asesor.captador.demo@urbanex.test`) a "Mis propiedades".
2. Escribe en la barra `http://localhost:3000/dashboard/opportunities/18`.
3. Entra como **admin** a "Mis propiedades".
4. La segunda capa (404 si alguien llama a la API por un recordatorio ajeno; 400 si ya está atendido) la cubren `test_foreign_or_missing_reminder_is_404` y `test_attending_twice_is_400` de `ReminderApiTests`. Basta su salida (Estándares §4).

**Resultado esperado:**
- ¿El captador ve "No tienes recordatorios pendientes." (no ve los del asesor demo)?
- ¿#18 le sale como no encontrada?
- ¿El admin, en su panel, ve solo los suyos (ninguno)? La vista de todo el equipo queda para después (DT-197).

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:12; captura 18:16 | El admin no tiene recordatorios en su panel. asesor.captador.demo ve "No tienes recordatorios pendientes" y no tiene oportunidades ("No hay oportunidades con estos filtros."). Al abrir `/dashboard/opportunities/18`, el backend responde 404 (`GET /api/opportunities/18/` → 404, más un "Broken pipe" del navegador al redirigir) (`evidencias\lote10\V-144.png`: cartera vacía del captador y la consola del `runserver`; los paneles de recordatorios, observados por Pablo, sin captura). **Observación:** la pantalla no dice "no encontrada": va en blanco, pasa por el login y termina en el panel. El dato no se filtra. Ya registrado como **DT-156** y como el hallazgo sin ID **V-108 (c)** (Deuda técnica); propuesta de Claude Code pendiente del ok de Pablo | Aprobado (con observación) |

### V-145 · HU-32 — Con actividad nueva, la Inactividad se cierra sola

**Pasos:**
1. Como **asesor** abre I-06A de **#18 (Andrea)** y registra una nota ("Llamé a la clienta").
2. Corre `generate_reminders` y recarga el panel de "Mis propiedades".
3. Córrelo otra vez.

**Resultado esperado:**
- ¿La corrida del paso 2 dice "Cerrados automáticamente: 1" y el de Inactividad de #18 ya no está en el panel?
- ¿En el paso 3 no vuelve (la nota es de hoy y el umbral de Contacto inicial es de 3 días)?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:25; capturas 18:24 y 18:25 | Nota "Llamé a la clienta" en #18 (Andrea). `generate_reminders`: "Inactividad 0, Visita mañana 0, Documento por vencer 0. Actualizados: 0. Cerrados automáticamente: 1." (`evidencias\lote10\V-145C (2).png`). El de #18 desaparece y el contador baja a 5 (`evidencias\lote10\V-145.png` y `evidencias\lote10\V-145C.png`, misma pantalla). 2ª corrida: todo en 0 (`evidencias\lote10\V-145B.png`), y sigue en 5 al recargar | Aprobado |

### Ronda 14 — Lote 10, ampliación: HU-13 (interés en un inmueble Reservado) y HU-14 (aviso de disponibilidad) (rama `feat/URB-36-HU-32-recordatorios-lote10`)

> **(2026-12-22, después de la auditoría §11) V-148: ~~Revalidación Pendiente~~ Aprobado en la revalidación** (Pablo, 2026-12-22, ~23:22; Ronda 14 de nuevo 4 de 4 Aprobado). El saludo del correo cambió en `f605da2` ("Hola:", sin nombre) y un correo de aviso ya guardado no se reemplaza (DT-238): hay que repetir solo la reversión y revisar los correos (pasos en V-148). V-146, V-147 y V-149 siguen Aprobado.
>
> **Estado (2026-12-22): Completa: 4 de 4 Aprobado.** Ronda hecha por Pablo el 2026-12-22, de ~18:40 a ~19:00 (hora de Ecuador; horas aproximadas, según sus notas), sobre la base de la Ronda 13 después de `setup_interest_list_demo` (inmueble #66; oportunidades #26 a #29, y #30 creada en V-146), y dictada a Claude Code ese mismo día. Capturas en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\lote10\` (12 archivos de esta ronda, revisados por Claude Code el 2026-12-22); lo que no tiene captura dice "observado por Pablo, sin captura". El correo de prueba de Pablo no se escribe en el repo. HU-13 y HU-14 siguen en **Pruebas** hasta la auditoría §11.
>
> *Texto original (2026-12-21):* las 4 Pendiente. Las redactó Claude Code y solo Pablo las llena: quién, fecha, hora, qué vio y la ruta de la captura en `C:\Users\Pablo\OneDrive\Documentos\Urbanex\evidencias\` (sugerido: `evidencias\lote10\`), fuera del repo. Hay una por criterio de Jira (DS-35). Reglas: DS-59. Video o GIF del flujo completo (Nivel 2): pendiente.
>
> **Preparación** (la hace Pablo; no depende del día):
> - La base de la Ronda 13 (ver su preparación), **después** de terminarla. Luego, desde `C:\Users\Pablo\Desktop\Urbanex-lote10\backend` con `$env:PIPENV_PIPFILE = 'C:\Users\Pablo\Desktop\Urbanex\backend\Pipfile'`: `pipenv run python manage.py setup_interest_list_demo --agent-id 2 --admin-id 1`. Anota lo que imprime: el id del inmueble "[DEMO-L10B] Casa reservada con lista de interesados" y los de sus 4 oportunidades.
> - Si haces esta ronda sin la 13, basta una base nueva con los pasos 1 a 3 de su preparación y este comando.
> - Arranque igual que en la Ronda 13. **Los correos salen en la consola del `runserver`** (`EMAIL_PROVIDER=console`): déjala a la vista.
>
> **Usuarios:** los de la Ronda 13 (admin id 1, asesor id 2). La ficha pública se abre **sin sesión** (ventana privada).
>
> **Datos** (contactos ficticios, todos sobre el inmueble [DEMO-L10B], que está Reservado):
>
> | Clave | Contacto | Celular | Estado | Aviso por correo | Para |
> |---|---|---|---|---|---|
> | A | Demo Lista Titular | 0990005001 | Reservada (tiene la reserva) | — | V-147, V-148 |
> | B | Demo Lista Con Aviso | 0990005002 | Lista de interesados | `demo.lista.aviso@example.com` | V-147, V-148, V-149 |
> | C | Demo Lista Sin Aviso | 0990005003 | Lista de interesados | sin correo (hay que llamarlo) | V-147, V-149 |
> | D | Demo Lista Contacto Previo | 0990005004 | Lista de interesados; el contacto ya existía con `demo.previo.viejo@example.com` | `demo.previo.nuevo@example.com` | V-148 |
>
> **Orden:** V-146 → V-147 → V-148 → V-149.

### V-146 · HU-13 — Canal exclusivo habilitado en propiedades Reservadas

**Pasos:**
1. Sin sesión, abre `http://localhost:3000/properties/<id del inmueble [DEMO-L10B]>`.
2. Abre también la ficha de un inmueble Disponible cualquiera del catálogo.
3. En la ficha Reservada, marca "Avísame por correo si se libera." sin escribir correo y pulsa "Quiero estar en la lista".
4. Llena nombre "Prueba Ronda 14", un celular nuevo (por ejemplo `0981234500`), tu correo de prueba, marca el aviso y la política de privacidad, y envía.

**Resultado esperado:**
- ¿En la Reservada ves "Propiedad reservada. Contacto y visitas no disponibles.", sin los botones "Contactar agente" ni "Agendar visita", y debajo el formulario "Este inmueble está reservado"?
- ¿El formulario tiene una sola casilla de correo ("Avísame por correo si se libera.") y no la de novedades?
- ¿En la Disponible ves los botones de siempre y **no** el formulario de la lista?
- ¿En el paso 3 sale "Para recibir el aviso por correo, indica tu correo." y no se envía?
- ¿En el paso 4 sale "¡Gracias!" con "Tu interés quedó registrado en la lista de este inmueble. Si vuelve a estar disponible, un asesor se comunicará contigo."?
- ¿Ningún texto lleva códigos como HU-13 o RF-03?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:40 (horas aproximadas, según sus notas); capturas 18:42 y 18:43 | Sin sesión, en ventana privada, ficha #66: etiqueta "Reservado", "Propiedad reservada. Contacto y visitas no disponibles." (también en la barra fija de abajo), sin "Contactar agente" ni "Agendar visita", y el formulario amarillo "Este inmueble está reservado" con una sola casilla de aviso por correo. Con nombre "Aaron", un celular de prueba, el correo de prueba de Pablo, el aviso y la política marcados: cuadro verde "¡Gracias!" con "Tu interés quedó registrado en la lista de este inmueble. Si vuelve a estar disponible, un asesor se comunicará contigo." y el enlace "Enviar otro mensaje" (`evidencias\lote10\V-146A.png`). Con el aviso marcado y sin correo: "Para recibir el aviso por correo, indica tu correo."; con la política desmarcada: "Debes aceptar la política de privacidad (LOPDP)"; en ninguno de los dos se registró nada (observado por Pablo, sin captura). La ficha #22 ("[CAT-HU10] Ejemplo 01", Disponible) muestra "Contactar agente" y "Agendar visita", también en la barra de abajo, sin el formulario (`evidencias\lote10\V-146B.png`). Ningún texto con códigos. (`V-147C .png` y `V-147D.png` son copias de estas dos.) | Aprobado |

### V-147 · HU-13 — Abre la oportunidad en estado Lista de Interesados

**Pasos:**
1. Entra como **asesor** a la cartera (`/dashboard/opportunities`) y filtra por estado "Lista de interesados".
2. Abre la de "Prueba Ronda 14" (I-06A) y luego las de B y C.
3. Mira el panel "Recordatorios" de "Mis propiedades".
4. Sin sesión, vuelve a enviar el formulario de la ficha Reservada con el mismo celular de V-146; después, con el celular del titular (`0990005001`).
5. Como asesor, recarga la cartera y abre la de A.

**Resultado esperado:**
- ¿La cartera muestra 4 en "Lista de interesados" (B, C, D y Prueba Ronda 14), con canal "Interés en reservada" y el asesor demo como responsable?
- ¿En I-06A dice "Está en la lista de interesados porque el inmueble está reservado. No avanza desde aquí: cuando se revierta la reserva pasa sola a Contacto inicial." y no el texto genérico "fuera de la secuencia"?
- ¿El bloque "Aviso de disponibilidad" dice "Pidió aviso por correo si el inmueble se libera: …" en B y en la de V-146, y "No dejó correo para el aviso: llámalo cuando el inmueble se libere." en C?
- ¿El panel tiene una "Nueva asignación" por cada una, con "…en la Lista de interesados, desde la ficha pública del inmueble reservado…"?
- ¿En el paso 4 las dos respuestas son el mismo "¡Gracias!" del V-146?
- ¿Tras el paso 4 sigue habiendo 4 en la lista (no se duplicó) y A sigue "Reservada", con una interacción nueva en su línea de tiempo?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:50; capturas 18:45 a 18:51 | Como asesor.demo, cartera filtrada por "Lista de interesados": 4 oportunidades, #27, #28, #29 y #30, todas con canal "Interés en reservada" (`evidencias\lote10\V-147.png`). #30 sale con el nombre "PRUEBA DOS" porque Pablo usó el celular de la #25 de la Ronda 13: el contacto ya existía y se conservó su nombre (DS-28), así que quedó probado también el caso del contacto previo. En #30: "Nueva asignación" con "…en la Lista de interesados, desde la ficha pública del inmueble reservado", el texto de la lista ("…cuando se revierta la reserva pasa sola a Contacto inicial.") y "Aviso de disponibilidad" con "Pidió aviso por correo si el inmueble se libera" y el correo de prueba de Pablo. En #28: "No dejó correo para el aviso: llámalo cuando el inmueble se libere." (observados por Pablo, sin captura). Reenvió el formulario de #66 con el mismo celular de #30 y después con `0990005001` (el titular, con el nombre "Prueba 3"): las dos veces el mismo "¡Gracias!" (`evidencias\lote10\V-147A.png`, 18:50) y la lista siguió en 4. #26 sigue Reservada, con una interacción nueva de Sistema: "Interés en el inmueble reservado registrado desde el formulario web (sin mensaje)" (`evidencias\lote10\V-147E.png`; `V-147f.png` es la misma pantalla). **Comprobado por Claude Code en la base (2026-12-22, solo lectura):** #26 no guardó correo para el aviso, su contacto sigue sin correo y con el nombre "Demo Lista Titular", y su único cambio de estado después de las 18:32 es Reservada → Perdida a las 18:57 (la reversión de V-148); #30 es la única oportunidad de ese contacto sobre el inmueble #66, con 2 interacciones (18:41 y 18:49) | Aprobado |

### V-148 · HU-14 — Notificación automática al liberarse la reserva

**Pasos:**
1. Entra como **admin**, abre I-06A de A (el titular), pulsa "Revertir la reserva", escribe el motivo "Prueba Ronda 14" y confirma con "Revertir reserva".
2. Mira la consola del `runserver`.
3. Como asesor, abre I-06A de B, de D y de la de V-146.

**Resultado esperado:**
- ¿La reversión funciona como en la Ronda 11 (A pasa a Perdida y el inmueble a Disponible)?
- ¿En la consola sale un correo con asunto "Urbanex: el inmueble que te interesa está disponible otra vez" para `demo.lista.aviso@example.com`, otro para `demo.previo.nuevo@example.com` (no para el correo viejo de D) y otro para el de V-146?
- ¿Cada uno saluda por el nombre, dice el título y el sector del inmueble y trae el enlace `http://localhost:3000/properties/<id>`, sin nombre, correo ni teléfono del asesor?
- ¿No hay correo para C (no dejó correo) ni para A?
- ¿En I-06A de B, D y la de V-146 el bloque dice "Se le avisó por correo (…) el <fecha y hora> que el inmueble se liberó."?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~18:57; capturas 18:59 y 19:02 | Como admin, en I-06A de #26: "Revertir la reserva", motivo "Prueba Ronda 14", confirmado con "Revertir reserva". Aviso "Reserva revertida: la oportunidad quedó "Perdida" y el inmueble Disponible." y "Oportunidad perdida (definitiva). Motivo: Reserva revertida. Motivo: Prueba Ronda 14". En la consola del `runserver` salieron 3 correos "Urbanex: el inmueble que te interesa está disponible otra vez": a `demo.lista.aviso@example.com` ("Hola Demo Lista Con Aviso"), a `demo.previo.nuevo@example.com` (no al viejo; "Hola Demo Lista Contacto Previo") y al correo de prueba de Pablo ("Hola PRUEBA DOS:"), cada uno con el título, el sector, el enlace `http://localhost:3000/properties/66` y sin datos del asesor; ninguno para #28 ni para #26; después, `POST /api/opportunities/26/revert-reservation/` → 200 (`evidencias\lote10\V-148.png`: I-06A de #26 y la consola con el correo de #30; los otros dos, observados por Pablo). En #27, #29 y #30, I-06A dice "Se le avisó por correo (…) el 22 dic 2026, 6:57 p. m. que el inmueble se liberó." (`evidencias\lote10\V-148B.png`, #30 como admin; #27 y #29, observados por Pablo). **Nota:** las capturas muestran el correo de prueba de Pablo; no se escribe aquí | Aprobado |

**Revalidación (2026-12-22, DT-238): ~~Pendiente~~ Aprobado** (Pablo, ~23:22). El correo que se aprobó arriba saludaba por el nombre guardado ("Hola PRUEBA DOS:"); desde `f605da2` saluda "Hola:", y un correo de aviso ya guardado no se reemplaza por otro. Se repite solo la reversión y se revisan los correos.

> **Preparación** (hecha por Claude Code el 2026-12-22, con el "ok" de Pablo): base nueva del worktree. La de las Rondas 13 y 14 quedó apartada, sin borrar, como `backend/db.sqlite3.antes-revalidacion-v148`. Comandos: `migrate`, `setup_demo_data` y `setup_interest_list_demo --agent-id 2 --admin-id 1`, todos con exit 0. Ids: inmueble **#5** "[DEMO-L10B] Casa reservada con lista de interesados", Reservado; titular A **#1**; B **#2** (`demo.lista.aviso@example.com`); C **#3** (sin correo); D **#4** (`demo.previo.nuevo@example.com`). Usuarios: admin id 1 y asesor id 2. Arranque igual que en la Ronda 13; deja a la vista la consola del `runserver`.

**Pasos:**
1. Sin sesión (ventana privada), en `http://localhost:3000/properties/5`, envía el formulario con el celular de B (`0990005002`), el nombre "Otra Persona", el correo `otra.persona@example.com` y las dos casillas marcadas.
2. Como **asesor**, abre I-06A de **#2** (B) y mira el bloque "Aviso de disponibilidad".
3. Como **admin**, abre I-06A de **#1** (el titular), pulsa "Revertir la reserva", escribe el motivo "Revalidación V-148" y confirma con "Revertir reserva".
4. Mira la consola del `runserver`; luego abre I-06A de #2 y de #4.

**Resultado esperado:**
- ¿En el paso 1 sale el mismo "¡Gracias!" de siempre?
- ¿En el paso 2 el aviso sigue con `demo.lista.aviso@example.com` (**no** cambió a `otra.persona@example.com`) y el contacto sigue llamándose "Demo Lista Con Aviso"?
- ¿En el paso 4 salen 2 correos "Urbanex: el inmueble que te interesa está disponible otra vez", uno a `demo.lista.aviso@example.com` y otro a `demo.previo.nuevo@example.com`, y ninguno a `otra.persona@example.com`, a C ni a A?
- ¿Cada correo empieza con "Hola:" y no lleva ningún nombre ("Demo Lista Con Aviso", "Demo Lista Contacto Previo", "Otra Persona") ni datos del asesor, pero sí el título, "Sector DEMO L10B, Quito" y el enlace `http://localhost:3000/properties/5`?
- ¿En I-06A de #2 y #4 dice "Se le avisó por correo (…) el <fecha y hora> que el inmueble se liberó."?

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~23:15 (formulario) y ~23:22 (reversión); capturas 23:19 y 23:23 | Antes de revertir, como asesor en I-06A de #2: el contacto sigue "Demo Lista Con Aviso" y el bloque dice "Aviso de disponibilidad. Pidió aviso por correo si el inmueble se libera: demo.lista.aviso@example.com.", no el correo de Otra Persona (`evidencias\lote10\V-149Re.png`). Como admin, en I-06A de #1: reserva revertida con el motivo "Motivo V-148"; aviso "Reserva revertida: la oportunidad quedó "Perdida" y el inmueble Disponible." En la consola salieron dos correos "Urbanex: el inmueble que te interesa está disponible otra vez", que empiezan con "Hola:" sin nombre: uno a `demo.lista.aviso@example.com` y otro a `demo.previo.nuevo@example.com`; ninguno a `otra.persona@example.com`. La captura muestra el de `demo.previo.nuevo@example.com`, con "Sector DEMO L10B, Quito", el enlace `http://localhost:3000/properties/5` y `POST /api/opportunities/1/revert-reservation/` 200 a las 23:22:42 (`evidencias\lote10\V-149Re2.png`); el de `demo.lista.aviso@example.com`, según Pablo. En I-06A de #2 y #4, "Se le avisó por correo" a las 23:22 (según Pablo; sin captura). **Nota:** las dos capturas se llaman `V-149Re*` pero son de V-148; no se renombran. **Comprobación de Claude Code** (2026-12-22, después de la revalidación; consulta de solo lectura a la base del worktree): #2 y #4 con `release_notified_at` 04:22 UTC (23:22 en Ecuador) y su correo de siempre; #1 y #3 sin aviso; inmueble #5 `disponible`; ningún contacto "Otra Persona" | Aprobado |

### V-149 · HU-14 — Dirigida a los contactos en la Lista de Interesados

**Pasos:**
1. Como **asesor**, en la cartera filtra por "Lista de interesados" y luego por "Contacto inicial".
2. Abre I-06A de C y mira su historial.
3. Mira el panel "Recordatorios" de "Mis propiedades".
4. Sin sesión, recarga la ficha del inmueble [DEMO-L10B].

**Resultado esperado:**
- ¿"Lista de interesados" queda vacía y B, C, D y la de V-146 aparecen en "Contacto inicial"?
- ¿El historial de C tiene "Lista de interesados → Contacto inicial", hecho por admin.demo, con "Inmueble liberado: se revirtió la reserva y sale de la Lista de interesados."?
- ¿La "Nueva asignación" de cada una cambió a "Se liberó el inmueble: … estaba en la Lista de interesados y …", con "pidió aviso por correo" en B y D, y "no dejó correo para el aviso: llámalo" en C, y sigue habiendo una sola por oportunidad?
- ¿La ficha pública ya muestra "Contactar agente" y "Agendar visita", y no el formulario de la lista?
- (Que un correo que falla no frena a los demás, que revertir dos veces no avisa dos veces y que reabrir un cierre no avisa lo cubren `ReleaseNoticeTests` e `InterestListEndToEndTests`; basta su salida, Estándares §4.)

| Quién | Cuándo | Qué vi | Resultado |
|---|---|---|---|
| Pablo | 2026-12-22, ~19:00; capturas 19:04 y 19:05 | "Lista de interesados" quedó vacía en la cartera del asesor; #27, #28, #29 y #30 en Contacto inicial. Historial de #28: "Lista de interesados → Contacto inicial", 18:57, admin.demo, "Inmueble liberado: se revirtió la reserva y sale de la Lista de interesados." (observado por Pablo, sin captura). Las "Nueva asignación" cambiaron a "Se liberó el inmueble…": "pidió aviso por correo" en #27, #29 y #30, y "no dejó correo para el aviso: llámalo" en #28 (`evidencias\lote10\V-149.png`, #28, que conserva su hora de creación, 6:32 p. m.; #30 en `V-148B.png`). El de #29 también sigue con su hora de creación (18:32) y el texto actualizado. El panel del asesor sigue en 9. La ficha #66, recargada sin sesión, muestra "Disponible" y otra vez "Contactar agente" y "Agendar visita" (`evidencias\lote10\V-149B.png`). Los casos sin pantalla (correo que falla, revertir dos veces, reabrir un cierre) los cubren `ReleaseNoticeTests` e `InterestListEndToEndTests` (suite del 2026-12-21, Estándares §4) | Aprobado |

## Estado actual (2026-11-02)

- **Ronda 3 validada** (V-20 a V-25, Pablo, 2026-10-29 y 2026-10-30): las 6 aprobadas.
- **HU-44 (Fase B), PR #9 existente:** rama `feat/URB-02-HU-44-gestion-usuarios`; V-33..V-39 quedan **Pendiente**. Se conservan las observaciones atribuidas a Sebas del 2026-10-30/31, sin tratarlas como validación aprobada ni reemplazar la evidencia visual pendiente. V-40..V-42 aún no se han realizado.
- **Ambientes:** Sebas informó que la ronda manual del 2026-10-30 se hizo en Supabase PostgreSQL; esa información no se verificó en esta sesión. La suite automatizada de la rama se ejecuta en SQLite con `EMAIL_PROVIDER=console`; la suite local contra PostgreSQL: **No ejecutado**.
- **Seguridad de pruebas (FX-20):** `UserManagementApiTests` fuerza el proveedor de consola y las dos pruebas específicas de Resend parchean el punto de uso en `apps.users.serializers`; la `.env` local no dispara llamadas externas durante la suite.
- **Migraciones:** Sebas indicó que `users.0007`/`0008` ya se aplicaron en Supabase antes de editar el archivo histórico. Sebas propuso restablecer la base de desarrollo y migrar desde `develop` junto a Pablo (DT-96): propuesta **POR CONFIRMAR**, no ejecutada (corregido por Pablo, 2026-11-03). No correr `migrate` contra Supabase en esta tarea. `appraisals.0002`/`0003` aparecían pendientes al iniciar el servidor; no se aplicaron. `makemigrations --check --dry-run` detectó la diferencia `documents/0002_alter_document_file.py` (DT-92); no se generó migración.
- **Frontend (2026-11-02):** `npm run build` exit 0; `npx tsc --noEmit -p .` exit 0; `npx eslint .` exit 0, con 0 errores y 2 avisos por `SiteNav` sin usar en `app/page.tsx` y `app/properties/page.tsx` (DT-24).
- **FX-18 (2026-10-30):** el admin de θ da por rol admin, además de agregar, los permisos de ver la app y la lista (`backend/apps/appraisals/admin.py`), con 2 pruebas nuevas (`EngineParametersAdminTests`). Sin la corrección, la prueba falla igual que V-25. La suite base de `origin/develop` fue 90/90.
- **Hallazgos nuevos:** DT-80, DT-81 y DT-82; N-05 ampliada (pregunta también para la empresa); evidencia nueva en DT-01 y DT-74.
- **Siguiente:** repetir V-33..V-42 y registrar evidencia humana; aclarar la diferencia de mayúsculas en email (DT-95), decidir la propuesta de base de datos de Sebas, **POR CONFIRMAR** (DT-96) (corregido por Pablo, 2026-11-03) y revisar los mensajes 401 (DT-97). La PR #9 ya existe. HU-04, HU-06 y HU-08 completas: **POR CONFIRMAR** (C-02 y θ v1 provisionales, pendientes del tutor).

### Estado anterior (2026-10-30, tarde) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades`

- **PR #7 (motor) fusionada** en `develop` (`9801bc9`).
- **EP-5, primer corte (FX-19)** en la rama `feat/URB-30-34-HU-27-HU-34-oportunidades` (desde `develop` `9801bc9`), en 4 commits:
  - `257ba1c`: commit 1, modelos y migración de `apps.opportunities`;
  - `4282a87`: commit 2, servicio, API y pruebas;
  - `199294a`: commit 3, pantallas I-07 e I-06;
  - el commit de documentación (este registro).
- **Pruebas:** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests apps.opportunities.tests` → **125/125 OK** (2026-10-30); `makemigrations --check` sin cambios; `tsc`, `eslint` de los archivos nuevos y `next build` exit 0; `eslint .` con los mismos 2 errores y 4 avisos previos de DT-24.
- **Migraciones nuevas:** `opportunities.0001_initial`. **Endpoints nuevos:** `POST` y `GET /api/opportunities/`, `GET /api/opportunities/eligible-properties/` y `GET /api/opportunities/agents/`.
- **Decisiones aprobadas:** DS-26 (EP-5 antes de la tarea 4), DS-27 (`apps.opportunities`; §1 y §7 del contexto maestro corregidos en `docs/handoff/`) y DS-28 (reglas del corte).
- **Hallazgos nuevos:** DT-100 (la copia de la raíz del contexto maestro está obsoleta), DT-101 (sin enlace en el menú), DT-102 ("sector" = `location`), DT-103 (filtro de propiedad limitado) y DT-104 (sin auditoría RF-14). DT-31 al día.
- **Archivos compartidos (GPS §3):** una línea en `backend/config/settings.py` y una en `backend/config/urls.py`. **No se tocaron** `backend/apps/users/`, `dashboard/page.tsx`, `SiteNav.tsx` ni `lib/api.ts`.
- **Pendiente:** validación de Pablo (V-26 a V-32); el commit 4 (enlace en el menú) solo con su orden. La rama **ya tiene push** (`origin/feat/URB-30-34-HU-27-HU-34-oportunidades`); **la PR todavía no existe** (la abre Pablo). Al integrar HU-44, revisar DT-105.
- **Avisar a Sebas:** ejecutar `migrate` (`opportunities.0001`); el cambio en `settings.py` es una línea en `INSTALLED_APPS`.

### Estado anterior (2026-10-28, noche)

- **PR #6 (tarea 3) fusionada** en `develop` (`44ccd2e`).
- **Rama `feat/URB-10-11-motor-avaluos`** (desde `develop`), en 7 commits:
  - `2368420`: docs (DS-21 aprobada, DS-22, DS-23);
  - `739f7a7`: fase 1, núcleo;
  - `0b158da`: fase 2, θ versionado;
  - `97bb755`: fase 3, comparables sintéticos;
  - `ca3542a`: fase 4, HU-04 y HU-06 en el backend;
  - `ba466b8`: fase 5, I-11 e I-12;
  - el commit del handoff y del ajuste de I-11.
- **Pruebas:** suite **88/88 OK**; `makemigrations --check` sin cambios; `tsc` y `next build` exit 0; `eslint`: **2 errores previos de DT-24, ninguno nuevo** (corregido el 2026-10-29: `npx eslint .` → 2 errores y 4 avisos en `login/page.tsx:49` y `dashboard/page.tsx:233`, que vienen de `28d117fd` y `2c8d4c45`, ambos anteriores a esta rama).
- **Validación visual pendiente:** V-20 a V-25. *(Hecha el 2026-10-29/30: ver "Estado actual".)*
- **DT-65:** resuelto en la copia de Pablo (DS-24). La propuesta para sacar la BD del repositorio está en [Seguridad §5.3](docs/handoff/URBANEX_SEGURIDAD_Y_DEUDA.md#53-dejar-de-versionar-dbsqlite3-y-media-inf-03-dt-70-dt-02-n-04) y **no se ejecutó** (N-04).
- **Hallazgos nuevos:** DT-74 (un borrador impide recalcular), DT-75 (la antigüedad del dato se mide con `updated_at`) y DT-76 (I-11 muestra datos de mercado de otros asesores).
- **Preguntas para el tutor:** C-02 frente a RF-11, la superficie en viviendas y el resto, en la conversación del 2026-10-28.
- **Avisar a Sebas:**
  - verificar que la base sea SQLite local antes de `migrate`; ejecutar `setup_comparables_demo` solo en desarrollo;
  - inutilizar las 3 cuentas publicadas en su copia (DT-65);
  - no se tocó ningún archivo compartido de GPS §3.

## Estado anterior (2026-10-27)

- **PR #2 (`feat/URB-15-HU-53-proceso-publicacion` → `develop`) fusionada el 2026-10-27 a las 13:19 (hora local, `ddf4223`).** Evidencia del PR: 52/52 pruebas automáticas y pruebas manuales por **Postman** (publicar sin avalúo → 400; borrador → calibrar → aprobar). **No hubo validación en la interfaz:** HU-08 y HU-53 siguen con la parte funcional y la visual **Pendientes** (ver la sección de validaciones de arriba).
- El último commit de ese PR (`ef43c52`) versionó `backend/db.sqlite3` y 3 `.pyc`: registrado en **DT-02**. No se ejecutó `git rm --cached` (depende de N-04).
- **Rama actual:** `feat/URB-13-HU-08-pantalla-avaluo`. Con URB-15 ya en `develop`, se integra ahora por PR (DS-09). La fusión de prueba con `origin/develop` no tiene conflictos (`git merge-tree` → exit 0; `develop` solo trae los 4 binarios de `ef43c52`, que esta rama no toca).
- **Línea base 2026-10-27:** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **52/52 OK**.
- **Respuestas de Pablo a las 7 preguntas del 2026-10-27:** registradas como DS-14 a DS-18 en [Deuda técnica §4](docs/handoff/URBANEX_DEUDA_TECNICA.md#4-decisiones-tomadas-sesión-2026-10-24-aprobadas-por-pablo).

### Seeder (2026-10-27, rama `chore/DT-14-seeder-datos-demo`)
- La PR #3 (URB-13) se fusionó en `develop` el 2026-10-27 a las 21:18 UTC (`45250ec`). La rama del seeder sale de ese `develop`.
- **`817da84` (FX-15):** comando `pipenv run python manage.py setup_demo_data` (`backend/apps/users/management/commands/setup_demo_data.py`) según DS-17. Uso y propiedades en la **Preparación** de la sección de validaciones.
- **Pruebas:** 6 nuevas (`SetupDemoDataCommandTests`): sin `DEMO_PASSWORD` falla; con `DEBUG=False` se niega; roles, `is_staff` y contraseña; las 4 propiedades en captación con los requisitos esperados (`get_missing_publication_requirements`) y sin valor sugerido; repetir no duplica y actualiza la contraseña; no aprueba un borrador abierto. `manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **58/58 OK**; `makemigrations --check` → sin cambios.
- **No ejecutado** sobre la BD local de Pablo: crea registros que no se pueden borrar y modifica `db.sqlite3` (rastreado, DT-02). Lo ejecuta Pablo al preparar la validación.
- Hallazgo nuevo: **DT-54** (Pillow no está en el `Pipfile`).

### Tarea 5: seguridad e infraestructura (2026-10-27, rama `docs/DT-42-seguridad-y-deuda`)
- **Solo documentación, sin cambios de código ni de configuración.** Nuevo [`URBANEX_SEGURIDAD_Y_DEUDA.md`](docs/handoff/URBANEX_SEGURIDAD_Y_DEUDA.md), **publicable**: sin pasos de explotación. Los detalles de reproducción se guardan en privado, fuera del repositorio.
- **Contenido:**
  - inventario SEC-01 a SEC-12 e INF-01 a INF-04, cada uno con categoría, componente, severidad, estado y plan;
  - control de acceso;
  - JWT (recomendación B para D-05, sin implementar);
  - entradas y archivos;
  - DT-42 (POR CONFIRMAR);
  - base de datos y almacenamiento (objetivo del contexto maestro §2; momento y proveedor POR CONFIRMAR);
  - dejar de versionar `db.sqlite3`/`media/`;
  - requisitos previos al despliegue.
- **⛔ Regla DS-20:** ningún despliegue, tampoco el de demostración, con riesgos Altos abiertos.
- **DS-19:** despliegue de demostración aprobado por el tutor (aprox. 2026-10-20), fuera de la infraestructura de la empresa. **✅ Servicios confirmados por Pablo: Vercel + Render + Supabase** (las del contexto maestro §2); el momento del despliegue sigue POR CONFIRMAR.
- **⚠️ ¡ACCIÓN PARA PABLO! (DT-65):** la `db.sqlite3` versionada en el repositorio público contiene credenciales cifradas de cuentas de desarrollo. Cambia esas contraseñas (y donde las reutilices).
- **Nuevos en Deuda técnica:** DT-61 a DT-71 (sección "Seguridad e infraestructura"), DS-19 y DS-20. **Ampliados:** DT-10, DT-20, DT-39 y DT-42.

### Orden acordado (2026-10-27)
1. ~~**PR de URB-13 → `develop`**~~ Fusionada (PR #3).
2. **Seeder** `setup_demo_data` (DT-14, DS-17): **hecho** en `chore/DT-14-seeder-datos-demo` (`817da84`). En la misma rama: Pillow declarado en `Pipfile`/`Pipfile.lock` (cierra DT-54) y registro de la validación. Falta la PR hacia `develop`.
3. ~~**Validación visual de Pablo**~~ **Hecha el 2026-10-27:** V-01 a V-12 aprobadas; **DT-40 cerrado**. Hallazgos: DT-25 (actualizado), DT-55 a DT-60 y N-05 (pregunta para el tutor). HU-08 completa: **POR CONFIRMAR** hasta el plazo de D-04 (2026-10-28, 08:00; ver arriba).
4. **Tarea 3:** modales/avisos con Tailwind en `dashboard/page.tsx` + `GET …/publication-requirements/` en el Expediente (DS-15). **Hecha el 2026-10-27** en `feat/URB-15-HU-53-modales-requisitos` (desde `develop` `7a43bad`), en 4 commits:
   - `5e68dce`, fase 1: endpoint + 6 pruebas + tipo TS;
   - `cf62881`, fase 2a: componente `Dialog`;
   - `3bda58f`, fase 2b: dashboard;
   - `a3a8f13`, fase 3: DT-60 y DT-58.

   Backend **64/64 OK**; `tsc` y `next build` OK; `eslint` solo con el error previo de DT-24. **Avisar a Sebas:** se tocaron `users/views.py`, `users/urls.py` y `dashboard/page.tsx`.

   **Validación visual hecha el 2026-10-28:** V-13 a V-18 aprobadas (Pablo, `asesor.demo`). Se cierran DT-58 y DT-60. Hallazgos: DT-72, DT-73 y evidencia nueva para N-05. Línea base antes de preparar la PR: `manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **64/64 OK** (2026-10-28). Siguiente paso: la PR hacia `develop`, que abre Pablo en GitHub (DT-53).
5. **Tarea 5:** `docs/handoff/URBANEX_SEGURIDAD_Y_DEUDA.md` (incluye las opciones de DT-42). **Hecha el 2026-10-27** en `docs/DT-42-seguridad-y-deuda` (desde `develop` `47b59ce`, tras fusionar la PR #4 del seeder); ver "Tarea 5" abajo.
6. **Motor de avalúos (DS-21, DS-22, 2026-10-28)**, en la rama `feat/URB-10-11-motor-avaluos`, por fases:
   1. núcleo puro;
   2. θ versionado (`EngineParameters`);
   3. comparables sintéticos (DS-23);
   4. backend de HU-04 y HU-06;
   5. pantalla I-11 y resultado en I-12.
7. **Tarea 4:** filtros del catálogo P-02 (HU-10 / URB-16, adelantada) solo con los campos existentes (DS-16). **Se pospone hasta después del motor (DS-22).** **(2026-10-30) Se pospone otra vez, hasta después del primer corte de EP-5 (DS-26).**
8. **EP-5 "Seguimiento de oportunidades", primer corte (DS-26, 2026-10-30):** HU-27 (I-07) y HU-34 (I-06) en `feat/URB-30-34-HU-27-HU-34-oportunidades`. La máquina de estados de RF-06 (HU-29, HU-31, I-06A) va en un corte posterior.

Las tareas 4 a 6 empiezan después de fusionar la PR del seeder, cada una en su rama desde `develop` (DS-14).

---

## Sesión anterior (2026-10-25)

- **Sprint según el backlog definitivo:** EP-2, Sprint 2 (URB-13 / HU-08, pantalla I-12) para desbloquear HU-53 (DT-40).
- **Rama:** `feat/URB-13-HU-08-pantalla-avaluo`, creada desde `feat/URB-15-HU-53-proceso-publicacion` (commit `4b9e52b`) por decisión de Pablo (**DS-09**), porque `develop` aún no tiene `apps.appraisals`. **Subida a `origin` el 2026-10-25** (`git push -u`, con las fases 1 y 2, antes de empezar la fase 3). PR sin abrir. Orden de integración: primero la PR de URB-15 y después la de URB-13.
- **Línea base al iniciar:** `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **52/52 OK**; `npx tsc --noEmit -p .` → exit 0.

### Terminado en la sesión 2026-10-25

| Commit | Fase | Cambio | Evidencia |
|---|---|---|---|
| `161f845` | 1 | `frontend/types/appraisal.ts` (contrato de `Appraisal` y del 400 de publicar) + `authFetch`/`ApiError` en `frontend/lib/api.ts` (FX-12) | `tsc` exit 0; `eslint` sobre los 2 archivos exit 0; backend 52/52 OK |
| `af9b416` | 2 | Pantalla **I-12** en `/dashboard/properties/[id]/appraisal` (FX-13): "Iniciar avalúo" explícito, "Precio actual de publicación" gris deshabilitado, tarjeta del motor sin valor sugerido, calibración (PATCH), aprobación con confirmación, solo lectura, reevaluación e historial. `dashboard/page.tsx` **sin tocar** | `tsc` exit 0; `eslint` sobre la página exit 0; `npx next build` exit 0 con `ƒ /dashboard/properties/[id]/appraisal`; backend 52/52 OK |
| `4c9b699` | — | Handoff tras las fases 1 y 2: Deuda técnica, GPS, Estado de procesos, Avance de épicas, Guía, Estándares, Auditoría y este archivo | — |
| `3783919` | 3 | `dashboard/page.tsx` (archivo compartido, commit propio, FX-14): botón "Avalúo" hacia I-12; fila "Avalúo aprobado" del Expediente con datos reales; `missing_requirements` como lista sobre la tabla (con "Ir al avalúo"); "Publicar" solo en `captacion` (DT-46); clave `reservador` (DT-47) | `tsc` exit 0; `eslint` solo con el error previo de DT-24 (también presente en `HEAD`); `next build` exit 0; backend 52/52 OK |
| (este commit) | — | Handoff tras la fase 3 | — |

- **No ejecutado:** validación visual ni prueba en el navegador; los servidores no estaban levantados durante la sesión (`localhost:3000` y `127.0.0.1:8000` sin respuesta, comprobado antes de la fase 2 y después de la fase 3).
- **Sin migraciones ni cambios de backend** en esta sesión.

### Decisiones aprobadas por Pablo (detalle en Deuda técnica §4)
- **DS-09** Rama apilada sobre URB-15 (excepción a "ramas desde `develop`").
- **DS-10** Ruta `/dashboard/properties/[id]/appraisal`: el avalúo pertenece a la propiedad.
- **DS-11** Botón explícito "Iniciar avalúo" (crea un registro con folio que no se borra).
- **DS-12** "Precio actual de publicación" visible como referencia en un campo gris deshabilitado, para no confundirlo con el motor (D-04).
- **DS-13** Página nueva (fase 2) y archivo compartido (fase 3) en commits separados; la fase 3 va después de la fase 2.
- Corrección de Pablo registrada en Estándares §3: en Client Components `useParams()` devuelve el objeto directamente, sin `await`.

### Hallazgos nuevos registrados en Deuda técnica
- **DT-45 (P2):** `frontend/CLAUDE.md` apunta a `@AGENTS.md`, que se eliminó: la IA del frontend no recibe instrucciones.
- **DT-46 (P2):** el dashboard mostraba "Publicar" en estados que el servidor rechaza con 409. **Resuelto en la fase 3.**
- **DT-47 (P3):** `STATUS_LABELS` del dashboard usaba `reservado`; el backend guarda `reservador`. **Resuelto en la fase 3.**
- **DT-50 (P3, fase 3):** los enlaces "Abrir avalúo" / "Ir al avalúo" salen de la página y descartan los cambios sin guardar del modal.
- **DT-48 (P3):** I-12 muestra "Iniciar avalúo" aunque la propiedad no sea tuya (el servidor responde 400; no hay fuga de datos).
- **DT-49 (P3):** en PowerShell 5.1, `git commit -m` con comillas dobles falla; usar `git commit -F`.
- Actualizados: **DT-23** (el build confirma que se usa `next.config.mjs`; el `.ts` está vacío), **DT-26** y **DT-22** (en parte resueltos con `authFetch`), **DT-37** (I-12 sin pruebas automáticas), **DT-40** (fases 1 y 2 hechas).

### Validaciones pendientes (requieren a una persona)
Las validaciones de esta sesión se movieron, con pasos y resultado esperado, a la sección **"Validaciones pendientes de Pablo"** al inicio de este archivo (V-01 a V-12). Al 2026-10-27 **seguían sin hacerse**: no se hicieron el 2026-10-26 porque no hay usuario asesor (DT-14).

### Próxima tarea (de esa sesión; la vigente está en "Estado actual")
1. ~~Fase 3 de DT-40~~ Hecha el 2026-10-25 (`3783919`).
2. Registrar el resultado de las validaciones de Pablo (quién, cuándo, qué se vio) y, si pasan, cerrar DT-40 y marcar como validados los criterios de HU-08 y HU-53 en Avance de épicas.
3. ~~Abrir las PR en orden: URB-15 → `develop`~~ (fusionada el 2026-10-27) y después URB-13 (DS-09). Tras fusionar, cada copia verifica la base seleccionada antes de aplicar migraciones locales; nunca contra Supabase. **Avisar a Sebas** de que la fase 3 modificó `dashboard/page.tsx`.
4. Decidir DT-45 (qué hacer con `frontend/CLAUDE.md`) y DT-23 (borrar `next.config.ts`).
5. Resolver DT-39 junto con C-08.

---

## Sesión anterior (2026-10-24)

- **Sprint según el backlog definitivo:** trabajo de EP-2 que adelanta el Sprint 2 (HU-08) y el Sprint 3 (HU-53).
- **Rama:** `feat/URB-15-HU-53-proceso-publicacion` (desde `develop`; **subida a `origin` el 2026-10-24, PR todavía sin abrir**).
- **Historias trabajadas en la sesión:**
  - URB-05 / HU-01: cierre de **DT-07** (catálogo público).
  - URB-13 / HU-08: **modelo base inmutable** de avalúos (sin motor, D-04).
  - URB-15 / HU-53: **bloqueo de publicación** sin requisitos (cierre de DT-08).

### Terminado en la sesión 2026-10-24

| Commit | Cambio | Evidencia |
|---|---|---|
| `2817dcd` | **DT-07:** un anónimo solo ve `disponible`/`reservador` en la lista; el detalle de una ficha en captación responde 404. El dueño y el admin siguen viéndola | 3 pruebas nuevas en `apps.users.tests` |
| `58b968c` | **HU-08:** app `apps.appraisals` con `Appraisal` (§7 + `status` BORRADOR→APROBADO + `approved_at`), inmutabilidad idéntica a `Document`, 3 restricciones de BD, placeholder manual (`# TODO: Implementar motor de cálculo HITL`), API `/api/appraisals/` (list, retrieve, create, PATCH de calibración, `approve/`; sin PUT ni DELETE), admin de solo lectura | 18 pruebas en `apps.appraisals.tests`; `makemigrations --check` sin cambios |
| `cca371e` | **HU-53:** `PropertyPublishView` solo publica desde `captacion` (409 en otro caso) y responde 400 con `missing_requirements` si falta foto, `CORRETAJE` vigente no rechazado o avalúo `APROBADO`; todo en transacción con `select_for_update` | `test_publish_property_permission` reescrita + 7 pruebas de rechazo |
| `d33b698` | Handoff actualizado: Estado de procesos, Deuda técnica, GPS, Avance de épicas, Guía de continuidad, DoD (comando de pruebas) y esta directiva | — |
| (commit de DT-09, ver `git log`) | **DT-09 (P0) resuelto (FX-11):** `status` en `read_only_fields` de `PropertySerializer`; `POST` crea siempre en `captacion` y `PATCH` ignora `status`. `PropertyPublishView` queda como única vía hacia `disponible` | `test_patch_cannot_change_status`, `test_create_ignores_status`; 52/52 OK |

### Pruebas ejecutadas y resultado
- `pipenv run python manage.py test apps.users.tests apps.documents.tests apps.appraisals.tests` → **52/52 OK** (15 users + 19 documents + 18 appraisals), tras cerrar DT-09.
- Línea base al iniciar la sesión: `apps.users.tests apps.documents.tests` → 22/22 OK.
- `pipenv run python manage.py makemigrations --check --dry-run` → sin cambios.
- **No ejecutado:** validación visual en el navegador de ninguno de los tres cambios (pendiente; ver abajo).

### Migraciones / endpoints nuevos
- Migración `appraisals/0001_initial`. **Aplicada en la BD local de Pablo el 2026-10-24** (`showmigrations appraisals` → `[X] 0001_initial`). Su `db.sqlite3` cambió pero **no se sube** (DT-02). Antes de `migrate`, verificar que el motor sea SQLite local; nunca ejecutar contra Supabase. Si una copia local carece de la tabla, aplicar allí las migraciones para que `/api/appraisals/` y la publicación funcionen (DT-43).
- `GET/POST /api/appraisals/`, `GET/PATCH /api/appraisals/<uuid>/`, `POST /api/appraisals/<uuid>/approve/`.
- Cambio de contrato: `POST /api/auth/properties/<id>/publish/` ahora puede responder **400** `{detail, missing_requirements[{code, message}]}` o **409** (no está en captación).
- Archivos compartidos tocados: `backend/config/settings.py` (`INSTALLED_APPS`) y `backend/config/urls.py`, una línea cada uno. **Avisar a Sebas.**

### Decisiones aprobadas en la sesión (detalle en Deuda técnica §4)
- **DS-01** `Appraisal` con ciclo BORRADOR → APROBADO; aprobado = inmutable.
- **DS-02** Sin motor (D-04): `suggested_value = NULL`, `is_manual_fallback = True`, confianza `BAJO`. Nunca un valor ficticio.
- **DS-03** Todos los campos del §7 creados ya.
- **DS-04** Corretaje válido para publicar = versión vigente, no vencida y no `RECHAZADO` (`PENDIENTE` sí sirve). **Cierra N-01.**
- **DS-05** Avalúo: lo crean, calibran y aprueban el asesor dueño o el admin.
- **DS-06** Se permiten avalúos nuevos sobre propiedades publicadas (reevaluación); un solo borrador abierto por propiedad.
- **DS-07** Publicar es solo `captacion → disponible`.
- **DS-08** El filtro público usa `'reservador'` (errata DT-16) sin tocar `models.py`.

### Hallazgos nuevos registrados en Deuda técnica
- ~~**DT-09 subió a P0**~~ **Resuelto el mismo día (FX-11).** Efecto colateral registrado: HU-09 (retirar con motivo) ya no puede hacerse por PATCH y necesitará su propia acción; reglas de `status` en `validate()` quedan latentes (DT-44).
- **DT-39 (P1):** un usuario autenticado con rol `cliente` todavía ve propiedades en captación.
- **DT-40 (P1):** **bloqueo funcional esperado de HU-53**: sin pantallas I-11/I-12 un avalúo solo se aprueba por la API, así que hoy **no se puede publicar desde la interfaz**. Es el comportamiento correcto del proceso.
- **DT-41:** el comando de pruebas ahora incluye `apps.appraisals.tests`.
- **DT-42:** formato del `folio` POR CONFIRMAR. **DT-43:** migración aplicada en la copia SQLite local de Pablo; cada copia verifica el motor antes de aplicar migraciones y nunca las ejecuta contra Supabase.

### Validaciones pendientes (requieren a una persona)
Movidas a la sección **"Validaciones pendientes de Pablo"** al inicio de este archivo (V-01, V-02, V-11 y V-12).

### Bloqueos
- **D-04** (fórmula del motor) sigue abierta: bloquea HU-06 y el cálculo de HU-08.
- HU-53 y HU-01 ya no tienen bloqueos técnicos de backend; falta validación en la UI (DT-40) y DT-39.

### Próxima tarea (de esa sesión; la vigente está en "Estado actual")
1. **Abrir el PR** de `feat/URB-15-HU-53-proceso-publicacion` (ya en `origin`) hacia `develop`, revisarlo y fusionarlo con autorización del responsable de integración. Tras fusionar, cada copia verifica el motor y aplica migraciones solo a su base local de desarrollo, nunca a Supabase.
2. ~~Cerrar DT-09 (P0)~~ Hecho el 2026-10-24 (FX-11).
3. **Pantalla I-12** (calibrar y aprobar avalúo) + `frontend/types/appraisal.ts` en una ruta nueva; conectar la fila "Avalúo aprobado" del Expediente y mostrar `missing_requirements` al publicar (DT-40).
4. Resolver DT-39 junto con C-08 (¿se mantiene el rol `cliente`?).

---

## Historial

### Pendientes del 2026-10-28 (pausa de Pablo el 2026-10-27 por la noche; archivado el 2026-10-29)
1. ~~**⏰ 08:00 — D-04:** ¿llegó la fórmula del motor?~~ **No llegó. Plan B activado por Pablo el 2026-10-28:** la propuesta [DS-21](docs/handoff/URBANEX_DS-21_MOTOR_AVALUOS.md) **se aprobó el mismo día con carácter provisional** (D-04 resuelta provisionalmente). El motor se implementa en `feat/URB-10-11-motor-avaluos`.
2. ~~**🧪 URGENTE — Validaciones V-13 a V-18**~~ **Hechas el 2026-10-28 (15:30–16:05): las 6 aprobadas**, registradas en "Ronda 2". Queda V-19 (corta).
3. ~~**🔑 DT-65:** cambiar las contraseñas de las cuentas de la `db.sqlite3` publicada~~ **Hecho en la copia de Pablo el 2026-10-28 (DS-24):** contraseñas inutilizables y sin superusuario. Falta la copia de Sebas.
4. ~~Abrir la PR de la tarea 3~~ **Fusionada el 2026-10-28 (PR #6).** **Nuevo orden (DS-22):** primero el motor (HU-04 y HU-06, con I-11) y después la tarea 4 (filtros P-02, DS-16).
5. **🧪 Ronda 3 (motor DS-21):** V-20 a V-25. Antes, verificar el motor; `migrate` y `setup_comparables_demo` se ejecutan solo en SQLite local de desarrollo. *(Sigue pendiente al archivar: ver "Pendiente ahora".)*

### Sesión anterior (registro hasta 2026-10-22)
- **Sprint:** Sprint 1
- **Historias:** URB-04 / HU-46 (sesión en cliente), URB-05 / HU-01 (registrar propiedad en captación), URB-08 / HU-05 (características y ubicación exacta).
- **Rama:** `develop` (fusionado y respaldado en `test`).
- **Terminado:**
  - Aislamiento de sesiones en el frontend con `sessionStorage` para token, email y rol (`HU-46`).
  - Identificador visual de sesión global en el `RootLayout` (`SiteNav`) y en el Dashboard.
  - Modal inteligente (detecta si usar `POST` para crear o `PATCH` para editar).
  - Carga de imágenes vinculadas al ID de la propiedad (`HU-01`).
  - Mapas interactivos con `Leaflet` (OpenStreetMap) para capturar `latitude` y `longitude` sin APIs de pago (`HU-05`).
  - Modal en 4 viñetas (Datos generales, Ubicación, Multimedia, Expediente) con validación por viñeta y previsualización de fotos (`HU-01`, `HU-05`).
  - Buscador de sectores con Nominatim + `flyTo` (`HU-05`).
  - Corrección: `Property` no tenía `latitude`/`longitude`. Agregado `terreno` a los tipos.
  - Modelo `apps.documents.Document` con versionado inmutable, sin borrado, 20 MB/PDF-imagen y validación solo Admin (`HU-03` modelo, `HU-37` regla).
  - API `/api/documents/` conectada a la viñeta Expediente (`URB-07 / HU-03`). Validación visual pendiente.
- **Pruebas de entonces:** pruebas manuales de UI en el Dashboard; corrección del error de hidratación al anidar el mapa; `ssr: false` para el mapa; manejo visual del 401; `apps.documents.tests` 19/19 OK; `apps.users.tests` con 4 errores preexistentes (corregidos después: FX-02).
- **Migraciones de entonces:** `users/0006` (latitude, longitude, terreno) y `documents/0001_initial`.
- **Decisiones aprobadas:** Leaflet en lugar de Google Maps (costos); nombres de campos en inglés (`latitude`, `longitude`) para alinear JSON y modelo.

### V-46 · HU-10 — Catálogo con filtros y paginación

**Pendiente.** ID comprobado antes de usarlo en `origin/develop` y las demás referencias remotas mediante `git show <ref>:Project_Progress.md` tras el fetch del 2026-11-11; sin coincidencias anteriores de V-46. No modifica V-45 de HU-09. Los puntos siguientes corresponden al alcance DS-16 aprobado; el cotejo con los criterios literales del Anexo 2 está Pendiente.

Sustituido: la tabla ya está completa (2026-11-13). La validación humana de Reservado continúa Pendiente, diferida a HU-35.

1. Abrir `/properties` como visitante. Confirmar filtros legibles en móvil y escritorio, operación deshabilitada, solo Disponible/Reservado y etiqueta «Reservado».
2. Combinar tipo, ubicación, precio mínimo/máximo, dormitorios/baños mínimos y superficie; confirmar resultados acordes. Probar los límites exactos y limpiar filtros. La URL debe conservar la búsqueda al recargar o compartirla.
3. Con más de 20 coincidencias, avanzar y retroceder; confirmar 20 en la primera página, filtros conservados, conteo correcto y sin repetidos. Al cambiar filtros, volver a la primera página.
4. Probar búsqueda sin coincidencias; con un catálogo realmente vacío, comprobar «No hay propiedades disponibles por ahora.» (DT-118). No retirar ni alterar datos compartidos para esta prueba; usar datos locales preparados por Sebas.
5. Probar URL con rango de precio invertido, tipo inválido o número no válido; confirmar mensaje junto al campo y posibilidad de corregir. Abrir `?page=999` y volver a la primera página. Comprobar navegación por teclado y foco visible.
6. Verificar la tarjeta, acceso a ficha y título/descripción del catálogo. Con el servicio inaccesible, comprobar el mensaje de reintento. La comprobación del agente por renderizado simulado no cubre navegador ni integración en vivo.

**Evidencia humana:** una por criterio del Anexo 2 cuando se coteje, guardada localmente en `evidence/HU-10/`; para Nivel 2 agregar video/GIF de flujo completo (DS-35). Solo Sebas u otra persona completa la tabla con quién, fecha, hora, observación y ruta. No se adjuntan capturas al repositorio.

| Quién | Fecha | Hora (Guayaquil) | Qué vio exactamente | Evidencia local | Resultado |
|---|---|---|---|---|---|
| Sebas | 2026-11-13 | 15:23 | Catálogo con 26 propiedades y tarjetas visibles; apertura de la ficha del Ejemplo 22 con sus características y precio. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/01-catalogo.png | Aprobado |
| Sebas | 2026-11-13 | 15:24 | Filtros combinados Casa, 3+ habitaciones y precio máximo de 151.600 USD: aparecen dos propiedades compatibles, de 145.000 y 125.000 USD. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/02-filtros.png | Aprobado |
| Sebas | 2026-11-13 | 15:26 | Orden Precio: menor a mayor aplicado; las primeras tarjetas muestran 85.000, 90.000 y 95.000 USD. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/03-orden.png | Aprobado |
| Sebas | 2026-11-13 | 15:27 | Navegación a página 2 de 2 con 22 coincidencias; conserva filtros de habitaciones y baños y orden ascendente. Muestra las dos propiedades restantes, de 200.000 y 285.000 USD. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/04-pagina.png | Aprobado |
| Sebas | 2026-11-13 | 15:28 | Búsqueda zzzzz sin coincidencias: muestra cero propiedades y el mensaje para cambiar valores o limpiar filtros. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/05-vacio.png | Aprobado |
| Sebas | 2026-11-13 | 15:29 | Precio mínimo 200 y máximo 100: muestra el error «El precio máximo debe ser mayor o igual al mínimo» y permite corregir los valores. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/06-error.png | Aprobado |
| Sebas | 2026-11-13 | 15:30 | Vista estrecha del catálogo con búsqueda, botón Filtros, conteo, selector de orden y tarjetas legibles. Comprobación realizada y aprobada por Sebas. | evidence/HU-10/07-movil.png | Aprobado |
| Sebas | 2026-11-11 | 15:31 | El catálogo sin propiedades mostró «No hay propiedades disponibles por ahora.». La captura corresponde al diseño anterior y documenta ese comportamiento. | evidence/HU-10/01-catalogo-vacio.png | Aprobado |
| Sebas | 2026-11-11 | 15:34 | Con el servicio inaccesible, el catálogo mostró «No pudimos cargar el catálogo. Intenta nuevamente en unos momentos.» y un enlace de recuperación. La captura corresponde al diseño anterior. | evidence/HU-10/06-django-caido.png | Aprobado |

**Confirmación humana (2026-11-13):** Sebas aprobó expresamente en la conversación las siete comprobaciones del catálogo actual y las dos pruebas anteriores de catálogo vacío y servicio inaccesible. Estas últimas corresponden al diseño anterior.

**Aclaración de alcance:** según indicación expresa de Sebas en esta conversación, la referencia al Anexo 2 no se utiliza como fuente de aceptación para esta entrega de HU-10, porque no hay un documento vigente disponible. Se toma como referencia el contexto maestro, HU-10/URB-16, la decisión DS-16 y las ampliaciones aprobadas durante esta tarea. Esta aclaración sustituye el pendiente de cotejo con Anexo 2 para esta validación; no modifica por sí sola las reglas generales del repositorio.

**Decisión de Pablo, 2026-11-13, auditoría §11 del PR #27:** para HU-10 se acepta como referencia de criterios el backlog del contexto maestro (filtros combinados, paginación, estados visibles y SEO), DS-16 y las ampliaciones aprobadas; el cotejo con el Anexo 2 queda **POR CONFIRMAR**, como en el lote 2. Esta decisión prevalece sobre las aclaraciones anteriores que lo descartaban como pendiente; no se crea un DS aquí, pues Pablo lo registra en su PR.

**Ampliación de pasos V-46 tras usabilidad (2026-11-11, Pendiente):**

- Recargar `/dashboard/availability` como admin, seleccionar asesor.demo y repetir como asesor en Mi disponibilidad. Debe cargar sin 500; puede mostrar cero franjas porque no se agregaron horarios. El endpoint respondió 200 en pruebas del agente, pero la pantalla necesita comprobación humana.
- Para paginación abrir `/properties?location=DEMO+HU10`. Hay 24 ejemplos: 20 tarjetas en página 1 y 4 en página 2; probar Siguiente/Anterior y cambiar un filtro desde página 2 para volver a la 1. Las dos publicaciones originales siguen disponibles; no forman parte de esa búsqueda.
- En escritorio comprobar filtros a la izquierda y resultados a la derecha. A 375 px comprobar botón Filtros: abrir/cerrar, teclado, selección de mínimos y búsqueda; tarjetas sin desplazamiento horizontal. Los errores de URL deben abrir el panel para corregirlos. Esta comprobación no requiere más datos.
- Probar precios `285000`, superficie `95,5` (normaliza a punto), campos vacíos y cero. Letras, negativos y notación como `1e3` no deben entrar en los campos del formulario. Los valores de ejemplo no son filtros activos. Los enlaces manipulados manualmente siguen validados por el servidor.
- La base sigue sin Reservado. Ese caso conserva Pendiente; los ejemplos se publicaron por HU-53 y no se crearon reservas ficticias. No se puede marcar V-46 completa por las pruebas automáticas.

Mantener la tabla humana de V-46 vacía hasta que Sebas registre sus observaciones, fecha, hora y evidencia reales. No se transcribe el reporte de publicaciones como aprobación global.

Sustituido: la tabla ya está completa (2026-11-13). La validación humana de Reservado continúa Pendiente, diferida a HU-35.

**V-46 — pasos vigentes tras barra superior (2026-11-11, validación humana Pendiente):** esta ampliación supersede las instrucciones anteriores de panel lateral. Las cuatro capturas barra-superior-*.png son del agente y no llenan la tabla humana.

1. En escritorio, confirmar barra superior y grid de ancho completo. Desplazarse y comprobar que la barra permanezca debajo de la navegación. A 1600 px se esperan cinco columnas; el número disminuye con el ancho. La imagen debe conservar 4:3 y título/ubicación deben ser legibles o consultables al abrir la ficha.
2. Buscar DEMO HU10 desde la lupa o Enter. Abrir Precio: mover ambos controles y escribir límites exactos, incluido un valor mayor a 5 millones. La escala debe ampliarse sin recortar el importe. Vacío significa sin límite. Probar mínimo mayor a máximo: debe mostrar error sin aplicar ni cerrar.
3. Desde página 2, aplicar un precio válido: conservar ubicación, volver a página 1 y actualizar resultados. Probar Cancelar y Escape después de editar: URL y resultados deben conservarse; el foco debe volver al botón que abrió el panel.
4. Probar pills de habitaciones/baños (mínimos), grid de tipos reales y superficie en Más filtros. Aplicar un grupo no debe cambiar otros filtros aplicados. Quitar una etiqueta y Limpiar todo deben actualizar URL/resultados sin dejar filtros ocultos.
5. A 375 y 320 px, comprobar búsqueda y botón Filtros, abrir el diálogo, recorrer todo con teclado/desplazamiento, aplicar/cancelar y cerrar con Escape. Verificar que ningún control ni tarjeta provoque desplazamiento horizontal. Operación sigue deshabilitada; no hay controles ficticios para campos ausentes.
6. Completar los casos vigentes de estados públicos, errores/servicio caído, metadatos y paginación de 20. Reservado humano y cotejo literal del Anexo 2 conservan Pendiente; no se crearon reservas sobre la base local.

Registrar solo observaciones humanas reales en la tabla V-46 con quién, fecha, hora Bogotá y evidencia local. No se marca el rediseño aprobado por inferencia de las pruebas del agente.

**V-46 — pasos vigentes del slider doble/histograma/parqueaderos (2026-11-12, Pendiente):** esta nota supersede las referencias anteriores a dos controles de rango independientes y a un máximo visual inicial de 5 millones. No modifica observaciones humanas previas ni declara una aprobación nueva.

1. Abrir /properties sin filtros y Precio. Verificar una sola pista y dos controles, mínimo y máximo; en esta SQLite, sin otros filtros, deben partir de 85000 y 285000 USD. El histograma debe indicar 26 propiedades aunque la página muestre 20. Las barras reflejan datos reales, no una campana dibujada.
2. Mover mínimo hacia la derecha y máximo hacia la izquierda con ratón y en celular. Deben avanzar de 100 en 100 USD sin cruzarse. Tab debe permitir enfocar cada control; flechas ±100, PageUp/PageDown ±1000, Home/End hasta los extremos permitidos sin cruzar el otro. Si ambos coinciden, el teclado y los inputs deben permitir ampliar otra vez.
3. Escribir importes exactos con centavos y uno fuera del rango original. Los inputs deben conservarlos; la pista se ajusta y no recorta el importe. Cancelar/Escape conserva la búsqueda aplicada; Aplicar actualiza resultados/URL y reinicia la página. Un campo vacío sigue sin limitar.
4. Abrir Más filtros y seleccionar 2 o más parqueaderos. Aplicar: en los datos locales actuales deben quedar siete resultados; abrir Precio y comprobar distribución de siete. Cambiar el rango de precio no debe eliminar la distribución de los demás filtros. Quitar el chip de parqueaderos o Limpiar todo restablece búsqueda y gráfico.
5. Revisar chevron SVG y separación del texto en Precio, Habitaciones y baños, Tipo de propiedad y Más filtros. A 375 y 320 px confirmar que no haya desplazamiento horizontal y que el diálogo permita usar ambos controles, superficie y parqueaderos.
6. Buscar una ubicación inexistente y abrir Precio: mostrar ausencia de precios sin inventar barras. El caso de precio único está cubierto por prueba automática; si se comprueba visualmente, usar una búsqueda que tenga un solo precio sin modificar datos compartidos. No aprobar casos no observados.

Evidencia automática local del agente: slider-doble-desktop-20261112.png, slider-doble-mobile-20261112.png y parqueaderos-20261112.png en evidence/HU-10. Sirve como antecedente; Sebas completa la tabla humana solo con fecha/hora, observaciones y evidencia propias. Ascensor/mascotas/modelos se tratarán después; Reservado humano y Anexo 2 siguen Pendiente.

**V-46 — pasos vigentes de Sin preferencia y cantidades (2026-11-12, Pendiente):** supersede las instrucciones anteriores que llamaban mínimos a todas las cantidades de parqueaderos.

1. Abrir Habitaciones y baños sin filtros: ambos grupos deben tener Sin preferencia activo en fila propia y 1+/2+/3+/4+ debajo. Elegir 2+ en habitaciones exige al menos dos, sin restringir baños si sigue Sin preferencia. Cancelar no aplica cambios.
2. En Más filtros, Parqueaderos debe mostrar Sin preferencia/0/1/2/3+ como botones; Sin preferencia inicialmente activo. Elegir 0 y aplicar exige exactamente cero, no todos. En los datos locales actuales hay 12 coincidencias; chip Sin parqueadero y parking_spaces=0 en URL. Reabrir: cero sigue seleccionado.
3. Volver a Sin preferencia y aplicar: desaparece el parámetro de parqueaderos y se recuperan las 26 públicas actuales. Elegir 1 o 2 exige cantidades exactas; 3+ incluye tres o más. La base actual no tiene públicas con 3+; ese caso tiene prueba automática con datos aislados, sin simular validación visual humana.
4. Combinar con ubicación/precio y comprobar que el histograma siga la misma selección; al cambiar/aplicar desde página 2, volver a la 1. Limpiar todo elimina todos los filtros; habitaciones/baños/parqueaderos vuelven a Sin preferencia.
5. A 320/375 px verificar que la primera opción completa sea legible, números juntos y selección activa visible; probar teclado, Aplicar/Cancelar y Escape. Capturas del agente preferencias-*-20261112.png solo son antecedente local; la tabla humana requiere observación/fecha/hora/evidencia propias.

Cotejo literal Anexo 2, Reservado humano y validación humana global de V-46 siguen Pendiente. No se marcan aprobaciones ni se cambian porcentajes con esta nota.

**V-46 — pasos vigentes de orden e interfaz limpia (2026-11-13, Pendiente):** supersede la selección exacta de parqueaderos y los botones Sin preferencia anteriores. Sebas indicó no ofrecer cero y usar mínimos con +.

1. Elegir Ordenar: Precio menor a mayor y mayor a menor. Revisar también página 2: orden global, sin duplicados; cambiar orden desde página 2 debe volver a la 1 y conservar los filtros. Volver a Más recientes restaura el orden original. Cambiar/limpiar filtros conserva el orden elegido.
2. Abrir Habitaciones y baños sin filtros: ningún número seleccionado y sin botón Sin preferencia. Seleccionar 2+, repetir click para desmarcar y aplicar: no debe quedar parámetro ni restricción. Probar conservación de otros filtros y Cancelar.
3. Parqueaderos debe mostrar solo 1+/2+/3+, todos mínimos. En los datos actuales 1+ devuelve 14 propiedades. Repetir el activo lo desmarca; aplicar elimina parking_spaces. No se ofrece cero; enlaces antiguos con cero ya no buscan cantidades exactas, equivalen a sin restricción.
4. Abrir Precio: histograma y controles sin instrucciones de arrastre, campo vacío o conteo del panel; inputs con ejemplos numéricos. Al arrastrar/enfocar debe aparecer el importe junto al control. Errores reales siguen visibles; lectores de pantalla conservan etiquetas/instrucciones ocultas. La ausencia de precios no debe mostrar un tooltip con importe inventado.
5. Revisar ordenado, barra y diálogo a 320/375 px, sin desbordamiento. Pasos por operación (1000 renta/50000 venta) no se prueban todavía: operación sigue pendiente, paso actual 100 USD. Mantener pruebas de teclado, aplicar/cancelar/Escape, historial URL y estados públicos.

Capturas del agente orden-precio-tooltip-desktop-20261113.png, orden-catalogo-mobile-20261113.png y filtros-numeros-mobile-20261113.png en evidence/HU-10 solo son antecedente automático. La tabla humana sigue Pendiente hasta registro de Sebas con fecha/hora/observación/evidencia propias. Anexo 2 y Reservado humano conservan Pendiente; sin aprobación del agente ni recálculo de porcentajes.

Sustituido: la tabla ya está completa (2026-11-13). La validación humana de Reservado continúa Pendiente, diferida a HU-35.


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

### V-45 · HU-09 — Edición, retirada y reactivación de propiedades

**Aprobado por Sebas el 2026-11-10 a las 14:59 (Bogotá).** ID comprobado después de `git fetch origin` contra las referencias remotas disponibles; no se encontró otro encabezado V-45. Sebas completó la tabla personalmente con fecha, hora, observación y evidencia local; el agente no aprueba esta validación. Una evidencia por criterio: la prueba automática cubre estados y permisos y las capturas locales respaldan el criterio visual, sin datos reales.

1. Como asesor propietario, editar el título y precio de una propiedad publicada: guardar y comprobar los nuevos valores sin cambio de estado.
2. Pulsar Retirar en una Disponible: intentar confirmar sin motivo (debe mostrar error y conservar estado); escribir motivo y confirmar. Debe quedar No disponible, mostrar el motivo y dejar de aparecer en catálogo/ficha pública. Repetir desde Reservado si existe un dato de prueba adecuado.
3. Pulsar Reactivar: confirmar que vuelve a En captación y continúa oculta al público. Pulsar Publicar: si falta foto, corretaje vigente o avalúo aprobado, debe mostrar los requisitos; al completarlos, la publicación puede devolverla a Disponible.
4. Comprobar que no hay botones para asignar Vendido/Arrendado manualmente y que un asesor distinto no puede modificar la propiedad por API (esto último también tiene prueba automática).

| Quién | Fecha y hora | Qué observó | Resultado y ruta de evidencia |
|---|---|---|---|
| Sebas | 2026-11-10, 14:59 (Bogotá; hora de registro) | Realicé el recorrido manual hasta el punto 8: edición de título y precio conservada después de recargar y estado Disponible; retiro con motivo obligatorio, paso a No disponible y exclusión del catálogo público; reactivación a En captación manteniéndose oculta; publicación posterior con retorno a Disponible y aparición en el catálogo. | Evidencias locales: `C:/Users/mateo/Documents/Urbanex/evidence/HU-09/PropiedadActualizada.png`, `C:/Users/mateo/Documents/Urbanex/evidence/HU-09/RetiroPropiedad.png`, `C:/Users/mateo/Documents/Urbanex/evidence/HU-09/PublicarPropiedad.png` y `C:/Users/mateo/Documents/Urbanex/evidence/HU-09/ReplubicarPropiedad.png`. Resultado: Aprobado. |

**Regla recibida de Sebas (2026-11-09):** retiro solo desde Disponible o Reservado con motivo obligatorio; retorno de No disponible únicamente a En captación. El motivo se conserva al reactivar y se vuelve a validar la publicación por HU-53. La política sobre visitas/oportunidades existentes sigue como pregunta en Deuda técnica; no se implementan cancelaciones automáticas.

### DoD de trabajo — URB-09 / HU-09 (2026-11-09)

Casillas sin aprobación del agente; evidencia técnica en Estándares §4, registro de esta rama. Copiar al PR cuando se autorice su preparación.

| Punto | Evidencia / pendiente |
|---|---|
| Criterios Anexo 2 / Estado | HU-09: motivo y cambios de estado controlados; sin Vendido/Arrendado manual. Regla de reactivación indicada por Sebas en esta conversación |
| Proceso y contrato | POST withdraw con `{unavailability_reason: string}` no vacío; POST reactivate con `{}`; ambos responden 200 con DTO Property. 400 motivo inválido, 401 anónimo, 403 otro asesor, 404 inexistente, 409 estado no permitido |
| Reglas en servidor | Permiso dueño/admin, transacción y select_for_update; status sigue de solo lectura en POST/PATCH |
| Pruebas | 8 API nuevas y suite integrada 251 OK en SQLite; frontend 17/17 |
| TypeScript, ESLint, build | exit 0; ESLint conserva 2 avisos DT-24 |
| Migraciones | Pendiente DT-92: check exit 1 conocido; no se agregan migraciones |
| PostgreSQL | No ejecutado, DT-68, permitido en Nivel 1; obligatorio al cerrar lote/entrega |
| Errores/casos límite | Motivo ausente/vacío/espacios/null, permisos, estados finales, repetición, ocultación y requisitos de republicación cubiertos por PropertyWithdrawalApiTests |
| Validación de interfaz | Aprobada por Sebas en V-45, 2026-11-10 a las 14:59 (Bogotá); cuatro evidencias locales referenciadas en la tabla humana |
| Regresiones | Suite integrada completa 251 OK; concurrencia PostgreSQL No verificada |
| Docs y explicación | Handoff y nota de cierre de esta sesión; GPS explica conexión API/cliente |
| Auditoría y revisión | Pendientes antes del PR; esta sesión de implementación no es auditoría independiente |
| Git y archivos compartidos | views.py y dashboard/page.tsx incluidos en Fase 0; deben ir en commits separados cuando se autoricen. Sin commit/push en esta sesión |

### Preparación de revisión — correcciones HU-09 (2026-11-11)

**Título propuesto para el PR:** `feat(URB-09): permite retirar y reactivar propiedades con motivo privado`.

**Ramas propuestas:** `feat/URB-09-HU-09-actualizar-propiedad` → `develop`. Esta propuesta no constituye una orden para abrir el PR.

**Descripción propuesta:** HU-09 permite editar propiedades publicadas, retirarlas con motivo obligatorio y reactivarlas a En captación; volver al catálogo exige comprobar de nuevo los requisitos de publicación HU-53. Los cambios de estado se autorizan para propietario/admin y no permiten asignar Vendido/Arrendado manualmente. El motivo se conserva para la gestión interna y las respuestas públicas devuelven `null`. La actualización de avance conserva los registros históricos y agrega los resultados de HU-09 por separado.

**Cómo se conectan los cambios:** las rutas y vistas de retirada/reactivación usan los serializers de `backend/apps/users/`; el dashboard llama a esas acciones y actualiza la propiedad con la respuesta de la API. La corrección de esta sesión actúa solo en la representación de `PropertySerializer`: mantiene el contrato `string | null` que ya usa `frontend/types/property.ts`, por lo que no requiere editar el frontend. `backend/apps/users/tests.py` comprueba privacidad, conservación del motivo y acceso interno. Los documentos de handoff registran pruebas, alcance y pendientes; V-45 conserva la atribución humana existente.

| DoD / preparación | Evidencia o pendiente |
|---|---|
| Criterios y proceso de negocio | HU-09 en Estado de procesos: motivo obligatorio y cambios de estado controlados; estados finales sin asignación manual |
| Contrato backend/frontend | `PropertySerializer` y `frontend/types/property.ts`: motivo `string | null`; público `null`, acceso autenticado existente conservado |
| Reglas en servidor | `PropertyWithdrawalApiTests`: permisos, transiciones, errores y republicación; serializer restringe la representación pública |
| Pruebas unitarias e integración/API | Focalizadas 10 OK; suite completa 253 OK, exit 0, SQLite; comandos y resultados en Estándares §4 |
| TypeScript, ESLint, build y pruebas frontend | Revisión previa en esta sesión: TypeScript sin diagnósticos, ESLint exit 0 con 2 avisos DT-24, build exit 0, npm test 17/17; no hubo cambios posteriores de frontend |
| Migraciones | Pendiente: check exit 1 por DT-92; ninguna migración generada, aplicada o editada |
| PostgreSQL | No ejecutado (DT-68, permitido para Nivel 1; obligatorio para cierre de lote/entrega) |
| Casos límite y regresiones | 253 pruebas OK; privacidad comprobada en Disponible/Reservado, después de republicar y sin contexto de solicitud; motivo almacenado y acceso interno conservados |
| Documentación y evidencia | Progress, Estado, Avance, Deuda, GPS, Estándares y Seguridad actualizados; bloque histórico de EP-2 idéntico a `origin/develop` |
| Validación humana | V-45 existente de Sebas, 2026-11-10 14:59, conservada. Comprobación humana de la corrección: Pendiente |
| Archivos prohibidos, credenciales y migraciones históricas | Sin archivos prohibidos ni migraciones en el diff local de esta corrección; auditoría integral de rama/commits Pendiente |
| Integración, commits y push | Pendientes: integrar `develop` actualizado antes de pedir PR; commits por capa y archivos compartidos separados; mostrar staged antes de cada commit; requieren orden |
| Auditoría y revisión del otro integrante | Pendiente: auditoría de solo lectura en chat nuevo sobre el contenido final; esta implementación no la sustituye |

**Comprobación humana propuesta (Pendiente, sin aprobación del agente):** al gestionar una propiedad retirada, comprobar que propietario/admin siguen viendo el motivo en el panel; al reactivar y publicar, comprobar que el catálogo y la ficha públicos cargan y que sus respuestas no contienen el texto del motivo. Registrar quién, fecha, hora, observación y evidencia local si se realiza. No se modifica la tabla humana de V-45.


### HU-10 — integración de develop c420e56 (2026-11-13)

`git pull --no-rebase --no-commit origin develop` incorporó `c420e56` (PR #24, incluye HU-09 y lotes anteriores). Hubo conflictos solo en los siete documentos de seguimiento. Resolución aditiva: conserva todas las líneas de develop y todas las adiciones de HU-10 respecto de la base común; comprobación por conteos de líneas → ALL_HU10_ADDITIONS_AND_ALL_DEVELOP_LINES_PRESERVED. El primer control que comparaba también líneas históricas de HEAD señaló metadatos modificados legítimamente en develop; se ajustó el control a adiciones de HU-10 frente a base común y contenido completo de develop. No se descartaron aportaciones ajenas. AGENTS incorpora únicamente el cambio entrante de rango DS-50..69 de Pablo.

Las pruebas de retirada/privacidad de HU-09 necesitaban leer results del catálogo paginado. `users/tests.py` adapta cuatro lecturas, conservando las aserciones de ausencia del motivo público y visibilidad interna; /properties/mine/ mantiene array. Primer intento focal: 10 pruebas, 1 error por una lectura heredada adicional; corregida → 10 OK (2.539s), exit 0. No se cambia el serializer ni la implementación de HU-09. La primera suite integrada se interrumpió voluntariamente al detectar la incompatibilidad para corregirla; no cuenta como ejecución completa.

La SQLite de trabajo no se migró: showmigrations devuelve pendientes documents.0002, visits.0003 y opportunities.0002/0003. Las suites usan base de prueba independiente y aplican allí las migraciones. Antes de usar en navegador las funcionalidades entrantes, coordinar respaldo y aplicación local de las migraciones pendientes; no se atribuye la suite a esa SQLite. PostgreSQL No ejecutado (DT-68). Las aprobaciones humanas previas se conservan, Reservado humano y auditoría permanecen Pendiente. Sin push ni PR.


**Resultado final de integración HU-10 (2026-11-13):** suite integrada SQLite 372 OK (443.805s), exit 0; migraciones No changes detected, exit 0; frontend 41/41, TypeScript/ESLint/build exit 0, un aviso previo. DT-92 Resuelto por su criterio técnico; sqlmigrate de documents.0002 no-op. Se conserva develop c420e56 y el alcance de HU-10; controles documentales 7/7 y nueve aprobaciones humanas conservadas. Sin push, PR ni migrate en la base de trabajo. PostgreSQL No ejecutado (DT-68). Las notas previas de integración/suite en curso son historial y quedan sustituidas por este resultado. HU-10 en Pruebas; Reservado humano y auditoría Pendiente. Las migraciones locales pendientes indicadas arriba requieren respaldo y aplicación coordinada antes de usar los flujos entrantes en la SQLite de trabajo.


### HU-10 — aclaraciones tras auditoría (2026-11-13)

**Aclaración aditiva de referencia de aceptación — HU-10 (2026-11-13):** por indicación expresa de Sebas, para esta entrega se utiliza el contexto maestro, HU-10/URB-16, DS-16 y las ampliaciones aprobadas durante la tarea como referencia de aceptación, al no disponer de un Anexo 2 vigente. Las menciones anteriores al cotejo pendiente de ese anexo quedan como antecedentes y no representan una tarea pendiente de esta entrega. Esta aclaración se limita a HU-10 y no modifica las reglas generales de AGENTS.md ni sustituye las validaciones humanas requeridas.

**Decisión de Sebas sobre la comprobación de Reservado (2026-11-13):** se pospone la comprobación visual humana de la tarjeta Reservado hasta disponer del flujo de HU-35, «Registrar el abono de reserva». El catálogo ya contempla ese estado, pero el corte actual no ofrece una acción funcional para producir una reserva desde la interfaz. Sebas prefiere comprobar de extremo a extremo el cambio de estado y su representación cuando ese flujo exista, sin introducir reservas por código en esta tarea. Referencias: Contexto maestro, backlog §10 (HU-10 / URB-16 y HU-35 / URB-39), y C-09 de Deuda técnica. No se implementa HU-35 dentro de HU-10 ni se altera la base de trabajo para fabricar el caso.

La comprobación humana de Reservado conserva resultado **Pendiente**, con ejecución diferida por decisión de Sebas a la validación de HU-35; no constituye una prueba realizada ni Aprobada. Esta nota sustituye las instrucciones anteriores que la exigían ejecutar ahora para esta entrega. No declara por sí misma que la auditoría sea Aprobada o que la rama sea Apta para PR: documenta la respuesta al hallazgo de alcance para su revisión. Se conservan las nueve aprobaciones humanas de V-46 y HU-10 permanece en Pruebas hasta registrar el cierre correspondiente.

**Horas de V-46:** Sebas corrigió personalmente los horarios de las nueve filas en Project_Progress.md y confirmó esa corrección en la conversación: el 2026-11-13, 15:23, 15:24, 15:26, 15:27, 15:28, 15:29 y 15:30; el 2026-11-11, 15:31 y 15:34, en hora de Bogotá. Son horarios aportados por Sebas, no deducidos por el agente de las capturas. Las rutas de evidencia y los resultados humanos existentes se conservan.


**Cierre documental para publicación de la rama (2026-11-13):** Sebas autorizó cerrar la documentación y hacer push de `feat/URB-16-HU-10-catalogo-filtros`. Comprobación documental → nueve filas de V-46 con hora HH:MM y archivo de evidencia existente, aclaración de aceptación idéntica en Progress y Estado de procesos, sin marcadores de conflicto; `git diff --check` → exit 0. Son comprobaciones de consistencia, no una aprobación funcional emitida por el agente. No hubo cambios de código desde la integración `5a950b5`; resultados previos en Estándares §4: 372 backend OK, 41 frontend OK, TypeScript/ESLint/build y chequeo de migraciones exit 0. No se repitieron suites por este cambio exclusivamente documental.

La respuesta documental a los hallazgos de horas y referencia de aceptación queda preparada. La prueba humana de Reservado sigue Pendiente con ejecución diferida a HU-35 por decisión expresa de Sebas. El informe anterior del auditor no se reescribe ni se declara Aprobado por el agente; estas aclaraciones se presentan para su consideración en la revisión del PR. HU-10 permanece en Pruebas. Actualización de SQLite de trabajo pendiente para después del push, según Sebas; requiere respaldo y comprobación de SQLite local antes de migrate. PostgreSQL No ejecutado (DT-68, Nivel 1). El PR lo abre la persona; publicar esta rama no fusiona develop.

### HU-10 — respuesta documental a auditoría PR #27 (2026-11-13)

**Decisión de Pablo, 2026-11-13, auditoría §11 del PR #27:** para HU-10 se acepta como referencia de criterios el backlog del contexto maestro (filtros combinados, paginación, estados visibles y SEO), DS-16 y las ampliaciones aprobadas; el cotejo con el Anexo 2 queda **POR CONFIRMAR**, como en el lote 2. Esta decisión prevalece sobre las aclaraciones anteriores que lo descartaban como pendiente; no se crea un DS aquí, pues Pablo lo registra en su PR.

Se registran DT-121 (renderizado Reservado), DT-122 (SEO/canonical del catálogo) y DT-123 (tamaño de página duplicado). HU-10 permanece Pruebas, sin sumar puntos; el cierre de la primera parte no equivale a pasar la HU a Listo. Reservado humano se comprueba con HU-35. El PR continúa con sus cambios de código originales; esta preparación no los modifica. Borrador de descripción en evidence/HU-10/pr-27.md, sin publicar.


### HU-46 — corrección de enlace de recuperación en consola (2026-11-16)

El correo de consola es MIME quoted-printable: = aparece como =3D y la URL puede partirse. El fix en users/serializers.py añade Enlace de recuperación: <URL original> después de send_mail solo con proveedor console y backend console de Django. Resend mantiene el texto original y no imprime el enlace. Se ejecutan nueve regresiones nuevas y las existentes de recuperación/JWT; resultados en Estándares §4. No se modifica generación de tokens, modelos, settings ni views; tampoco frontend, .env o datos reales. Sin commit/push/PR. Rama desde develop 6e0caca; borrado previo de .env.example de Sebas conservado fuera del fix.

La política actual se conserva: pedir otro enlace no invalida los anteriores aún vigentes; completar el cambio invalida enlaces pendientes y JWT anteriores. Permitir solo el último enlace requeriría confirmar esa regla y ampliar alcance a views.py; no se implementó por inferencia. Comprobación humana del ajuste y envío Resend real Pendiente. No se alteran aprobaciones previas ni estados/puntos de HU.

**Comprobación humana del fix de consola — Pendiente:** iniciar Django con SQLite, EMAIL_PROVIDER=console y el backend de consola; pedir recuperación desde /forgot-password para una cuenta activa existente. Copiar la línea Enlace de recuperación completa y abrirla, cambiar la contraseña y verificar acceso con la nueva; reutilizar el enlace debe fallar. No quitar = ni juntar manualmente líneas MIME. Validar cierre de una sesión anterior al cambio. Registrar persona, fecha, hora, observación y evidencia local solo después de probar. No hay aprobación del agente.

**Prueba Resend posterior — Pendiente:** Sebas configura en su entorno EMAIL_PROVIDER=resend, clave válida y remitente permitido; reinicia Django y comprueba que settings.EMAIL_PROVIDER indique resend sin mostrar claves. El destinatario debe ser real y permitido por su cuenta/dominio. Se probará el enlace desde el correo; este fix conserva esa ruta y sus simulaciones pasan, pero no acredita entrega real. No se enviará correo sin destinatario y autorización concretos.


### HU-46 — plantillas HTML de activación y recuperación (2026-11-16)

Sebas autorizó ampliar la misma rama con tres plantillas: users/emails/base.html, activation.html y password_reset.html. La base comparte marca Urbanex, botón azul, aviso de uso único, vencimiento y enlace alternativo. Activación indica 24 horas y recuperación 60 minutos, sin cambiar su política. users/serializers.py renderiza con autoescape de Django, envía text+html a Resend y html_message a send_mail; conserva texto y enlaces copiables de consola para ambos casos. No cambia tokens, JWT, modelos, settings, frontend o dependencias. No se lee ni edita .env.

Según Sebas (2026-11-16), el envío real anterior con Resend y texto funcionó; no se atribuye esa observación al HTML nuevo. Se generaron vistas con Andrea y TOKEN-FICTICIO en evidence/HU-46/email-activation-preview.html y email-password_reset-preview.html, y capturas a 720/375 px con sufijo 20261116. Edge automático: ancho de documento igual al viewport, dos enlaces ficticios correctos y sin scripts en ambos correos/tamaños, EMAIL_BROWSER_QA_EXIT=0. Es revisión en navegador, no evidencia de recepción ni renderizado en Gmail/Outlook.

**Prueba humana de HTML:** reiniciar Django y solicitar recuperación con Resend; comprobar marca, botón, texto, vencimiento y apertura del enlace. Probar activación mediante la creación o reinvitación autorizada de una cuenta de prueba. El acceso de prueba debe conservar uso único y caducidad. No se enviaron correos reales por el agente ni se crean cuentas habituales en esta ampliación. Las versiones de texto y consola se conservan.

**Registro humano incorporado por Sebas (2026-11-16):** las filas siguientes documentan su aprobación de la presentación HTML y apertura de ambos botones. Ambas rutas locales existen. La comprobación de existencia no resuelve la discrepancia detectada previamente en la captura de activación, registrada en la nota de cierre de esta sesión; no se sustituyen por vistas ficticias del agente.

| Quién | Fecha | Hora (Guayaquil) | Qué vio exactamente | Evidencia local | Resultado |
|---|---|---|---|---|---|
| Sebas | 2026-12-16 | 22:03 | Recibí el correo HTML de activación con estilo Urbanex y el botón «Activar mi cuenta» visible; al abrirlo cargó la página de activación correctamente. | evidence/HU-46/html-activacion.png | Aprobado |
| Sebas | 2026-11-16 | 03:17 | Recibí el correo HTML de recuperación con estilo Urbanex. El botón «Restablecer contraseña» abrió el formulario correctamente. | evidence/HU-46/html-recuperacion.png | Aprobado |

**Resolución de discrepancia (2026-12-16, 22:03):** Sebas repitió la captura del correo HTML de activación con el botón «Activar mi cuenta» visible en `evidence/HU-46/html-activacion.png`. La discrepancia previa queda resuelta.

**Reporte humano del ajuste (2026-11-16):** Sebas confirmó en la conversación que todo funciona y pidió crear los commits. Se registra su confirmación sin atribuir al agente una aprobación ni completar por inferencia horarios, casos específicos o rutas de evidencia. Las validaciones anteriores se conservan. La preparación de commits no sustituye la auditoría de solo lectura del PR.


### Fix compartido HU-44/HU-46 — cierre de nombre e integración (2026-11-16)

**Decisión específica de Sebas (2026-11-16):** este trabajo se presenta como corrección posterior al merge del componente de correos de cuenta, con alcance compartido HU-44/URB-02 (activación) y HU-46/URB-04 (recuperación, consola y regresiones JWT). No se vuelven a implementar ni se reabren automáticamente las historias originales. Sebas autorizó renombrar la rama local de feat/URB-04-HU-46-correo-consola a **fix/URB-02-04-HU-44-46-correos**, como excepción puntual al nombre feat y a una historia por rama de AGENTS.md §5. No se modifica AGENTS.md ni se establece una excepción general para otros trabajos.

**Criterio de flujo:** se usa fix/ por la naturaleza correctiva de este ajuste sobre funcionalidades ya integradas, no porque Gitflow prohíba crear otra rama de desarrollo después de un merge. El [modelo original de Gitflow](https://nvie.com/posts/a-successful-git-branching-model/) permite nombres de ramas de trabajo distintos de los reservados; hotfix corresponde a reparaciones urgentes desde master/producción. Este trabajo nace de develop y su PR debe volver a develop; no es un hotfix de producción. Los nombres de rama antiguos en registros de ejecución/commits se conservan como historial. Los cinco commits originales se mantuvieron sin reescritura ni force push.

**Integración comprobada:** git fetch origin confirmó origin/develop en 6e0caca; comparación previa HEAD...origin/develop → 5 0. git pull --ff-only origin develop desde la rama fix → Already up to date, exit 0; HEAD_SIN_CAMBIOS=True; git merge-base --is-ancestor origin/develop HEAD → exit 0. No se incorporó código nuevo; se conserva la suite previa del mismo código de 383 OK (293.867s), check sin cambios, registrados en Estándares §4. Solo se actualiza documentación; no se repite la suite. Sin cambios de frontend, .env, migraciones o base habitual.


### V-47 · HU-11 — Ficha de detalle de propiedad pública y catálogo compatible

**Aprobado por Sebas el 2026-11-22 a las 13:48.** ID en rango asignado a Sebas (V-33..59). Sebas completó la tabla personalmente con fecha, hora, observación y evidencia local; el agente no aprueba esta validación.

| Quién | Fecha | Hora | Qué vio exactamente | Evidencia local | Resultado |
|---|---|---|---|---|---|
| Sebas | 2026-11-22 | 13:40 | Ficha pública con fondo slate-100, tarjetas de características principales en blanco con bordes definidos, galería y mapa cargados correctamente sin desbordamientos. | evidence/HU-11/01-ficha-desktop.png | Aprobado |
| Sebas | 2026-11-22 | 13:42 | En vista móvil (375 px) la barra contextual inferior aparece al hacer scroll sin tapar contenido ni causar overflow lateral. | evidence/HU-11/02-barra-inferior-mobile.png | Aprobado |
| Sebas | 2026-11-22 | 13:44 | Portada con buscador inicial HomeSearch funcional con selección opcional de comprar/alquilar; botón duplicado de portal asesores retirado de portada. | evidence/HU-11/03-portada-buscador.png | Aprobado |
| Sebas | 2026-11-22 | 13:46 | Catálogo con grupos de filtros aplicados resaltados en azul, chips eliminables operativos sobre resultados y tarjetas compactas en proporción 16:10. | evidence/HU-11/04-catalogo-filtros-activos.png | Aprobado |
| Sebas | 2026-11-22 | 13:48 | Formulario de contacto con checkbox de novedades retirado, mensaje de error de formato de celular tras blur/envío inválido y estado claro de WhatsApp. | evidence/HU-11/05-formulario-validacion-celular.png | Aprobado |


### V-48 · HU-11 — Cierre de alcance, formularios públicos y navegación del panel

Validación: Aprobado por Sebas el 2026-12-14 a las 21:50. Tabla completada por Sebas con comprobación en navegador y capturas locales en evidence/HU-11/.

**Puntos a comprobar:**
- **a)** Propiedad en arriendo: la pantalla de avalúo muestra el aviso `"El avalúo automático es solo para propiedades en venta; registra el valor de forma manual."` y no calcula.
- **b)** Propiedad en venta: el avalúo automático sigue funcionando.
- **c)** Ficha pública: `"Referencial"` junto al precio.
- **d)** Casilla de visitas como en `develop` (`"Quiero recibir la confirmación de la visita en mi correo. Si no la marcas, el asesor te confirmará por WhatsApp."`). Marcada y sin correo: muestra el error. Desmarcada: la solicitud sale sin correo.
- **e)** Casilla de novedades restaurada (`"Quiero recibir novedades de propiedades en mi correo."`) y desmarcada por defecto. Marcada y sin correo: muestra el error.
- **f)** Sin telemetría: en la pestaña Red del navegador no hay llamadas de telemetría al navegar la ficha.
- **g)** Agenda, disponibilidad y oportunidades con `PageLayout` / `PageHeader` alineados y navegación directa desde `SiteNav` (`Panel del agente`), sin enlace redundante `"← Volver al panel"` (decisión UX/UI en `PLANTILLA_VISTA.md` y `DS-42`).

| Punto | Quién | Fecha | Hora | Qué vio exactamente | Evidencia local | Resultado |
|---|---|---|---|---|---|---|
| a | Sebas | 2026-12-14 | 21:15 | En avalúo de propiedad en arriendo se mostró el aviso "El avalúo automático es solo para propiedades en venta; registra el valor de forma manual." sin calcular valor automático. | evidence/HU-11/v48-a-avaluo-arriendo.png | Aprobado |
| b | Sebas | 2026-12-14 | 21:21 | En avalúo de propiedad en venta con comparables el motor automático calculó el valor sugerido con normalidad. | evidence/HU-11/v48-b-avaluo-venta.png | Aprobado |
| c | Sebas | 2026-12-14 | 21:27 | En la ficha pública se mostró la palabra "referencial" junto al precio en USD. | evidence/HU-11/v48-c-precio-referencial.png | Aprobado |
| d | Sebas | 2026-12-14 | 21:33 | En VisitRequestForm apareció la casilla exacta de develop; marcada sin correo mostró el error esperado y desmarcada envió la solicitud sin correo. | evidence/HU-11/v48-d-visita-casilla.png | Aprobado |
| e | Sebas | 2026-12-14 | 21:39 | En InterestForm apareció desmarcada por defecto la casilla "Quiero recibir novedades de propiedades en mi correo." y marcada sin correo mostró el error esperado. | evidence/HU-11/v48-e-interes-novedades.png | Aprobado |
| f | Sebas | 2026-12-14 | 21:44 | En la pestaña Red del navegador al abrir la ficha y cargar el mapa no se registró ninguna llamada a /api/telemetry/. | evidence/HU-11/v48-f-sin-telemetria.png | Aprobado |
| g | Sebas | 2026-12-14 | 21:50 | Agenda, Disponibilidad y Oportunidades mantuvieron PageLayout y PageHeader alineados, navegando directo por SiteNav (Panel del agente) sin enlace redundante "← Volver al panel". | evidence/HU-11/v48-g-navegacion-panel.png | Aprobado |
