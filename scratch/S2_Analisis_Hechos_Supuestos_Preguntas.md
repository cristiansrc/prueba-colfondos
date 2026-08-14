# Análisis de Hechos, Supuestos y Preguntas Abiertas
**Paso 2 del Paso a Paso Sugerido LT (Sección 5)**
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad

---

## 📌 1. HECHOS (Datos Confirmados e Invariables)

Los hechos corresponden a información explícita, normas vigentes y estados comprobados extraídos directamente del Mini-RAG:

| ID | Hecho / Regla | Fuente Mini-RAG | Impacto / Relevancia Técnica |
|---|---|---|---|
| **H-01** | La imposibilidad de actualizar correo/celular provoca bloqueos en trámites digitales, aumentando visitas presenciales y llamadas al Contact Center. | `01_Iniciativa_Negocio.md` | Justifica la prioridad del negocio y los KPIs de reducción de costos. |
| **H-02** | El portal actual opera en **PortalX 7.0**, pero la estrategia de arquitectura exige que nuevas capacidades se construyan prioritariamente sobre **PortalX 7.4**. | `02_Arquitectura_Portal_Actual.md` y `03_Roadmap_PortalX.md` | Define la arquitectura objetivo (desacoplamiento como micro-frontend). |
| **H-03** | La integración actual opera en **IntegrationHub OnPrem**, pero la estrategia de arquitectura exige evaluar nuevas capacidades en **IntegrationHub Cloud**. | `04_Integracion_Actual_IntegrationHub.md` y `05_Roadmap_IntegrationHub_Cloud.md` | Orquestación híbrida: Cloud para SaaS/externos, OnPrem para core interno. |
| **H-04** | **PROHIBICIÓN ABSOLUTA:** Ciberseguridad prohíbe estrictamente almacenar fotos, videos o biometría facial en el canal digital. Solo se permite conservar ID transacción, resultado, proveedor y timestamp. | `08_Ciberseguridad.md` | Restricción estricta de base de datos y cumplimiento normativo. |
| **H-05** | Todo componente expuesto a internet requiere **escaneo de código seguro obligatoriamente (3 días hábiles)** previo a producción. | `08_Ciberseguridad.md` | Reserva de 3 días obligatorios en la ruta crítica del Plan L1. |
| **H-06** | QA exige pruebas en **Chrome, Edge y Safari**, con evidencias de certificación por historia. | `09_QA.md` | Obligatoriedad de matriz de pruebas cross-browser. |
| **H-07** | El Comité de Cambios (CAB) sesiona exclusivamente los **martes a las 11:00 AM** y los pases a producción son posteriores a las **9:00 PM**. | `12_Cambios_Despliegues.md` | Restricción de calendario en la planificación del despliegue L1. |
| **H-08** | **Antecedente INC-001 (Safari):** Ocurrió un fallo en Safari por uso de JS no soportado en WebKit mientras la API devolvía HTTP 200 exitoso. | `13_Incidentes_Historicos.md` | Causa raíz idéntica al escenario del Incidente de Sustentación (Sección 9). |
| **H-09** | **Restricciones de tiempo:** El flujo total debe durar **< 3 minutos** y la validación de identidad **< 60 segundos**. | `14_Restricciones_KPIs.md` | SLA no negociable para la experiencia del afiliado. |
| **H-10** | Es obligatorio usar Correlation ID y logging estructurado por transacciones. | `07_Microservicios_Java.md` y `11_Observabilidad.md` | Trazabilidad end-to-end obligatoria en backend y servicios. |

---

## 💡 2. SUPUESTOS (Decisiones Técnicas para Avanzar de L0 a L1)

Los supuestos son hipótesis razonables adoptadas por el Líder Técnico para desbloquear la planificación sin detener el avance:

| ID | Supuesto Adoptado | Justificación Técnica | Componentes Afectados |
|---|---|---|---|
| **S-01** | **Módulo Desacoplado en PortalX 7.4:** La solución se construirá como un componente web independiente en PortalX 7.4 e incrustado/redireccionado desde el Portal 7.0 actual. | Evita modificar componentes legados de PortalX 7.0 y previene incompatibilidades JS en Safari (`03_Roadmap_PortalX.md`). | Frontend (PortalX 7.4 / 7.0) |
| **S-02** | **Integración Biométrica vía SaaS en IntegrationHub Cloud:** La validación facial se consumirá a través de un proveedor SaaS expuesto en IntegrationHub Cloud, registrando únicamente el token/ID del resultado. | Cumple con la restricción de Ciberseguridad de no almacenar fotos (`08_Ciberseguridad.md`) y acelera la integración. | IntegrationHub Cloud / Identity Orchestration Service |
| **S-03** | **Fallback de Validación de Identidad (OTP SMS/Email):** En caso de fallar la biometría facial o si el usuario no cuenta con cámara, el sistema ofrecerá un flujo secundario de preguntas de seguridad + OTP enviado al correo/celular secundario confirmado. | Garantiza la continuidad del trámite para el 100% de los afiliados sin elevar deserción. | Identity Capability API / Customer Data Service |
| **S-04** | **Reintentos y Circuit Breaker en Messaging API:** Se implementará un patrón Circuit Breaker con máximo 3 reintentos para el envío del código de verificación OTP. | Mitiga el timeout de proveedores de telefonía/SMS sin bloquear la experiencia (`06_Catalogo_APIs.md`). | Messaging Service / Backend |
| **S-05** | **Escaneo de Ciberseguridad en la Ruta Crítica:** Se reservarán 3 días hábiles completos en la penúltima semana del plan L1 antes del CAB del martes. | Evita rechazos en el comité por falta de dictamen de Ciberseguridad. | DevOps / Ciberseguridad / CAB |

---

## ❓ 3. PREGUNTAS ABIERTAS (Gaps Faltantes para el Negocio / Arquitectura)

Puntos donde la documentación corporativa del Mini-RAG explícitamente presenta vacíos y requiere validación en reuniones técnicas/QBR:

| ID | Pregunta Abierta / Gap | Fuente Mini-RAG | Riesgo Asociado | Acción para Resolver |
|---|---|---|---|---|
| **P-01** | **¿Cuál es el volumen transaccional diario y pico esperado para esta funcionalidad?** | `01_Iniciativa_Negocio.md` | Riesgo de subdimensionamiento de infraestructura y cuotas en IntegrationHub Cloud. | Solicitar estimación a Producto / PO de Dominio Servicio. |
| **P-02** | **¿Cuál es el proveedor definitivo contratado para la validación facial y su contrato OpenAPI?** | `01` y `06_Catalogo_APIs.md` | Bloqueo en la construcción de los contratos de API y mocks de pruebas. | Solicitar contrato al equipo de Integración Empresarial. |
| **P-03** | **¿Existen políticas de costo/cobro por transacción de validación biométrica?** | `01` y `14_Restricciones_KPIs.md` | Sobrecosto operativo por reintentos ilimitados del usuario. | Definir límite máximo de 3 intentos fallidos por día/afiliado. |
| **P-04** | **¿Cuál es el procedimiento de atención en sucursal si la validación digital falla definitivamente?** | `01_Iniciativa_Negocio.md` | Deserción y mala experiencia del cliente sin canal de contención. | Solicitar al PO la definición del flujo de derivación a Mesa de Servicio. |
