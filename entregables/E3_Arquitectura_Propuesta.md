# Entregable E3: Arquitectura Propuesta
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad
**Rol Evaluado:** Líder Técnico (LT)
**Peso Evaluativo:** 20%

---

## 1. Visión General de la Arquitectura Objetivo (Diagrama C4 / Mermaid)

```mermaid
graph TB
    subgraph Capa_Presentacion [Capa de Presentación - Portal Digital]
        Portal70[PortalX 7.0 - Contenedor Legado]
        Portal74[PortalX 7.4 - Micro-frontend Desacoplado]
    end

    subgraph Capa_Integracion_Cloud [Capa de Integración Cloud - IntegrationHub Cloud]
        IH_Cloud_GW[API Gateway / Endpoints REST HTTPS]
        IH_Cloud_ACL[Anti-Corruption Layer - ACL / DTO Canónico]
    end

    subgraph Proveedor_Externo [Proveedor SaaS de Biometría]
        BiometriaSaaS[API Facial - Restricción doc 08: NO almacenamiento fotos]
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

    subgraph Capa_DevOps_CICD [Pipeline CI/CD & Automatización QA]
        Pipeline_CICD[Pipeline CI/CD Corporativo]
        WebKit_Auto[Herramienta de Prueba de Automatización WebKit]
        Device_Farm[Granja de Dispositivos Móviles Corporativa iOS/macOS Safari 17]
    end

    subgraph Capa_Persistencia [Capa de Datos, PII & Trazabilidad]
        DB_Draft[(BD SQL Draft Table - PENDING_VERIFICATION & OTP Hash)]
        DB_Core[(BD SQL Customer Contact - PII Encrypted)]
        DB_Audit[(BD SQL Audit Log - Retención 5 Años)]
        SMS_Email[Proveedores de SMS & Correo Electrónico]
    end

    %% Conexiones
    Portal70 -.->|Incrustación / Redirección| Portal74
    Portal74 -->|REST HTTPS / X-Correlation-ID| IH_Cloud_GW
    IH_Cloud_GW --> IH_Cloud_ACL
    IH_Cloud_ACL -->|Transformación a Contrato Real| BiometriaSaaS
    IH_Cloud_GW -->|mTLS Seguro| IH_OnPrem_GW
    IH_OnPrem_GW --> MS_Identity
    IH_OnPrem_GW --> MS_Customer
    IH_OnPrem_GW --> MS_Messaging
    MS_Identity -->|Orquesta OTP/Verificación| MS_Verification
    MS_Verification -->|Persiste Hash OTP Expiración 120s| DB_Draft
    MS_Verification -->|Solicita Despacho OTP| MS_Messaging
    MS_Customer -->|Transacción Confirmada| DB_Core
    MS_Customer -->|Audit Logs| DB_Audit
    MS_Messaging -->|SMTP / HTTP| SMS_Email

    Pipeline_CICD --> WebKit_Auto
    WebKit_Auto --> Device_Farm
    Device_Farm -->|Pruebas E2E Automáticas| Portal74
```

---

## 2. Diagrama de Secuencia del Flujo Principal (Happy Path Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Afiliado as Afiliado (Navegador Safari/Chrome)
    participant UI as PortalX 7.4 (Micro-frontend)
    participant IH_Cloud as IntegrationHub Cloud (ACL Gateway)
    participant SaaS as Proveedor SaaS Biometría
    participant IH_OnPrem as IntegrationHub OnPrem (mTLS)
    participant Identity as Identity Orchestration Service
    participant Verification as Verification Service
    participant Customer as Customer Data Service
    participant Messaging as Messaging Service
    participant DB as BD SQL (Core & Audit)

    Afiliado->>UI: 1. Inicia actualización (Correo/Celular)
    UI->>IH_Cloud: 2. POST /api/v1/identity/validate (X-Correlation-ID: uuid-123)
    IH_Cloud->>SaaS: 3. Invoca API Facial (Token/Score)
    SaaS-->>IH_Cloud: 4. Retorna ValidationStatus: SUCCESS
    IH_Cloud->>IH_OnPrem: 5. Bridge mTLS (X-Correlation-ID: uuid-123)
    IH_OnPrem->>Identity: 6. Process Identity Success
    Identity->>Verification: 7. Genera OTP Contingencia (Si aplica, Expiración 120s)
    Verification->>DB: 8. Persiste Draft & OTP Hash (TBL_CONTACT_UPDATE_DRAFT)
    Identity->>Customer: 9. Actualiza Correo/Celular en Core
    Customer->>DB: 10. Persiste PII Cifrada (AES-256) & Log Audit (Retención 5 Años)
    Identity->>Messaging: 11. Despacha Notificación Confirmación
    Messaging-->>Afiliado: 12. Envía SMS / Email de Confirmación
    Customer-->>UI: 13. Retorna Status HTTP 200 OK
    UI-->>Afiliado: 14. Muestra Pantalla de Éxito (< 3 min Total)
```

---

## 3. Modelo de Persistencia, Gobierno de PII y Retención de Datos

```mermaid
erDiagram
    TBL_CONTACT_UPDATE_DRAFT ||--o{ TBL_CONTACT_AUDIT_LOG : "generado_por"
    TBL_CUSTOMER_CONTACT ||--o{ TBL_CONTACT_AUDIT_LOG : "auditado_por"

    TBL_CONTACT_UPDATE_DRAFT {
        string draft_id PK "UUID Transacción"
        string affiliate_id FK "ID Afiliado Encrypted"
        string new_email_draft "PII Cifrada (Supuesto AES-256)"
        string new_mobile_draft "PII Cifrada (Supuesto AES-256)"
        string otp_hash "Hash del código OTP (Expiración 120s)"
        string status "PENDING_VERIFICATION / EXPIRED / COMPLETED"
        timestamp created_at "Timestamp creación"
    }

    TBL_CUSTOMER_CONTACT {
        string affiliate_id PK "ID Afiliado"
        string email_address "Correo Oficial Cifrado"
        string mobile_number "Número Celular Cifrado"
        timestamp updated_at "Fecha última actualización"
    }

    TBL_CONTACT_AUDIT_LOG {
        string log_id PK "UUID Audit"
        string transaction_id "ID Transacción"
        string correlation_id "Correlation ID (doc 11)"
        string provider_name "Nombre Proveedor SaaS (doc 08)"
        string provider_status "RESULT_OK / RESULT_FAIL (Sin fotos)"
        timestamp logged_at "Timestamp Retención 5 Años"
    }
```

### Principios de Gobierno de Datos y PII:
1. **No Almacenamiento de Biometría (Doc 08):** La tabla `TBL_CONTACT_AUDIT_LOG` registra únicamente identificadores de transacción, resultado, proveedor y marca de tiempo. **Cero almacenamiento de fotos o rasgos faciales**.
2. **Cifrado de PII:** Correo y celular son encriptados en reposo en la base de datos corporativa (**Supuesto LT: AES-256**). *Nota de trazabilidad: el doc `08_Ciberseguridad.md` exige explícitamente TLS 1.2+ en tránsito y gestión segura de secretos, pero no fija algoritmo de cifrado en reposo; AES-256 es una recomendación del LT a validar con Ciberseguridad en la Semana 1.*
3. **Política de Retención:** Registros de auditoría conservados por 5 años; borradores en `TBL_CONTACT_UPDATE_DRAFT` eliminados automáticamente tras 24 horas si no son completados.

---

## 4. Requisitos No Funcionales (NFRs) Integrados en la Arquitectura

- **Disponibilidad:** 99.9% en canal digital mediante arquitectura desacoplada en PortalX 7.4 (`03`).
- **Latencia & Budget:** Transacción completa **< 3 minutos**; respuesta de validación **< 60 segundos** (`14_Restricciones_KPIs.md`).
- **Resiliencia (RTO/RPO):** RTO < 1 hora, RPO = 0 respaldado por transaccionalidad ACID en BD SQL.
- **Trazabilidad:** Inyección de `X-Correlation-ID` en el cliente e inspección en logs estructurados JSON (`11_Observabilidad.md`).

---

## 5. Ciberseguridad y Calidad (`08_Ciberseguridad.md`)

- **Cifrado:** **TLS 1.2 o superior** (siguiendo textualmente la norma del doc `08_Ciberseguridad.md`) en tránsito.
- **Escaneo Seguro:** 3 días hábiles obligatorios de escaneo de código seguro previo al CAB (`08_Ciberseguridad.md`).
