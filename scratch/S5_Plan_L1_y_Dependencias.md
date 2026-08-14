# Documento de Trabajo: S5 - Plan L1 y Dependencias
**Paso 5 del Paso a Paso Sugerido LT (Sección 5)**
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad

---

## 📅 1. MATRIZ DE PLANIFICACIÓN L1 (PLANTILLA SECCIÓN 8)

El plan L1 contempla un cronograma estructurado de **5 semanas (25 días hábiles)** respetando la ruta crítica de Ciberseguridad (3 días hábiles de escaneo), la matriz de QA cross-browser y la ventana del Comité de Cambios (CAB - Martes 11:00 AM).

| Actividad | Responsable | Participantes | Estimación | Dependencias / Riesgos |
|---|---|---|---|---|
| **1. Aterrizaje Técnico y Definición de Contratos** | Líder Técnico (LT) | PO, Arquitecto Integración, Dev Lead | **3 días** (Semana 1) | **Dep:** Mini-RAG corporativo.<br>**Riesgo:** Contrato OpenAPI de biometría no definitivo (solucionado con Mocking). |
| **2. Validación y Aprobación de Arquitectura** | Arquitecto de Software | LT, Dev Frontend, Dev Backend | **2 días** (Semana 1) | **Dep:** Definición del patrón PortalX 7.4 desacoplado e IntegrationHub Cloud. |
| **3. Diligenciamiento Formato Ciberseguridad** | Especialista Ciber | LT, DevOps | **2 días** (Semana 1) | **Dep:** Diagrama de flujo de datos sensibles y confirmación de NO almacenamiento de fotos (`08_Ciberseguridad.md`). |
| **4. Estrategia y Estimación de Pruebas QA** | QA Lead | Tester Automation, LT | **2 días** (Semana 1) | **Dep:** Diseño de casos de prueba cross-browser (Chrome, Edge, Safari 17) y pruebas de degradación (`09_QA.md`). |
| **5. Construcción Backend (Microservicios Java)** | Backend Dev | LT, DBA | **7 días** (Semanas 2-3) | **Dep:** Ambientes Dev/QA de BD SQL y contratos OpenAPI (`07_Microservicios_Java.md`). |
| **6. Construcción Frontend (PortalX 7.4)** | Frontend Dev | LT, UX Designer | **6 días** (Semanas 2-3) | **Dep:** Definición de endpoints REST y manejo defensivo de Promesas JS para Safari 17 (`03_Roadmap_PortalX.md`). |
| **7. Integración IntegrationHub Cloud / OnPrem** | Integration Specialist | LT, Backend Dev | **5 días** (Semana 3) | **Dep:** Publicación de endpoints en API Gateway Cloud y túnel mTLS hacia OnPrem (`04` y `05`). |
| **8. Pruebas Funcionales e Integración QA** | QA Tester | Dev FE, Dev BE, LT | **4 días** (Semana 4) | **Dep:** Finalización del código y disponibilidad de ambientes Staging/QA. |
| **9. Escaneo de Código Seguro (SAST/DAST)** | Ciberseguridad / DevOps | LT, Dev Lead | **3 días hábiles** (Semana 4) | **Dep:** Congelamiento de código (Code Freeze).<br>**Riesgo:** **Ruta crítica obligatoria (`08_Ciberseguridad.md`)**. |
| **10. Pruebas Cross-Browser y Safari 17 Cert** | QA Automation | Frontend Dev, LT | **2 días** (Semana 4) | **Dep:** Dictamen del escaneo seguro y validación explícita sobre motores WebKit/Safari 17. |
| **11. Solicitud y Aprobación en Comité CAB** | Release Manager / LT | PO, Arquitectura, Ciber | **1 día** (Martes 11:00 AM - Semana 5) | **Dep:** Entrega del paquete de evidencias (Certificado QA + Dictamen Ciber + Plan Rollback) (`12_Cambios_Despliegues.md`). |
| **12. Despliegue en Producción y Sanity Check** | Ingeniero DevOps | LT, QA, Mesa de Servicio | **1 noche** (Martes pos 9:00 PM - Semana 5) | **Dep:** Aprobación formal del CAB.<br>**Riesgo:** Faltante de variables de ambiente (`INC-004`). |
| **13. Hipercuidado (Hypercare) y Handover** | Líder Técnico (LT) | Mesa de Servicio, Nivel 2 | **2 días** (Semana 5) | **Dep:** Monitoreo de dashboards de observabilidad con Correlation ID (`11_Observabilidad.md`). |

---

## 🔗 2. ANÁLISIS DE RUTA CRÍTICA Y DEPENDENCIAS

```mermaid
gantt
    title Cronograma Plan L1 - Ruta Crítica de Despliegue (5 Semanas)
    dateFormat  YYYY-MM-DD
    axisFormat %w

    section Semana 1: Definición
    Aterrizaje Técnico & Contratos :a1, 2026-09-01, 3d
    Validación Arquitectura        :a2, after a1, 2d
    Formato Ciberseguridad         :a3, 2026-09-03, 2d
    Estrategia QA Cross-Browser    :a4, 2026-09-04, 2d

    section Semanas 2-3: Construcción
    Construcción Backend Java      :b1, 2026-09-08, 7d
    Construcción Frontend PortalX74:b2, 2026-09-09, 6d
    Integración IntegrationHub     :b3, 2026-09-14, 5d

    section Semana 4: Certificación & Ciber
    Pruebas Funcionales & QA       :c1, 2026-09-21, 4d
    Escaneo Ciberseguridad (3 días):crit, c2, 2026-09-23, 3d
    Certificación Safari 17        :c3, after c2, 2d

    section Semana 5: Despliegue & Operación
    Comité CAB (Martes 11:00 AM)   :crit, d1, 2026-09-29, 1d
    Despliegue PROD (pos 9:00 PM)  :crit, d2, 2026-09-29, 1d
    Hypercare & Handover HelpDesk  :d3, 2026-09-30, 2d
```

---

## 👥 3. MATRIZ DE PERFILES Y RESPONSABILIDADES (RACI)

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

*Leyenda RACI: **R** = Responsible (Ejecuta), **A** = Accountable (Aprueba/Responsable final), **C** = Consulted (Consultado), **I** = Informed (Informado).*
