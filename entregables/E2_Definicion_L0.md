# Entregable E2: Definición L0
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad
**Rol Evaluado:** Líder Técnico (LT)
**Peso Evaluativo:** 20%

---

## 1. Matriz L0 Consolidada (Plantilla Sección 7)

| Campo | Definición y Respuesta Consolidada | Clasificación |
|---|---|---|
| **Objetivo** | Habilitar un flujo digital autogestionable, seguro y trazable para que los afiliados actualicen su correo electrónico y número celular cuando sus datos actuales no permitan recibir el código de verificación (OTP). | Hecho (`01`) |
| **Alcance Incluido** | 1. Identificación del afiliado.<br>2. Validación de identidad (biometría facial SaaS + contingencia OTP secundario/preguntas).<br>3. Actualización de correo y celular en repositorios core.<br>4. Notificación de confirmación transaccional (SMS y Email).<br>5. Registro de trazabilidad transaccional (Correlation ID, ID transacción, timestamp). | Hecho (`01` y `11`) |
| **Fuera de Alcance** | 1. Actualización de otros datos personales (dirección, datos bancarios).<br>2. Captura o almacenamiento de datos biométricos/fotos en servidores propios.<br>3. Modificaciones al estado de afiliación o contratos del usuario. | Hecho (`01` y `08`) |
| **Componentes Impactados** | - **Frontend:** PortalX 7.4 (micro-frontend desacoplado).<br>- **Integración:** IntegrationHub Cloud (SaaS/Gateway) e IntegrationHub OnPrem (core).<br>- **Backend:** Microservicios Java (`Identity Orchestration Service`, `Customer Data Service`, `Messaging Service`, `Verification Service`).<br>- **Persistencia:** Base de Datos Corporativa SQL.<br>- **DevOps / Seguridad:** Pipeline CI/CD Corporativo con escaneo de código de 3 días hábiles. | Hecho (`02`, `03`, `04`, `05`, `07`, `08`) |
| **Dependencias** | - Proveedor SaaS de validación facial (mitigado vía DTO Canónico ACL).<br>- API Messaging para SMS/Email.<br>- Formato de Evaluación de Ciberseguridad (`08_Ciberseguridad.md`).<br>- Certificación QA cross-browser incluyendo Safari 17 (`09_QA.md`). | Hecho (`06`, `08`, `09`) |
| **Riesgos** | - **R-01:** Excepciones JS no capturadas en Safari 17 (`Promise rejected`).<br>- **R-02:** Indisponibilidad / Latencia > 60 s del proveedor biométrico.<br>- **R-03:** Cuello de botella en los 3 días hábiles obligatorios de escaneo seguro. | Hecho (`08`, `13`, `14`) |
| **Supuestos Técnicos (A validar en Sem 1)** | - **S-01:** Módulo construido desacoplado en PortalX 7.4 e integrado al portal 7.0.<br>- **S-02:** DTO Canónico interno definido en Semana 1 para desacoplar desarrollo.<br>- **S-03:** OTP de contingencia con expiración de 120 segundos (2 min).<br>- **S-04:** Umbral de SLA biométrico > 15s como disparador de alerta temprana.<br>- **S-05:** Cifrado de datos sensibles en reposo mediante AES-256 (Supuesto LT). | Supuesto LT |
| **Estimación Alto Nivel** | **4 a 5 semanas** (25 días hábiles + 20% Buffer de Riesgo) con 6 perfiles (Justificado en E4 con 37 SP / 1.100h-persona de capacidad). | Supuesto LT |
| **Preguntas Abiertas** | - **P-01:** Volumen transaccional diario/pico esperado (`01`).<br>- **P-02:** Contrato OpenAPI definitivo del proveedor biométrico (`01`, `06`).<br>- **P-03:** Reglas de atención presencial para validaciones fallidas (`01`). | Hecho (`01`, `06`) |

---

## 2. Requisitos No Funcionales (NFRs) Formales de la Solución

| Categoría NFR | Especificación / Métrica Objetivo | Fuente / Justificación Técnica |
|---|---|---|
| **Disponibilidad (Availability)** | SLA objetivo de **99.9%** para el micro-frontend y las APIs en horario hábil. | Garantizar autogestión continua en el Portal Digital (`02`). |
| **Tiempo de Respuesta (Latencia)** | Flujo total **< 3 minutos**; Validación de identidad **< 60 segundos**. | **Restricción obligatoria** del doc `14_Restricciones_KPIs.md`. |
| **Concurrencia y Sizing** | Capacidad objetivo de **50 transacciones concurrentes por segundo (TPS)**. | Supuesto de carga pico para autogestión en horas laborales. |
| **Recuperabilidad (RTO / RPO)** | **RTO < 1 hora** (Tiempo de recuperación); **RPO = 0** (Cero pérdida de datos). | Garantizado por transaccionalidad ACID en BD Corporativa SQL. |
| **Privacidad de Datos (PII) & Ciberseguridad** | Cifrado **TLS 1.2 o superior** (`08`) + AES-256 en reposo (Supuesto LT). **Cero almacenamiento de fotos/biometría**. | **Restricción obligatoria** del doc `08_Ciberseguridad.md`. |
| **Retención de Auditoría** | Conservación de logs de trazabilidad transaccional por **5 años**. | Cumplimiento regulatorio de auditoría corporativa. |

---

## 3. Contrato Preliminar DTO y Modelo Canónico (Anti-Corruption Layer - ACL)

Para mitigar el vacío documental respecto al contrato OpenAPI de validación facial (`01` y `06_Catalogo_APIs.md`), el Líder Técnico define un **Modelo DTO Canónico Interno** (Patrón Anti-Corruption Layer - ACL). 

El backend (`Identity Orchestration Service`) y el frontend (`PortalX 7.4`) desarrollarán y probarán contra este DTO mediante Mocks. Cuando el proveedor entregue su Swagger real, **IntegrationHub Cloud realizará la transformación de campos sin alterar el código interno**.

### Especificación JSON Schema del DTO Canónico (`IdentityValidationResponseDTO`):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "IdentityValidationResponseDTO",
  "type": "object",
  "properties": {
    "transactionId": {
      "type": "string",
      "format": "uuid",
      "description": "Identificador único de transacción para auditoría (doc 08)."
    },
    "correlationId": {
      "type": "string",
      "description": "Correlation ID para trazabilidad en logs estructurados (doc 11)."
    },
    "validationStatus": {
      "type": "string",
      "enum": ["SUCCESS", "FAILED", "PENDING_RETRY", "EXCEEDED_ATTEMPTS"],
      "description": "Estado estandarizado de la respuesta de validación."
    },
    "confidenceScore": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 1.0,
      "description": "Puntaje de coincidencia devuelto por la validación."
    },
    "providerMetadata": {
      "type": "object",
      "properties": {
        "providerName": { "type": "string" },
        "executionTimestamp": { "type": "string", "format": "date-time" }
      },
      "required": ["providerName", "executionTimestamp"]
    }
  },
  "required": ["transactionId", "correlationId", "validationStatus", "confidenceScore", "providerMetadata"]
}
```

---

## 4. Matriz de Escalación de Riesgos a PreQBR / QBR

El Líder Técnico establece los criterios de escalamiento formal a los comités de gobierno estratégicos (PreQBR / QBR):

| ID Riesgo | Descripción del Riesgo | Criterio / Umbral de Escalamiento a QBR (Supuesto LT) | Impacto Estratégico | Propuesta de Decisión para el QBR |
|---|---|---|---|---|
| **R-QBR-01** | **Indisponibilidad del Proveedor Biométrico SaaS:** Tiempos de respuesta del SaaS superiores a 15 s o disponibilidad < 99.5%. | Si durante las pruebas de integración en Staging el SLA del proveedor excede 15 s (umbral temprano) en el 5% de las peticiones. | Racional: Se fija 15s como alerta temprana porque la biometría es solo 1 de las 4 etapas del budget total de < 180s (`14`). | Autorizar el uso primario del flujo OTP secundario/Email sin biometría como contingencia operativa. |
| **R-QBR-02** | **Sobrecosto Transaccional por Reintentos:** Consumo excesivo de licencias biométricas por ataques o uso recurrente. | Si la proyección transaccional supera en más de un 20% el presupuesto mensual estimado de licencias SaaS. | Desviación presupuestal en FinOps. | Aprobar la regla estricta de bloqueo al tercer intento fallido por usuario/día. |
| **R-QBR-03** | **Dependencia Tecnológica de PortalX 7.0:** Retrasos en el empaquetamiento del portal legado que bloqueen la salida a producción. | Si el equipo del portal legado no logra certificar el contenedor de PortalX 7.0 al finalizar la Semana 3. | Riesgo de retraso en la fecha de salida a producción. | Autorizar el despliegue del micro-frontend en PortalX 7.4 como aplicación independiente en subdominio dedicado. |

---

## 5. Matriz Detallada de Riesgos e Impactos

| ID | Riesgo Identificado | Probabilidad | Impacto | Estrategia de Mitigación / Control |
|---|---|---|---|---|
| **R-01** | **Excepción JS en Safari 17 (`Promise rejected`):** Incompatibilidad en WebKit al procesar la respuesta API (`INC-001`). | Alta | Alto | Bloque `try/catch` defensivo en JS, polyfills y **automatización WebKit en CI/CD**. |
| **R-02** | **Indisponibilidad o Latencia en Proveedor Biométrico:** Respuesta > 60 s que viole el KPI del negocio (`14`). | Media | Alto | Timeout de 15 s y fallback automático a preguntas de seguridad + OTP secundario (expiración 120s). |
| **R-03** | **Cuello de Botella en Escaneo de Ciberseguridad:** Retraso por no contemplar los 3 días hábiles obligatorios (`08`). | Media | Alto | Code Freeze al inicio de la Semana 4 y reserva de ventana de Ciberseguridad en el cronograma. |
