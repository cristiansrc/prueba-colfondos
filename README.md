# Assessment Técnico - Líder Técnico (LT)
**Caso de Negocio:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad.

---

## 🟢 Estado del Proyecto: 100% Completo — Preparado para Sustentación

Todos los requerimientos de la prueba técnica de Líder Técnico han sido desarrollados, auditados e indexados:
- **Mini-RAG Corporativo:** 15/15 Documentos Markdown cargados e indexados en [`docs/mini_rag/`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/docs/mini_rag).
- **Motor CLI Mini-RAG:** Script funcional en [`tools/mini_rag.py`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/tools/mini_rag.py).
- **Entregables Obligatorios:** 7/7 Documentos completados en [`entregables/`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables).

---

## 📁 Estructura del Repositorio

```text
.
├── README.md                              # Guía del proyecto, estado final y checklist
├── docs/
│   └── mini_rag/                          # Repositorio oficial de 15 documentos corporativos (.md)
│       ├── 01_Iniciativa_Negocio.md
│       ├── 02_Arquitectura_Portal_Actual.md
│       ├── 03_Roadmap_PortalX.md
│       ├── 04_Integracion_Actual_IntegrationHub.md
│       ├── 05_Roadmap_IntegrationHub_Cloud.md
│       ├── 06_Catalogo_APIs.md
│       ├── 07_Microservicios_Java.md
│       ├── 08_Ciberseguridad.md
│       ├── 09_QA.md
│       ├── 10_Estandares_Desarrollo_IA.md
│       ├── 11_Observabilidad.md
│       ├── 12_Cambios_Despliegues.md
│       ├── 13_Incidentes_Historicos.md
│       ├── 14_Restricciones_KPIs.md
│       └── 15_Registro_IA.md
├── entregables/                           # Documentos de entregables obligatorios (E1 a E6 + Sustentación)
│   ├── E1_Analisis_Ejecutivo.md           # Problema, mapa interesados, KPIs, sensibilidad y gaps
│   ├── E2_Definicion_L0.md                # Matriz L0, NFRs, DTO Canónico (ACL), matriz QBR y riesgos
│   ├── E3_Arquitectura_Propuesta.md       # Arquitectura C4 Mermaid, Secuencia, PII/ER, stack y CI/CD WebKit
│   ├── E4_Plan_L1.md                      # Plan L1 5 semanas, Plantilla Sec 8, justificación capacidad/SP y RACI
│   ├── E5_Gobierno_y_Operacion.md         # Gobierno CAB, Data Rollback Plan, protocolo Hand-off TAP y OTP 120s
│   ├── E6_Evidencia_y_Registro_IA.md      # Trazabilidad real de prompts, descartes y gobierno HITL
│   └── Sustentacion_Incidente_Safari.md   # Análisis de decisión ejecutiva NO-GO del Incidente Safari 17
└── tools/
    └── mini_rag.py                        # Script CLI de búsqueda e indexación TF-IDF
```

---

## 📋 Lista de Entregables Obligatorios

| # | Entregable | Peso | Estado | Archivo |
|---|---|---|---|---|
| **E1** | **Análisis Ejecutivo** | 15% | **Completado** | [`entregables/E1_Analisis_Ejecutivo.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/E1_Analisis_Ejecutivo.md) |
| **E2** | **Definición L0** | 20% | **Completado** | [`entregables/E2_Definicion_L0.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/E2_Definicion_L0.md) |
| **E3** | **Arquitectura Propuesta** | 20% | **Completado** | [`entregables/E3_Arquitectura_Propuesta.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/E3_Arquitectura_Propuesta.md) |
| **E4** | **Plan L1** | 20% | **Completado** | [`entregables/E4_Plan_L1.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/E4_Plan_L1.md) |
| **E5** | **Gobierno y Operación** | 10% | **Completado** | [`entregables/E5_Gobierno_y_Operacion.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/E5_Gobierno_y_Operacion.md) |
| **E6** | **Evidencia y Registro de IA** | 15% | **Completado** | [`entregables/E6_Evidencia_y_Registro_IA.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/E6_Evidencia_y_Registro_IA.md) |
| **DOC** | **Incidente Safari 17** | Base | **Completado** | [`entregables/Sustentacion_Incidente_Safari.md`](file:///home/cristiansrc/Documentos/Proyectos/prueba-lider-tecnico/entregables/Sustentacion_Incidente_Safari.md) |

---

## 🚀 Uso del Motor Mini-RAG CLI

Para realizar búsquedas sobre la base de conocimiento de 15 documentos:
```bash
# Consultar estado de los documentos
python3 tools/mini_rag.py --status

# Realizar una búsqueda por palabras clave
python3 tools/mini_rag.py --query "ciberseguridad"
```
