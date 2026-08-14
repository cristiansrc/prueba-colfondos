# Entregable E4: Plan L1
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad
**Rol Evaluado:** Líder Técnico (LT)
**Peso Evaluativo:** 20%

---

## 1. Sección Consolidada de Validaciones Solicitadas a las 4 Áreas (Pregunta Guía 5)

En atención directa a la Pregunta Guía 5 ("¿Qué validaciones pediría a Arquitectura, Ciber, QA y DevOps?"), el Líder Técnico consolida las solicitudes formales a cada especialidad:

```mermaid
graph TD
    LT[Líder Técnico - Solicitudes de Validación] --> Arq[1. Arquitectura de TI]
    LT --> Ciber[2. Ciberseguridad]
    LT --> QA[3. QA & Automatización]
    LT --> DevOps[4. Operación & DevOps]

    Arq --> Arq1[Aprobar desacoplamiento PortalX 7.4 y ACL en IntegrationHub Cloud]
    Ciber --> Ciber1[Validar NO almacenamiento de biometría y escaneo SAST/DAST de 3 días]
    QA --> QA1[Certificar matriz cross-browser con Playwright WebKit en Safari 17]
    DevOps --> Dev1[Verificar checklist de variables de ambiente e inyección Correlation ID]
```

### Detalle Consolidado de Validaciones:
1. **A Arquitectura de TI (`03` y `05`):**
   - Validación del patrón de desacoplamiento en **PortalX 7.4** como micro-frontend para no impactar componentes legados de PortalX 7.0.
   - Aprobación del patrón **Anti-Corruption Layer (ACL)** en IntegrationHub Cloud para aislar el backend de cambios en la API del proveedor biométrico.
2. **A Ciberseguridad (`08_Ciberseguridad.md`):**
   - Revisión y visto bueno del Formato de Evaluación de Ciberseguridad.
   - Confirmación estricta de que el modelo de persistencia cumple la norma de **NO almacenar fotos, videos ni biometría facial** en la infraestructura corporativa.
   - Agendamiento con 3 semanas de anticipación de los **3 días hábiles obligatorios de escaneo de código seguro (SAST/DAST)** en la Semana 4.
3. **A QA & Automatización (`09_QA.md` y `13`):**
   - Diseño de la suite de pruebas funcionales, negativas (timeouts, OTP expirado) e indisponibilidad de proveedores externos.
   - Certificación obligatoria de la matriz cross-browser ejecutada sobre **motores WebKit/Safari 17 en la Granja de Dispositivos Móviles Corporativa**, evitando la recurrencia del antecedente `INC-001`.
4. **A Operaciones & DevOps (`11` y `12`):**
   - Automatización de los pipelines de construcción e integración continua en el Pipeline CI/CD Corporativo.
   - Validación del checklist de variables de ambiente en Staging previo al pase a producción (prevención de rollback `INC-004`).
   - Configuración de la propagación del header `X-Correlation-ID` en la infraestructura de observabilidad.

---

## 2. Racional de Capacidad, Velocidad y Justificación de Esfuerzo

El Líder Técnico presenta el sustento detallado de la estimación de **4 a 5 semanas (25 días hábiles)** con un equipo celular de **6 perfiles dedicados**:

### A. Composición de Capacidad del Equipo (6 Perfiles)
- **1 Líder Técnico (LT):** Arquitectura, gobierno, Ciberseguridad, CAB e incidentes (100% dedicación).
- **1 Desarrollador Frontend:** Desarrollo micro-frontend PortalX 7.4 y manejo defensivo JS (100% dedicación).
- **1 Desarrollador Backend Java:** Microservicios, DTO Canónico y persistencia SQL (100% dedicación).
- **1 Especialista de Integración:** IntegrationHub Cloud/OnPrem y patrón ACL (100% dedicación).
- **1 QA Automation Lead:** Pruebas funcionales, matriz cross-browser y automatización WebKit (100% dedicación).
- **1 Ingeniero DevOps / SecOps:** Pipelines CI/CD, observabilidad, escaneo Ciber y pases a producción (50% dedicación).

### B. Conversión de Story Points (SP) a Esfuerzo Días

| ID HU | Historia de Usuario / Capacidad | T-Shirt Sizing | Story Points (SP) | Esfuerzo Construcción | Racional de Esfuerzo |
|---|---|---|---|---|---|
| **HU-01** | Identificación de Afiliado & DTO Canónico ACL | **M** | 5 SP | 3 días | Definición de contrato interno y mocks de prueba. |
| **HU-02** | Orquestación Biométrica Facial SaaS vía ACL | **L** | 8 SP | 5 días | Lógica de estados, llamadas REST e integración Cloud. |
| **HU-03** | Flujo Contingencia OTP Email/SMS & Preguntas | **M** | 5 SP | 4 días | Fallback secundario y lógica de reintentos. |
| **HU-04** | Interfaz UI Micro-frontend PortalX 7.4 | **L** | 8 SP | 5 días | Construcción UI desacoplada y try/catch para Safari. |
| **HU-05** | Actualización Gobernada en BD Core | **S** | 3 SP | 3 días | Transaccionalidad ACID y draft table en BD. |
| **HU-06** | Observabilidad & Correlation ID | **S** | 3 SP | 2 días | Inyección de headers y dashboards por navegador. |
| **HU-07** | Pipeline CI/CD Corporativo & Tests WebKit | **M** | 5 SP | 3 días | Automatización en Granja de Dispositivos Móviles. |
| **TOTAL** | **Capacidad Total de la Iniciativa** | **XL** | **37 SP** | **≈148h de construcción (paralela)** | **Duración calendario: 5 semanas** |

> **Aclaración esfuerzo vs. duración (evitar lectura secuencial):** Los 37 SP equivalen a **≈148 horas-persona de construcción directa** (a razón de ~4h/SP). Estas horas **NO se ejecutan de forma secuencial**: se distribuyen en paralelo entre Frontend, Backend e Integración durante las Semanas 2-3, dentro de una **capacidad total del equipo de ≈1.100 horas-persona** (5,5 FTE × 25 días × 8h). La **duración calendario del proyecto es de 5 semanas (25 días hábiles)** e incluye —además de la construcción— aterrizaje, arquitectura, QA, escaneo de Ciberseguridad, CAB, despliegue y Hypercare, tal como refleja el Gantt de la Sección 4.

### C. Buffer de Riesgo Técnico y Gobierno (20% Incluido)
El cronograma contempla un **Buffer explícito del 20% (5 días hábiles)** dentro del margen de 5 semanas para absorber contingencias no planificadas (hallazgos en Ciberseguridad o retrasos en la entrega del Swagger definitivo del proveedor biométrico `P-02`).

> **Protección de la ruta crítica:** La secuencia Escaneo Ciber (3 días) → Certificación WebKit → CAB del martes es el tramo más ajustado del cronograma. Este buffer del 20% actúa como colchón directo sobre dicho tramo: si el escaneo reporta hallazgos o la certificación Safari 17 falla, se consume buffer sin mover la fecha comprometida del CAB. Es el mismo control que previene la recurrencia de `INC-001`.

---

## 3. Matriz de Planificación L1 (Plantilla Sección 8)

| Actividad | Responsable | Participantes | Estimación | Dependencias / Riesgos |
|---|---|---|---|---|
| **1. Aterrizaje Técnico & DTO Canónico ACL** | Líder Técnico (LT) | PO, Arquitecto Integración, Dev Lead | **3 días** (Semana 1) | **Dep:** Mini-RAG corporativo.<br>**Solución Riesgo:** Definición DTO Canónico ACL para desacoplar desarrollo. |
| **2. Validación y Aprobación de Arquitectura** | Arquitecto de Software | LT, Dev Frontend, Dev Backend | **2 días** (Semana 1) | **Dep:** Definición patrón PortalX 7.4 desacoplado e IntegrationHub Cloud. |
| **3. Diligenciamiento Formato Ciberseguridad** | Especialista Ciber | LT, DevOps | **2 días** (Semana 1) | **Dep:** Diagrama de flujo de datos sensibles y confirmación de NO almacenamiento de fotos (`08`). |
| **4. Setup Pipeline CI/CD & Tests WebKit** | QA Lead | Tester Automation, DevOps | **2 días** (Semana 1) | **Dep:** Configuración de pruebas automatizadas WebKit en Pipeline CI/CD Corporativo (`09_QA.md`). |
| **5. Construcción Backend (Microservicios Java)** | Backend Dev | LT, DBA | **7 días** (Semanas 2-3) | **Dep:** Ambientes Dev/QA de BD SQL y Mocks basados en el DTO Canónico (`07_Microservicios_Java.md`). |
| **6. Construcción Frontend (PortalX 7.4)** | Frontend Dev | LT, UX Designer | **6 días** (Semanas 2-3) | **Dep:** Definición de endpoints REST y manejo defensivo de Promesas JS para Safari 17 (`03_Roadmap_PortalX.md`). |
| **7. Integración IntegrationHub Cloud / OnPrem** | Integration Specialist | LT, Backend Dev | **5 días** (Semana 3) | **Dep:** Publicación de endpoints en API Gateway Cloud, ACL DTO mapping y túnel mTLS hacia OnPrem (`04` y `05`). |
| **8. Pruebas Funcionales e Integración QA** | QA Tester | Dev FE, Dev BE, LT | **4 días** (Semana 4) | **Dep:** Finalización del código y disponibilidad de ambientes Staging/QA. |
| **9. Escaneo de Código Seguro (SAST/DAST)** | Ciberseguridad / DevOps | LT, Dev Lead | **3 días hábiles** (Semana 4) | **Dep:** Congelamiento de código (Code Freeze).<br>**Riesgo:** **Ruta crítica obligatoria (`08_Ciberseguridad.md`)**. |
| **10. Pruebas Automáticas WebKit en CI/CD** | QA Automation | Frontend Dev, LT | **2 días** (Semana 4) | **Dep:** Ejecución de automatización WebKit en Granja de Dispositivos para certificación explícita sobre Safari 17. |
| **11. Solicitud y Aprobación en Comité CAB** | Release Manager / LT | PO, Arquitectura, Ciber | **1 día** (Martes 11:00 AM - Semana 5) | **Dep:** Evidencias (Certificado QA WebKit + Dictamen Ciber + Plan Rollback/Data Rollback) (`12_Cambios_Despliegues.md`). |
| **12. Despliegue en Producción y Sanity Check** | Ingeniero DevOps | LT, QA, Mesa de Servicio | **1 noche** (Martes pos 9:00 PM - Semana 5) | **Dep:** Aprobación formal del CAB.<br>**Riesgo:** Faltante de variables de ambiente (`INC-004`). |
| **13. Hipercuidado (Hypercare) y Handover** | Líder Técnico (LT) | Mesa de Servicio, Nivel 2 | **2 días** (Semana 5) | **Dep:** Monitoreo de dashboards de observabilidad con Correlation ID (`11_Observabilidad.md`). |

---

## 4. Diagrama Gantt de Ruta Crítica (5 Semanas)

```mermaid
gantt
    title Cronograma Plan L1 - Ruta Crítica de Despliegue (5 Semanas)
    dateFormat  YYYY-MM-DD
    axisFormat %d/%m

    section Semana 1: Definición & Contratos
    Aterrizaje Técnico & DTO Canónico ACL :a1, 2026-09-01, 3d
    Validación Arquitectura               :a2, after a1, 2d
    Formato Ciberseguridad                :a3, 2026-09-03, 2d
    Setup Pipeline CI/CD Tests WebKit     :a4, 2026-09-04, 2d

    section Semanas 2-3: Construcción Paralela
    Construcción Backend Java             :b1, 2026-09-08, 7d
    Construcción Frontend PortalX 7.4     :b2, 2026-09-09, 6d
    Integración IntegrationHub & ACL      :b3, 2026-09-14, 5d

    section Semana 4: Certificación & Ciber
    Pruebas Funcionales & QA              :c1, 2026-09-21, 4d
    Escaneo Ciberseguridad (3 días)       :crit, c2, 2026-09-23, 3d
    Certificación Automática Safari 17    :c3, after c2, 2d

    section Semana 5: Gobierno & Despliegue
    Comité CAB (Martes 11:00 AM)          :crit, d1, 2026-09-29, 1d
    Despliegue PROD (Martes pos 9:00 PM)  :crit, d2, 2026-09-29, 1d
    Hypercare & Handover HelpDesk         :d3, 2026-09-30, 2d
```

---

## 5. Matriz RACI de Responsabilidades

| Rol / Perfil | Aterrizaje & Arquitectura | Construcción FE/BE | Escaneo Ciber | Certificación QA | CAB & Despliegue | Hypercare & Handover |
|---|---|---|---|---|---|---|
| **Líder Técnico (LT)** | **A / R** | **A** | **A** | **A** | **A / R** | **A / R** |
| **Arquitecto de Software** | **C** | **I** | **I** | **I** | **C** | **I** |
| **Desarrollador Frontend** | **C** | **R** | **C** | **C** | **I** | **C** |
| **Desarrollador Backend** | **C** | **R** | **C** | **C** | **I** | **C** |
| **Integration Specialist** | **C** | **R** | **C** | **C** | **I** | **I** |
| **QA Automation Lead** | **C** | **I** | **I** | **R** | **C** | **I** |
| **Especialista Ciberseguridad**| **C** | **I** | **R** | **I** | **C** | **I** |
| **Ingeniero DevOps** | **I** | **C** | **R** | **I** | **R** | **R** |
| **Mesa de Servicio (HelpDesk)**| **I** | **I** | **I** | **I** | **I** | **C / R** |
