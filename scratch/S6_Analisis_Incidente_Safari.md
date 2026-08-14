# Documento de Trabajo: S6 - Análisis de Incidente Safari 17 desde Rol LT
**Paso 6 del Paso a Paso Sugerido LT (Sección 5 & Sección 9)**
**Escenario de Crisis:** 1 hora antes de salir a producción, QA reporta en Safari 17: La API de validación retorna HTTP 200 OK, pero el navegador arroja `Promise rejected - Unhandled Javascript exception`. Chrome y Edge funcionan correctamente. Impacto estimado: **15% de los usuarios**.

---

## 🚫 1. DECISIÓN DEL LÍDER TÉCNICO (LT)

### DECISIÓN DEFINITIVA: **NO-GO (PAUSA INMEDIATA DEL PASO A PRODUCCIÓN)**

#### Justificación Técnica y de Negocio:
1. **Riesgo de Experiencia y Operación (15% de Usuarios Afectados):** Un 15% de afiliados que usen dispositivos Apple (iOS/macOS con Safari 17) quedarán con el flujo congelado tras hacer clic en "Validar", a pesar de que el backend procese la transacción con éxito (HTTP 200). Esto generará confusión, reintentos duplicados y un pico inasumible de llamadas al Contact Center y reclamos en sucursales.
2. **Integridad del Flujo de Seguridad:** Al tratarse de un flujo de actualización de datos sensibles (correo y celular) que altera la recepción de códigos de verificación futuros, no es aceptable desplegar con errores de cliente no capturados en el navegador.
3. **Violación de Criterios de Certificación QA:** El lineamiento corporativo (`09_QA.md`) exige compatibilidad certificada en Chrome, Edge y Safari sin excepciones críticas abiertas.

---

## 🔍 2. EVIDENCIA REQUERIDA PARA EL DIAGNÓSTICO

Para confirmar la causa raíz y validar el comportamiento, el LT exige recolectar de inmediato las siguientes evidencias:

1. **Console Logs & Stack Trace del Navegador Safari 17:**
   - Captura exacta del error en la Web Inspector Console de Safari indicando la línea de código donde ocurre la promesa no capturada (`Unhandled Promise Rejection`).
2. **Payload HTTP y Headers de Respuesta de la API (Network Tab):**
   - Confirmar si la API retorna HTTP 200 pero el payload JSON contiene un tipo de dato, encoding o header no parseable por el deserializador JS en WebKit.
3. **Matriz de Dispositivos y Versiones Evaluadas:**
   - Confirmar si la falla se presenta de forma generalizada en Safari 17 (macOS y iOS 17) o en sub-versiones específicas (17.0 vs 17.4).
4. **Histórico de Cambios en la Liberación (Diff de Git):**
   - Comparar el código del módulo Frontend PortalX contra la liberación previa e identificar si se introdujo alguna API de JS moderna (ej. `Object.hasOwn()`, Top-level `await` o sintaxis de destructuring) no transpilada en el bundle.

---

## 🛠️ 3. PLAN DE MITIGACIÓN Y CORRECCIÓN TÉCNICA

```mermaid
flowchart TD
    A[Diagnóstico: Incompatibilidad JS/Promise en WebKit] --> B[Implementar Bloque defensivo Try/Catch Async-Await]
    B --> C[Agregar Polyfill / Ajustar Transpilador Babel/SWC]
    C --> D[Despliegue de Hotfix en Ambiente Staging]
    D --> E[Ejecución de Pruebas Re-focalizadas QA en Safari 17]
    E -->|Certificación Exitosa| F[Reprogramación en Próximo CAB - Martes 11:00 AM]
    E -->|Falla Persistente| G[Mantener Pausa & Análisis de Profundidad]
```

### Acciones Técnicas del Hotfix:
1. **Manejo Defensivo de Promesas en PortalX 7.4 (Frontend):**
   - Envolver la llamada al endpoint de validación en un bloque `async/await` con `try/catch` explícito y `.catch()` en la Promesa para garantizar que, ante cualquier fallo de deserialización en cliente, se muestre una interfaz de error amigable al usuario en lugar de congelar el navegador.
2. **Ajuste de Target en Transpilación / Polyfills:**
   - Verificar la configuración del empaquetador (Webpack/Vite) para asegurar que el target inclúya `safari 17` y aplique los polyfills adecuados para WebKit.
3. **Certificación Focalizada en Staging:**
   - Re-ejecutar la suite de pruebas funcionales en Safari 17 (iOS y macOS) verificando el flujo completo de validación y actualización.

---

## 📢 4. PLAN DE COMUNICACIÓN EJECUTIVA

| Audiencia | Canal | Mensaje Clave | Responsable |
|---|---|---|---|
| **Product Owner (PO) / Negocio** | Reunión de Crisis / Teams | "Se decide pausar el pase a producción debido a una incompatibilidad técnica detectada en Safari 17 que afectaría al 15% de los afiliados. Estamos aplicando el Hotfix y re-certificando para salida en la siguiente ventana autorizada." | Líder Técnico (LT) |
| **Operación TI & Mesa de Servicio** | Canal Oficial de Despliegues (`12_Cambios_Despliegues.md`) | "ATENCIÓN: El pase a producción del cambio INI-2026-001 programado para hoy queda CANCELADO. El ambiente de producción se mantiene en estado estable previo." | Release Manager / LT |
| **Equipo de Desarrollo y QA** | Teams Técnico | "Detener empaquetamiento. Aplicar Hotfix de manejo defensivo de promesas en PortalX 7.4 y re-certificar en Staging a primera hora." | LT / Dev Lead |

---

## 📝 5. CIERRE OPERATIVO Y LECCIONES APRENDIDAS (POST-MORTEM)

### Acciones de Cierre Operativo:
1. **Cancelación del Ticket en Mesa de Servicio:** Registrar en el sistema de gestión el motivo del NO-GO con la evidencia de QA adjunta (`12_Cambios_Despliegues.md`).
2. **Reprogramación en CAB:** Presentar el caso corregido y certified en la sesión del **Comité del siguiente martes 11:00 AM** para despliegue en la ventana pos 9:00 PM.

### Lecciones Aprendidas e Impacto Organizacional:
* **Conexión con Antecedente Histórico INC-001:** El documento `13_Incidentes_Historicos.md` registraba previamente una falla idéntica en Safari (`INC-001`). Esto demuestra la necesidad de incorporar automáticamente pruebas de regresión en Safari dentro del pipeline de CI/CD.
* **Acción Preventiva Permanente:** Incluir como criterio de congelamiento de código (Definition of Done) la matriz de ejecución de pruebas de automatización en browsers WebKit/Safari antes de solicitar la ventana de producción.
