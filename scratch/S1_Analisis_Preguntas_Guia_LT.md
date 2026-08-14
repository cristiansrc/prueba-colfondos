# Documento de Trabajo Temporal: Análisis Preguntas Guía LT
*Este archivo es una mesa de trabajo borrador entre la IA y el Líder Técnico (Usuario) para consolidar las respuestas antes de actualizar los entregables finales E1-E6.*

---

## 📌 Contexto Extraído del Mini-RAG (15 Documentos)

- **Caso de Negocio:** Actualización digital de datos de contacto (correo y celular) cuando los actuales están desactualizados y no permiten recibir el código de verificación (OTP).
- **Fechas y Vigencias:**
  - `01_Iniciativa_Negocio.md` (2026-06-15) - Mención explícita de información pendiente.
  - `02_Arquitectura_Portal_Actual.md` (2025-11-10) - PortalX 7.0 (Actual).
  - `03_Roadmap_PortalX.md` (2026-05-30) - PortalX 7.4 (Objetivo).
  - `04_Integracion_Actual_IntegrationHub.md` (2025-12-02) - OnPrem (Actual).
  - `05_Roadmap_IntegrationHub_Cloud.md` (2026-04-20) - Cloud (Objetivo).
  - `08_Ciberseguridad.md` (2026-03-12) - Prohibido guardar fotos/biometría en el canal; escaneo 3 días hábiles.
  - `12_Cambios_Despliegues.md` (2026-04-01) - CAB los martes a las 11:00 AM; Ventana pos 9:00 PM.
  - `13_Incidentes_Historicos.md` (2026-01-30) - INC-001 Safari: error JS en WebKit con API HTTP 200 OK.
  - `14_Restricciones_KPIs.md` (2026-06-20) - Flujo total < 3 min; Validación identidad < 60 seg.

---

## ❓ Preguntas Guía LT (Sección 6) - Respuestas Consolidadas

### Pregunta 1: ¿Cuál es el problema de negocio y qué valor busca la iniciativa?
* **Problema:** Los afiliados quedan bloqueados en sus trámites digitales porque su correo/celular registrado está desactualizado, lo que les impide recibir el código de verificación (OTP/2FA). Esto obliga al usuario a ir a oficinas presenciales o llamar al Contact Center.
* **Valor para el Negocio:**
  - **Eficiencia Operativa:** Reducción del tráfico en sucursales y Contact Center (disminución de costos por atención).
  - **Conversión Digital:** Incremento de la tasa de finalización de procesos digitales en el Portal.
  - **Seguridad y Confianza:** Actualización de datos de contacto bajo una validación de identidad estricta, previniendo suplantación de identidad.

---

### Pregunta 2: ¿Qué información falta para pasar de L0 a L1?
* **Información Faltante Identificada en el Mini-RAG:**
  1. **Volumen Transaccional Estimado** (doc `01_Iniciativa_Negocio.md`): Necesario para sizing de infraestructura, throughput en IntegrationHub y licenciamiento.
  2. **Contrato / Proveedor Definitivo de Validación Facial** (docs `01` y `06`): No se encuentra documentado el contrato OpenAPI/Swagger ni los tiempos de respuesta del proveedor biométrico.
  3. **Reglas de Reintentos y Tiempos de Entrega de SMS/Email** (doc `06_Catalogo_APIs.md`): La API Messaging no tiene SLA garantizado ni política de retries ante caídas de proveedores telefónicos.
  4. **Compatibilidad / Empaquetamiento de PortalX 7.0 vs 7.4** (docs `02` y `03`): Decidir si se construye desacoplado en PortalX 7.4 o si se extiende el módulo legado de PortalX 7.0.

---

### Pregunta 3: ¿Qué componentes o capacidades usaría y por qué?
* **Frontend:** **PortalX 7.4** (como micro-frontend / módulo desacoplado) para seguir el roadmap corporativo (doc 03) y mitigar incompatibilidades de bibliotecas JS antiguas de PortalX 7.0.
* **Capa de Integración:** **IntegrationHub Cloud** para la exposición de endpoints del portal y orquestación con proveedores SaaS (biometría), conectando vía mTLS con **IntegrationHub OnPrem** para los sistemas core legados (doc 04 y 05).
* **Backend Microservicios Java:**
  - `Identity Orchestration Service` (doc 07): Para orquestar la verificación de identidad.
  - `Customer Data Service` (doc 07): Para la actualización de los datos de contacto gobernados.
  - `Messaging Service` (doc 07): Para el envío de notificaciones de confirmación OTP/Email.
* **Persistencia / Ciberseguridad:** Base de Datos Corporativa para guardar datos de contacto actualizados y logs de trazabilidad (ID transacción, timestamp, resultado). **NUNCA almacenar biometría/imágenes** (cumpliendo doc 08).

---

### Pregunta 4: ¿Qué riesgos llevaría a PreQBR/QBR?
1. **Riesgo de Dependencia Externa (Biometría / Proveedor SaaS):** Indisponibilidad o latencia alta (> 60 segundos) del proveedor de validación de identidad que rompa el KPI del negocio (doc 14).
2. **Riesgo de Incompatibilidad WebKit / Safari (Incidente Histórico INC-001):** Fallos no detectados en navegadores Safari que generen `Promise rejection` no capturados mientras el backend retorna HTTP 200.
3. **Riesgo de Cuello de Botella en Ciberseguridad:** Los 3 días hábiles obligatorios de escaneo de código seguro (doc 08) pueden retrasar el pase a producción si se dejan para el final del sprint.
4. **Deuda Técnica de PortalX 7.0:** Riesgo de regresión en otros módulos del portal si no se empaqueta de forma desacoplada.

---

### Pregunta 5: ¿Qué validaciones pediría a Arquitectura, Ciber, QA y DevOps?
* **Arquitectura:** Validación del patrón de desacoplamiento PortalX 7.4 y la orquestación IntegrationHub Cloud <-> OnPrem.
* **Ciberseguridad:**
  - Evaluación del flujo de datos personales/sensibles.
  - Agendamiento con 3 días de anticipación del escaneo SAST/DAST.
  - Validación de no almacenamiento de datos biométricos en servidores locales (doc 08).
* **QA:** Pruebas funcionales, negativas y matiz de compatibilidad cross-browser (Chrome, Edge y **especialmente Safari** en iOS/macOS) según el lineamiento QA (doc 09).
* **DevOps:** Automatización de pipelines CI/CD, configuración de Correlation ID / trazabilidad (doc 11) y definición de variables de ambiente sin datos hardcodeados (evitando fallo INC-004).

---

### Pregunta 6: ¿Qué decisión tomaría ante el incidente Safari previo a producción?
* **Decisión:** **NO-GO (Pausar el pase a producción)** para la ventana actual.
* **Justificación:** Afecta al 15% de los usuarios. En un flujo crítico de actualización de datos y seguridad, no es aceptable dejar un 15% de usuarios bloqueados con excepciones JS no capturadas.
* **Acción Inmediata:**
  1. Aplicar manejo defensivo de Promesas (`try/catch` o `.catch()`) y polyfill en PortalX 7.4.
  2. Solicitar re-prueba focalizada a QA en ambiente Staging sobre versiones Safari 17.
  3. Presentar la solución corregida en el siguiente CAB (Martes 11:00 AM) para la siguiente ventana autorizada (pos 9:00 PM).

---

### Pregunta 7: ¿Cómo registraría uso de IA y costos asociados por HU? (Detalle de Human-in-the-Loop)

#### A. Campos del Registro de IA (Alineado con doc 15)
Se debe diligenciar una bitácora estructurada por cada Historia de Usuario (HU) con los siguientes campos:
1. **Identificador:** HU / Iniciativa / Bug.
2. **Herramienta:** Asistente IA de Desarrollo Corporativo / IDE AI.
3. **Prompt Utilizado:** Instrucción técnica contextualizada enviada a la IA.
4. **Respuesta de la IA:** Snippet, plantilla de arquitectura o test case generado.
5. **Ajustes Realizados por el Humano (LT/Dev):** Modificaciones necesarias hechas por el profesional.
6. **Decisión Tomada:** Aceptado, Rechazado o Modificado Parcialmente.
7. **Consumo:** Tokens / Créditos utilizados.
8. **Métricas de ROI:** Tiempo estimado de desarrollo tradicional sin IA vs Tiempo real con IA.

#### B. Concepto de **Human-in-the-Loop (HITL)** en el Gobierno de IA
El principio **Human-in-the-Loop (Humano en el Bucle)** establece que **la Inteligencia Artificial actúa exclusivamente como un co-piloto o acelerador**, pero el **Líder Técnico y los ingenieros humanos conservan la autoría, responsabilidad y supervisión final** de todo el ciclo de vida del software.

##### ¿Cómo se aplica HITL en la práctica para el LT?
* **Validación Arquitectónica:** Ningún diseño o patrón generado por la IA es adoptado a ciegas. El LT valida que cumpla con los roadmaps de PortalX 7.4 y IntegrationHub Cloud.
* **Revisión de Código y Seguridad (Code Review):** El LT/Dev auditación que el código sugerido por la IA no introduzca vulnerabilidades (OWASP Top 10), no viole las normas de Ciberseguridad (ej. asegurarse de que no intente guardar biometría/fotos localmente) y aplique manejo adecuado de excepciones (evitando errores silenciosos de Promesas en Safari).
* **Supervisión de Prompts y Contexto:** El humano define los límites del contexto corporativo, previniendo fuga de datos sensibles hacia modelos externos.
* **Responsabilidad Final:** Ante el negocio, comités y operación, la decisión técnica es 100% asumida por el Líder Técnico, fundamentada en evidencia empírica y pruebas.
