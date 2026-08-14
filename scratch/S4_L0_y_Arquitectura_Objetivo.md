# Documento de Trabajo: S4 - Definición L0 y Arquitectura Objetivo
**Paso 4 del Paso a Paso Sugerido LT (Sección 5)**
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad

---

## 📋 1. MATRIZ L0 OFICIAL (SEGÚN PLANTILLA SECCIÓN 7)

| Campo | Definición y Respuesta Consolidada |
|---|---|
| **Objetivo** | Habilitar un flujo digital 100% autogestionable, seguro y trazable para que los afiliados actualicen su correo electrónico y número celular cuando sus datos actuales estén desactualizados y no permitan recibir el código de verificación (OTP/2FA). |
| **Alcance Incluido** | 1. Identificación del afiliado.<br>2. Validación de identidad biométrica facial (vía proveedor SaaS) + Flujo alternativo de contingencia (preguntas + OTP secundario).<br>3. Actualización de correo electrónico y número celular en el perfil del afiliado.<br>4. Envío de notificación de confirmación transaccional (SMS y Email).<br>5. Registro de trazabilidad transaccional auditables (ID transacción, timestamp, resultado). |
| **Fuera de Alcance** | 1. Actualización de otros datos sensibles (dirección de residencia, cuentas bancarias).<br>2. Captura o almacenamiento de datos biométricos en servidores propios.<br>3. Modificaciones al core o contratos del afiliado.<br>4. Trámites presenciales o firma de documentos en física. |
| **Componentes Impactados** | - **Frontend:** PortalX 7.4 (micro-frontend desacoplado).<br>- **Integración:** IntegrationHub Cloud (SaaS/Gateway) e IntegrationHub OnPrem (core).<br>- **Backend:** Microservicios Java (`Identity Orchestration`, `Customer Data`, `Messaging`, `Verification`).<br>- **Persistencia:** Base de Datos Corporativa / SQL.<br>- **DevOps / Seguridad:** Pipeline CI/CD con escaneo de código de 3 días hábiles. |
| **Dependencias** | - Proveedor SaaS de validación facial y su contrato de integración.<br>- Disponibilidad de la API Messaging para SMS/Email.<br>- Aprobación del Formato de Evaluación de Ciberseguridad (`08_Ciberseguridad.md`).<br>- Certificación de QA cross-browser incluyendo Safari 17 (`09_QA.md`). |
| **Riesgos** | - **R-01:** Excepciones JS no capturadas en navegadores WebKit/Safari 17 (`Promise rejected`).<br>- **R-02:** Latencia > 60 s en la respuesta del proveedor biométrico SaaS.<br>- **R-03:** Retrasos en el pase a producción por no agendar los 3 días hábiles de escaneo seguro previo al CAB del martes. |
| **Supuestos** | - **S-01:** Módulo construido desacoplado en PortalX 7.4 e integrado al portal 7.0.<br>- **S-02:** Biometría administrada por SaaS de tercero, guardando solo el token de respuesta.<br>- **S-03:** Fallback de OTP secundario cuando la biometría falle o el usuario no posea cámara.<br>- **S-04:** Circuit Breaker en el backend con máximo 3 reintentos para notificaciones. |
| **Estimación Alto Nivel** | **4 a 5 semanas** de desarrollo y estabilización con un equipo celular de 6 perfiles (LT, Dev FE, Dev BE, Dev Integration, QA, DevOps/SecOps). |
| **Preguntas Abiertas** | - **P-01:** Volumen transaccional diario/pico esperado.<br>- **P-02:** Contrato OpenAPI definitivo del proveedor biométrico.<br>- **P-03:** Política de costo/límite de reintentos por usuario. |

---

## 🏗️ 2. ARQUITECTURA OBJETIVO DETALLADA

### A. Diagrama de Arquitectura de Solución (Mermaid)

```mermaid
graph TB
    subgraph Capa_Cliente [Capa de Cliente - Navegadores / Dispositivos]
        Safari[Safari 17 iOS/macOS]
        Chrome[Chrome / Edge]
    end

    subgraph Capa_Presentacion [Capa de Presentación - Portal Digital]
        Portal70[PortalX 7.0 - Portal Legado]
        Portal74[PortalX 7.4 - Micro-frontend Desacoplado]
    end

    subgraph Capa_Integracion_Cloud [Capa de Integración Cloud - IntegrationHub Cloud]
        IH_Cloud_GW[API Gateway / Exposición HTTPS]
        IH_Cloud_Orch[Orquestador de Integración External]
    end

    subgraph Proveedor_Externo [Proveedor SaaS de Biometría]
        BiometriaSaaS[API Proveedor Facial - Restricción Ciber: No Storage Fotos]
    end

    subgraph Capa_Integracion_OnPrem [Capa de Integración OnPrem - IntegrationHub OnPrem]
        IH_OnPrem_GW[API Gateway Internal / Bridge mTLS]
    end

    subgraph Capa_Backend [Capa de Microservicios Java - Spring Boot]
        MS_Identity[Identity Orchestration Service]
        MS_Verification[Verification Service - Genera/Valida OTP]
        MS_Customer[Customer Data Service]
        MS_Messaging[Messaging Service]
    end

    subgraph Capa_Persistencia [Capa de Datos & Notificaciones]
        DB_Corp[(BD Corporativa SQL - Datos & Audit Log)]
        SMS_Email[Proveedores de SMS & Correo Electrónico]
    end

    %% Flujos e Interacciones
    Safari -->|1. Navega / Inicia Flujo| Portal74
    Chrome -->|1. Navega / Inicia Flujo| Portal74
    Portal70 -.->|Redirección / Redirecciona| Portal74

    Portal74 -->|2. Invocación REST HTTPS / Correlation ID| IH_Cloud_GW
    IH_Cloud_GW --> IH_Cloud_Orch

    IH_Cloud_Orch -->|3. Validación Biométrica Token| BiometriaSaaS
    BiometriaSaaS -->|4. Retorna Token OK / Error| IH_Cloud_Orch

    IH_Cloud_GW -->|5. Conexión Segura mTLS| IH_OnPrem_GW
    IH_OnPrem_GW --> MS_Identity
    IH_OnPrem_GW --> MS_Customer
    IH_OnPrem_GW --> MS_Messaging

    MS_Identity -->|6. Orquesta Generación/Validación OTP| MS_Verification
    MS_Verification -->|7. Manejo de Estados OTP| MS_Customer
    MS_Customer -->|8. Persiste Contacto & Trazabilidad| DB_Corp
    MS_Messaging -->|9. Despacha Confirmación| SMS_Email
```

---

## 🛡️ 3. CAPACIDADES DE LA ARQUITECTURA OBJETIVO

### 1. Desacoplamiento y Evolución Tecnológica (PortalX 7.4)
- **Patrón:** Micro-frontend totalmente aislado de las librerías antiguas de PortalX 7.0 (`03_Roadmap_PortalX.md`).
- **Resiliencia Frontend:** Manejo estricto de Promesas con bloques `try/catch` para interceptar respuestas complejas y evitar bloqueos en motores WebKit/Safari 17.

### 2. Integración Híbrida Segura (IntegrationHub Cloud + OnPrem)
- **Cloud Layer:** Expone los endpoints HTTPS seguros para el canal digital y gestiona el handshake seguro con el proveedor SaaS de biometría.
- **OnPrem Layer:** Actúa como puente mTLS hacia la red interna corporativa para comunicarse con los microservicios Java y la BD SQL (`04` y `05_Roadmap_IntegrationHub_Cloud.md`).

### 3. Backend de Microservicios y Idempotencia
- `Identity Orchestration Service`: Controla la lógica de negocio de validación (biometría -> OTP fallback).
- `Verification Service`: Genera y valida los códigos OTP, y gestiona su ciclo de vida (hash y expiración de 120s en `TBL_CONTACT_UPDATE_DRAFT`).
- `Customer Data Service`: Interfaz gobernada para la actualización de datos de contacto con validación de esquemas y transaccionalidad ACID en BD Corporativa.
- **Circuit Breaker:** Implementación en `Messaging Service` con máximo 3 reintentos para mitigar retardos en operadores telefónicos.

### 4. Ciberseguridad y Privacidad de Datos
- **Cumplimiento Restricción Biométrica:** Ningún componente de la arquitectura captura ni almacena imágenes/fotos. Únicamente se conservan en la BD Corporativa: `transaction_id`, `timestamp`, `provider_status` y `audit_log` (`08_Ciberseguridad.md`).
- **Cifrado:** Encriptación **TLS 1.2 o superior** en tránsito (siguiendo textualmente la norma del doc `08_Ciberseguridad.md`) y AES-256 en datos de contacto guardados en reposo (Supuesto LT).

### 5. Observabilidad End-to-End
- **Trazabilidad:** Inyección de header `X-Correlation-ID` en el frontend PortalX 7.4 y propagación transversal por IntegrationHub y todos los microservicios Java (`11_Observabilidad.md`).
- **Monitoreo Diferenciado:** Dashboards de métricas separados por navegador (Chrome, Edge, Safari) para alertar anomalías exclusivas de clientes WebKit.
