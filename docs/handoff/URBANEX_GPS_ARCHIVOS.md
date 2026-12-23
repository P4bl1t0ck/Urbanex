# Urbanex — GPS de archivos y dependencias

Ultima actualizacion de continuidad: 2026-11-18 - respaldo de rama autorizado; HU-11 en Pruebas.

| Campo | Valor |
|---|---|
| Última actualización lote 10, ampliación | 2026-12-21 · Pablo (con Claude Code) · misma rama, con `develop` `d94fd49` integrado (`0177b01`): nueva sección de HU-13 y HU-14 en §1 (DS-59), migración `opportunities.0007_opportunity_release_notice`; de §3 solo toca `frontend/components/PropertyActions.tsx` (import y una línea, commit propio; también lo cambia el PR #37) |
| Última actualización lote 10 | 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-36-HU-32-recordatorios-lote10` (desde `develop` `7e2d185`): nueva sección del lote 10 en §1 (HU-32; DS-58), migración `opportunities.0006_reminder`; toca `frontend/app/dashboard/page.tsx` (§3, compartido: import y una línea, en su propio commit `0d6a6dd`; según Pablo, él avisa a Sebas) y `backend/apps/visits/services.py` (`request_visit`) |

| Última actualización · Lote 2 HU-50 historial de avalúos (A-05) | 2026-12-21 · Sebas (con Antigravity) · rama `feat/URB-52-HU-50-historial-avaluos`: nueva sección `HU-50` en §1 (`apps/appraisals/{serializers,views,tests}.py`, `frontend/types/appraisal.ts`, `frontend/lib/appraisals.ts` + `.test.mjs`, `frontend/app/dashboard/appraisals/page.tsx` y enlace solo-admin en `frontend/app/dashboard/page.tsx` compartido en commit separado; `DS-44`, `FX-30`, `FX-31`, sin migraciones) |
| Última actualización lote 9 · auditoría §11 | 2026-12-16 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9`: fila nueva en la sección del lote 9 de §1 con las 4 pruebas de los hallazgos de la auditoría §11 del PR #34 (sin cambios de código); DT-194 sin corregir. Según Pablo, avisó a Sebas por WhatsApp el 2026-12-13 que el lote 9 toca `backend/apps/documents/` (DS-57) |
| Última actualización lote 9 · Ronda 12 | 2026-12-16 · Pablo (con Claude Code) · misma rama `feat/URB-41-43-HU-37-39-documentos-lote9`: evidencia visual de las pantallas del lote 9 en §1 (V-133 a V-138 Aprobado por Pablo, 2026-12-15); sin archivos de código nuevos; DT-191 a DT-193 en las precauciones de I-06A y A-03 |
| Última actualización HU-11 · revisión Pablo y V-48 | 2026-12-14 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle`: `InterestForm.tsx` y `VisitRequestForm.tsx` restaurados a `develop`; `agenda`, `availability` y `opportunities` con `PageLayout`/`PageHeader` sin `"← Volver al panel"` (`PLANTILLA_VISTA.md`, `DS-42`) |
| Última actualización lote 9 | 2026-12-14 · Pablo (con Claude Code) · rama `feat/URB-41-43-HU-37-39-documentos-lote9`: nueva sección del lote 9 en §1 (HU-37 y HU-39; DS-57), sin migraciones y sin archivos de §3; toca `apps/documents` (sin dueño en `AGENTS.md` §4) y `setup_closing_demo.py` del lote 8 |
| Última actualización · auditoría §11 del PR #32 | 2026-12-13 · Pablo (con Claude Code) · misma rama (PR #32): línea DS-56 de §1: Pablo avisó a Sebas el 13-dic a las 23:30 por WhatsApp |
| Última actualización · publicación sin avalúo obligatorio | 2026-12-11 · Pablo (con Claude Code) · misma rama (PR #32): línea DS-56 al final de la sección del motor en §1; toca dos archivos compartidos (`backend/apps/users/views.py`, `frontend/app/dashboard/page.tsx`), cada uno en su commit; sin migraciones |
| Última actualización · motor de avalúos C-02 y DT-80 | 2026-12-08 · Pablo (con Claude Code) · rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80`: nueva sección en §1 (HU-04, HU-06 y HU-08; DS-55, DT-80), sin migraciones; choque esperado con el PR #30 descrito en la sección |
| Última actualización lote 8 | 2026-12-07 · Pablo (con Claude Code) · rama `feat/URB-43-46-HU-40-43-cierre-lote8`: nueva sección del lote 8 en §1 (HU-40 a HU-43; DS-54), con la migración `opportunities/0005`, el comando `setup_closing_demo` y el componente `ClosingAdminPanel.tsx`; ningún archivo de §3 tocado |
| Última actualización HU-11 · cierre de alcance | 2026-12-05 · Sebas (con Antigravity) · rama `feat/URB-14-HU-11-ficha-detalle`: salen del mapa de archivos `backend/apps/telemetry/`, `frontend/app/dashboard/dev/page.tsx` y `frontend/types/telemetry.ts` (ahora en `feat/telemetry-estadisticas`); `backend/config/settings.py`, `backend/config/urls.py` y `frontend/app/dashboard/page.tsx` (**compartidos**) dejan de referenciar telemetría, cada uno en su propio commit; `backend/apps/appraisals/services.py` (`subject_blocker`) bloquea el avalúo automático de arriendo; `frontend/components/VisitRequestForm.tsx` y `frontend/lib/propertyDetail.ts` con el check explícito de correo |
| Última actualización lote 7 | 2026-11-28 · Pablo (con Claude Code) · rama `feat/URB-39-40-HU-35-HU-36-reserva-documentos-lote7`: nueva sección del lote 7 en §1 (HU-35, HU-36, DT-163 y DT-158; DS-53), con las migraciones `opportunities/0004` y `documents/0003`; sin archivos de §3 |
| Última actualización HU-10 · correcciones PR #27 | 2026-11-13 · Decisión de Pablo: Anexo 2 POR CONFIRMAR; DT-121..123; HU-10 en Pruebas sin sumar puntos; correcciones solo documentales sobre 43b1e18 |
| Última actualización HU-10 · integración comprobada | 2026-11-13 · develop c420e56 integrado; SQLite 372 OK, frontend 41/41 y check sin cambios; DT-92 Resuelto; sin push |
| Última actualización HU-10 · integración de develop | 2026-11-13 · Integración de c420e56, conflictos documentales conservados y pruebas de HU-09 adaptadas a results; suite integrada en ejecución |
| Última actualización HU-10 · preparación de integración | 2026-11-13 · DT-92 corregido con storage callable y migración de estado; commits e integración autorizados por Sebas |
| Última actualización HU-10 · distribución | 2026-11-13 · Filtrar, grupos uniformes y orden junto al conteo; V-46 humana Pendiente |
| Última actualización HU-10 · orden y simplificación | 2026-11-13 · Contrato sort, orden estable por precio y UI/URL conectados; sin modelos/migraciones |
| Última actualización HU-10 · preferencias | 2026-11-12 · CatalogFilters cambia parqueaderos a botones; consulta y etiquetas distinguen cero y sin preferencia |
| Última actualización HU-10 · slider e histograma | 2026-11-12 · GET del catálogo agrega price_distribution y filtro parking_spaces; contrato y controles conectados |
| Última actualización HU-10 · barra superior | 2026-11-11 · CatalogFilters integra navegación por URL, diálogos nativos y barra adherente; PropertyCard compacta |
| Última actualización HU-10 · usabilidad | 2026-11-11 · CatalogFilters, utilidades/pruebas numéricas y setup_catalog_demo; sin dependencias nuevas |
| Última actualización HU-10 | 2026-11-11 · Catálogo con filtros, contrato paginado y pruebas; archivos compartidos avisados en Fase 0 |
| Última actualización de corrección HU-09 | 2026-11-11 · representación pública del motivo en serializer y cobertura de privacidad; sin cambios de frontend |
| Última actualización aditiva HU-09 | 2026-11-11 · V-45 aprobada por Sebas el 2026-11-10; responsabilidades y precauciones sin cambios |
| Última actualización HU-46 · precisión JWT | 2026-11-09 · Corrección posterior a auditoría PR #20; HU-46 permanece en Pruebas |
| Última actualización · registro humano V-44 | 2026-11-09 · Fila incorporada por Sebas; auditoría y revisión pendientes |
| Última actualización HU-46 · desbloqueo | 2026-11-09 · Decisión de Sebas aplicada; validación visual del comportamiento nuevo Pendiente |
| Última actualización de integración HU-46 | 2026-11-09 · D-05 revisada; registro humano V-44 conservado; HU-46 en Pruebas |
| Última actualización aditiva HU-46 | 2026-11-06 · Código, pruebas y documentación de recuperación/sesión; V-44 Pendiente |
| Actualización HU-45 (2026-11-04) | Se conservaron `PropertyOwnershipTests` y `AccountUnlockApiTests`; suite integrada 159/159 OK en SQLite. Según Sebas, V-43 cubrió ambos criterios de HU-45 |
| Actualización lote 2 (2026-11-08) final | Se agregaron pruebas para visits (CleanWithoutTimesTests). 229/229 pruebas backend OK. Archivos nuevos documentados en §1: backend/apps/visits/*, frontend/components/FreeSlotsPicker.tsx, frontend/lib/visits.ts, frontend/lib/visitsCalendar.ts, frontend/types/visit.ts, páginas en dashboard/agenda y availability |
| Actualización lotes 5 y 6 (2026-11-13) | Pablo (con Claude Code) · rama `feat/URB-33-32-25-26-HU-33-HU-31-HU-21-HU-23-lote5-6`: §1, sección HU-33/HU-31/HU-21/HU-23 (`apps.opportunities`, `apps.visits`, I-06A, P-08, I-08 y `ManualVisitDialog`). Ningún archivo de §3 tocado; sin migraciones (DS-52) |
| Actualización lote 4 (2026-11-09, noche) | Pablo (con Claude Code) · rama `feat/URB-20-21-35-36-HU-15-HU-16-HU-29-HU-30-contactos-crm`: §1, sección HU-15/HU-16/HU-29/HU-30 (`apps.opportunities`, P-07, I-06 e I-06A nueva). Ningún archivo de §3 tocado en el código; `AGENTS.md` (§3) solo en la fila de rangos (DS-50) |
| Actualización lote 3 (2026-11-09) | Pablo (con Claude Code) · rama `feat/URB-23-24-28-HU-19-HU-20-HU-25-solicitud-visitas` (PR #21): §1, sección HU-19/HU-20/HU-25 (archivos de `apps.visits`, `apps.opportunities`, P-07, P-08 e I-08). Ningún archivo de §3 tocado |
| Propósito | Saber qué archivo implementa qué HU, qué riesgo tiene tocarlo y de qué depende Avalúos |
| Fecha de auditoría | 2026-10-22 · rama `develop` con cambios sin commit |
| Última actualización | 2026-11-04 · Pablo (con Claude Code) · rama `feat/URB-30-34-HU-27-HU-34-oportunidades`: merge de `origin/develop` (`5fb3910`, con los PR #14 y #16); se conservan las entradas de ambos lados. Antes (develop): 2026-11-03 · Pablo (con Claude Code), rama `docs/user-story-mapping` · §3: fila de `docs/handoff/URBANEX_USM_TRAZABILIDAD.md` (mapa de historias, procesos y trazabilidad; columna Código revisada contra `develop` `d71c7f2`). Antes: 2026-11-02 · HU-44: V-33..V-42 Pendiente; observaciones manuales atribuidas a Sebas, no verificadas en esta sesión. Suite automatizada en SQLite; Sebas reportó validación manual en Supabase PostgreSQL; suite local PostgreSQL No ejecutado. DT-95..DT-97 y DS-40. Fila base de `dashboard/page.tsx` preservada desde `2c07f7d8`; se agregan filas actuales separadas para A-01 y `SiteNav`. Antes: 2026-10-31 · §3: `AGENTS.md`, `CLAUDE.md` y `.github/` (reglas para la IA, DS-25); `backend/db.sqlite3` y `frontend/CLAUDE.md` ya no se versionan. HU-44: migración histórica `users.0007`, 53/53 pruebas de users y suite 116/116 en SQLite. Antes: 2026-10-30 · `appraisals/admin.py` (FX-18, θ por rol admin) y `appraisals/tests.py` (44 pruebas). Antes: 2026-10-28 (noche) · motor DS-21 (FX-17): `engine/`, `services.py`, `EngineParameters`, comando `setup_comparables_demo` y pantalla I-11. Antes: 2026-10-28 · `setup_demo_data` no restaura el estado (DT-72); tarea 3 validada (V-13 a V-18). Antes: 2026-10-27 · endpoint de requisitos de publicación, `components/Dialog.tsx` y dashboard sin `alert`/`confirm`; seguridad para `users/views.py`/`serializers.py`; comando `setup_demo_data` (DT-14, `817da84`) y 6 pruebas nuevas. Antes: 2026-10-25 · fase 3 en `dashboard/page.tsx` (`3783919`); pantalla I-12, `frontend/types/appraisal.ts` y `authFetch` en `frontend/lib/api.ts` (DT-40, fases 1 y 2). Antes: 2026-10-24, app `apps.appraisals` y cambios en `users/views.py` y `users/tests.py` · Rama HU-12: 2026-11-01 · §1: HU-12 (metaetiquetas de la ficha, FX-24): `frontend/lib/propertyMetadata.ts`, sus pruebas `node --test` y `generateMetadata` en `frontend/app/properties/[id]/page.tsx`; script `npm test` en `frontend/package.json`. Antes: 2026-10-31 · §3: `AGENTS.md`, `CLAUDE.md` y `.github/` (reglas para la IA, DS-25); `backend/db.sqlite3` y `frontend/CLAUDE.md` ya no se versionan. Antes: 2026-10-30 · `appraisals/admin.py` (FX-18, θ por rol admin) y `appraisals/tests.py` (44 pruebas). Antes: 2026-10-28 (noche) · motor DS-21 (FX-17): `engine/`, `services.py`, `EngineParameters`, comando `setup_comparables_demo` y pantalla I-11. Antes: 2026-10-28 · `setup_demo_data` no restaura el estado (DT-72); tarea 3 validada (V-13 a V-18). Antes: 2026-10-27 (tarea 3) · endpoint de requisitos de publicación, `components/Dialog.tsx` y dashboard sin `alert`/`confirm`. Antes: 2026-10-27 (tarea 5) · §3: precaución de seguridad para `users/views.py`/`serializers.py`. Antes: 2026-10-27 · comando `setup_demo_data` (DT-14, `817da84`) y 6 pruebas nuevas en `users/tests.py`. Antes: 2026-10-25 · fase 3 en `dashboard/page.tsx` (`3783919`); pantalla I-12 (`frontend/app/dashboard/properties/[id]/appraisal/page.tsx`), `frontend/types/appraisal.ts` y `authFetch` en `frontend/lib/api.ts` (DT-40, fases 1 y 2). Antes: 2026-10-24, app `apps.appraisals` y cambios en `users/views.py` y `users/tests.py` · Rama de oportunidades: 2026-11-03 (noche, 23:50) · I-06 e I-07: validación visual repetida con hora y captura (V-26 a V-32). Antes, el mismo día · correcciones de la auditoría: API de oportunidades con 21 pruebas; I-06 e I-07 con la validación visual aprobada el 2026-11-01 y la repetición con captura pendiente. Antes: 2026-11-03 (tarde) · `opportunities/tests.py` (37 pruebas) y nota de `users/tests.py` (55 pruebas, `PropertyOwnershipTests`), FX-25. Antes: 2026-11-03 · Pablo (con Claude Code), rama `feat/URB-30-34-HU-27-HU-34-oportunidades`: merge de `origin/develop` (`a071b97`, con los PR #9 y #13); se conservan las entradas de ambos lados. Antes (rama de oportunidades, sin develop): 2026-10-30 (tarde) · EP-5, primer corte (FX-19): app nueva `apps.opportunities` (DS-27), pantallas I-06 e I-07, `types/opportunity.ts` y `lib/opportunities.ts`; una línea en `config/settings.py` y una en `config/urls.py` (§3). |
| Alcance | HU-01, HU-03, HU-05, HU-37, HU-44, HU-45, HU-46 + dependencias de HU-04, HU-06, HU-08 + (2026-10-30) HU-27 y HU-34 (EP-5) + HU-12 (2026-11-01) |

> **Este GPS es una guía de precauciones, no una lista de archivos intocables.** Sebas puede modificar lo necesario para Avalúos, siempre que revise las dependencias indicadas y ejecute las pruebas listadas.

Estados y validaciones: ver [Estado de procesos](URBANEX_ESTADO_PROCESOS.md). Deuda referenciada (DT-xx): ver [Deuda técnica](URBANEX_DEUDA_TECNICA.md).

Riesgo de regresión: **Alto** = lo usan varias HU o pantallas; **Medio** = una HU con integración frontend/backend; **Bajo** = aislado.

### Actualización aditiva HU-46 — 2026-11-09

`backend/apps/users/tests.py` agrega cobertura de invalidación de access/refresh tras cambio manual y activación, y Secure según DEBUG. No se modifican modelos, migraciones, vistas, serializers ni contratos frontend. Se revisó la integración de los compartidos `backend/config/settings.py`, `backend/config/urls.py`, `frontend/components/SiteNav.tsx` y `frontend/lib/api.ts`: se conservan la sesión HU-46 y las rutas/enlaces de oportunidades, disponibilidad y agenda de develop. El registro humano V-44 de Sebas (2026-11-07, 16:19) consta en `Project_Progress.md`; su captura existe localmente y no se incorpora a Git. HU-46 permanece en Pruebas; esta revisión no añade una aprobación humana.

### Decisión de recuperación y desbloqueo — 2026-11-09

`backend/apps/users/views.py` (**compartido**) guarda el desbloqueo y el contador cero al confirmar una recuperación válida. `backend/apps/users/tests.py` agrega tres pruebas: cuenta bloqueada puede recuperar e iniciar sesión; enlaces inválidos/vencidos/usados no desbloquean; cuenta aún no bloqueada también reinicia intentos. No cambia el contrato API ni el frontend y no hay migraciones nuevas.

**Decisión indicada por Sebas el 2026-11-09:** una cuenta activa que completa correctamente la recuperación segura de contraseña queda con `is_locked=False` y `failed_attempts=0`. El cambio se guarda junto con la contraseña dentro de la transacción existente de `PasswordResetConfirmView`; conserva la invalidación de JWT por `password_changed_at` y el consumo de los enlaces. Solicitar el correo no desbloquea. Los enlaces inválidos, vencidos o usados no cambian la contraseña, el bloqueo ni los contadores. Esta nota supersede la pregunta anterior sobre conservar el bloqueo; no se atribuye esta decisión a Pablo.

**Evidencia humana:** según Sebas en esta conversación (2026-11-09), las evidencias existentes están bien. Se conserva la fila humana de V-44 del 2026-11-07 sin añadir una aprobación del agente. El nuevo comportamiento de desbloqueo requiere una comprobación visual adicional por una persona; queda Pendiente y no se considera cubierto por la evidencia anterior.


### Registro humano de ampliación V-44 — 2026-11-09

Sebas incorporó personalmente en `Project_Progress.md`, ampliación V-44, su comprobación del 2026-11-09 a las 15:13:56: recuperación válida con desbloqueo, reinicio de intentos e inicio de sesión con la contraseña nueva. Evidencia local: `evidence/ResetPasswordUsuarioBloqueado.png`; la fecha y hora fueron confirmadas por Sebas en la conversación. La fila humana supersede las menciones anteriores que dejaban esa comprobación o su transcripción Pendiente. El agente conserva ese registro sin emitir una aprobación nueva ni recalcular porcentajes. HU-46 permanece en Pruebas; auditoría de solo lectura y revisión para el merge pendientes. DT-92, DT-68 y los riesgos de seguridad no se cierran con esta nota.

## 1. Mapa HU → archivos

### HU-01 · Registrar propiedad en captación → [estado](URBANEX_ESTADO_PROCESOS.md#hu-01)

| Ruta | Capa | Responsabilidad real | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/users/models.py` (`Property`, `PropertyImage`) | Modelo | Datos de la propiedad e imágenes | Código + `test_create_property_as_agent` | En Curso | **Alto** | Cualquier campo nuevo exige migración en la app `users`; `documents` tiene FK `PROTECT` hacia `Property` |
| `backend/apps/users/serializers.py` (`PropertySerializer`) | Serializer | Contrato JSON de propiedades; regla de `no_disponible` y prohibición de `vendido`/`arrendado` | Código | En Curso | **Alto** | Mantener sincronizado con `frontend/types/property.ts`. `get_agent_name` está duplicado |
| `backend/apps/users/views.py` (`PUBLIC_STATUSES`, `PropertyListCreateView`, `MyPropertiesView`, `PropertyDetailView`, `PropertyImageViewSet`) | Vista | CRUD de propiedades e imágenes; filtro del catálogo público para anónimos (lista y detalle) | Código + tests | En Curso | **Alto** | `PUBLIC_STATUSES` usa `'reservador'` (DT-16): cambiarlo cuando se migre. C-08 elimina `cliente`; `users.0007` pasa superusuarios heredados a admin y las demás cuentas a asesor inactivo con motivo. Las bases donde 0007 ya estaba aplicada requieren corrección separada (DT-93). Imágenes sin control (DT-10) |
| `backend/apps/users/urls.py` | Rutas | `/api/auth/properties/…`, `/api/auth/property-images/` | Código | Listo | Medio | El frontend tiene estas URLs hardcodeadas |
| `backend/apps/users/tests.py` | Test | 53 pruebas: regresiones de propiedades/publicación, `SetupDemoDataCommandTests` y `UserManagementApiTests` (23) | 53/53 aprobadas (2026-10-30) | — | Medio | Las pruebas de gestión fuerzan `EMAIL_PROVIDER=console`; las dos pruebas específicas de Resend simulan su punto de uso. Los helpers de documentos y del seeder usan storage temporal |
| `backend/apps/users/management/commands/setup_demo_data.py` (2026-10-27) | Comando (desarrollo) | Datos demo (DT-14, DS-17): admin y asesor demo + 4 propiedades en captación con distinto avance de los requisitos de HU-53 | 6 pruebas del comando; suite users 53/53 y backend 116/116 (2026-10-31, SQLite) | Listo | Bajo | Solo con `DEBUG=True` y `DEMO_PASSWORD`. Depende de `get_missing_publication_requirements()`, `Document.upload_new_version()` y `Appraisal.create_draft()/calibrate()/approve()`: si cambian sus firmas, actualizar el comando. Requiere Pillow (DT-54). Crea registros inmutables que no se pueden borrar. **No restaura** propiedades ya publicadas ni quita avalúos o documentos (DT-72): antes de una ronda de validación, leer el estado real que imprime el comando |
| `frontend/app/dashboard/page.tsx` | UI (I-03 + modal I-10) | Lista "Mis propiedades" + modal de 4 pestañas + guardado de propiedad, imágenes y documentos | `tsc` OK; validación visual parcial reportada por Sebas | En Curso | **Alto** | Registro base conservado de `2c07f7d8`: archivo compartido; al modificarlo, revisar las 4 pestañas. `validateForm()` es la única validación de la foto |
| `frontend/types/property.ts` | Tipos | Contrato TS de `Property` | `tsc` OK | Listo | **Alto** | Lo usan el dashboard, el catálogo, la ficha, `PropertyCard` y `lib/api` |
| `frontend/app/properties/page.tsx`, `frontend/components/PropertyCard.tsx` | UI (P-02) | Catálogo público | `next build` OK | En Curso | Medio | Muestra lo que devuelva el backend, incluida la captación (DT-07) |

> **Nota añadida (Pablo, con Claude Code, 2026-11-03), rama `feat/URB-30-34-HU-27-HU-34-oportunidades`:** `backend/apps/users/tests.py` tiene **55 pruebas** en esta rama: se sumó la clase `PropertyOwnershipTests` al final (2 pruebas, DT-107, FX-25, `1ee3c1b`) y se corrigió el comentario de `client_user` (`tests.py:45`), sin renombrarlo. Es carpeta de Sebas: el cambio va en un commit propio y con el menor diff posible por HU-45.

### HU-03 · Cargar documentación inicial → [estado](URBANEX_ESTADO_PROCESOS.md#hu-03)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/documents/models.py` | Modelo | `Document`, inmutabilidad, versionado, alerta a 30 días, `validate_document()` | 10 pruebas de modelo | Pruebas | Medio | No cambiar `MUTABLE_FIELDS` ni las restricciones sin actualizar las pruebas. `property` es nombre de FK: dentro de la clase usar `@builtins.property` |
| `backend/apps/documents/serializers.py` | Serializer | Lectura sin ruta de archivo; subida con detección de tipo real y permisos | 9 pruebas de API | Pruebas | Medio | `user_can_access_property()` es la regla de permisos por propiedad; reutilizable |
| `backend/apps/documents/views.py` | Vista | `DocumentViewSet`: listar, crear, detalle, descargar; sin update/delete | 9 pruebas de API | Pruebas | Medio | La descarga es provisional (HU-38 usará URLs firmadas) |
| `backend/apps/documents/urls.py`, `backend/config/urls.py` | Rutas | `/api/documents/` | Pruebas de API | Listo | Bajo | — |
| `backend/apps/documents/admin.py` | Admin | Admin de solo lectura | Código | Listo | Bajo | — |
| `backend/apps/documents/migrations/0001_initial.py` | Migración | Tabla y restricciones | Aplicada | Listo | Medio | **No editar** (ya aplicada); crear migraciones nuevas |
| `backend/apps/documents/tests.py` | Test | 19 pruebas | 19/19 aprobadas | — | — | Se ejecutan con `manage.py test apps.documents.tests` (DT-06) |
| `frontend/app/dashboard/page.tsx` (pestaña `docs`) | UI | Requisitos para publicar, expediente guardado, formulario y lista por subir | `tsc` OK; visual **pendiente** | Pruebas | Alto | Los tipos `DOC_TYPES` deben coincidir con `Document.DocType` |
| `.gitignore` (`backend/private_media/`) | Config | Excluir documentos privados de Git | `git check-ignore` OK | Listo | Alto | Nunca versionar `private_media/` |

### HU-05 · Características y ubicación → [estado](URBANEX_ESTADO_PROCESOS.md#hu-05)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/users/models.py` (`latitude`, `longitude`, `bedrooms`, `bathrooms`, `parking_spaces`, `area_m2`, `property_type`) | Modelo | Características estructuradas | Migración `0006` aplicada | En Curso | **Alto** | Faltan campos de RF-01 (DT-19) |
| `backend/apps/users/migrations/0006_property_latitude_property_longitude_and_more.py` | Migración | Coordenadas + tipo `terreno` | Aplicada (2026-10-22) | Listo | Medio | No editar |
| `frontend/components/MapPicker.tsx` | UI | Mapa Leaflet, clic para marcar, buscador Nominatim con `flyTo` | `tsc` OK; Nominatim probado con curl; visual **pendiente** | Pruebas | Medio | Solo se carga en cliente (`dynamic(..., { ssr: false })`). Exporta el tipo `LatLng` |
| `frontend/app/dashboard/page.tsx` (pestañas `general` y `location`) | UI | Formulario estructurado y coordenadas redondeadas a 6 decimales | `tsc` OK | En Curso | Alto | Si cambia `decimal_places`, cambiar también `toFixed(6)` |

### HU-37 · Validar un documento → [estado](URBANEX_ESTADO_PROCESOS.md#hu-37)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/documents/models.py` (`validate_document`) | Modelo | Solo admin, solo versión vigente, rechazo con motivo | 3 pruebas | En Curso | Bajo | Endpoint y UI corresponden al Sprint 7 |
| — | Endpoint / UI | **No existe** | — | — | — | — |

**(2026-12-14, lote 9)** El endpoint y la pantalla ya existen: ver la sección del lote 9 al final de §1.

### HU-08 · Calibrar y aprobar el avalúo (modelo base, 2026-10-24) → [estado](URBANEX_ESTADO_PROCESOS.md#hu-08)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/appraisals/models.py` | Modelo | `Appraisal` (§7 + `status`/`approved_at`), `MUTABLE_FIELDS`, `create_draft()` (placeholder + `# TODO: Implementar motor de cálculo HITL`), `calibrate()`, `approve()` | 11 pruebas de modelo | Pruebas | Medio | No ampliar `MUTABLE_FIELDS` ni quitar restricciones sin actualizar pruebas y [DS-01](URBANEX_DEUDA_TECNICA.md#4-decisiones-tomadas-sesión-2026-10-24-aprobadas-por-pablo). HU-06 debe escribir `suggested_value`/`confidence_level` **al crear**, nunca después. `@builtins.property` dentro de la clase |
| `backend/apps/appraisals/serializers.py` | Serializer | Lectura (todo solo lectura), creación de borrador, calibración PATCH | 7 pruebas de API | Pruebas | Bajo | Reutiliza `user_can_access_property()` de `documents` |
| `backend/apps/appraisals/views.py` | Vista | `AppraisalViewSet`: list, retrieve, create, PATCH, `approve/`; sin PUT ni DELETE | 7 pruebas de API | Pruebas | Bajo | `http_method_names` excluye PUT/DELETE: no quitarlo |
| `backend/apps/appraisals/urls.py`, `backend/config/urls.py` | Rutas | `/api/appraisals/` | Pruebas de API | Listo | Bajo | — |
| `backend/apps/appraisals/admin.py` | Admin | `Appraisal` de solo lectura (auditoría A-05). `EngineParameters` (θ): el rol admin ve la app, la lista y crea y activa versiones (FX-18, 2026-10-30) | `EngineParametersAdminTests` (2 pruebas); V-25 aprobada | Listo | Bajo | El acceso a `/admin/` exige `is_staff`: un admin creado desde A-01 no lo tendrá (DT-82) |
| `backend/apps/appraisals/migrations/0001_initial.py` | Migración | Tabla + 3 restricciones | Generada; aplicada en la BD de Pablo el 2026-10-24 (`[X] 0001_initial`). Cada copia debe ejecutar `migrate` (DT-43) | Listo | Medio | No editar una vez compartida |
| `backend/apps/appraisals/tests.py` | Test | 44 pruebas (2026-10-30: modelo, API, motor DS-21, θ, comparables sintéticos y admin de θ) | 44/44 aprobadas con `apps.appraisals.tests` | — | — | Incluir `apps.appraisals.tests` en el comando (DT-41) |
| `backend/config/settings.py` (`INSTALLED_APPS`) | Config | Registro de `apps.appraisals.apps.AppraisalsConfig` | `manage.py check` | Listo | Alto (compartido) | — |
| `frontend/types/appraisal.ts` (2026-10-25) | Tipos | Contrato TS de `Appraisal`, `AppraisalCalibratePayload` y del 400 de publicar (`MissingRequirement`, `PublishErrorResponse`) | `tsc` OK (commit `161f845`) | Listo | Medio | Espejo de `AppraisalSerializer` y de `get_missing_publication_requirements()`: si cambia un campo o un `code`, cambiar ambos en el mismo commit. Los Decimal llegan como `string` |
| `frontend/lib/api.ts` (`authFetch`, `ApiError`, 2026-10-25) | Cliente HTTP | Fetch autenticado (token de `sessionStorage`), `NEXT_PUBLIC_API_URL`; ante cualquier HTTP 401, `authFetch` sustituye el cuerpo por un mensaje genérico de sesión vencida | `tsc` + `eslint` OK | Listo | Medio | Un 401 de cualquier endpoint pierde su detalle original; afecta los errores de I-06, I-07, I-11 e I-12. Revisar esa UX antes de cambiar el comportamiento. `apiFetch` sigue igual para no romper el login |
| `frontend/app/dashboard/properties/[id]/appraisal/page.tsx` (2026-10-25) | UI (I-12) | Iniciar, calibrar, aprobar y ver el avalúo; precio de publicación como referencia; historial de aprobados | `tsc`, `eslint`, `next build` OK (commit `af9b416`); **visual pendiente** | Pruebas | Medio | No mostrar ni calcular un valor sugerido hasta D-04 (DS-02, DS-12). El campo "Precio actual de publicación" es solo referencia: el valor del motor irá en la tarjeta "Resultado del motor". Usa `useParams()` (devuelve el objeto, sin `await`). Botón "Iniciar avalúo" sin guarda de dueño (DT-48) |
| `backend/apps/appraisals/engine/` (`calculator.py`, `factors.py`, `theta.py`; 2026-10-28) | Dominio puro (HU-06) | Motor DS-21: capa 1 (homogeneización, atípicos, pesos, CV, confianza), registro de factores por nombre y versión, validación de θ, zona provisional por radio | 10 pruebas `EngineCalculatorTests`, incluido el ejemplo de DS-21 §8 (commit `739f7a7`) | Pruebas | Medio | **Sin acceso a la BD.** Cambiar una fórmula = registrar una versión nueva del factor (`superficie@2`), nunca editar la existente: los avalúos guardan la traza con el nombre del factor. `Decimal` siempre; `area_m2` se convierte con `str()` |
| `backend/apps/appraisals/models.py` (`EngineParameters`, `Appraisal.engine_parameters`, `create_draft(comparables=…)`; 2026-10-28) | Modelo | θ versionado e inmutable, una sola versión activa; FK del avalúo a la versión usada; `create_draft()` llama al motor | 4 pruebas `EngineParametersTests` + 7 de la API (commits `0b158da`, `ca3542a`) | Pruebas | Medio | Migraciones `0002_engine_parameters` y `0003_theta_v1` (datos): **cada copia ejecuta `migrate`** (DT-43). θ solo cambia creando versiones desde el admin |
| `backend/apps/appraisals/services.py` (2026-10-28) | Servicio (HU-04) | `find_candidates()`: mismo tipo, estados de θ, dato reciente (`updated_at`, DT-75), misma zona y orden del motor | Pruebas de la API | Pruebas | Medio | Cuando exista `Property.zone` (N-03), solo cambia `same_zone()` en el motor |
| `backend/apps/appraisals/views.py` (`candidates`) + `serializers.py` (`comparables`, `suggested_value_display`) (2026-10-28) | Vista / serializer | `GET /api/appraisals/candidates/`; `POST` con comparables revalidados | 7 pruebas `AppraisalEngineApiTests` | Pruebas | Medio | Muestra datos de mercado de otros asesores (DT-76) |
| `backend/apps/appraisals/management/commands/setup_comparables_demo.py` (2026-10-28) | Comando (desarrollo) | 11 comparables sintéticos en `vendido`, sin asesor (DS-23) | 3 pruebas (commit `97bb755`) | Listo | Bajo | Solo con `DEBUG=True`. Las coordenadas rodean a las propiedades de `setup_demo_data`: si estas cambian de lugar, ajustar ambos |
| `frontend/app/dashboard/properties/[id]/appraisal/comparables/page.tsx` (2026-10-28) | UI (I-11) | Elegir de 3 a 5 comparables, calcular o registrar manual, con confirmación en `Dialog` | `tsc`, `eslint`, `next build` OK (commit `ba466b8`); **visual pendiente** (V-20) | Pruebas | Medio | Sin pruebas automáticas (DT-37). Ruta nueva: `dashboard/page.tsx` no se tocó |

### HU-53 · Publicar una propiedad (2026-10-24) → [estado](URBANEX_ESTADO_PROCESOS.md#hu-53)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/users/views.py` (`get_missing_publication_requirements`, `PropertyPublishView`) | Vista / regla de dominio | Requisitos (foto, corretaje vigente no rechazado, avalúo aprobado) y transición `captacion → disponible` en transacción | 8 pruebas en `apps.users.tests` | Pruebas | **Alto** | Cualquier requisito nuevo va en `get_missing_publication_requirements()` con su `code`. El contrato del 400 (`detail` + `missing_requirements`) lo consumirá la UI |
| `backend/apps/users/serializers.py` (`PropertySerializer`) | Serializer | `status` en `read_only_fields` (DT-09 resuelto, FX-11) | `test_patch_cannot_change_status`, `test_create_ignores_status` | Listo | **Alto** | **No volver a hacer `status` escribible.** Nuevas transiciones (HU-09, reserva, cierre) = acciones explícitas en vistas propias |
| `backend/apps/users/views.py` (`PropertyPublicationRequirementsView`) + `urls.py` (2026-10-27) | Vista | `GET /api/auth/properties/<id>/publication-requirements/`: `{status, can_publish, missing_requirements}` sin cambiar el estado; dueño o admin (DS-15) | 6 pruebas en `apps.users.tests` (commit `5e68dce`) | Pruebas | Medio | Reutiliza `get_missing_publication_requirements()`: un requisito nuevo aparece aquí y en el 400 a la vez (`test_requirements_match_publish_rejection` lo comprueba) |
| `frontend/components/Dialog.tsx` (2026-10-27) | UI | Modal accesible de aviso o confirmación con Tailwind; reemplaza `alert`/`confirm` | `tsc`, `eslint` OK (commit `cf62881`) | Listo | Bajo | Usarlo en toda confirmación nueva (Estándares §3). Pendiente en I-12 (DT-51) |
| `frontend/app/dashboard/page.tsx` (`handlePublish`, `publishCandidate`, `publishProblem`, `notice`, `loadPublicationRequirements`, `saveErrors`; 2026-10-27; antes `publishFeedback`, 2026-10-25) | UI | Publica con `authFetch` y muestra `missing_requirements` como lista sobre la tabla (con "Ir al avalúo"); "Publicar" solo en `captacion`; botón "Avalúo" hacia I-12; fila "Avalúo aprobado" del Expediente con datos reales | `tsc`, `next build` OK; `eslint` sin errores nuevos (commit `3783919`); validado V-13 a V-18 (2026-10-28) | Pruebas | Alto | Sus cambios de acceso a I-12, expediente y publicación forman parte de la misma funcionalidad: sin ellos la pantalla nueva no se integra al proceso real. Mantener un commit de integración pequeño y separado de la pantalla nueva (DS-13). Los 401 genéricos de `authFetch` afectan también a esta pantalla |

### HU-12 · Compartir la ficha (2026-11-01) → [estado](URBANEX_ESTADO_PROCESOS.md#hu-12)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `frontend/lib/propertyMetadata.ts` | Lógica (frontend) | `buildPropertyMetadata()`: título, descripción con precio referencial, Open Graph y Twitter de una ficha; "Propiedad no disponible" + `noindex` si no es pública. `PUBLIC_STATUSES` copia la regla de `backend/apps/users/views.py` | 9 pruebas (`npm test`), commit `2305868` | Pruebas | Bajo | Solo `import type`: así `node --test` lo ejecuta sin compilar. Si cambia `PUBLIC_STATUSES` en el backend o la errata `reservador` (DT-16), cambiarlo aquí también |
| `frontend/lib/propertyMetadata.test.mjs` | Pruebas | Casos de metadatos por estado, foto y descripción | `npm test` → 9/9 | Pruebas | Bajo | Es `.mjs` para que `tsc` no lo revise e importa `./propertyMetadata.ts` con extensión |
| `frontend/app/properties/[id]/page.tsx` (`generateMetadata`, `getProperty`) | UI (P-03) | Publica las metaetiquetas de la ficha; `metadataBase` desde `NEXT_PUBLIC_SITE_URL` (por defecto `http://localhost:3000`); `cache()` comparte una consulta entre metadatos y página | `next build` exit 0, HTML comprobado (FX-24), commit `d690286` | Pruebas | Medio | En producción, `NEXT_PUBLIC_SITE_URL` debe ser el dominio público (DT-110). Navbar duplicada: DT-25 |
| `frontend/package.json` (`"test"`) | Configuración | `node --test "lib/**/*.test.mjs"`; requiere un Node que ejecute TypeScript sin flags (v22.18+ o v23.6+; Pablo usa v25.9.0; la versión de Sebas **No verificada**) | `npm test` | Listo | Bajo | Sin dependencias nuevas. Node avisa `MODULE_TYPELESS_PACKAGE_JSON`; no agregar `"type": "module"` sin revisar la configuración de Next |

### HU-44, HU-45, HU-46 · Acceso → estado [HU-44](URBANEX_ESTADO_PROCESOS.md#hu-44) · [HU-45](URBANEX_ESTADO_PROCESOS.md#hu-45) · [HU-46](URBANEX_ESTADO_PROCESOS.md#hu-46)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/users/models.py` (`User`, `UserActivationToken`) | Modelo | Roles `admin`/`asesor`, email único, teléfono, motivo de desactivación y token hash de activación | Migraciones `0007`/`0008` + suite en SQLite; Sebas informó que estaban aplicadas en Supabase | Pruebas | **Alto** | `AUTH_USER_MODEL = "users.User"`: no editar migraciones ya aplicadas; la edición local de `0007` no corrige Supabase (DT-93/DT-96). Restablecimiento y migración desde `develop` propuestos por Sebas: **POR CONFIRMAR**, no ejecutados (corregido por Pablo, 2026-11-03) |
| `backend/apps/users/views.py` (`LoginView`, gestión/activación de usuarios) | Vista | Login JWT activo; API admin-only para listar/crear/editar/desactivar/reinvitar; activación de un solo uso | 23 pruebas de `UserManagementApiTests`; suite backend 116/116 ejecutada en SQLite | Pruebas | **Alto** | V-33..V-39 Pendiente; observaciones anteriores atribuidas a Sebas, sin evidencia visual adjunta. V-37 fue parcial; la desasignación está cubierta por `test_deactivation_keeps_user_and_unassigns_properties`. Django Admin no es la A-01; errores de email deben atenderse explícitamente |
| `backend/config/settings.py` | Configuración compartida | SQLite por defecto; PostgreSQL opcional por `DB_ENGINE`; correo de consola por defecto y Resend opcional | `manage.py check`; suite backend | Pruebas | **Alto (compartido)** | Secretos solo en entorno; probar PostgreSQL por separado antes de usarlo |
| `backend/apps/users/admin.py` | Admin interno | Herramienta Django para desarrolladores; no es la interfaz diaria de administración | Código | Intencional | Bajo | La administración de la inmobiliaria vive en Next.js; desbloqueo HU-45 pendiente |
| `frontend/app/(auth)/login/page.tsx` | UI (I-01) | Formulario de login; guarda token, rol y email en `sessionStorage` | `tsc`, ESLint y build OK | Listo | Medio | La recuperación de contraseña (I-02) sigue pendiente |
| `frontend/app/dashboard/users/page.tsx` | UI (A-01) | Lista, crea, edita y desactiva usuarios; permite reenviar activación; muestra teléfonos y limita entrada a 10 dígitos | `tsc`, ESLint y build reportados previamente; V-33..V-39 Pendiente, observaciones anteriores atribuidas a Sebas | Pruebas | **Alto** | Solo rol admin; no ofrece acción DELETE; API vuelve a autorizar cada operación. La tabla de propiedades no expone el asesor responsable; el comportamiento de desasignación está cubierto por prueba automática |
| `frontend/app/dashboard/page.tsx` (acceso a A-01) | UI | Botón **Administrar usuarios** en el dashboard, dirigido a `/dashboard/users` | Validación visual V-40 Pendiente | Pruebas | **Alto** | Comprobar que solo se muestre a rol `admin`; la API sigue autorizando cada operación |
| `frontend/app/activate/page.tsx` | UI de activación | Establecer contraseña desde enlace con token, una vez y dentro de 24 h | `tsc`, ESLint y build reportados previamente; V-33..V-36 Pendiente | Pruebas | Medio | En desarrollo el enlace aparece en la consola de Django; entrega real por Resend no verificada |
| `frontend/components/SiteNav.tsx` | Navegación compartida | Navegación según rol y cierre de sesión global trasladado a esta barra | `tsc`, ESLint y build reportados previamente; validación visual V-41 Pendiente | Pruebas | Medio (compartido) | Logout emite el evento de sesión para sincronizar componentes; validar que invalide la sesión desde A-01 |
| `frontend/lib/auth-session.ts` | Sesión compartida | Notifica cambios de sesión a la navegación | `tsc`, ESLint y build | Pruebas | Medio | Mantener el evento sincronizado con login, activación y logout |
| `frontend/types/user.ts` | Tipos | Contrato TypeScript para usuarios gestionados por A-01 | Comparación con `ManagedUserSerializer`; `tsc` | Pruebas | Medio | Cambios deben reflejar exactamente el serializer |
| `frontend/lib/api.ts` (`apiFetch`, `authFetch`, `ApiError`) | Cliente HTTP | Fetch público/autenticado; conserva el cuerpo y el estado de error de DRF | `tsc`, ESLint y build reportados previamente | Listo | Medio | `authFetch` lee JWT desde `sessionStorage`; convierte respuestas 401 en un mensaje genérico de sesión vencida (DT-97); validar pantallas afectadas con V-42 |
| `backend/apps/users/views.py` + `urls.py` (HU-45, 2026-11-03) | API | Login con mensaje genérico centralizado; `POST /api/auth/users/<id>/unlock/` admin-only, reinicia `is_locked` y `failed_attempts` | Suite backend: 120 OK en SQLite en memoria; `makemigrations --check --dry-run` sigue detectando `documents/0002` | Pruebas | Alto | Sin modelo ni migración nueva; el bloqueo ya existente se conserva. No ejecutar pruebas PostgreSQL hasta confirmar el destino de la base de pruebas |
| `backend/apps/users/tests.py` (HU-45, clase nueva al final) | Pruebas API | Cobertura de autorización, desbloqueo, contador, 400 de cuenta desbloqueada y respuesta genérica | 120 pruebas backend OK en SQLite en memoria | Pruebas | Medio | V-43 completada por Sebas el 2026-11-04; la suite PostgreSQL no se verificó |
| `frontend/app/dashboard/users/page.tsx` (A-01, HU-45) | UI | Estado bloqueado y acción **Desbloquear** solo cuando la cuenta está bloqueada | `npm run build`, TypeScript y ESLint ejecutados; V-43 completada por Sebas | Pruebas | Alto | La API vuelve a autorizar la acción; no cambiar el tipo existente, que ya incluye `is_locked` y `failed_attempts` |
| `frontend/app/(auth)/login/page.tsx` (HU-45, 2026-11-04) | UI (I-01) | Conserva correo, limpia contraseña tras `401` y muestra «No se pudo iniciar sesión. Revisa tus credenciales.» | `npm run build` y TypeScript exit 0; ESLint exit 0 con 2 avisos preexistentes; V-43 completada por Sebas el 2026-11-04 | Pruebas | Medio | Mantener el mismo mensaje para credenciales incorrectas y cuentas bloqueadas |

**Actualización aditiva HU-46 (2026-11-06):** D-05 personalizado aprobado por Pablo, según Sebas. La suite integrada reportó 165/165 OK en SQLite; V-44 Pendiente; PostgreSQL No ejecutado.

| Ruta | Capa | Responsabilidad HU-46 | Evidencia técnica | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/users/models.py` (`User.password_changed_at`, `PasswordResetToken`) y `migrations/0009_password_reset_and_password_changed_at.py` | Modelo y migración | Guarda el cambio de contraseña y hashes de enlaces de un solo uso, vigentes 60 minutos | Suite backend; `makemigrations --check --dry-run` aún detecta solo `documents/0002_alter_document_file.py` (DT-92) | Pruebas | Alto | No editar migraciones históricas ni correr migraciones contra Supabase |
| `backend/apps/users/authentication.py` | Autenticación | Rechaza access JWT emitidos antes de `password_changed_at` | Pruebas de tokens anteriores al cambio de contraseña | Pruebas | Alto | Mantener el criterio sincronizado con el serializer de refresh |
| `backend/apps/users/serializers.py` y `views.py` | API | Solicitud neutral, confirmación de recuperación, envío por consola/Resend, refresh y logout con CSRF | Suite backend: 165 OK en SQLite | Pruebas | Alto | El refresh no se devuelve en JSON; envío fallido queda registrado y no revela si existe la cuenta |
| `backend/apps/users/urls.py`, `backend/config/urls.py` y `backend/config/settings.py` | Rutas y configuración compartida | I-02, cookie refresh, CORS con credenciales, CSRF y autenticación por versión de contraseña | Suite backend y comprobación de configuración | Pruebas | **Alto (compartido)** | En local, ambos servicios deben usar `localhost`; en producción, configurar `CORS_ALLOWED_ORIGINS` y `FRONTEND_BASE_URL` por entorno |
| `backend/apps/users/tests.py` | Pruebas API | Cobertura de solicitud neutral, vencimiento, uso único, invalidación de JWT, cookie HttpOnly, CSRF y logout | Suite integrada: 165/165 OK en SQLite | Pruebas | Medio | PostgreSQL No ejecutado |
| `frontend/app/(auth)/forgot-password/page.tsx` y `reset-password/page.tsx` | UI (I-02) | Solicita instrucciones y establece una nueva contraseña; elimina el token del fragmento de URL | `npm test`, TypeScript, ESLint y build | Pruebas | Medio | V-44 visual Pendiente; no incluir tokens ni correos reales en capturas |
| `frontend/app/(auth)/login/page.tsx` | UI (I-01) | Recibe access en JSON y refresh solo en cookie HttpOnly; enlace a recuperación | TypeScript y build; suite backend | Pruebas | Medio | Mantener respuesta de error neutral |
| `frontend/lib/api.ts`, `auth-session.ts` y `components/SiteNav.tsx` | Cliente HTTP y navegación compartidos | Renueva access con CSRF, repite la petición, elimina sesión local y borra la cookie al cerrar sesión | TypeScript, ESLint y build; V-44 visual Pendiente | Pruebas | **Alto (compartido)** | Probar rutas protegidas y logout desde la interfaz |

### HU-27 y HU-34 · Abrir oportunidades y cartera con filtros (EP-5, 2026-10-30) → estado [HU-27](URBANEX_ESTADO_PROCESOS.md#hu-27) · [HU-34](URBANEX_ESTADO_PROCESOS.md#hu-34)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/models.py` | Modelo | `Contact`, `Opportunity` (todos los campos de §7) y `OpportunityStatusHistory` inmutable; restricción `opportunity_single_active_per_contact_property` | 16 pruebas de modelo (commit `257ba1c`) | Pruebas | Medio | `TERMINAL_STATUSES` (`CIERRE`, `PERDIDA`) define qué es "activa" (DS-28): cambiarlo exige una migración de la restricción. El historial no admite `update` ni `delete`. `property` es nombre de FK: dentro de la clase usar `@builtins.property` |
| `backend/apps/opportunities/validators.py` | Dominio | `normalize_phone()`: celular de Ecuador → `+5939XXXXXXXX` (DS-28) | `NormalizePhoneTests` | Pruebas | Bajo | `Contact.phone` es único sobre el valor normalizado: cualquier entrada nueva (RF-02, RF-03, Messenger) debe pasar por esta función |
| `backend/apps/opportunities/services.py` | Servicio | `open_manual_opportunity()` (HU-27) y `get_or_create_contact()`, reutilizable por HU-15/HU-16; `eligible_properties()` y `assignable_agents()` | Pruebas de API (commit `4282a87`) | Pruebas | Medio | Única vía para abrir una oportunidad: transacción, 409 por `OpportunityConflict` y fila de apertura en el historial. No crear oportunidades con `Opportunity.objects.create` fuera de un servicio |
| `backend/apps/opportunities/serializers.py`, `views.py`, `urls.py` | Serializer / vista | `POST` y `GET /api/opportunities/` (filtros, paginación de 20, rango en hora de Ecuador), `eligible-properties/` y `agents/` | ~~19~~ 21 pruebas de API (+2 del 403 de `IsInternalUser`, DT-106, FX-25) (corregido por Pablo, 2026-11-03) | Pruebas | Medio | `IsInternalUser` deja fuera al rol `cliente` (valor heredado, C-08; 403 probado, DT-106). `EligiblePropertySerializer` solo expone datos públicos (DS-28): no agregar el asesor. Los querysets de entrada están limitados a lo elegible (DT-67) |
| `backend/apps/opportunities/admin.py` | Admin | Solo lectura de las tres tablas | Código | Listo | Bajo | — |
| `backend/apps/opportunities/migrations/0001_initial.py` | Migración | Tablas, índices y restricción | Aplicada en las pruebas; **cada copia ejecuta `migrate`** (DT-43) | Listo | Medio | Depende de `users.0006`: no choca con las `users.0007`/`0008` de la rama de HU-44. No editar una vez compartida |
| `backend/apps/opportunities/tests.py` | Test | ~~35 pruebas (modelo y API)~~ 37 pruebas (modelo y API; +2 del 403 de `IsInternalUser`, DT-106, FX-25) (corregido por Pablo, 2026-11-03) | 37/37 OK; suite completa 155/155 con `develop` fusionado (2026-11-03). Antes: 35/35 y 125/125 (2026-10-30) | — | — | Se ejecuta con la etiqueta `apps.opportunities.tests` (DT-06) |
| `frontend/types/opportunity.ts` | Tipos | Contrato TS de la API | `tsc` OK (commit `199294a`) | Listo | Medio | Espejo de `serializers.py`: cambiar ambos en el mismo commit |
| `frontend/lib/opportunities.ts` | Cliente HTTP | Llamadas a `/api/opportunities/` con `authFetch` | `tsc`, `eslint` OK | Listo | Bajo | No modifica `lib/api.ts` (compartido) |
| `frontend/app/dashboard/opportunities/page.tsx` | UI (I-06) | Cartera paginada con filtros; `?opened=` y `?property=` en la URL | `tsc`, `eslint`, `next build` OK; ~~**visual pendiente**~~ visual aprobada 2026-11-01 (V-30, V-31, Pablo); repetida con hora y captura el 2026-11-03 (corregido por Pablo, 2026-11-03) | Pruebas | Medio | Sin pruebas automáticas (DT-37). El rol de `sessionStorage` solo decide qué controles se ven. Filtro de propiedad limitado (DT-103) |
| `frontend/app/dashboard/opportunities/new/page.tsx` | UI (I-07) | Apertura manual con confirmación en `Dialog`, errores por campo, aviso de 409 y de contacto reutilizado | `tsc`, `eslint`, `next build` OK; ~~**visual pendiente**~~ visual aprobada 2026-11-01 (V-26 a V-29, V-32, Pablo); repetida con hora y captura el 2026-11-03 (corregido por Pablo, 2026-11-03) | Pruebas | Medio | Sin enlace en el menú (DT-101) |

### HU-22, HU-18, HU-24 · Gestión de Disponibilidad, Visitas y Agenda (Lote 2)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/visits/*` | Backend | Modelos (`AgentAvailability`, `Visit`), vistas, URLs y tests de la gestión de turnos y agenda | Suite 229/229 OK | Listo | Medio | Reglas estrictas de turnos cruzados y 30 mins mínimo. |
| `frontend/lib/visits.ts`, `visitsCalendar.ts`, `types/visit.ts` | Lógica/Tipos | Tipos compartidos y lógica para el calendario de visitas | `tsc` OK | Listo | Medio | Sincronizar siempre con el backend. |
| `frontend/components/FreeSlotsPicker.tsx` | Componente UI | Selector de franjas horarias libres | Visual V-65 a V-77 | Listo | Medio | — |
| `frontend/app/dashboard/agenda/page.tsx`, `frontend/app/dashboard/availability/page.tsx` | Pantallas UI | Interfaz para la agenda del asesor/admin y la configuración de disponibilidad | Visual V-65 a V-77 | Listo | Medio | — |

### HU-19, HU-20, HU-25 · Solicitud de visita, confirmación y resultado (lote 3, 2026-11-09, DS-39) → estado [HU-19](URBANEX_ESTADO_PROCESOS.md#hu-19) · [HU-20](URBANEX_ESTADO_PROCESOS.md#hu-20) · [HU-25](URBANEX_ESTADO_PROCESOS.md#hu-25)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/visits/services.py` | Servicio | `request_visit()` (HU-19: transacción, bloqueo del asesor, `free_slots()`, contacto y oportunidad, cambio a Visita Programada), `send_visit_notifications()` (HU-20, con `on_commit`), `public_visit_by_token()` (P-08) y `record_outcome()` (HU-25) | `VisitRequestTests`, `VisitNotificationTests`, `PublicVisitTests`, `VisitOutcomeTests` | Pruebas | Alto | Única vía para que el cliente cree visitas. La concurrencia real en PostgreSQL depende de DT-143 (fuera de este PR) |
| `backend/apps/visits/views.py`, `urls.py`, `serializers.py` | API | `POST properties/<id>/request/` (público, 3/min y 10/día por IP), `GET public/<token>/` (público, 30/min), `POST <id>/outcome/` (asesor de la visita o admin); campos nuevos en la agenda | Mismas pruebas + `VisitRequestThrottleTests` | Pruebas | Medio | La respuesta pública nunca lleva el token ni datos del cliente; los límites cuentan por proceso (DT-148, DT-149) |
| `backend/apps/visits/models.py` + `migrations/0003_…` | Modelo | `Visit.confirmation_email`, `outcome_recorded_at`, `outcome_recorded_by` | `makemigrations --check` (solo `documents/0002`, DT-92) | Pruebas | Medio | Migración nueva, sin editar `0001`/`0002` |
| `backend/apps/visits/admin.py` | Admin | Campos nuevos de solo lectura | — | Pruebas | Bajo | El estado sigue editable a mano (DT-151) |
| `backend/apps/opportunities/models.py` + `migrations/0002_…` | Modelo | `OpportunityStatusHistory.changed_by` opcional; `SYSTEM_REASON_CLIENT_PORTAL` | Pruebas de HU-19 (historial sin usuario) | Pruebas | Medio | Migración nueva en `opportunities` (Pablo) |
| `backend/apps/opportunities/services.py` | Servicio | `get_or_create_contact(email_opt_in=…)` (solo en un contacto nuevo) y `change_status()` (estado + historial) | Pruebas de `apps.opportunities` y de HU-19/HU-25 | Pruebas | Medio | Lo reutilizarán HU-15, HU-16 y HU-29: no cambiar la firma sin revisar `apps.visits` |
| `frontend/components/FreeSlotsPicker.tsx` | Componente UI (P-07) | Las horas son botones; abre el formulario y muestra la confirmación | `tsc`, `eslint`, build; visual Pendiente (V-78) | Pruebas | Medio | — |
| `frontend/components/VisitRequestForm.tsx` (nuevo) | Componente UI (P-07) | Formulario de HU-19: nombre, celular, correo opcional, casillas de correo y LOPDP; errores por campo, 409 y 429 | Visual Pendiente (V-78 a V-81) | Pruebas | Medio | Sin enlace a la política de privacidad (DT-150) |
| `frontend/app/visits/[token]/page.tsx`, `PublicVisitView.tsx` (nuevos) | Pantalla P-08 | Solo lectura por token: propiedad, fecha, estado y asesores; `noindex` y `no-referrer` | Build (`ƒ /visits/[token]`); visual Pendiente (V-82) | Pruebas | Medio | El token es privado: no registrarlo en logs ni enlaces externos |
| `frontend/app/dashboard/agenda/page.tsx` | Pantalla I-08 | "Confirmar por WhatsApp", asesor de seguimiento, resultado registrado y modal de HU-25 (reutiliza `components/Dialog.tsx` sin cambiarlo) | Visual Pendiente (V-83 a V-85) | Pruebas | Medio | — |
| `frontend/lib/visits.ts`, `frontend/types/visit.ts` | Lógica/Tipos | `requestVisit`, `getPublicVisit`, `recordVisitOutcome` y sus tipos | `tsc` exit 0 | Pruebas | Medio | Cambiar el tipo y el serializer en el mismo commit |

### HU-15, HU-16, HU-29, HU-30 · Contactos, avance de estado e interacciones (lote 4, 2026-11-09, DS-50) → estado [HU-15](URBANEX_ESTADO_PROCESOS.md#hu-15) · [HU-16](URBANEX_ESTADO_PROCESOS.md#hu-16) · [HU-29](URBANEX_ESTADO_PROCESOS.md#hu-29) · [HU-30](URBANEX_ESTADO_PROCESOS.md#hu-30)

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/models.py` + `migrations/0003_opportunityinteraction.py` | Modelo | `OpportunityInteraction` (NOTA, CONTRAOFERTA, SISTEMA): inmutable, `CheckConstraint` de precio (solo contraoferta, > 0) y de autor (vacío solo en SISTEMA), `visit` opcional | `OpportunityInteractionModelTests` (13) | Pruebas | Medio | Migración nueva sobre `opportunities.0002` del lote 3: fusionar el PR #21 antes que este |
| `backend/apps/opportunities/services.py` | Servicio | `agent_whatsapp_number()` (HU-15), `validate_web_interest()` y `register_web_interest()` (HU-16), `advance_blocker()` y `advance_status()` (HU-29), `add_interaction()` (HU-30); `get_or_create_contact(refresh_privacy=…)` | `WhatsAppContactApiTests`, `WebInterestApiTests`, `StatusAdvanceApiTests`, `InteractionApiTests` | Pruebas | Alto | `NEXT_STATUS` es el corte temporal de RF-06 (C-09). `refresh_privacy` es `False` por defecto: HU-19 y HU-27 no cambian. `apps.visits` importa este módulo, por eso `Visit` se importa dentro de las funciones |
| `backend/apps/opportunities/views.py`, `urls.py`, `serializers.py` | API | Públicas: `public/properties/<id>/whatsapp/` (30/min) e `/interest/` (3/min y 10/día). Internas: detalle `<id>/`, `<id>/status/` e `<id>/interactions/` (asesor asignado o `role == 'admin'`; otro asesor 404) | Las mismas pruebas + `OpportunityDetailApiTests`, `WebInterestThrottleTests` | Pruebas | Medio | Tasas en la vista y configurables por `scope` (DT-155); las rutas públicas van antes del router. Inventario público en Seguridad §1.3 |
| `backend/apps/opportunities/admin.py` | Admin | `OpportunityInteraction` de solo lectura | — | Pruebas | Bajo | — |
| `frontend/types/opportunity.ts`, `frontend/lib/opportunities.ts` | Tipos/Lógica | Contratos y llamadas del lote 4 (`getWhatsAppContact`, `registerInterest`, `getOpportunity`, `advanceOpportunity`, `createInteraction`) | `tsc` exit 0 | Pruebas | Medio | Cambiar el tipo y el serializer en el mismo commit |
| `frontend/lib/opportunityPipeline.ts` (+ `.test.mjs`, nuevos) | Lógica pura | Etapas de la barra, enlace `wa.me` prellenado, validación de montos y línea de tiempo | `npm test` (5 pruebas nuevas, 22/22) | Pruebas | Bajo | Solo `import type`, para que `node --test` lo ejecute |
| `frontend/components/WhatsAppContactButton.tsx`, `InterestForm.tsx`, `AutoGrowTextarea.tsx` (nuevos) | Componentes UI (P-07) | Botón de WhatsApp (oculto con `null`/404/error), formulario de interés y campo de texto que crece con el contenido | Build; visual Pendiente (V-86 a V-90) | Pruebas | Medio | `AutoGrowTextarea` se reutiliza en I-06A |
| `frontend/app/properties/[id]/page.tsx` | Pantalla P-07 | Monta el botón (bajo el precio) y el formulario (antes de las franjas), solo si la propiedad está Disponible | Build | Pruebas | Medio | La ficha la tocan también HU-12, HU-18 y HU-19 |
| `frontend/app/dashboard/opportunities/[id]/page.tsx` (nuevo) | Pantalla I-06A | Barra de 4 etapas, avance con confirmación (`Dialog`), historial, formulario de nota o contraoferta y visitas | Build (`ƒ /dashboard/opportunities/[id]`); visual Pendiente (V-91 a V-95) | Pruebas | Medio | Reutiliza `components/Dialog.tsx` sin cambiarlo |
| `frontend/app/dashboard/opportunities/page.tsx` | Pantalla I-06 | Enlace "Ver detalle" y nombre del contacto hacia I-06A | Build | Pruebas | Bajo | — |

### HU-33, HU-31, HU-21, HU-23 · Seguimiento, Perdida, cancelar y visita coordinada (lotes 5 y 6, 2026-11-13, DS-52) → estado [HU-33](URBANEX_ESTADO_PROCESOS.md#hu-33) · [HU-31](URBANEX_ESTADO_PROCESOS.md#hu-31) · [HU-21](URBANEX_ESTADO_PROCESOS.md#hu-21) · [HU-23](URBANEX_ESTADO_PROCESOS.md#hu-23)

Sin migraciones ni archivos de §3.

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/services.py` | Servicio | `mark_lost()` y `LOSS_REASONS` (HU-31); `accepts_interactions()` (Cierre y Perdida) | `MarkLostApiTests` (11), `InteractionApiTests` | Pruebas | Alto | Perdida desde un estado con reserva: DT-158 (HU-35). `Visit` se importa dentro de la función (ciclo con `apps.visits`) |
| `backend/apps/opportunities/serializers.py`, `views.py` | API | Detalle con `documents` (HU-33, de la propiedad, sin enlace), `can_mark_lost` y `loss_or_reversion_reason`; `POST <id>/lose/`; `eligible-properties/?mine=1` (HU-23) | `OpportunityFollowUpApiTests` (3), `MarkLostApiTests`, `test_mine_filters_the_agent_properties_but_not_for_admin` | Pruebas | Medio | Lee `apps.documents.Document` sin modificar esa app; DT-31 sigue abierta |
| `backend/apps/visits/services.py` | Servicio | `cancel_visit()` y avisos (HU-21); `register_coordinated_visit()`, `reschedule_visit()`, `agent_free_slots()`, `agent_lead_time()` (HU-23); `request_visit()` con `registered_by`, `origin_channel` y `lead_time` opcionales; `record_visit_event()` (entrada SISTEMA) | `ClientVisitCancelTests` (5), `AgentVisitCancelTests` (6), `CoordinatedVisitTests` (9), `RescheduleVisitTests` (7) + las del lote 3 sin cambios | Pruebas | Alto | `request_visit()` es el camino de HU-19: sus valores por defecto mantienen el comportamiento del cliente. Plazos configurables sin tocar `settings.py`: `VISIT_CLIENT_CANCEL_NOTICE_MINUTES` (60) y `VISIT_AGENT_MIN_LEAD_TIME_MINUTES` (30) |
| `backend/apps/visits/views.py`, `urls.py`, `serializers.py` | API | Pública: `POST public/<token>/cancel/` (30/min, mismo 404 que P-08). Internas: `<id>/cancel/`, `<id>/reschedule/`, `<id>/reschedule-slots/`, `coordinated/`, `coordinated/free-slots/`; `can_cancel` en la agenda y `can_cancel`/`cancel_until` en P-08 | Las mismas pruebas; `test_each_visit_shows_property_client_date_and_time` y `test_shows_property_date_status_and_agent_until_start` con los campos nuevos | Pruebas | Medio | Inventario público en Seguridad §1.3 |
| `frontend/types/opportunity.ts`, `frontend/lib/opportunities.ts`, `frontend/lib/opportunityPipeline.ts` (+ `.test.mjs`) | Tipos/Lógica | `OpportunityDocument`, `LOSS_REASONS`, `markOpportunityLost()`, `getEligibleProperties(mine)`; `buildTimeline` con documentos | `npm test` 23/23; `tsc` exit 0 | Pruebas | Medio | `LOSS_REASONS` debe coincidir con el backend |
| `frontend/types/visit.ts`, `frontend/lib/visits.ts` | Tipos/Lógica | `cancelPublicVisit()`, `cancelVisit()`, `getCoordinatedSlots()`, `createCoordinatedVisit()`, `getRescheduleSlots()`, `rescheduleVisit()` | `tsc` exit 0 | Pruebas | Medio | — |
| `frontend/app/dashboard/opportunities/[id]/page.tsx` | Pantalla I-06A | Documentos en la línea de tiempo (HU-33) y "Marcar como perdida" con diálogo (HU-31) | Build; visual Pendiente (V-96 a V-99) | Pruebas | Medio | DT-156 sin tocar |
| `frontend/app/visits/[token]/PublicVisitView.tsx` | Pantalla P-08 | "Cancelar visita" con confirmación hasta 1 h antes (HU-21) | Build; visual Pendiente (V-100) | Pruebas | Medio | — |
| `frontend/app/dashboard/agenda/page.tsx` | Pantalla I-08 | "Cancelar" con motivo (HU-21), "Reprogramar" y "Registrar visita coordinada" (HU-23) | Build; visual Pendiente (V-100 a V-103) | Pruebas | Medio | Reutiliza `components/Dialog.tsx` sin cambiarlo |
| `frontend/components/ManualVisitDialog.tsx` (nuevo) | Componentes UI (I-08) | `ManualVisitDialog` y `RescheduleVisitDialog` (HU-23) | Build; visual Pendiente (V-102, V-103) | Pruebas | Medio | — |

### HU-35, HU-36, DT-163 y DT-158 · Abono de reserva y documentos de la transacción (lote 7, 2026-11-28, DS-53) → estado [HU-35](URBANEX_ESTADO_PROCESOS.md#hu-35) · [HU-36](URBANEX_ESTADO_PROCESOS.md#hu-36)

Migraciones: `opportunities/0004_reservationdeposit` y `documents/0003_document_opportunity` (la segunda depende de la primera). Ninguna en `users` y ningún archivo de §3 tocado (`settings.py`, `config/urls.py`, `lib/api.ts`, catálogo y ficha pública sin cambios).

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/models.py` + `migrations/0004_reservationdeposit.py` | Modelo | `ReservationDeposit` inmutable (monto > 0, fecha no futura, método, referencia, registrado por, `is_current` con un solo vigente por oportunidad); `reservation_amount` es copia del monto | `ReservationDepositModelTests` (5) | Pruebas | Alto | Solo `is_current` puede cambiar (para HU-42). No escribir `reservation_amount` fuera de `register_reservation()` |
| `backend/apps/opportunities/services.py` | Servicio | `NEXT_STATUS` completo de RF-06 (sin el atajo, C-09); `register_reservation()` (abono, oportunidad Reservada e inmueble Reservado en una transacción, bloqueando oportunidad y luego inmueble); `is_frozen()`, `PropertyReserved` (409), `lost_blocker()` (DT-158), `upload_transaction_document()` (HU-36), aviso de DT-163 desde `mark_lost()` | `ReservationApiTests` (9), `FrozenOpportunityTests` (5), `ReservationLossRuleTests` (2), `LostVisitNoticeTests` (5), `StatusAdvanceApiTests` ajustadas | Pruebas | Alto | `RESERVED_PROPERTY_STATUS = 'reservador'` (errata DT-16): si Sebas migra a `reservado`, cambiarlo aquí. Mismo orden de bloqueos en `advance_status()` y `register_reservation()` |
| `backend/apps/opportunities/serializers.py`, `views.py` | API | `POST <id>/reservation/`; detalle con `reservation`, `is_frozen`, `property_status`, `can_register_reservation`, `accepts_transaction_documents`, `mark_lost_blocked_reason` y documentos con `scope`; `property_reserved_response()` (409 con `code`) | Las mismas pruebas; `TransactionDocumentsInTimelineTests` | Pruebas | Medio | `apps.visits` importa `property_reserved_response` de estas vistas |
| `backend/apps/opportunities/management/commands/setup_reservation_demo.py` (nuevo) | Datos de prueba | Escenarios A a F de la Ronda 10; solo `DEBUG` y SQLite; idempotente; no crea usuarios | `SetupReservationDemoCommandTests` (3) | Pruebas | Bajo | Reutiliza `_setup_property()` de `setup_demo_data` y la vista de publicar de HU-53, sin modificarlos |
| `backend/apps/documents/models.py` + `migrations/0003_document_opportunity.py` | Modelo | `Document.opportunity` (FK nullable) y `property` nullable con la regla "exactamente uno"; versionado por oportunidad y tipo; tipo `COMPROBANTE_ABONO`; carpeta `documents/opportunity_<id>/` | `TransactionDocumentApiTests` (11) y las de HU-03 sin cambios | Pruebas | Alto | `upload_new_version()` recibe `property=` u `opportunity=` por nombre. `apps/documents` no tiene dueño en `AGENTS.md` §4 (HU-03 de Pablo; DT-92 de Sebas): avisar a Sebas |
| `backend/apps/documents/serializers.py`, `views.py` | API | `POST /api/documents/` con `opportunity` (ajena o inexistente: 404; tipos y estado de la transacción); `GET ?opportunity=`; el asesor ve los de sus propiedades y los de sus oportunidades | Las mismas pruebas | Pruebas | Alto | El captador no ve los documentos de una oportunidad de otro asesor |
| `backend/apps/visits/services.py`, `views.py` | Servicio/API | 409 `property_reserved` en franjas libres, solicitud del portal y visita coordinada (`request_visit()` lo vuelve a comprobar con el inmueble bloqueado); `send_lost_cancellation_notice()` (DT-163) | `ReservedPropertyVisitTests` (4), `LostVisitNoticeTests` | Pruebas | Medio | Los demás estados no públicos siguen en 404 |
| `frontend/types/opportunity.ts`, `frontend/lib/opportunities.ts`, `frontend/lib/opportunityPipeline.ts` (+ `.test.mjs`) | Tipos/Lógica | Tipos del abono y de los documentos; `registerReservation()`, `listTransactionDocuments()`, `uploadTransactionDocument()` y `downloadDocument()` (con `fetch`, DT-165); barra de 6 etapas, `isNotFutureDate`, `documentFileProblem`, `groupDocumentVersions` | `npm test` 46/46; `tsc` exit 0 | Pruebas | Medio | `RESERVATION_METHODS` y `TRANSACTION_DOC_TYPES` deben coincidir con el backend |
| `frontend/app/dashboard/opportunities/[id]/page.tsx` | Pantalla I-06A | Formulario y recuadro del abono, aviso de congelada, texto de HU-42 en lugar de "Marcar como perdida" con reserva, sección "Documentos de la transacción" | Build; visual Pendiente (V-104 a V-112) | Pruebas | Medio | DT-156 sin tocar |

### HU-40, HU-41, HU-42 y HU-43 · Cierre, comisión, reversión y reapertura (lote 8, 2026-12-07, DS-54) → estado [HU-40](URBANEX_ESTADO_PROCESOS.md#hu-40) · [HU-41](URBANEX_ESTADO_PROCESOS.md#hu-41) · [HU-42](URBANEX_ESTADO_PROCESOS.md#hu-42) · [HU-43](URBANEX_ESTADO_PROCESOS.md#hu-43)

Migración: solo `opportunities/0005_commissionagreement`. No hay ninguna en `users`. No se tocó ningún archivo de §3: `settings.py`, `config/urls.py`, `SiteNav.tsx`, `lib/api.ts` y `apps/visits` siguen sin cambios.

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/models.py` + `migrations/0005_commissionagreement.py` | Modelo | `CommissionAgreement` inmutable: captador, asesor, precio base, % total, % del captador, montos, notas, quién y cuándo. Restricciones de rango en la base | `test_the_agreement_is_immutable`, `CommissionApiTests` (7) | Pruebas | Medio | No se edita ni se borra (`save`, `delete` y `queryset.update` lo impiden). Si se vuelve a cerrar se crea otro y vale el último |
| `backend/apps/opportunities/services.py` | Servicio | `confirm_closing()`, `finalize_closing()`, `register_commission()`, `return_to_agent()`, `revert_reservation()`, `reopen_closing()`, `closing_actions()`, `operation_of()` (venta por defecto hasta el PR #30), `cancel_scheduled_visits()` (también lo usa `mark_lost()`), `PropertyStateConflict` (409), correos de devolución y reapertura en `on_commit`, gancho `notify_interest_list()` vacío (HU-14) | `ConfirmClosingApiTests` (12), `ReturnToAgentApiTests` (6), `RevertReservationApiTests` (8), `ReopenClosingApiTests` (7), `OperationOfTests` (2) | Pruebas | Alto | Bloqueo: oportunidad y luego inmueble. `finalize_closing()` bloquea las demás oportunidades **después** del inmueble: revisar con PostgreSQL (DT-68). Al integrar el PR #30, quitar el valor por defecto de `operation_of()` y probar arriendo |
| `backend/apps/opportunities/serializers.py`, `views.py` | API | `POST <id>/close/`, `commission/`, `return/`, `revert-reservation/`, `reopen/` (`admin_action`: 404 ajena, 403 asesor antes de leer el cuerpo, 400 y 409 con `code`); `?queue=closing` solo para el admin; detalle con `closed_at` y bloque `closing` solo para el admin (por el `request` del contexto) | `ClosingPermissionTests` (6) | Pruebas | Alto | Toda respuesta de detalle debe usar `detail_response()` para que el admin reciba `closing` |
| `backend/apps/opportunities/admin.py` | Admin | `CommissionAgreementAdmin` de solo lectura | — | Pruebas | Bajo | — |
| `backend/apps/opportunities/management/commands/setup_closing_demo.py` (nuevo) | Datos de prueba | Escenarios G a M de la Ronda 11. Solo con `DEBUG` y SQLite; idempotente. Crea o reutiliza el captador `asesor.captador.demo` con `DEMO_PASSWORD` | `SetupClosingDemoCommandTests` (3) | Pruebas | Bajo | Usa los servicios reales; no escribe estados a mano |
| `frontend/components/ClosingAdminPanel.tsx` (nuevo) | Componente A-03 | Recuadro "Cierre (administrador)": confirmar el cierre, acuerdo de comisión con vista previa, devolver, revertir y reabrir con motivo. Un 409 recarga la ficha | Build, `tsc`, `eslint`; visual Pendiente (V-113 a V-121) | Pruebas | Medio | Solo se monta para el admin; el servidor vuelve a comprobarlo (403) |
| `frontend/app/dashboard/opportunities/[id]/page.tsx`, `frontend/app/dashboard/opportunities/page.tsx` | Pantallas I-06A e I-06 | Monta el panel si `role === "admin"` y hay `closing`; textos de Pendiente de comisión y Cierre; botón "Cola de cierre" solo para el admin | Build; visual Pendiente (V-113) | Pruebas | Medio | DT-156 sin tocar |
| `frontend/types/opportunity.ts`, `frontend/lib/opportunities.ts`, `frontend/lib/opportunityPipeline.ts` | Tipos/Lógica | `ClosingInfo`, `CommissionAgreement` y las cargas de las acciones; `confirmClosing()`, `registerCommission()`, `returnToAgent()`, `revertReservation()`, `reopenClosing()`; `isPercent`, `priceDiffers`, `commissionPreview` (en centavos) | `npm test` 50/50 (4 pruebas nuevas al final de `lib/opportunityPipeline.test.mjs`, autorizadas por Pablo el 2026-12-07) | Pruebas | Medio | `commissionPreview` redondea igual que el backend (mitad hacia arriba) |

### HU-04, HU-06, HU-08 · Motor con 1-2 comparables y comparables legibles (2026-12-08, DS-55, DT-80) → estado [HU-04](URBANEX_ESTADO_PROCESOS.md#hu-04) · [HU-06](URBANEX_ESTADO_PROCESOS.md#hu-06) · [HU-08](URBANEX_ESTADO_PROCESOS.md#hu-08)

Rama `feat/URB-7-9-HU-04-HU-06-motor-c02-dt80` (Jira URB-7 y URB-9). **Sin migraciones** ni dependencias; ningún archivo de §3 tocado. **Choque esperado con el PR #30 de Sebas** (sin fusionar): toca `Sample`, `_sample_snapshot()` y `compute()` en `engine/calculator.py`, un mensaje de `_apply_engine()` en `models.py`, `subject_blocker()` y `find_candidates()` en `services.py`, y agrega pruebas al final de `tests.py`. Esta rama no toca `Sample` ni `_sample_snapshot()` y pone sus pruebas en medio del archivo, para reducir conflictos.

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/appraisals/engine/calculator.py` | Dominio puro | `compute()`: 0 → manual; 1-2 → cálculo con confianza MEDIO; 3-5 igual que antes. Sin CV con 1 comparable. `RANGE_BANDS` (±10/15/20 %, fuera de θ) y claves nuevas del snapshot (`sample_size`, `confidence_reason`, `range_*`) | `EngineFewComparablesTests` (4, incluida la huella de `a13e8ab`) | Pruebas | Medio (choque con el PR #30) | No cambiar los pasos de 3-5: la prueba de huella lo detecta |
| `backend/apps/appraisals/models.py` | Modelo | `_apply_engine()`: 1-2 solo si hay menos de 3 candidatos (400 si no); `_with_descriptions()` copia título, ubicación y distancia en el snapshot nuevo (DT-80 a) | `FewComparablesApiTests` (7) | Pruebas | Bajo | El snapshot se escribe solo al crear; nunca reescribir los guardados |
| `backend/apps/appraisals/serializers.py` | API | `comparables_current_info`: título y ubicación actuales para snapshots antiguos (DT-80 b), solo lectura | `test_old_snapshot_shows_current_title_without_rewriting_it` | Pruebas | Bajo | Muestra datos de mercado de otros asesores, como la API de candidatos (DT-76) |
| `backend/apps/appraisals/views.py`, `services.py` | API | `candidates/`: `notice` con 1-2 candidatos, `min_selectable` y bloqueos sin códigos (DT-176) | `FewComparablesApiTests` | Pruebas | Bajo | — |
| `backend/apps/appraisals/management/commands/setup_comparables_demo.py` | Datos de prueba | Escenarios Conocoto (1), Calderón (2) y sujetos Pifo (0), Conocoto y Calderón del asesor demo (si existe); solo `DEBUG` | `SetupComparablesDemoCommandTests` (4) | Pruebas | Bajo | Importa `AGENT_EMAIL` de `apps/users` (de Sebas, solo lectura); DT-175 |
| `frontend/lib/appraisalConfidence.ts` (+ `.test.mjs`, nuevos) | Lógica | Aviso de confianza, rango, aviso suave fuera de rango, etiqueta del comparable y ayuda por columna | `npm test` (4 pruebas) | Pruebas | Bajo | Textos sin códigos (la prueba lo revisa) |
| `frontend/app/dashboard/properties/[id]/appraisal/comparables/page.tsx` | Pantalla I-11 | Aviso de la API, mínimo elegible, diálogo con confianza media; el manual no envía comparables | Build; visual Pendiente (V-123 a V-126, V-129, V-130) | Pruebas | Bajo | — |
| `frontend/app/dashboard/properties/[id]/appraisal/page.tsx` | Pantalla I-12 | Aviso de confianza, rango, aviso suave al calibrar, tabla legible con leyenda | Build; visual Pendiente (V-124 a V-129) | Pruebas | Bajo | — |
| `frontend/types/appraisal.ts` | Tipos | Campos nuevos del snapshot, `comparables_current_info`, `notice`, `min_selectable` | `tsc` | Pruebas | Bajo | Mantener igual al serializer y a `candidates/` |

**(2026-12-11, DS-56, ~~URB-15~~ URB-13, clave corregida el 2026-12-13) Publicar sin avalúo aprobado:** `backend/apps/users/views.py` (compartido; de Sebas; ~~avisado por Pablo~~ **(2026-12-13)** Pablo avisó a Sebas el 13-dic a las 23:30 por WhatsApp) separa `get_missing_publication_requirements()` (foto y corretaje) de `get_publication_warnings()` (alerta `no_approved_appraisal`), que viaja en `warnings` del 200 de publicar y de `publication-requirements` → `frontend/types/appraisal.ts` (`PublicationWarning`, `PublishSuccessResponse`) → `frontend/lib/appraisalReference.ts` (+ `.test.mjs`, nuevos: ids con avalúo aprobado y estados con etiqueta) → `frontend/app/dashboard/page.tsx` (compartido: diálogo "¿Publicar?", aviso verde, etiqueta en "Mis propiedades" con una consulta a `/api/appraisals/`, fila del Expediente). Pruebas: `apps.users.tests` y `npm test`; visual Pendiente (V-131, V-132); **(2026-12-13)** Aprobado por Pablo (V-131 con observación; repetida a las 22:25 con #47, sin avalúo: Aprobado). Precaución: si vuelve un requisito ligado al avalúo, cambiar ambas funciones y el tipo `MissingRequirementCode`.

### HU-37 y HU-39 · Validar documentos, bloqueo documental del cierre y alertas (lote 9, 2026-12-14, DS-57) → estado [HU-37](URBANEX_ESTADO_PROCESOS.md#hu-37) · [HU-39](URBANEX_ESTADO_PROCESOS.md#hu-39)

Rama `feat/URB-41-43-HU-37-39-documentos-lote9` (desde `develop` `985184b`; `ba1edaa` integrado en `28744f7`). **Sin migraciones** ni dependencias. Ningún archivo de §3 tocado (`settings.py`, `config/urls.py`, `SiteNav.tsx`, `lib/api.ts`). Toca `backend/apps/documents/`, que no tiene dueño en `AGENTS.md` §4 (según Pablo, él avisa a Sebas). Choque posible con el PR #30 de Sebas en `frontend/app/dashboard/opportunities/page.tsx` y, cuando entre, en `operation_of()` (arriendo).

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/documents/models.py` | Modelo | `ecuador_today()`; `is_expired`, `days_to_expiration` y `expiring_soon` con el día de Ecuador (el último día vale) | 2 pruebas nuevas en `apps/documents/tests.py` | Pruebas | Bajo | Sin migración. Para vigencias no usar `timezone.localdate()` (UTC, DT-01, DT-190) |
| `backend/apps/documents/serializers.py`, `views.py` | API | `DocumentReviewSerializer`; `POST <uuid>/validate/`: 404 si no lo ve, 403 si no es admin, 400 por la entrada; llama a `review_document()` | `DocumentValidationApiTests` (7) | Pruebas | Medio | El orden 404 → 403 → 400 es a propósito: no cambiarlo sin cambiar las pruebas |
| `backend/apps/opportunities/services.py` (bloque del lote 9, desde `CLOSING_DOCUMENTS`) | Servicio | Los 5 documentos de la venta y el estado de cada uno; `closing_documents_status()`, `closing_documents_blocker()`, `require_closing_documents()`; `review_document()` y correo de rechazo en `on_commit`; `document_alerts()`. Lo llaman `advance_blocker()`, `advance_status()`, `confirm_closing()`, `register_commission()` y `closing_actions()` | `ClosingDocumentsStatusTests` (7), `AdvanceWithDocumentsApiTests` (4), `ClosingDocumentsBlockTests` (5), `ReviewDocumentServiceTests` (8), `DocumentAlertsServiceTests` (7), `ClosingDocumentsEndToEndTests` (1) | Pruebas | Alto | Un solo texto de bloqueo para la API, I-06A y el recuadro del admin. El estado del inmueble (409) se revisa antes que los documentos |
| `backend/apps/opportunities/serializers.py`, `views.py` | API | Detalle con `closing_documents` y `can_validate_documents`; resumen de documentos con vigencia y quién decidió; `GET document-alerts/` | `DocumentValidationApiTests`, `DocumentAlertsApiTests` (3) | Pruebas | Medio | `can_validate_documents` solo oculta los botones; el servidor vuelve a comprobarlo (403) |
| `backend/apps/opportunities/management/commands/setup_documents_demo.py` (nuevo) y `setup_closing_demo.py` | Datos de prueba | Los 5 casos del lote 9 (en regla, falta, rechazado, vencido y pendiente); el del lote 8 ahora carga y aprueba los 5 documentos antes de Pendiente de cierre | `SetupDocumentsDemoCommandTests` (2), `SetupClosingDemoCommandTests` (3) | Pruebas | Bajo | Solo con `DEBUG` y SQLite; usan los servicios reales |
| `backend/apps/opportunities/tests.py` (auditoría §11 del PR #34, 2026-12-16) | Pruebas | 4 pruebas nuevas, sin cambiar el código: `ClosingDocumentsStatusTests.test_the_block_uses_the_ecuador_night_not_utc` (hora fijada de 19:00 a 23:59 de Ecuador, sin pasar `today`: vigente el último día, vencido al siguiente), `ReviewDocumentServiceTests.test_a_failed_email_keeps_the_rejection_and_is_logged`, `DocumentAlertsServiceTests.test_closed_and_lost_opportunities_have_no_alerts` y `DocumentValidationApiTests.test_without_a_session_there_is_no_access` | Estándares §4, ejecución del 2026-12-16 posterior a la auditoría | Pruebas | Bajo | La carrera entre el rechazo y el cierre en PostgreSQL no se puede probar en SQLite: DT-194 |
| `frontend/app/dashboard/opportunities/[id]/page.tsx` | Pantalla I-06A | Sección "Documentos para el cierre" con el estado de cada documento; "Aprobar" y "Rechazar" (diálogo con motivo) solo con `can_validate_documents`; enlace a las alertas; sin textos con códigos de HU | Build, `tsc`, `eslint`; ~~visual Pendiente~~ visual Aprobado (V-133 a V-136, Pablo, 2026-12-15) | Pruebas | Medio | DT-169 sin tocar. Pendientes de la Ronda 12: DT-191 (ancla `#closing-docs-title` en la URL), DT-192 (aviso de Perdida bloqueada sin contexto) y DT-193 (texto fijo "Vendido o Arrendado") |
| `frontend/components/ClosingAdminPanel.tsx` | Componente A-03 | Aviso con `documents_blocked_reason` y enlace a la sección | Build; ~~visual Pendiente~~ visual Aprobado (V-136, Pablo, 2026-12-15) | Pruebas | Bajo | El enlace deja `#closing-docs-title` en la URL (DT-191) |
| `frontend/app/dashboard/documents/alerts/page.tsx` (nuevo), `frontend/app/dashboard/opportunities/page.tsx` | Pantalla | Página "Alertas de documentos" con filtros por tipo; botón en la cartera para los dos roles | Build; ~~visual Pendiente~~ visual Aprobado (V-137 con nota y V-138, Pablo, 2026-12-15) | Pruebas | Bajo | Sin enlace en `SiteNav.tsx` (DT-189) |
| `frontend/types/opportunity.ts`, `frontend/lib/opportunities.ts`, `frontend/lib/documentChecklist.ts` (+ `.test.mjs`, nuevos) | Tipos/Lógica | Tipos del estado documental y de las alertas; `reviewDocument()`, `getDocumentAlerts()`; motivo, botones, vigencia, colores y filtros | `npm test` (5 pruebas nuevas) | Pruebas | Bajo | `MAX_REJECTION_REASON` igual que el backend (1000) |

### HU-32 · Recordatorios de seguimiento (lote 10, 2026-12-16, DS-58) → estado [HU-32](URBANEX_ESTADO_PROCESOS.md#hu-32)

Rama `feat/URB-36-HU-32-recordatorios-lote10` (desde `develop` `7e2d185`). Migración `opportunities.0006_reminder`; sin dependencias. De §3 solo toca `frontend/app/dashboard/page.tsx` (import y `<RemindersPanel />` debajo del encabezado, commit `0d6a6dd`; choque probable con el PR #30). No toca `settings.py`, `config/urls.py`, `SiteNav.tsx` ni `lib/api.ts`.

**Cómo se conectan:** el comando `generate_reminders` (o, al abrir una oportunidad, `create_assignment_reminder`) escribe filas de `Reminder` → la API `GET /api/opportunities/reminders/` las entrega → `RemindersPanel` las muestra en I-03 (las del usuario) o en I-06A (`?opportunity=<id>`) → "Atender" llama a `POST …/<id>/attend/`.

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/models.py` (`Reminder`), `migrations/0006_reminder.py` | Modelo | Recordatorio con tipo, mensaje, `trigger_key`, atendido, atendido el y atendido por; un solo activo por oportunidad y tipo; uno atendido no vuelve a activo | `ReminderModelTests` (5) | Pruebas | Bajo | No editar la migración una vez fusionada |
| `backend/apps/opportunities/reminders.py` | Servicio | Reglas de DS-58: qué aviso corresponde a cada oportunidad (`inactivity_target`, `visit_target`, `documents_target`), crear, actualizar o cerrar (`sync_opportunity`, `generate_reminders`), Nueva asignación, atender y la función de enganche de HU-28 | `GenerateRemindersTests` (15), `ReminderPrecisionTests` (13) | Pruebas | Alto | Fechas con el día de Ecuador, nunca `timezone.localdate()` (DT-01). Importa de `services.py`; `services.py` y `visits/services.py` lo importan dentro de la función para no crear un ciclo |
| `backend/apps/opportunities/management/commands/generate_reminders.py` | Comando | Corre `generate_reminders()` y escribe los conteos por tipo en la salida y en el log | `test_command_reports_counts_by_type_in_the_log_and_output` | Pruebas | Medio | Se corre a mano (D-06, DT-230); idempotente |
| `backend/apps/opportunities/services.py` (`open_manual_opportunity`, `register_web_interest`), `backend/apps/visits/services.py` (`request_visit`) | Servicio | Llaman a `create_assignment_reminder()` dentro de la transacción que crea la oportunidad | `AssignmentReminderTests` (6) | Pruebas | Medio | Solo cuando se **crea** la oportunidad; no si el asesor la abre para sí mismo (Q10) |
| `backend/apps/opportunities/serializers.py` (`ReminderSerializer`), `views.py` (`ReminderListView`, `ReminderAttendView`), `urls.py`, `admin.py` | API | Listar activos (del usuario o de una oportunidad) y atender; 404 ajeno, 400 ya atendido; admin de Django de solo lectura | `ReminderApiTests` (11), `RemindersEndToEndTests` (1) | Pruebas | Medio | Las rutas `reminders/` van antes del router para no chocar con `<pk>/` |
| `backend/apps/opportunities/management/commands/setup_reminders_demo.py` | Datos de prueba | 6 casos de la Ronda 13; solo SQLite y `DEBUG` | `SetupRemindersDemoCommandTests` (2) | Pruebas | Bajo | No corre el comando; las fechas valen el día en que se crea |
| `frontend/components/RemindersPanel.tsx`, `frontend/lib/reminders.ts`, `frontend/lib/reminders.test.mjs`, `frontend/types/reminder.ts` | Pantalla | Panel con tipo, mensaje, fecha en hora de Ecuador, enlace, contador y "Atender"; lógica pura probada con `npm test` | `npm test` (7 nuevas) | Pruebas | Bajo | Llama a la API con `authFetch` sin modificar `lib/api.ts` |
| `frontend/app/dashboard/page.tsx` (**compartido**), `frontend/app/dashboard/opportunities/[id]/page.tsx` | Pantalla | I-03: panel del usuario; I-06A: sección de la oportunidad | `tsc` y `eslint` (Estándares §4) | Pruebas | Medio | En `dashboard/page.tsx` solo el import y una línea |


### HU-13 y HU-14 · Lista de interesados y aviso de disponibilidad (lote 10 ampliación, 2026-12-21, DS-59) → estado [HU-13](URBANEX_ESTADO_PROCESOS.md#hu-13) y [HU-14](URBANEX_ESTADO_PROCESOS.md#hu-14)

Misma rama `feat/URB-36-HU-32-recordatorios-lote10`, con `develop` `d94fd49` integrado (`0177b01`). Migración `opportunities.0007_opportunity_release_notice` (depende solo de `0006_reminder`); sin dependencias. De §3 solo toca `frontend/components/PropertyActions.tsx` (también lo cambia el PR #37 de Sebas): el import y una línea después del diálogo, en su propio commit (`72951d7`), lejos del bloque que cambia #37. No toca `settings.py`, `config/urls.py`, `SiteNav.tsx`, `lib/api.ts`, `InterestForm.tsx`, `opportunityPipeline.ts` (PR #36), `app/properties/[id]/page.tsx` (PR #37), `apps/users`, `apps/visits` ni `apps/documents`.

**Cómo se conectan:** en la ficha pública de un inmueble Reservado, `PropertyActions` muestra `ReservedInterestForm` → `registerInterest()` (`lib/opportunities.ts`) hace `POST /api/opportunities/public/properties/<id>/interest/` con `release_notice` → `PropertyInterestView` → `register_web_interest()` crea la oportunidad en Lista de interesados (o deja la interacción en la que ya existe) y guarda el correo del aviso → el asesor la ve en la cartera (I-06) y en I-06A (bloque "Aviso de disponibilidad"). Cuando el admin revierte la reserva (`revert_reservation()`), `release_interest_list()` pasa la Lista a Contacto inicial y actualiza su "Nueva asignación" (`on_interest_list_released()` en `reminders.py`), `release_notice_recipients()` calcula a quién avisar y, después del commit, `notify_interest_list()` manda un correo por persona con `send_release_notice()`.

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/opportunities/models.py` (`release_notice_email`, `release_notified_at`), `migrations/0007_opportunity_release_notice.py` | Modelo | Correo para el aviso (consentimiento propio, D4) y cuándo salió (no avisar dos veces) | `ReservedInterestApiTests`, `ReleaseNoticeTests` | Pruebas | Bajo | No editar la migración una vez fusionada |
| `backend/apps/opportunities/services.py` (`validate_web_interest`, `interest_properties`, `register_web_interest`) | Servicio | HU-13: inmueble Reservado → Lista de interesados con canal `INTERES_RESERVADA`; sin duplicados; el titular no entra; relee el estado con el inmueble bloqueado | `ReservedInterestApiTests` (17) | Pruebas | Medio | El formulario de HU-16 usa la misma función: probar los dos estados |
| `backend/apps/opportunities/services.py` (`release_interest_list`, `release_notice_recipients`, `notify_interest_list`, `send_release_notice`, `revert_reservation`) | Servicio | HU-14: la Lista pasa a Contacto inicial (D6); ids calculados en la transacción (D7); un correo por oportunidad en `on_commit`, fallo solo al log | `ReleaseNoticeTests` (14), `InterestListEndToEndTests` (1) | Pruebas | Medio | No llamar a `notify_interest_list` fuera de `on_commit`; reabrir un cierre no avisa (D8). Orden de bloqueos: DT-235 |
| `backend/apps/opportunities/reminders.py` (`ASSIGNMENT_ORIGINS['reserved_web']`, `on_interest_list_released`) | Servicio | Texto de la Nueva asignación al entrar en la Lista; al revertir, la misma dice a quién llamar (decisión 3b) | `test_the_agent_gets_one_reminder_saying_whom_to_call` | Pruebas | Bajo | Un solo activo por tipo: se actualiza, no se crea otro |
| `backend/apps/opportunities/views.py` (`PropertyInterestView`, `RESERVED_INTEREST_OK_MESSAGE`), `serializers.py` (`release_notice`; detalle con `release_notice_email` y `release_notified_at`) | API | Mismo endpoint de HU-16 para Disponible o Reservado; texto fijo por estado; I-06A recibe el correo del aviso | `ReservedInterestApiTests` | Pruebas | Medio | WhatsApp sigue solo para Disponible (`public_property_or_404`) |
| `backend/apps/opportunities/management/commands/setup_interest_list_demo.py` | Datos de prueba | Inmueble "[DEMO-L10B]" Reservado con 3 personas en la Lista (Ronda 14); solo SQLite y `DEBUG`, idempotente | `SetupInterestListDemoCommandTests` (4) | Pruebas | Bajo | Correr después de la Ronda 13; si el inmueble ya se liberó, pide una base nueva |
| `frontend/components/ReservedInterestForm.tsx`, `frontend/lib/reservedInterest.ts`, `frontend/lib/reservedInterest.test.mjs` | Pantalla | Formulario de la Lista (P-06) con la casilla de aviso; validación, errores y texto de I-06A como lógica pura | `npm test` (5 nuevas) | Pruebas | Bajo | Sin casilla de novedades (decisión 5) |
| `frontend/components/PropertyActions.tsx` (**compartido**, PR #37) | Pantalla | Muestra `ReservedInterestForm` solo con el inmueble Reservado | `tsc` y `eslint` | Pruebas | Medio | Solo el import y una línea; no tocar los botones ni la barra fija |
| `frontend/app/dashboard/opportunities/[id]/page.tsx`, `frontend/lib/opportunities.ts`, `frontend/types/opportunity.ts` | Pantalla | I-06A: texto propio de la Lista y bloque "Aviso de disponibilidad" (D5); tipos y envío nuevos | `tsc` y `eslint` | Pruebas | Bajo | — |

### HU-50 · Supervisión de historial de avalúos (Lote 2 de Sebas, 2026-12-21, DS-44, FX-30, FX-31) → estado [HU-50](URBANEX_ESTADO_PROCESOS.md#hu-50)

Rama `feat/URB-52-HU-50-historial-avaluos` (Jira `URB-52`, pantalla `A-05`). **Sin migraciones** ni dependencias nuevas. Módulo `backend/apps/appraisals/` aprobado por Pablo para este alcance; único archivo compartido de §3 tocado: `frontend/app/dashboard/page.tsx` (un enlace solo-admin hacia `/dashboard/appraisals`, en commit separado).

| Ruta | Capa | Responsabilidad | Evidencia | Estado | Riesgo | Precauciones |
|---|---|---|---|---|---|---|
| `backend/apps/appraisals/serializers.py` (`format_property_code`, `get_theta_version`, `AppraisalHistoryFilterSerializer`, `AppraisalHistoryItemSerializer`) | Serializer | Validación estricta de los 5 filtros de `A-05` (`400` ante opciones/fechas inválidas) y contrato de lectura de avalúos aprobados con `property_code` (`INM-0001`) y versión `θ` | `AppraisalHistoryAdminTests` (6 pruebas) | Pruebas | Bajo | Mantener sincronizado con `frontend/types/appraisal.ts`; no alterar `AppraisalSerializer` usado por `I-12` |
| `backend/apps/appraisals/views.py` (`IsAdminRole`, `AppraisalHistoryPagination`, `sanitize_csv_text`, `filter_approved_appraisals`, `history`, `export_csv`) | Vista / API | `GET /api/appraisals/history/` (paginada de a 20, `summary` agregado en BD y `agents`) y `GET /api/appraisals/export-csv/` (UTF-8 con BOM y protección anti-fórmulas OWASP); exclusivos `admin` (`401` anónimo, `403` asesor), bordes diarios en `America/Guayaquil` y `Cache-Control: no-store` | `apps.appraisals.tests` 66/66 OK; suite SQLite 618/618 OK | Pruebas | Medio | No cambiar `get_queryset()` de `list` (`GET /api/appraisals/?property=<id>`), que usan los asesores en `I-12` y `dashboard` (`DS-56`). `sanitize_csv_text` solo aplica a columnas de texto libre para conservar negativos numéricos |
| `backend/apps/appraisals/tests.py` (`AppraisalHistoryAdminTests`) | Pruebas | Permisos `401`/`403`/`200` (incluye admin inactivo), exclusión de `BORRADOR`, campos `INM-0001`/varianza/`θ`, filtros combinables con borde nocturno en Quito, paginación vs. CSV completo y escape anti-fórmulas | 6/6 nuevas aprobadas | Pruebas | Bajo | — |
| `frontend/types/appraisal.ts` (`AppraisalHistoryFilters`, `AppraisalHistoryItem`, `AppraisalHistorySummary`, `AppraisalHistoryAgent`, `AppraisalHistoryResponse`) | Tipos | Contratos TS estrictos (sin `any`) de `history/` y sus filtros | `tsc` exit `0` | Pruebas | Medio | Espejo de `AppraisalHistoryItemSerializer` y `history/` |
| `frontend/lib/appraisals.ts` y `frontend/lib/appraisals.test.mjs` (nuevos) | Lógica / Pruebas | Construcción de query para `history/` y `export-csv/`, validación de fechas, formato `INM-0001`, moneda/brecha/semáforo de varianza y nombre de CSV en hora de Ecuador | `npm test` 82/82 (+5 pruebas) | Pruebas | Bajo | Usar solo `import type` en `lib/appraisals.ts` para ejecución directa con `node --test` |
| `frontend/app/dashboard/appraisals/page.tsx` (nuevo) | Pantalla `A-05` | Supervisión solo-admin con `PageLayout width="standard"`, `PageHeader`, `Dialog.tsx` (detalle completo y error CSV), `authFetch`, 4 tarjetas KPI, filtros combinables, exportación CSV y 4 estados (carga, éxito, vacío, error/`403` con `role="alert"`) | `eslint`, `next build` (`17/17`) y `tsc` exit `0`; `V-52.1..5` **Aprobado por Sebas** (`57f89e0`*) | Pruebas | Bajo | Sin `SiteNav` adicional ni `"← Volver al panel"` redundante (`PLANTILLA_VISTA.md`, `DS-42`) |
| `frontend/app/dashboard/page.tsx` (**compartido**) | Integración panel | Enlace `"Historial de avalúos"` hacia `/dashboard/appraisals` visible únicamente cuando `userInfo.role === "admin"` | `build`, `tsc` y `eslint` exit `0`; `V-52.1` **Aprobado por Sebas** (`57f89e0`*) | Pruebas | **Alto (compartido)** | Mantener en **commit separado** para facilitar reconciliación con `feat/atributos-propiedad` |
| `frontend/components/SiteNav.tsx` (**compartido**) | Navegación raíz | `DT-131` (fix `V-108 (c)` / `V-52.1`): espera `sessionSnapshot` antes de redirigir rutas `/dashboard/...` a `/login` | `npm test` 95/95 post-merge, `eslint`, `build` y `tsc` exit `0`; `V-52.1` **Aprobado por Sebas** (`57f89e0`, fecha `2026-12-21 23:51` por confirmar) | Pruebas | **Alto (compartido)** | Mantener en **commit separado** al preparar el PR |

## 2. Mapa de dependencias de Avalúos (HU-04, HU-06, HU-08)

```mermaid
flowchart LR
  subgraph Existe["Existe hoy"]
    P[Property<br/>apps/users/models.py]
    U[User.role<br/>admin/asesor]
    D[Document CORRETAJE<br/>apps/documents]
    T[types/property.ts]
    DB[dashboard/page.tsx<br/>pestaña Expediente]
    PUB[PropertyPublishView<br/>exige requisitos HU-53]
    IMM[Patrón de inmutabilidad<br/>Document]
    A[apps.appraisals<br/>Appraisal base, sin motor]
    UI[Pantalla I-12<br/>/dashboard/properties/id/appraisal]
  end
  subgraph Falta["Falta / por decidir"]
    Z[Property.zone y demás<br/>campos de RF-01]
    D04[Decisión D-04<br/>fórmula y umbrales]
    C02[Contradicción C-02<br/>1–2 comparables]
    SEED[Datos de comparables<br/>sintéticos]
    UI11[Pantalla I-11<br/>comparables]
  end
  P -->|FK property| A
  U -->|agent, permisos| A
  Z --> A
  D04 --> A
  C02 --> A
  SEED --> A
  IMM -.patrón.-> A
  A -->|avalúo aprobado| PUB
  D -->|corretaje vigente| PUB
  A --> UI
  T --> UI
  UI11 -.HU-04.-> A
  A -.estado del requisito.-> DB
  DB -->|botón Avalúo| UI
```

| Dependencia | Tipo | Detalle | Archivo |
|---|---|---|---|
| `Property` como sujeto del avalúo | **Confirmada** | FK a `'users.Property'` (el modelo vive en la app `users`, no en `apps.properties`) | `backend/apps/users/models.py` |
| Precio por m² de comparables | **Confirmada** | Existen `price` (Decimal) y `area_m2` (Float). Mezclar Decimal con Float exige conversión explícita | `backend/apps/users/models.py` |
| Mismo tipo de propiedad | **Confirmada** | `property_type`: `casa`, `departamento`, `local`, `terreno` | `backend/apps/users/models.py` |
| Segmentación por zona | **Provisional (2026-10-28, DS-21 §7)** | No existe `zone`: se usa un radio de 1,5 km entre coordenadas (θ). Las propiedades sin coordenadas no se pueden calcular (registro manual). Destino: `zone` con lista controlada (N-03) | DT-19, `engine/calculator.py` (`same_zone`) |
| Otras variables del motor (antigüedad, conservación, área útil, operación) | **Falta / D-04** | No existen; cuáles se usan depende de D-04 | DT-19 |
| Qué propiedades sirven de comparables (¿estados? ¿solo vendidas?) | **POR CONFIRMAR** | RF-11 dice "base interna" sin precisar estados | Decisión de negocio |
| Requisito de publicación | **Implementada (2026-10-24)** | `get_missing_publication_requirements()` usa `Appraisal.objects.approved()`; `test_publish_property_permission` reescrita | `backend/apps/users/views.py`, `backend/apps/users/tests.py` |
| Contrato de corretaje | **Implementada (2026-10-24)** | Versión vigente, no vencida y no `RECHAZADO` (DS-04) | `backend/apps/users/views.py` |
| Permisos | **Confirmada** | Patrón `role == 'admin' or property.agent_id == user.id` (en `PropertyOwnerOrAdminOrReadOnly` y `user_can_access_property`). En la BD de desarrollo **no hay asesores ni admins** hasta ejecutar `setup_demo_data` (2026-10-27, DT-14) | `backend/apps/users/views.py`, `backend/apps/documents/serializers.py` |
| Autenticación | **Confirmada** | JWT Bearer; el frontend lee `sessionStorage.getItem("access")` | `frontend/app/dashboard/page.tsx` |
| Inmutabilidad del avalúo (HU-08) | **Implementada (2026-10-24)** | Mismo enfoque que `Document` + ciclo BORRADOR → APROBADO | `backend/apps/appraisals/models.py` |
| Tipos TS | **Implementada (2026-10-25)** | `frontend/types/appraisal.ts`; importa `Property` de `types/property.ts` sin duplicarlo | `frontend/types/appraisal.ts` |
| Pantalla I-12 | **Implementada (2026-10-25), visual pendiente** | Ruta `/dashboard/properties/[id]/appraisal` (DS-10) | `frontend/app/dashboard/properties/[id]/appraisal/page.tsx` |
| Indicador en la UI | **Implementada (2026-10-25, fase 3), visual pendiente** | La fila "Avalúo aprobado" de la pestaña Expediente consulta `GET /api/appraisals/?property=<id>` al editar | `frontend/app/dashboard/page.tsx` |
| Zona horaria | **Confirmada** | `TIME_ZONE='UTC'`: las fechas del avalúo se guardarán en UTC (DT-01) | `backend/config/settings.py` |
| Borrador IA (HU-07) | Fuera del alcance de Sebas | No hay servicio LLM configurado; HU-08 necesita un campo de justificación aunque HU-07 no exista | — |

## 3. Archivos compartidos que requieren coordinación

| Archivo | Por qué es compartido | Qué coordinar antes de tocarlo |
|---|---|---|
| `backend/apps/users/models.py` | `User` + `Property` + `PropertyImage` en un solo archivo | Avisar antes de agregar campos; dos migraciones `users.0007` paralelas generan conflicto (`makemigrations --merge`) |
| `backend/apps/users/migrations/` | Numeración secuencial e historial compartido | Hacer pull antes de `makemigrations`; no editar migraciones aplicadas. `0007` se ajustó por C-08 después de su aplicación en Supabase; no corrige allí los datos (DT-93/DT-96). Sebas propuso restablecer la base de desarrollo y migrar desde `develop` junto a Pablo: propuesta **POR CONFIRMAR**, no ejecutada (corregido por Pablo, 2026-11-03) |
| `backend/config/settings.py` | `INSTALLED_APPS`, zona horaria, DRF | Un cambio de `TIME_ZONE` o de los permisos por defecto afecta a todas las apps. (2026-10-30) Incluye `apps.opportunities` (una línea, FX-19); la rama de HU-44 cambia otras zonas del archivo (BD y correo). Si DT-01 cambia `TIME_ZONE`, el filtro de fechas de I-06 sigue bien: ya usa `America/Guayaquil` de forma explícita |
| `backend/config/urls.py` | Rutas raíz | Ya incluye `api/appraisals/` (2026-10-24) y `api/opportunities/` (2026-10-30); agregar rutas nuevas sin tocar las demás |
| `backend/apps/users/views.py` | Catálogo, detalle y publicación | `PUBLIC_STATUSES` y `get_missing_publication_requirements()` son reglas de negocio: cambiarlas exige actualizar pruebas, Estado de procesos y Deuda |
| `frontend/app/dashboard/page.tsx` | Modal de propiedad + Expediente + lista | Es el punto de entrada y la integración del flujo funcional de I-12; mantener sus cambios acotados y en un commit de integración propio dentro de la funcionalidad (DS-13) |
| `frontend/types/property.ts` | Contrato usado por 5 archivos | Cambiar el tipo y el serializer en el mismo commit |
| `backend/db.sqlite3` | **Ya no se versiona (2026-10-31, DS-25, `9872e98`)**; cada copia tiene la suya | Antes del primer pull de `develop` con DS-25, copiarla fuera del repo: Git la borra de la carpeta. Los datos demo se recrean con `setup_demo_data` (DT-02) |
| `frontend/lib/api.ts` (2026-10-25) | Cliente HTTP de todas las pantallas (`apiFetch`, `authFetch`) | No cambiar la firma de `apiFetch` (lo usa el login). `authFetch` convierte los 401 en un mensaje genérico de sesión vencida; afecta a I-06, I-07, I-11, I-12 y el dashboard |
| `backend/apps/users/views.py` + `serializers.py` (seguridad, 2026-10-27) | Visibilidad de propiedades e imágenes por usuario | Antes de tocar la visibilidad (DT-39) o las fotos (DT-10), leer el estado por componente de [Seguridad §1.1](URBANEX_SEGURIDAD_Y_DEUDA.md#11-estado-por-componente-confirmado-por-código-2026-10-27) y actualizarlo en el mismo cambio. **Riesgo Alto abierto: no desplegar** (DS-20) |
| `frontend/CLAUDE.md` (2026-10-25) | **Ya no se versiona (2026-10-31, FX-21):** `next dev` lo genera en cada copia | Nada: está en el `.gitignore`. Las reglas para la IA están en `AGENTS.md` de la raíz (DT-45 resuelto) |
| `AGENTS.md` (2026-10-31) | **Única fuente de reglas** para cualquier asistente de IA (DS-25) | Lo editan Pablo y Sebas; cambiar una regla es una decisión (DS): acordarla antes y registrarla en Deuda técnica |
| `CLAUDE.md` (raíz) y `.github/copilot-instructions.md` (2026-10-31) | Puntos de entrada de Claude Code y de Copilot: solo apuntan a `AGENTS.md` | No agregar reglas aquí; van en `AGENTS.md` |
| `.github/pull_request_template.md` y `docs/handoff/PLANTILLA_TAREA.md` (2026-10-31) | Plantilla de cada PR y ficha de cada tarea (DS-25) | Mantenerlas alineadas con `AGENTS.md` §2, §10 y §11 |
| `docs/handoff/URBANEX_USM_TRAZABILIDAD.md` (2026-11-03) | User Story Mapping: etapas, procesos PROC-01..08, HU → RF/RNF/pantalla y la columna **Código** (archivos y endpoints de cada paso, sin números de línea). Lo leen los dos y lo cita `AGENTS.md` §1 | No copia estados: enlaza a Estado de procesos. Al implementar un paso, actualizar su celda Código en el mismo PR; si se fusiona una rama citada como "rama sin fusionar", quitar esa marca. El corte del 60 % (§2) y el §6 son **PROPUESTA**: no cambiarlos sin acuerdo de Pablo y Sebas |

### Corrección aditiva de privacidad HU-09 — 2026-11-11

| Archivo | Responsabilidad añadida | Precaución |
|---|---|---|
| `backend/apps/users/serializers.py` | `PropertySerializer.to_representation()` devuelve motivo `null` para solicitudes anónimas o sin contexto | Conservar la forma del DTO y el motivo almacenado; el acceso autenticado existente se mantiene |
| `backend/apps/users/tests.py` | Dos pruebas nuevas y ampliación de la republicación: privacidad pública, consulta interna y serializer sin contexto | Datos sintéticos; resultados completos en Estándares §4 |
| `docs/handoff/URBANEX_AVANCE_EPICAS.md` (**compartido**) | Restaura el bloque histórico de EP-2 y agrega la actualización de HU-09 por separado | Mantener filas ajenas y la atribución de V-45 a Sebas |

El frontend sigue usando el DTO `Property` existente (`unavailability_reason: string | null`): el catálogo recibe `null` y el panel autenticado conserva el texto del motivo. No se editan vistas, rutas, modelos, migraciones, tipos ni componentes frontend en esta corrección.

### Actualización aditiva HU-09 — 2026-11-09

| Archivo | Responsabilidad | Riesgo / precaución |
|---|---|---|
| `backend/apps/users/serializers.py` | `PropertyWithdrawalSerializer` exige motivo no vacío; `PropertySerializer` permite editar sin confundir el estado guardado con una transición | Mantener `status` de solo lectura; afecta a creación/edición de propiedades |
| `backend/apps/users/views.py` (**compartido**) | `PropertyWithdrawalView` y `PropertyReactivationView`: permiso dueño/admin, transacción y bloqueo de propiedad, transición controlada, respuesta Property | No tocar login HU-46; integrar develop después del merge de PR #20 y repetir comprobaciones si cambia el código |
| `backend/apps/users/urls.py` | Rutas `properties/<id>/withdraw/` y `properties/<id>/reactivate/` | Conservar rutas existentes; ninguna transición genérica por PATCH |
| `backend/apps/users/tests.py` | `PropertyWithdrawalApiTests`, permisos/errores, edición, visibilidad y republicación | SQLite; PostgreSQL No ejecutado (DT-68) |
| `frontend/app/dashboard/page.tsx` (**compartido**) | Botones Retirar/Reactivar, motivo y confirmación mediante Dialog; actualiza la fila con el DTO del servidor | V-45 aprobada por Sebas el 2026-11-10; no modificar modal de expediente ni flujo de avalúos |

Sin cambios de modelos, migraciones, contratos de tipos ni dependencias. API y cliente usan el DTO `Property` existente. Se conserva el último motivo al reactivar; no se crea un historial adicional. Resultados en Estándares §4.

### Corrección posterior a auditoría PR #20 — precisión de JWT (2026-11-09)

`backend/apps/users/authentication.py` define `PasswordVersionRefreshToken`: añade `password_version` al refresh y el access la hereda. La comprobación compartida exige coincidencia con `User.password_changed_at` completo; conserva compatibilidad conservadora para JWT antiguos, rechazando el segundo ambiguo. `backend/apps/users/views.py` (**compartido**, incluido en la Fase 0 autorizada) usa esa clase en `LoginView`; no cambia otras vistas. `backend/apps/users/tests.py` comprueba login anterior, recuperación y nuevo login con el mismo `iat`, rechazo de access/refresh anteriores, acceso con los nuevos y renovación válida; también cubre tokens heredados ambiguos. Sin cambios de frontend, dependencias, modelos ni migraciones. Comandos y resultados en Estándares §4.

### HU-10 / URB-16 — archivos del catálogo (2026-11-11)

| Archivo | Función y conexión | Compartido / precaución |
|---|---|---|
| `backend/apps/users/views.py` | Valida query mediante `PropertyCatalogQuerySerializer`; filtros combinados y paginación de 20 con `PropertyCatalogPagination`; orden estable por fecha/id. Lista GET cambia a `count/next/previous/results`; POST conserva su respuesta | **Sí**, avisado y aprobado en Fase 0. Conserva PUBLIC_STATUSES y visibilidad autenticada; sin cambiar permisos |
| `backend/apps/users/tests.py` | Diez pruebas de API nuevas para filtros, límites, entradas inválidas, visibilidad y paginación; prueba existente adaptada a results | Área users de Sebas |
| `backend/apps/appraisals/tests.py` | Única adaptación de prueba de comparables sintéticos al campo results | Ampliación de alcance autorizada expresamente por Sebas; sin cambio de motor |
| `frontend/lib/api.ts`, `frontend/types/property.ts` | `getProperties(filters)` usa `apiFetch` para conservar errores 400/404 y devolver el contrato paginado; tipos específicos de búsqueda/respuesta | **Sí**, avisados en Fase 0; firmas de apiFetch/authFetch sin cambios |
| `frontend/app/properties/page.tsx` | P-02: formulario GET, filtros persistidos en URL, errores por campo, limpiar búsqueda, resultados/paginación y metadatos SEO | Catálogo; validación humana V-46 Pendiente |
| `frontend/components/PropertyCard.tsx` | Traduce el valor heredado reservador a la etiqueta Reservado | Sin cambiar estados guardados ni ficha |

Sin dependencias, cambios de esquema ni rutas nuevas. Evidencia automática en Estándares §4; no equivale a aprobación humana.

### HU-10 — archivos adicionales de usabilidad (2026-11-11)

| Archivo / recurso | Función y precaución |
|---|---|
| `frontend/components/CatalogFilters.tsx` (nuevo) | Componente cliente del formulario GET; panel móvil expandible y visible en escritorio, campos decimales controlados, selectores de mínimos, mensajes accesibles y campos vacíos sin límite |
| `frontend/lib/catalogFilters.ts`, `frontend/lib/catalogFilters.test.mjs` (nuevos) | Normalización decimal sin exponentes/signos/letras, valores iniciales y vista previa con unidades; cuatro pruebas de lógica |
| `frontend/app/properties/page.tsx` | Mantiene carga/errores/paginación en servidor; integra el componente y distribución lateral. Cambiar la query reinicia el estado del formulario mediante key |
| `backend/apps/users/management/commands/setup_catalog_demo.py` (nuevo), `users/tests.py` | Comando local SQLite/DEBUG con 24 ejemplos por defecto (21–60), asesor existente, sin cambiar usuarios; requisitos demo reutilizados y publicación por HU-53. Seis pruebas de conservación, idempotencia, rechazo y rollback |
| SQLite/media locales y `evidence/HU-10/sqlite-antes-visits-20261111.sqlite3` | Respaldo antes de aplicar migraciones existentes de visits y agregar ejemplos; no versionar. No se editan migraciones ni archivos de visits |

Ampliación presentada y aprobada por Sebas; sin dependencias nuevas. `setup_catalog_demo` es de uso local y no se ejecuta contra Supabase. V-46 conserva validación humana Pendiente.

### HU-10 — evolución a barra superior (2026-11-11)

| Archivo | Responsabilidad actual |
|---|---|
| `frontend/components/CatalogFilters.tsx` | Sustituye lateral: barra sticky con altura de SiteNav observada mediante ResizeObserver; búsqueda, paneles y diálogo nativo móvil con Aplicar/Cancelar/Escape, borradores independientes, etiquetas y limpieza. useTransition/useRouter solicitan resultados al servidor conservando URL |
| `frontend/lib/catalogFilters.ts`, `catalogFilters.test.mjs` | Composición de URL conservando filtros y reiniciando página, validación por panel, escala visual ampliable y límites de manijas del slider. Siete pruebas adicionales, once de catálogo en total |
| `frontend/app/properties/page.tsx` | Mantiene consulta al backend/errores/paginación; grid de ancho completo hasta 1600 px y columnas de objetivo 280 px, adaptables a móvil |
| `frontend/components/PropertyCard.tsx` | Imagen 4:3, precio destacado, atributos en línea, título enlazado y ubicación truncada; mantiene estados públicos y acceso a ficha |

Sin tocar SiteNav, layout, backend, modelos ni SQLite en este rediseño. No se añaden dependencias: diálogo y sliders nativos. Comprobaciones Edge/capturas en Estándares §4; evidencia visual local ignorada por Git. V-46 humana Pendiente.

### HU-10 — conexión de distribución y parqueaderos (2026-11-12)

| Archivo | Cambio autorizado y conexión |
|---|---|
| `backend/apps/users/views.py` (**compartido**) | Query serializer/lookup para mínimo parking_spaces; list mantiene las cuatro claves y agrega price_distribution. `catalog_price_distribution` calcula hasta 20 intervalos con centavos y Count/Min/Max, sobre visibilidad/otros filtros antes de precio y paginación |
| `backend/apps/users/tests.py` | Siete pruebas nuevas para parqueaderos inválidos/combinados, conteo sobre todas las páginas, exclusión de estados ocultos, exclusión del propio precio, precio único/cero y fronteras en centavos; ajusta contrato vacío |
| `frontend/types/property.ts` (**compartido**) | PriceDistribution y bins; parking_spaces en filtros; metadata del catálogo en el contrato |
| `frontend/app/properties/page.tsx` | Conserva parking_spaces en query/paginación y pasa price_distribution del resultado al componente |
| `frontend/components/CatalogFilters.tsx` | Una pista con dos controles ARIA slider, pointer capture para ratón/táctil, teclado a 100 USD, barras reales, parqueaderos en Más filtros y etiquetas; chevrón SVG con espacio |
| `frontend/lib/catalogFilters.ts`, `catalogFilters.test.mjs` | Límites reales ampliables por inputs, saltos en centavos de 100 USD, bloqueo de cruce y validación/URL de parqueaderos; tres casos nuevos y actualización de los anteriores del slider |

Sin editar modelos, migraciones, configuración, rutas, SiteNav o datos locales. Documentación y contratos actualizados en el alcance aprobado; V-46 humana Pendiente.

### HU-10 — archivos de preferencias y cantidades (2026-11-12)

| Archivo | Responsabilidad actualizada |
|---|---|
| `backend/apps/users/views.py` (**compartido**) | Reemplaza parking_spaces__gte por igualdad para 0/1/2; 3 y mayores mantienen mínimo. La selección alimenta tanto resultados como distribución; sin cambio de permisos |
| `backend/apps/users/tests.py` | Cubre 0/1/2 exactos, 3+ incluyendo cuatro, ausencia de filtro, combinación y distribución coherente; agrega prueba de diferencia cero/sin preferencia y adapta fixture de histograma |
| `frontend/components/CatalogFilters.tsx` | Sin preferencia en habitaciones/baños/parqueaderos; primera opción en fila propia y estado activo visible. Parqueaderos usa botones 0/1/2/3+ y título sin mínimos; chip explícito para cero |
| `frontend/lib/catalogFilters.ts`, `catalogFilters.test.mjs` | parkingFilterLabel distingue Sin parqueadero, singular/exacto y mínimo 3+; prueba conservación del string 0 y eliminación del filtro al volver a Sin preferencia |

Cinco archivos de código y siete documentos en Fase 0 aprobada. No cambian modelos, migraciones, datos, dependencias, layout o SiteNav. Tipos/contrato mantienen el mismo parámetro, con interpretación de 0/1/2 explicitada aquí y en Deuda. V-46 humana Pendiente.

### HU-10 — archivos de orden y simplificación (2026-11-13)

| Archivo | Responsabilidad actualizada |
|---|---|
| `backend/apps/users/views.py` (**compartido**) | sort recent/price_asc/price_desc validado; orden en servidor antes de paginar y desempate por id. Parqueaderos vuelve a __gte en todos los valores; distribución conserva alcance y filtros |
| `backend/apps/users/tests.py` | Orden global sobre varias páginas y empates, rechazo de sort inválido, alcance/distribución invariantes; adapta parqueaderos a mínimos y cero heredado sin restricción |
| `frontend/types/property.ts` (**compartido**) | sort en el contrato de parámetros, sin cambiar respuesta o esquema de modelo |
| `frontend/app/properties/page.tsx` | Lee y conserva sort al paginar, lo excluye del indicador de filtros; normaliza ceros numéricos heredados como sin restricción |
| `frontend/lib/catalogFilters.ts`, `catalogFilters.test.mjs` | toggleSelection para desmarcar; URL conserva orden al cambiar/limpiar filtros y reinicia página; normaliza mínimo cero; etiquetas de parqueaderos positivas siempre con + |
| `frontend/components/CatalogFilters.tsx` | Dropdown de orden, grupos numéricos sin preferencia/cero visibles, tooltip del importe al mover/enfocar control; placeholders con ejemplos y explicaciones sr-only; errores visibles preservados |

Siete archivos de código y siete documentos presentados en Fase 0; aclaración posterior de parqueaderos atribuida a Sebas. Sin SiteNav, layout, modelos, migraciones, datos o dependencias nuevos. V-46 humana Pendiente; evidencia visual automatizada local no se versiona.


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


### HU-10 — integración de develop c420e56 (2026-11-13)

`git pull --no-rebase --no-commit origin develop` incorporó `c420e56` (PR #24, incluye HU-09 y lotes anteriores). Hubo conflictos solo en los siete documentos de seguimiento. Resolución aditiva: conserva todas las líneas de develop y todas las adiciones de HU-10 respecto de la base común; comprobación por conteos de líneas → ALL_HU10_ADDITIONS_AND_ALL_DEVELOP_LINES_PRESERVED. El primer control que comparaba también líneas históricas de HEAD señaló metadatos modificados legítimamente en develop; se ajustó el control a adiciones de HU-10 frente a base común y contenido completo de develop. No se descartaron aportaciones ajenas. AGENTS incorpora únicamente el cambio entrante de rango DS-50..69 de Pablo.

Las pruebas de retirada/privacidad de HU-09 necesitaban leer results del catálogo paginado. `users/tests.py` adapta cuatro lecturas, conservando las aserciones de ausencia del motivo público y visibilidad interna; /properties/mine/ mantiene array. Primer intento focal: 10 pruebas, 1 error por una lectura heredada adicional; corregida → 10 OK (2.539s), exit 0. No se cambia el serializer ni la implementación de HU-09. La primera suite integrada se interrumpió voluntariamente al detectar la incompatibilidad para corregirla; no cuenta como ejecución completa.

La SQLite de trabajo no se migró: showmigrations devuelve pendientes documents.0002, visits.0003 y opportunities.0002/0003. Las suites usan base de prueba independiente y aplican allí las migraciones. Antes de usar en navegador las funcionalidades entrantes, coordinar respaldo y aplicación local de las migraciones pendientes; no se atribuye la suite a esa SQLite. PostgreSQL No ejecutado (DT-68). Las aprobaciones humanas previas se conservan, Reservado humano y auditoría permanecen Pendiente. Sin push ni PR.


**Resultado final de integración HU-10 (2026-11-13):** suite integrada SQLite 372 OK (443.805s), exit 0; migraciones No changes detected, exit 0; frontend 41/41, TypeScript/ESLint/build exit 0, un aviso previo. DT-92 Resuelto por su criterio técnico; sqlmigrate de documents.0002 no-op. Se conserva develop c420e56 y el alcance de HU-10; controles documentales 7/7 y nueve aprobaciones humanas conservadas. Sin push, PR ni migrate en la base de trabajo. PostgreSQL No ejecutado (DT-68). Las notas previas de integración/suite en curso son historial y quedan sustituidas por este resultado. HU-10 en Pruebas; Reservado humano y auditoría Pendiente. Las migraciones locales pendientes indicadas arriba requieren respaldo y aplicación coordinada antes de usar los flujos entrantes en la SQLite de trabajo.


### HU-10 — correcciones documentales PR #27 (2026-11-13)

Corrección exclusivamente documental en Progress, Estado, Deuda, Avance, GPS, Estándares y Trazabilidad. Los archivos frontend/components/PropertyCard.tsx, frontend/app/properties/page.tsx y backend/apps/users/views.py se citan como evidencia de DT-121..123 y no se modifican. Borrador de descripción local en evidence/HU-10/pr-27.md, ignorado por Git. Sin cambios de dependencias, datos, modelos, migraciones, permisos o exposición; Seguridad N/A por no cambiar riesgo.
# Actualización aditiva HU-11 — 2026-11-16

Última actualización HU-11: 2026-11-16. Rama `feat/URB-14-HU-11-ficha-detalle`.

| Archivo | Responsabilidad |
|---|---|
| `frontend/components/PropertyGallery.tsx` | Galería cliente de las URLs de `Property.images`: selección, miniaturas, flechas, captions y errores de carga; no sube archivos |
| `frontend/app/properties/[id]/page.tsx` | Integra galería y datos públicos; precio referencial, estado y parqueaderos; 404 separado de fallo de conexión; conserva HU-12 y funciones existentes |
| `backend/apps/users/tests.py` | Regresiones de estados privados, datos públicos y varias fotos sin escribir archivos multimedia |

Se usa el contrato existente `PropertyImage`; no se editan modelos, serializers, API compartida, settings ni migraciones. Trazabilidad y Avance son documentos compartidos: actualización aditiva avisada en Fase 0.
# Ampliación HU-11 · almacenamiento público configurable — 2026-11-16

Última actualización de esta ampliación: 2026-11-16. Autorizada por Sebas en la conversación; sustituye la decisión pendiente sobre cuándo integrar Cloudinary en la nota HU-11 anterior.

| Archivo | Responsabilidad / coordinación |
|---|---|
| `backend/config/settings.py` (**compartido**) | `STORAGES.default` configurable mediante `public_media_config(os.environ)`; staticfiles conserva su backend. Avisado antes de editar |
| `backend/config/media_storage.py` | `PublicMediaStorage`: nuevas fotos a local o Cloudinary, lectura por referencia conservando archivos anteriores, URLs HTTPS `f_auto,q_auto`, timeout de 30 s y error 503 genérico |
| `backend/Pipfile` y `backend/Pipfile.lock` | SDK cloudinary 1.47.0 y dependencia six 1.17.0; versiones anteriores conservadas |
| `backend/apps/users/tests.py` | Nueve pruebas de configuración, archivos locales, subida/API simulada, cambio de proveedor, error 503, almacenamiento privado y borrado explícito |

Configuración local, sin valores secretos:

```dotenv
MEDIA_PROVIDER=local
```

Para nuevas fotos en Cloudinary, configurar **solo en `backend/.env` local** y reiniciar Django:

```dotenv
MEDIA_PROVIDER=cloudinary
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

Los tres valores vacíos deben completarse localmente desde la cuenta propia; no compartirlos ni incorporarlos a Git. El agente no leyó ni editó `.env`. No se recrea `.env.example`, cuya eliminación intencional en la rama fix fue informada por Sebas. Al iniciar con `pipenv run`, Pipenv carga `.env`; las pruebas usan `PIPENV_DONT_LOAD_ENV=1` y `MEDIA_PROVIDER=local` para no usar credenciales reales.

Las rutas `properties/images/...` siguen leyendo disco local incluso al activar Cloudinary; las nuevas referencias `cloudinary/<cuenta>/<id>` generan URLs remotas incluso al volver a local. La cuenta queda en la referencia, sin claves. No se trasladan fotos antiguas; deben conservarse en `MEDIA_ROOT`. En desarrollo Django sirve `/media/` con DEBUG; el despliegue necesita servir los archivos locales restantes o planificar su migración. La subida usa un identificador aleatorio y no sobrescribe originales. No se modifican modelos, rutas API ni migraciones.

Los documentos tienen `private_storage()` explícito y no pasan por el proveedor público. El backend remoto está destinado a subida y URL: `open`, `path`, `size` y `exists` remotos no están implementados. No cambia el borrado automático de archivos: Django no elimina el objeto remoto al eliminar una fila; la limpieza de huérfanos requiere una tarea definida. Subida real y comprobación de cuenta **Pendiente**.
# Fixes aditivos HU-11 · fotos y navegación — 2026-11-16

Última actualización de estos fixes: 2026-11-16. Archivos adicionales aprobados por Sebas; compartidos avisados antes de editar.

| Archivo | Cambio y conexión |
|---|---|
| `frontend/components/PropertyCard.tsx` | Foto enlaza a ficha |
| `frontend/components/PropertyGallery.tsx` | Vista ampliada nativa, navegación y Escape |
| `frontend/app/properties/[id]/page.tsx` | Elimina SiteNav duplicado; layout general intacto |
| `frontend/app/dashboard/page.tsx` (**compartido**) | Confirmación de borrado inmediato vía authFetch, errores y actualización de fotos/tabla/requisitos |
| `backend/apps/users/views.py` (**compartido**) | Queryset owner/admin y destroy con bloqueo del inmueble; protege última foto pública y borra archivo antes de fila |
| `backend/apps/users/serializers.py` (**compartido**) | Valida inmueble autorizado al subir; impide trasladar fotos entre inmuebles |
| `backend/config/media_storage.py` | Borrado local/remoto con respuesta 503 genérica; valida resultado remoto ok/not found |
| `backend/apps/users/tests.py` | Ocho pruebas de gestión; nueve de proveedor conservadas/adaptadas |

Esta nota sustituye la limitación anterior de no eliminar archivos al borrar fotos por el endpoint. No añade una limpieza general de huérfanos ni cambia el borrado en cascada del modelo. No existe transacción distribuida disco/Cloudinary + BD: si el archivo se elimina y el commit de BD falla, puede quedar una referencia pendiente; repetir acepta remoto not found y permite terminar. PostgreSQL/concurrencia real No verificado. Las fotos ya subidas se siguen resolviendo según proveedor; no se cambia `.env` ni se migran datos.
**Actualización aditiva HU-11 (2026-11-16, tarjeta completa):** `frontend/components/PropertyCard.tsx` usa un solo Link para imagen y datos, con destino `/properties/<id>` y foco visible; nombre sin enlace independiente. Sin cambios de API, tipos, almacenamiento, dependencias ni archivos compartidos de código en este ajuste.
**Última actualización aditiva HU-11 (2026-11-17, disposición/collage):** `frontend/components/PropertyCard.tsx` mantiene Link único y agrega target blank con noopener/noreferrer y aviso accesible; estado con punto de color/texto. `frontend/app/properties/[id]/page.tsx` organiza resumen izquierda/galería derecha, regreso compacto y bloques inferiores a una columna; pasa status a galería y conserva metadatos/API. `frontend/components/PropertyGallery.tsx` recibe status, muestra badge sobre principal y miniaturas mayores; clic abre diálogo blanco con rejilla completa, scroll vertical enfocable y posicionamiento a foto elegida, sin contador/Ampliar/carrusel. API, tipos, backend y SiteNav sin cambios. Revisión humana pendiente en Project_Progress; no se añaden dependencias.
**Última actualización aditiva HU-11 (2026-11-17, proporciones/navegación):** `frontend/app/properties/[id]/page.tsx` coloca galería izquierda/datos derecha a partir de lg y fotos arriba en móvil. `frontend/components/PropertyGallery.tsx` selecciona principal por id, permite flechas/teclado/miniaturas/gesto horizontal y centra fila cuando cabe; desborda solo su contenedor cuando no. img nativa con width adaptable y height auto sustituye marcos fijos/recorte; sin caption visible. Collage blanco en columnas naturales sin gap/padding, con scroll/Escape/foco conservados. Se conserva dato caption en API/BD; no se toca PropertyCard ni backend. Verificación humana móvil y CLS pendientes.
**Última actualización aditiva HU-11 (2026-11-17, formato final):** PropertyGallery usa marco principal aspect 4:3 y miniaturas h-28/h-32 con object-cover; collage mantiene img de alto natural con p-2/gap-2/mb-2 (8 px). Corrección explícita de Sebas, sin cambiar navegación, columnas o proveedores. Revisión visual móvil Pendiente.
**Última actualización aditiva HU-11 (2026-11-17, principal completa):** PropertyGallery cambia solo object-cover a object-contain en img principal; marco 4:3 conserva tamaño, fotografía completa con proporción original y posibles franjas. Miniaturas siguen uniformes con object-cover; collage natural separado sin cambios.
# Ampliación Venta/Alquiler, terrenos y siete demos — 2026-11-17

Última actualización de esta ampliación: 2026-11-17. Scope aprobado por Sebas; compartidos avisados antes de editar.

| Archivos | Función |
|---|---|
| users/models.py (**compartido**) y users/migrations/0010_property_operation_type.py (**compartido**) | operación venta/arriendo, compatibilidad Venta confirmada por Sebas, normalización terrenos y constraints. No se editan migraciones anteriores |
| users/serializers.py y views.py (**compartidos**) | operación explícita en API de alta, filtro por operación y bloqueo temporal de reclasificación con publicación/avalúos |
| appraisals/services.py, engine/calculator.py, models.py, tests.py | comparables de misma operación, control en motor puro y nuevos snapshots con operación. Sin alterar parámetros DS-21 o snapshots previos |
| users/management/commands/setup_demo_data.py, setup_catalog_demo.py y tests.py | demos coherentes; --count 7 exige base separada y proveedor local, sin borrar datos. Modo anterior 21..60 se conserva para paginación |
| config/settings.py (**compartido**) | SQLITE_DB_PATH opcional, por defecto backend/db.sqlite3; selector local no afecta PostgreSQL |
| frontend/types/property.ts (**compartido**) | operación en DTO y filtros |
| frontend/app/dashboard/page.tsx (**compartido**) | selector obligatorio de operación, precio contextual y campos de terreno ocultos |
| frontend/components/PropertyCard.tsx, CatalogFilters.tsx; app/properties/page.tsx, app/properties/[id]/page.tsx | filtro de operación en escritorio/móvil, precio contextual y terreno sin habitaciones/baños; regreso azul |
| frontend/lib/catalogFilters.ts y su test; propertyMetadata.ts y su test | conservación/validación de operación en URL y metadatos de venta/alquiler |

Muestra preparada en `evidence/HU11-operacion/demo-7.sqlite3`; copia de prueba de migración en `evidence/HU11-operacion/migracion-0010.sqlite3`. Ambas son locales e ignoradas; contienen cuentas de desarrollo y no se publican. La original backend/db.sqlite3 queda sin cambios y sin users.0010. Para usar el nuevo código hay que seleccionar una base ya migrada; el backend anterior debe detenerse antes de reutilizar puerto 8000.

Desde backend/, en una terminal local para esta muestra (sin leer o cambiar .env):

```powershell
$env:PIPENV_DONT_LOAD_ENV = "1"
$env:DB_ENGINE = "sqlite"
$env:DEBUG = "True"
$env:MEDIA_PROVIDER = "local"
$env:EMAIL_PROVIDER = "console"
$env:SQLITE_DB_PATH = "C:\Users\mateo\Documents\Urbanex\evidence\HU11-operacion\demo-7.sqlite3"
pipenv run python manage.py runserver
```

Mantener frontend en localhost:3000 y API local en puerto 8000. Volver a iniciar sesión al cambiar de backend; las cuentas conservan sus contraseñas anteriores, sin valores en documentación. La configuración no usa las claves de .env ni prueba envíos reales. No hace falta ejecutar migrate otra vez en la muestra preparada. No ejecutar migrate sobre Supabase.

El comando de muestras `pipenv run python manage.py setup_catalog_demo --count 7 --agent-id <id>` es idempotente en la base de muestra y rechaza bases con otras propiedades. Los siete ya están creados; repetirlo no reduce una base existente de 28. Fotos y documentos demo nuevos se guardan localmente sin sobrescribir archivos anteriores. Para volver a la base original se necesita coordinar su migración antes de usar el nuevo modelo; no basta cambiar la variable.
**Última actualización aditiva (2026-11-17, atribución de fixes):** modelo/selector/API de operación → fix HU-01/URB-05; reglas de terreno → fix HU-05/URB-08; restricción de edición → fix HU-09/URB-09; CatalogFilters/PropertyCard y consulta filtrada → fix HU-10/URB-16; appraisals/services → fix HU-04/URB-10; engine/calculator y traza → fix HU-06/URB-11; propertyMetadata → fix HU-12/URB-17. Página de ficha y galería → HU-11/URB-14. Infraestructura Cloudinary/demos → DT-69/DT-14. HU-53/URB-15 conserva publicador sin chequeo independiente nuevo; usa la operación válida garantizada por alta/constraint.
# Base demo activa habitual — 2026-11-17

Última actualización: 2026-11-17. Por autorización expresa de Sebas condicionada a conservar usuarios/contraseñas, la muestra de siete pasa a **backend/db.sqlite3**, ya con users.0010 aplicada. Sustituye la indicación anterior de usar SQLITE_DB_PATH para probar la muestra. La base de 28 queda respaldada íntegramente en `evidence/HU11-operacion/backup-28-20261117-2b58429f.sqlite3`; fotos/archivos anteriores y Cloudinary no se eliminan.

Comprobado: 3 usuarios con todos sus campos/hashes/IDs idénticos; registros auxiliares de activación/recuperación conservados, 7 propiedades públicas, 4 ventas/3 alquileres, sin errores de FK. Configuración habitual usa SQLite y db.sqlite3. Backend reiniciado; API real HTTP 200/count 7. No es necesario definir parámetros adicionales ni ejecutar migrate otra vez para la base preparada. Desde backend: `pipenv run python manage.py runserver` (si ya está funcionando, basta recargar frontend). Copias de evidence/ y DB activa no se versionan.

El servidor debe detenerse antes de volver a sustituir SQLite para evitar conexiones/escrituras concurrentes. La migración existe para añadir operación y restricciones; cambiar de base no elimina esa necesidad de esquema. No se migra Supabase. Recuperación del conjunto anterior: detener backend y restaurar una copia del backup; antes de usar el nuevo modelo con ese conjunto antiguo hay que coordinar/aplicar users.0010 en la copia restaurada. No borrar el respaldo ni archivos que referencia.
# Barra, flujos bajo demanda y similares — 2026-11-17

Última actualización: 2026-11-17. Fase 0/ok de Sebas, sin dependencias nuevas ni backend/BD modificados.

| Archivo | Función / HU |
|---|---|
| `frontend/app/properties/[id]/page.tsx` | HU-11/URB-14: cuadro principal gris con datos positivos, descripción sin bloque duplicado, candidatos del catálogo por tipo y fila de tarjetas similares; monta acciones con key por inmueble |
| `frontend/components/PropertyActions.tsx` (nuevo) | HU-11: barra fija y diálogo nativo; safe area, reserva de espacio, foco/scroll, bloqueo de cierre al enviar; reutiliza contacto y visitas. Reservado sin acciones |
| `frontend/lib/propertyDetail.ts` y `.test.mjs` (nuevos) | selección de principales/similares y extracción de solo nombre/celular/correo, con tres pruebas |
| `frontend/components/InterestForm.tsx` | fix HU-16/URB-20: datos iniciales/callback opcionales, conserva datos personales tras envío y reinicia mensaje/consentimientos; mismo payload |
| `frontend/components/FreeSlotsPicker.tsx` | fix HU-18/URB-18 y HU-19/URB-23: transmite borrador personal al formulario; 404 muestra mensaje dentro del diálogo |
| `frontend/components/VisitRequestForm.tsx` | fix HU-19/URB-23: datos iniciales/callback opcionales; consentimientos de visita nuevos y separados |
| `WhatsAppContactButton.tsx` (reutilizado sin editar) | fix de colocación HU-15/URB-21: mismo enlace/celular/reglas DS-50, ahora dentro de Contactar agente |

No se editan PropertyCard, Dialog genérico, lib/api o tipos de payload en esta etapa. Nombre/celular/correo compartidos solo durante interacción con la misma ficha; cierre/reapertura conserva esos tres campos pero monta consentimiento sin marcar. Cambiar de inmueble reinicia acciones. No envía interés antes de solicitar visita ni copia opt-in de novedades al de confirmación.

Similar usa GET catálogo público filtrado por tipo, elimina id actual/duplicados y no públicos, prioriza operación y limita a seis sobre candidatos de primera página. Con muestra actual, casa/departamento/local tienen un candidato del otro régimen; etiqueta de operación visible en tarjeta. Terreno único no muestra sección. Fallo de consulta secundaria no bloquea ficha.

Evidencia técnica local: `evidence/HU11-ux/review.cjs`, `review-results.json` y capturas desktop/mobile-page/contact/visit.png. Edge headless aislado/CDP sin paquetes nuevos, horarios mock y cero envíos/escrituras. Verificación técnica no sustituye validación humana ni prueba física de teclado/safe area; tabla Pendiente en Progress.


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

Ultima actualizacion: 2026-11-18. Fix HU-10/URB-16: app/page.tsx usa nuevo components/HomeSearch.tsx, formulario GET nativo con radios operation_type y property_type/location opcionales. No nuevo SiteNav, dependencias ni busquedas externas. app/properties/page.tsx aplica withCatalogOperation antes de API, conserva URL/paginacion y usa grid320px; CatalogFilters.tsx agrega panel operation con confirmacion y precio reseteable, tipo sin Todos con toggle, botones azules y limpiar manteniendo operacion. lib/catalogFilters.ts y test agregan withCatalogOperation, clearedCatalogFilters y operationDraftChange con3casos. PropertyCard.tsx imagen16:10 y titulo/direccion de dos lineas, menos separacion y sin leyendas de precio; mantiene /mes, enlace integral y politica de pestanas por entorno. Componentes compartidos repercuten en similares sin cambiar su seleccion. Backend/contratos no cambiaron.


### Ajuste HU-10: nombres fijos y operacion eliminable - 2026-11-18

Ultima actualizacion: 2026-11-18. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas solicita retirar CTA Acceso Portal Asesores de portada, mantener nombre de filtros aunque se seleccione opcion, evitar repeticion Venta o alquiler y permitir limpiar operacion. Tras preguntar sobre limpieza, Sebas aclara que quiere nombre fijo y sin opcion por defecto; se comunica interpretacion aplicada: catalogo directo sin operacion muestra ventas y alquileres, eleccion desde portada se conserva. Esto sustituye el anterior default venta/no mezclar en UI; API no cambia. Boton fijo propuesto Comprar o alquilar y Tipo de inmueble; azul solo con filtro aplicado, opciones elegidas en chips eliminables. Limpiar filtros elimina operacion y conserva orden; quitar chip de operacion limpia tambien precios para no arrastrar rangos de otra modalidad. Repetir opcion de operacion permite desmarcarla. Panel desktop tiene un solo titulo; movil tiene leyenda dentro de filtros. HomeSearch conserva sus radios de entrada Venta/Alquiler y no pierde la eleccion al buscar. CTA asesores eliminado solo de portada, navegacion raiz intacta.

Archivos: app/page.tsx, app/properties/page.tsx, components/CatalogFilters.tsx, lib/catalogFilters.ts y test. No nuevo backend, modelo, dependencia, datos ni claves. Pruebas51/51, tsc/lint/build exit0. Prueba Edge aislada por stdin: desktop1440x1000, portada sin CTA duplicado, catalogo7 sin operacion, venta4 y chip elimina operacion/precio a7, alquiler3 y tipoCasa1 con nombres invariables, titulo panel una vez, limpiar restaura7. Movil375x812 elimina chip Alquiler a7 y sin overflow. No formularios contacto/visita ni archivos evidence, navegador cerrado. Validacion humana Pendiente sobre etiqueta Comprar o alquilar y revision visual; observacion automatizada no aprueba V. Fix/ampliacion HU-10/URB-16, HU-11 permanece en Pruebas sin puntos. Sin commit/push/PR. Cambios previos de ficha y tarjetas conservados. Siguiente paso: Sebas revisa nombres y confirma UX.


### Busqueda opcional y filtros compatibles - 2026-11-19

Ultima actualizacion: 2026-11-19. Fix HU-10/URB-16: HomeSearch.tsx radios Comprar/Alquilar sin defaultChecked y reset nativo sin JS; app/page.tsx copia evita instruccion obligatoria. CatalogFilters.tsx clearPanel trabaja sobre panelKeys/draft, borra errores propios, footer Limpiar/Filtrar, aviso terreno y fieldsets de habitaciones/banos disabled. lib/catalogFilters.ts agrega compatibleCatalogFilters y clearCatalogDraftFields, normaliza URL y entrada withCatalogOperation; test agrega3casos de inmutabilidad/alcance/terreno/enlaces. app/properties/page.tsx detecta combinacion directa incompatible antes de normalizar, avisa con role status y consulta sin habitaciones/banos. No nuevas dependencias/contratos/backend.


### Fix HU-10: resaltado de grupos aplicados - 2026-11-19

Ultima actualizacion: 2026-11-19. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Reporte de Sebas confirmado: CatalogFilters solo resaltaba tipo/operacion. Ahora usa panelKeys para precio, habitaciones/banos, tipo y mas filtros; grupo azul si tiene algun campo aplicado, no por borrador sin confirmar. Boton movil Filtros tambien azul cuando hay filtros activos. Precio0 cuenta como filtro; desmarcar precio deja otros grupos azules. Solo CatalogFilters.tsx y docs, sin backend/BD/dependencias nuevos. npm test54/54, tsc/lint/build exit0; lectura HTTP+HTMLParser de3URLs verifica estados precio/rooms/more [false,false,false], [true,true,true], [false,true,true]. Validacion visual humana Pendiente. HU-11 en Pruebas, sin nuevos commits/push ni evidence. Siguiente paso: Sebas revisa resaltado al aplicar/quitar filtros.


### Contacto: WhatsApp y correo opcional sin novedades - 2026-11-19

Ultima actualizacion: 2026-11-19. Codex con Sebas, rama feat/URB-14-HU-11-ficha-detalle. Sebas reporta WhatsApp ausente, pide ayuda celular solo ante error y retirar casilla de novedades; posteriormente pregunta finalidad del correo segun contexto maestro. RF-03 lineas72-73 contempla correo opcional y opt-in novedades, no obliga correo para interes. HU-20/URB-24 confirma visitas en flujo distinto. Lectura de servicios confirma register_web_interest no envia email; correo se muestra al asesor en oportunidades/[id]/page.tsx:239. Se propone mantener correo opcional como canal para consulta, no se implementa confirmacion automatica ni campana, pendiente decision de alcance futura. Retirar casilla es solicitud explicita de Sebas; no se reescribe RF-03 ni DS-50 historicos.

Diagnostico WhatsApp comprobado sin mostrar numeros: GET de las7propiedades200 y whatsapp_phone ausente; SQLite modo solo lectura confirma asesores activos sin celular registrado en las7asignaciones. No es problema del enlace: falta dato de asesor. No se inventa numero ni se modifica usuario; configurar desde Administrar usuarios > editar asesor > Telefono. WhatsAppContactButton.tsx mantiene reglas de backend, muestra estado de carga/no disponible/error en lugar de desaparecer sin explicacion, Reintentar ante fallo; numero valido produce wa.me existente. Ningun numero real leido en salida ni clave expuesta.

InterestForm.tsx y VisitRequestForm.tsx retiran ayuda permanente de celular, agregan validacion contactPhoneError al salir del campo/enviar y mensaje accesible solo ante error. Helper acepta formatos DS-28 (local09 o +5939, separadores permitidos). InterestForm retira casilla novedades/validacion asociada y envia email_opt_in=false; correo sigue opcional, LOPDP obligatorio. No implica alta publicitaria ni modifica consentimientos previos de contactos existentes: DS-28 conserva datos de contacto reutilizado. Sin backend, migraciones o dependencias nuevas. Fix HU-15/URB-21, HU-16/URB-20 y presentacion celular HU-19/URB-23.

Pruebas:55/55 frontend, tipos/lint/build exit0, build16/16. Helper nuevo cubre formatos validos, faltante, corto/largo y extranjero. Navegador real datos demo: aviso no disponible, una sola casilla LOPDP, ayuda no aparece inicialmente, teclado real invalido+blur muestra error y corregir lo retira. Primera prueba con eventos sinteticos fallo; repetida con Input de CDP verifico validacion. Pruebas mock iniciales de reintento fallaron por asumir una sola consulta al montar: StrictMode hace dos y el mock daba exito en la segunda. Mock corregido para mantener fallo hasta Reintentar -> WHATSAPP_RETRY_OK,3GET simulados, enlace visible con numero sintetico, nunca abierto. No contactos/visitas enviados, correos, cambios en usuarios ni archivos evidence; navegadores cerrados. Revision visual/telefono humano Pendiente, HU-11 en Pruebas, sin aprobacion V, commit/push/PR. Siguiente paso: Sebas registra celular de trabajo en asesor y decide si quiere confirmacion transaccional como funcion nueva. Suite backend no repetida; PostgreSQL No ejecutado DT-68.
