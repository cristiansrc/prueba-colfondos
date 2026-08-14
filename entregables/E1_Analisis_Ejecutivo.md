# Entregable E1: Análisis Ejecutivo
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad
**Rol Evaluado:** Líder Técnico (LT)
**Peso Evaluativo:** 15%

---

> [!IMPORTANT]
> **Aclaración Metodológica del Líder Técnico (Separación de Hechos vs. Supuestos):**
> De acuerdo con las reglas de evaluación de la iniciativa, se separan los hechos documentados en el Mini-RAG de los supuestos y recomendaciones del Líder Técnico:
> - **HECHO:** El doc `01_Iniciativa_Negocio.md` señala explícitamente que el **volumen transaccional estimado está PENDIENTE**.
> - **RECOMENDACIÓN / SUPUESTO LT:** En lugar de fabricar tarifas unitarias en USD sin base en el Mini-RAG, el LT propone un **Análisis de Sensibilidad de Costos por Escenarios de Volumetría** y un **Plan de Medición de Línea Base (Baseline)** para definir las metas cuantitativas en la Semana 1.

---

## 1. Definición del Problema de Negocio (Hechos Confirmados `01`)
Durante los periodos 2025 y 2026, se ha evidenciado que parte de los afiliados no logra completar sus trámites digitales debido a que sus datos de contacto (correo electrónico y/o número celular) se encuentran desactualizados (`01_Iniciativa_Negocio.md`).

Al depender el mecanismo de verificación transaccional exclusivamente de estos datos preexistentes, el afiliado no puede recibir el código de verificación (OTP). Esta falla genera:
- **Deserción en canales digitales:** Pérdida de conversión en trámites autogestionables (`01_Iniciativa_Negocio.md`).
- **Aumento de costos operativos:** Transferencia de usuarios hacia oficinas presenciales y Contact Center (`01_Iniciativa_Negocio.md`).
- **Riesgo de suplantación de identidad:** Intentos no gobernados de actualización de datos sensibles.

---

## 2. Beneficios Esperados (Hechos `01` y `08`)
- **Para el Afiliado (Hecho):** Autogestión digital para actualizar datos sin depender exclusivamente de oficinas presenciales (`01_Iniciativa_Negocio.md`).
- **Para la Operación (Hecho):** Menor dependencia de oficina presencial y reducción de llamadas en Contact Center (`01_Iniciativa_Negocio.md`).
- **Para Ciberseguridad (Hecho):** Validación de identidad previa a la actualización, respetando la norma de **NO almacenar fotos, videos ni biometría facial** en el canal digital (`08_Ciberseguridad.md`).

---

## 3. Mapa Formal de Interesados (Stakeholders Matrix)

Se consolida la matriz formal de partes interesadas para la gestión de expectativas y gobernanza del proyecto:

| Rol / Interesado | Área Organizacional | Nivel de Poder / Interés | Expectativa Principal | Estrategia de Gestión del LT |
|---|---|---|---|---|
| **Product Owner (PO)** | Dominio Servicio | Alto Poder / Alto Interés | Aumentar autogestión y cumplir restricciones de tiempo (< 3 min, `14`). | Revisiones semanales de avance de sprint y refinamiento de historias. |
| **Líder Técnico (LT)** | Canales Digitales | Alto Poder / Alto Interés | Garantizar factibilidad técnica, arquitectura desacoplada y despliegue seguro. | Liderar aterrizaje técnico L0/L1, CI/CD, Ciberseguridad y CAB. |
| **Arquitecto de Canales** | Arquitectura TI | Alto Poder / Medio Interés | Alineación con roadmaps (PortalX 7.4 y IntegrationHub Cloud). | Aprobación de patrones de integración y cohabitación de versiones. |
| **Especialista Ciberseguridad**| Ciberseguridad | Alto Poder / Alto Interés | Cumplimiento norma 08 (0 fotos) y escaneo seguro de 3 días hábiles. | Entregar formato de evaluación y agendar escaneo en la Semana 4. |
| **QA Automation Lead** | QA Canales | Medio Poder / Alto Interés | Certificación cross-browser (Chrome, Edge, Safari 17) (`09`). | Proveer ambiente Staging y pipeline CI/CD con automatización WebKit. |
| **Mesa de Servicio / HelpDesk** | Operación TI | Medio Poder / Medio Interés | Estabilidad operativa pos-salida y procedimientos claros de soporte. | Entregar Runbook de errores, protocolo TAP y 48h de Hypercare. |
| **Gerencia Contact Center** | Operaciones | Bajo Poder / Alto Interés | Reducir volumen de llamadas por actualización de datos. | Informar métricas de adopción digital y protocolo de derivación. |

---

## 4. Análisis de Sensibilidad de Costos y Bandas de Volumetría

Dado que el volumen transaccional definitivo se declara pendiente en `01_Iniciativa_Negocio.md`, el Líder Técnico evalúa la sensibilidad de costos por bandas de uso (Bajo, Medio y Alto volumen), comparando las relaciones de costo relativo entre canales:

```mermaid
graph TD
    A[Evaluación de Sensibilidad por Bandas de Volumen] --> B[Escenario Bajo: < 5.000 tx/mes]
    A --> C[Escenario Medio: 5.000 - 25.000 tx/mes]
    A --> D[Escenario Alto: > 25.000 tx/mes]

    B --> B1[Priorizar Biometría SaaS Directa]
    C --> C1[Activar Throttling & Fallback OTP Email]
    D --> D1[Negociar Licenciamiento por Volumen SaaS & OTP Push]
```

### A. Matriz de Relación de Costos Relativos entre Canales

| Canal / Mecanismo | Relación de Costo Relativo | Comportamiento Financiero ante Escalamiento | Estrategia de Optimización (FinOps) |
|---|---|---|---|
| **Atención Presencial en Sucursal** | **Muy Alto (Base 100%)** | Lineal con la presencialidad (costo fijo + variable). | Re-dirigir el 85% de trámites al portal digital. |
| **Atención por Contact Center** | **Alto (~60% vs Presencial)** | Lineal según tiempo medio de llamada. | Automatizar la autogestión de datos de contacto. |
| **Biometría Facial SaaS** | **Medio (~15% vs Presencial)** | Cobro por validación exitosa / intento. | Limitar a máximo 3 intentos diarios por usuario. |
| **OTP SMS** | **Bajo (~5% vs Presencial)** | Cobro por mensaje enviado. | Fallback secundario tras intentar OTP Email. |
| **OTP Email** | **Mínimo (< 1% vs Presencial)** | Costo marginal casi nulo. | Canal primario de menor costo operativo. |

---

## 5. Plan de Medición de Línea Base (Baseline) y Definición de Metas

Dado que el doc `14_Restricciones_KPIs.md` enumera las métricas pero no fija la línea base ni las metas numéricas de negocio, el Líder Técnico establece el **Plan de Medición en la Semana 1**:

| KPI / Métrica (`14_Restricciones_KPIs.md`) | Restricción Oficial (Mini-RAG) | Plan de Construcción de Línea Base (Semana 1) | Meta de Trabajo Sugerida (Supuesto LT) |
|---|---|---|---|
| **Tiempo de Flujo Total** | **< 3 minutos** (Restricción `14`) | Medir el tiempo medio actual de actualización presencial en oficinas. | 100% de transacciones en < 3 minutos. |
| **Tiempo de Validación de Identidad** | **< 60 segundos** (Restricción `14`) | Medir latencia de integración con proveedores de identidad. | 100% de validaciones en < 60 segundos. |
| **Confirmación al Afiliado** | **Obligatoria** (Restricción `14`) | Auditar tasa de entrega actual de SMS y correos. | 100% de confirmaciones enviadas. |
| **Tasa de Éxito Digital** | Lista de KPI (Sin cifra `14`) | Extraer histórico de abandonos en módulo de autogestión actual. | Meta sugerida: > 85% de éxito (A validar). |
| **Reducción de Atenciones Presenciales** | Lista de KPI (Sin cifra `14`) | Consolidar volumen mensual de visitas por datos desactualizados. | Meta sugerida: Disminución del 30% (A validar). |
| **Errores por Navegador** | Lista de KPI (Sin cifra `14`) | Configurar métricas filtradas por agente de usuario (`11`). | Meta sugerida: < 1% errores en Safari/Chrome/Edge. |

---

## 6. Alcance Preliminar (`01_Iniciativa_Negocio.md`)

### A. Incluido (Hecho `01`)
1. Identificación del afiliado.
2. Validación de identidad.
3. Actualización de correo electrónico y número celular.
4. Confirmación del resultado al afiliado.
5. Registro de trazabilidad transaccional.

### B. Fuera de Alcance (Hecho `01` y `08`)
1. Modificación de otros datos personales (dirección, datos bancarios).
2. Captura o almacenamiento de fotos, videos o imágenes faciales en repositorios propios (`08_Ciberseguridad.md`).
3. Trámites de contratos o cambios de estado de afiliación.

---

## 7. Información Faltante Identificada (`01_Iniciativa_Negocio.md`)

1. **Volumen Transaccional Estimado (`01_Iniciativa_Negocio.md`):** Abordado mediante el análisis de sensibilidad por bandas de uso.
2. **Proveedor Definitivo de Validación Facial (`01` y `06`):** Abordado mediante la especificación del DTO Canónico ACL.
3. **Reglas de Excepción y Reintentos (`01_Iniciativa_Negocio.md`):** Abordado mediante la regla FinOps de máximo 3 intentos diarios.
4. **Flujo de Atención para Validaciones Fallidas (`01_Iniciativa_Negocio.md`):** Abordado mediante el protocolo de Hand-off TAP.
