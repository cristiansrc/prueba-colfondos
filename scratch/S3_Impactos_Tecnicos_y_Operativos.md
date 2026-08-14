# Documento de Trabajo: S3 - Análisis de Impactos Técnicos y Operativos
**Paso 3 del Paso a Paso Sugerido LT (Sección 5)**
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad

---

## 🛠️ 1. IMPACTOS TÉCNICOS POR CAPA Y COMPONENTE

El análisis de impactos técnicos evalúa los cambios requeridos en código, arquitectura, infraestructura y ciberseguridad para soportar la solución de forma resiliente.

### A. Capa de Presentación (Frontend - Portal Digital)
* **Impacto:** Adopción de **PortalX 7.4** como micro-frontend / módulo desacoplado (según roadmap `03_Roadmap_PortalX.md`).
* **Acciones Técnicas:**
  - Desarrollar la interfaz de actualización de datos de contacto de forma modular, independiente de los scripts JS legados de PortalX 7.0 (`02_Arquitectura_Portal_Actual.md`).
  - **Manejo Defensivo de Promesas JS (Prevención Incidente Safari INC-001):** Envolver todas las llamadas asíncronas HTTP/Fetch en bloques `try/catch` o `.catch()` explícitos y aplicar Polyfills para evitar que respuestas exitosas con payloads complejos generen `Promise rejected - Unhandled Javascript exception` en WebKit/Safari 17.

### B. Capa de Integración (IntegrationHub Cloud / OnPrem)
* **Impacto:** Modelo de integración híbrido expuesto hacia el canal digital (`04` y `05_Roadmap_IntegrationHub_Cloud.md`).
* **Acciones Técnicas:**
  - **IntegrationHub Cloud:** Exposición del API Gateway para el portal digital y conectividad con el proveedor SaaS de biometría facial.
  - **IntegrationHub OnPrem:** Conexión mediante mTLS seguro hacia las APIs internas (`Customer Data API` y `Identity Capability API`).
  - **Resiliencia:** Configurar politicas de Timeout (< 60 segundos según `14_Restricciones_KPIs.md`) y retries gobernados en la `Messaging API` para prevenir bloqueos por indisponibilidad de operadores SMS/Email (`06_Catalogo_APIs.md`).

### C. Capa de Microservicios Java (Backend Core)
* **Impacto:** Modificación y orquestación de servicios en la suite de backend (`07_Microservicios_Java.md`).
* **Acciones Técnicas:**
  - `Identity Orchestration Service`: Administrar la máquina de estados del flujo de validación (biometría -> OTP fallback -> resultado).
  - `Customer Data Service`: Ejecutar la actualización efectiva del correo y celular en la base de datos a través de interfaces gobernadas.
  - `Messaging Service`: Enviar notificaciones transaccionales de confirmación al usuario al completar la actualización.
  - **Estándares de Observabilidad:** Inyección obligatoria de `Correlation ID` (Trace ID) y logs estructurados JSON en cada microservicio (`11_Observabilidad.md`).

### D. Ciberseguridad e Infraestructura
* **Impacto:** Cumplimiento normativo y controles obligatorios de seguridad (`08_Ciberseguridad.md`).
* **Acciones Técnicas:**
  - **Restricción de Biometría:** Garantizar que ni fotos, videos ni imágenes faciales ingresen o se almacenen en los servidores de la empresa. Únicamente se persiste: `transaction_id`, `status_code`, `provider_name` y `timestamp`.
  - **Cifrado:** Aplicar TLS 1.2+ en tránsito y cifrado AES-256 para los datos de contacto almacenados.
  - **Escaneo Seguro (SAST/DAST):** Agendar y reservar **3 días hábiles obligatorios** para el escaneo de código seguro previo al envío al CAB.

### E. QA y Automatización
* **Impacto:** Ampliación de la cobertura de pruebas funcionales y de regresión (`09_QA.md`).
* **Acciones Técnicas:**
  - Matriz de pruebas cross-browser priorizando **Safari (macOS/iOS)**, Chrome y Edge.
  - Pruebas negativas: Simulación de tiempos de espera (timeouts), códigos OTP expirados y degradación del proveedor biométrico.

---

## ⚙️ 2. IMPACTOS OPERATIVOS Y DE GOBIERNO

El análisis de impactos operativos evalúa las afectaciones a los procesos de TI, comités, mesas de ayuda y canales de atención al afiliado.

### A. Mesa de Servicio / HelpDesk (Soporte Nivel 1 y 2)
* **Impacto:** Atención de consultas y casos de borde donde la validación digital falle.
* **Acciones Operativas:**
  - **Transferencia a Operaciones (Runbook):** Entregar matriz de códigos de error HTTP/negocio para que el HelpDesk identifique si la falla es de red, OTP expirado o bloqueo por intentos fallidos.
  - **Período de Hipercuidado (Hypercare):** Disponer de un equipo de ingeniería de soporte durante las primeras 48 horas post-salida a producción.

### B. Gestión de Cambios y Despliegues (TI Operativa)
* **Impacto:** Alineación con el procedimiento oficial de la empresa (`12_Cambios_Despliegues.md`).
* **Acciones Operativas:**
  - **Presentación en CAB:** Solicitud de cambio agendada obligatoriamente para los **martes a las 11:00 AM**, presentando el acta de QA, informe de Ciberseguridad (sin vulnerabilidades altas) y plan de Rollback.
  - **Ventana de Despliegue:** Ejecución del pase a producción programado para **después de las 9:00 PM**.
  - **Checklist de Variables de Ambiente:** Auditoría previa de archivos de configuración para evitar caídas o rollbacks por falta de variables (prevención `INC-004`).

### C. Operación de Canales de Atención (Contact Center y Sucursales)
* **Impacto:** Descongestión de canales presenciales y actualización del flujo de atención.
* **Acciones Operativas:**
  - Reducción esperada en el volumen de llamadas de actualización de datos en el Contact Center.
  - Definición del protocolo de derivación presencial: Si un usuario supera 3 intentos fallidos de validación de identidad digital, el sistema emite una cita prioritaria o indicación clara para acudir a sucursal presencial de forma segura.

---

## 📊 3. MATRIZ RESUMEN DE IMPACTOS TÉCNICOS Y OPERATIVOS

| Componente / Área | Tipo de Impacto | Criticidad | Acción / Control Clave |
|---|---|---|---|
| **PortalX 7.4 (Frontend)** | Técnico | **Alta** | Decoupled micro-frontend, `try/catch` defensivo en JS para Safari 17. |
| **IntegrationHub Cloud** | Técnico | **Media** | Exposición de APIs REST, orquestación SaaS y mTLS con OnPrem. |
| **Microservicios Java** | Técnico | **Media** | Correlation ID, machine de estados de identidad e idempotencia. |
| **Ciberseguridad** | Técnico / Gobierno | **Alta** | Bloqueo de fotos/biometría en BD y 3 días de escaneo SAST/DAST. |
| **QA / Testing** | Técnico | **Alta** | Pruebas cross-browser (Safari iOS/macOS) y casos de indisponibilidad. |
| **Mesa de Servicio** | Operativo | **Media** | Runbook de soporte, matriz de errores y Hypercare de 48 horas. |
| **CAB / Despliegues** | Operativo | **Alta** | Presentación martes 11:00 AM, despliegue pos 9:00 PM, checklist de config. |
