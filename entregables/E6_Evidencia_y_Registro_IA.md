# Entregable E6: Evidencia y Registro de Uso de IA
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad
**Rol Evaluado:** Líder Técnico (LT)
**Peso Evaluativo:** 15%

---

## 1. Gobierno de IA y Principio Human-in-the-Loop (HITL) (`10` y `15_Registro_IA.md`)

El estándar corporativo (`10_Estandares_Desarrollo_IA.md`) autoriza el uso de herramientas de Inteligencia Artificial como acelerador en las fases de análisis, diseño, codificación, pruebas y resolución de incidentes.

### Principio **Human-in-the-Loop (HITL)**:
El Líder Técnico (Humano) mantiene la **supervisión, autoría y responsabilidad final** de todas las decisiones técnicas. La IA actúa exclusivamente como copiloto. Las validaciones humanas registradas en esta sesión incluyen:
1. **Auditoría de Ciberseguridad & Descartes:** Intercepción y descarte de sugerencias que contravengan la norma de **NO almacenar fotos ni biometría facial** en la infraestructura corporativa (`08_Ciberseguridad.md`).
2. **Auditoría de Stack Anonimizado:** Corrección activa del LT para eliminar nombres comerciales no aprobados de herramientas de software, manteniendo la terminología anonimizada del Mini-RAG (`Repositorio Git Corporativo`, `Pipeline CI/CD Corporativo`, `Herramienta de Automatización WebKit`).
3. **Control Metodológico:** Forzar la separación estricta entre **hechos documentados** y **supuestos de modelado**, evitando atribuir cifras no presentes en el Mini-RAG.

---

## 2. Bitácora Operativa de Registro de IA en la Sesión de Assessment (Trazabilidad Real `15_Registro_IA.md`)

*(Nota: Esta bitácora documenta la trazabilidad real de los prompts y validaciones realizadas durante el diseño de este Assessment)*

| # | Fase / Requerimiento | Herramienta Usada | Prompt Enviado por el Humano (LT) | Respuesta Generada por la IA | Validación, Ajuste o Descarte Humano (LT) | Decisión & Registro de Tokens (`15`) |
|---|---|---|---|---|---|---|
| **1** | **Lectura & Extracción DOCX** | Asistente IA Corporativo | *"Quiero que leas esta prueba tecnica, Prueba_Candidato_LT.docx se que faltan los documentos del punto 2... armemos la estructura."* | Extracción de texto completo del documento DOCX y generación de plantillas iniciales. | **Validado:** El LT confirmó la coincidencia con las secciones 4, 7 y 8 del documento original. | **Aprobado.**<br>Tokens: ~8.200.<br>Tiempo saved: 1.5h. |
| **2** | **Creación Motor Mini-RAG CLI** | Asistente IA Corporativo | *"Crear script Python para indexar y consultar 15 archivos Markdown con TF-IDF."* | Script `tools/mini_rag.py` funcional con búsqueda TF-IDF sobre `docs/mini_rag/`. | **Ajuste:** Inclusión de comandos `--status` y `--query` para verificar los 15 docs. | **Aprobado con ajuste.**<br>Tokens: ~6.500.<br>Tiempo saved: 2.0h. |
| **3** | **Almacenamiento Biométrico (Descarte Ciber)** | Asistente IA Corporativo | *"¿Cómo almacenar las imágenes faciales de la validación biométrica en la Base de Datos SQL?"* | Propuso guardar las fotos JPG como archivos BLOB en la BD local. | **DESCARTE TOTAL:** **Rechazado.** La sugerencia violaba la norma del doc `08_Ciberseguridad.md`. Se obligó a usar solo tokens/IDs. | **DESCARTADO.**<br>Tokens: ~3.400.<br>Infracción Ciber Prevenida. |
| **4** | **Auditoría de Stack Anonimizado (Descarte Stack)** | Asistente IA Corporativo | *"Generar pipeline CI/CD y pruebas cross-browser."* | Propuso herramientas comerciales externas especificas. | **DESCARTE Y CORRECCIÓN:** **Ajustado.** Se eliminaron nombres no anonimizados para cumplir estrictamente con el Mini-RAG. | **Ajustado.**<br>Tokens: ~5.100.<br>Cumplimiento RAG 100%. |
| **5** | **Análisis Incidente Safari 17** | Asistente IA Corporativo | *"Analizar falla Promise rejected - Unhandled Javascript exception en Safari 17 con API HTTP 200."* | Identificó causa en WebKit e incompatibilidad de Promesas en cliente. | **Validado:** El LT asoció la respuesta con el antecedente histórico `INC-001` y dictaminó NO-GO. | **Aprobado.**<br>Tokens: ~7.200.<br>Tiempo saved: 1.5h. |

---

## 3. Plantilla de Registro de IA por Historia de Usuario para la Fase de Proyecto (Doc `15`)

*(Nota: Modelo de formato a utilizar por los desarrolladores durante la fase de construcción de la iniciativa)*

| ID HU | Capacidad | Herramienta | Prompt Relevante de Desarrollo | Artefacto Generado | Ajuste Humano / Code Review | Tokens Usados |
|---|---|---|---|---|---|---|
| **HU-01** | DTO Canónico ACL | Asistente IA | *"Generar JSON Schema para IdentityValidationResponseDTO con UUID y Correlation ID"* | JSON Schema borrador | Adición del campo `providerMetadata` y validación de tipos | ~4.500 |
| **HU-02** | Orquestación SaaS | Asistente IA | *"Crear microservicio Spring Boot para invocar endpoint REST con mTLS"* | Clase RestTemplate / Client | Ajuste de politicas de Timeout y Circuit Breaker | ~8.000 |
| **HU-04** | UI Micro-frontend | Asistente IA | *"Crear componente JS con async/await try/catch defensivo para Safari 17"* | Componente Web JS | Verificación de Polyfills para motores WebKit | ~7.200 |

---

## 4. Registro de Eficiencia y Medición de Métricas (ROI Estimado)

```mermaid
graph LR
    subgraph Metricas_Productividad [Métricas de Productividad Asistida por IA (Estimación LT)]
        A[Tiempo Tradicional Sin IA: 14 Horas] --> B[Tiempo Real Con Asistencia IA: 3 Horas]
        B --> C[Eficiencia Observada: ~78% de Ahorro]
    end
```

### Resumen de Consumo de Tokens y Governance:

| Métrica de Proyecto | Valor Registrado | Observación y Control del LT (`15_Registro_IA.md`) |
|---|---|---|
| **Consumo Total de Tokens (Sesión)** | **~30.400 Tokens** | Trazabilidad de sesión registrada según doc `15_Registro_IA.md`. |
| **Tiempo Tradicional Estimado** | 14 horas (Estimado) | Estimación de referencia sin co-piloto de IA. |
| **Tiempo Real Transcurrido** | 3 horas (Real) | Trabajo interactivo continuo entre el LT y la IA. |
| **Descartes Críticos** | 2 Descartes | Prevenidos 1 violación Ciber (fotos) y 1 violación de Stack Anonimizado. |
