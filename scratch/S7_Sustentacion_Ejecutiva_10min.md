# Documento de Trabajo: S7 - Guía de Sustentación Ejecutiva (Máximo 10 Minutos)
**Paso 7 del Paso a Paso Sugerido LT (Sección 5)**
**Rol Evaluado:** Líder Técnico (LT)
**Objetivo:** Guion estructurado minuto a minuto para la sustentación ejecutiva ante el comité evaluador (45 a 60 min de defensa total).

---

## ⏱️ ESTRUCTURA Y TIEMPOS DE LA PRESENTACIÓN (10 MINUTOS)

```mermaid
gantt
    title Estructura de la Sustentación Ejecutiva (10 Minutos)
    dateFormat  m:ss
    axisFormat %M:%S

    section Agenda Minuto a Minuto
    1. Contexto & FinOps (1:30)            :active, m1, 0:00, 1:30
    2. Alcance L0 & DTO ACL (2:00)         :m2, after m1, 2:00
    3. Arquitectura Objetivo & CI/CD (2:00):m3, after m2, 2:00
    4. Plan L1 & Justificación (2:00)      :m4, after m3, 2:00
    5. Incidente Safari & Data Rollback(1:30):m5, after m4, 1:30
    6. Gobierno IA & Cierre (1:00)         :m6, after m5, 1:00
```

---

## 🗣️ GUION MINUTO A MINUTO PARA EL LÍDER TÉCNICO

### 📍 Minuto 0:00 - 1:30 | 1. Problema de Negocio, Hechos y Análisis de Sensibilidad FinOps
> *"Buenos días a todos. Presento la estructuración técnica de la iniciativa **INI-2026-001: Actualización Digital de Datos de Contacto con Validación de Identidad**.*
> 
> *Como hecho verificado en el doc `01`, el problema central es la imposibilidad de completar trámites por datos desactualizados. Para responder a las restricciones de negocio sin congelar la iniciativa por datos pendientes, apliqué la regla de **separación estricta de hechos y supuestos**:*
> 
> *- **FinOps & Sensibilidad:** Dado que el volumen definitivo está pendiente en `01`, evaluamos la sensibilidad de costos por bandas de uso (Bajo, Medio y Alto), analizando las relaciones de costo relativo entre canales (Presencial: 100% vs Biometría SaaS: ~15% vs OTP SMS: ~5% vs OTP Email: < 1%), priorizando el canal de menor costo y fijando un cap de 3 intentos biométricos por día."*

---

### 📍 Minuto 1:30 - 3:30 | 2. Alcance L0, DTO Canónico ACL y Escalación QBR
> *"Para abordar la falta de contrato OpenAPI del proveedor biométrico (`01` y `06`):*
> 
> 1. ***Patrón ACL / DTO Canónico:** Definimos un JSON Schema DTO interno en la Semana 1. Frontend y Backend construyen contra Mocks. Cuando el proveedor entregue su Swagger, **IntegrationHub Cloud hace la adaptación sin tocar el código interno**.*
> 2. ***Matriz de Escalación QBR:** Establecimos umbrales formales: si el SLA del SaaS biométrico excede 15 s (umbral temprano para proteger el budget total de < 180s, `14`), se escala a QBR para activar la contingencia de OTP secundario sin biometría."*

---

### 📍 Minuto 3:30 - 5:30 | 3. Arquitectura Objetivo y Pruebas WebKit en CI/CD
> *"Nuestra arquitectura respeta estrictamente los roadmaps y normas corporativas:*
> 
> - ***Frontend:** Módulo desacoplado en **PortalX 7.4** (`03`) con manejo defensivo de Promesas.*
> - ***Integración Híbrida:** **IntegrationHub Cloud** para exposición pública/SaaS y **OnPrem** para sistemas core (`04` y `05`).*
> - ***Ciberseguridad:** Cumplimiento textual de **TLS 1.2 o superior** y **NO almacenar imágenes faciales** en infraestructura propia (`08`).*
> - ***Automatización CI/CD WebKit:** Integración de pruebas automatizadas en motor WebKit y Granja de Dispositivos en el **Pipeline CI/CD Corporativo** para frenar fallos de Safari antes de Staging."*

---

### 📍 Minuto 5:30 - 7:30 | 4. Plan L1 y Justificación del Esfuerzo (37 SP / Capacidad 6 Perfiles)
> *"El plan L1 está proyectado a **5 semanas (25 días hábiles)** con 6 perfiles:*
> 
> - ***Racional de Capacidad:** La estimación de 37 Story Points representa ~148h de construcción directa, respaldada por una capacidad total de 1.100h-persona en 5 semanas (5.5 FTEs), contemplando testing, ciberseguridad, CAB y un **Buffer del 20% (5 días hábiles)**.*
> - ***Ruta Crítica:** Congelamiento de código en la Semana 4 para cumplir con los **3 días hábiles obligatorios de escaneo de Ciberseguridad** (`08`).*
> - ***Gobierno:** Presentación en el **CAB el martes 11:00 AM** para pase a producción el **martes pos 9:00 PM** (`12`)."*

---

### 📍 Minuto 7:30 - 9:00 | 5. Incidente Safari 17 y Data Rollback Plan
> *"A una hora del pase a producción, QA detectó una falla de `Promise rejected` en Safari 17. Mi decisión fue **NO-GO**.*
> 
> - ***Justificación:** No es aceptable dejar un 15% de usuarios bloqueados (`INC-001`).*
> - ***Data Rollback Plan:** Adicional al rollback de binarios, diseñamos el protocolo de reversión en BD (`sp_rollback_pending_contact_updates.sql`) sobre la tabla borrador `TBL_CONTACT_UPDATE_DRAFT`.*
> - ***Protocolo TAP:** Diseñamos el Hand-off operativo con **Token de Atención Prioritaria (TAP)** y código QR para derivar amigablemente a sucursal si el afiliado supera 3 intentos fallidos."*

---

### 📍 Minuto 9:00 - 10:00 | 6. Gobierno de IA (HITL con Descartes) y Conclusiones
> *"El uso de IA se rigió bajo el estándar corporativo (`10` y `15`):*
> 
> - ***Human-in-the-Loop:** La IA fue co-piloto, pero el Líder Técnico ejerció control total. Ejemplo de **Descarte:** Rechacé una sugerencia de la IA de almacenar fotos JPG en la BD SQL por violar la norma de Ciberseguridad (`08`).*
> 
> *Esta propuesta garantiza rigor arquitectónico, viabilidad financiera y gobierno de operaciones impecable."*
