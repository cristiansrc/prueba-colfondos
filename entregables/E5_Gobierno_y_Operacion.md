# Entregable E5: Gobierno y Operación
**Iniciativa:** INI-2026-001 - Actualización Digital de Datos de Contacto con Validación de Identidad
**Rol Evaluado:** Líder Técnico (LT)
**Peso Evaluativo:** 10%

---

## 1. Esquema de Gobierno de Cambios y Despliegues (`12_Cambios_Despliegues.md`)

```mermaid
flowchart LR
    A[Certificación QA WebKit en CI/CD] --> B[Escaneo Ciberseguridad 3 Días]
    B --> C[Aprobación Comité CAB Martes 11:00 AM]
    C --> D[Ventana Mantenimiento Pos 9:00 PM]
    D --> E[Despliegue CI/CD & Data Rollback Plan]
    E --> F[Hypercare 48h & Handover Mesa Servicio]
```

### A. Comité de Control de Cambios (CAB)
- **Frecuencia y Horario:** Sesiones semanales los **martes a las 11:00 AM** (`12_Cambios_Despliegues.md`).
- **Paquete de Evidencias Obligatorio:**
  1. Acta de Certificación QA con evidencias de automatización cross-browser (Pruebas WebKit + Safari 17).
  2. Dictamen favorable de Ciberseguridad tras **3 días hábiles de escaneo SAST/DAST** (sin vulnerabilidades Altas o Críticas abiertas) (`08_Ciberseguridad.md`).
  3. Plan de Despliegue, Plan de Rollback de Código y **Plan de Reversión de Datos (Data Rollback Plan)** probado en Staging.
  4. Checklist de variables de ambiente verificado para evitar fallos de configuración (`INC-004`).

---

## 2. Estrategia de Reversión de Datos (Data Rollback Plan)

En caso de que se deba ejecutar un Rollback de versión durante la ventana de despliegue (martes pos 9:00 PM), no basta con revertir los binarios; se debe garantizar la consistencia de los datos almacenados durante la ventana.

### Protocolo de Data Rollback en BD Corporativa:
1. **Aislamiento de Transacciones en Vuelo (Draft Table):** Los datos de contacto no se escriben directamente sobre la tabla principal del perfil hasta que la transacción es 100% validada. Se almacenan temporalmente en `TBL_CONTACT_UPDATE_DRAFT` con estado `PENDING_VERIFICATION`.
2. **Transaccionalidad ACID Defensiva:** Si ocurre un fallo en la llamada al backend o se dispara el Rollback del despliegue, la transacción en BD ejecuta un `ROLLBACK` explícito a nivel SQL.
3. **Script de Depuración y Limpieza (Data Rollback Script):**
   - Ejecución del script almacenado `sp_rollback_pending_contact_updates.sql`.
   - Marca como `EXPIRED_ROLLBACK` todos los registros pendientes creados durante la ventana de mantenimiento.
   - Restablece el puntero de datos de contacto al estado anterior auditado en la tabla histórica `TBL_CONTACT_AUDIT_LOG`.
4. **Invalidación de Tokens OTP:** El `Verification Service` cancela y purga de la tabla `TBL_CONTACT_UPDATE_DRAFT` (donde reside el `otp_hash`) todos los códigos OTP emitidos durante la ventana de despliegue, invalidando cualquier verificación en vuelo. La `Identity Capability API` corporativa solo se notifica del resultado; el ciclo de vida del OTP es responsabilidad del microservicio interno.

---

## 3. Protocolo Operativo de Hand-off y Derivación Segura para Validaciones Fallidas

Para resolver la brecha documental identificada en `01_Iniciativa_Negocio.md` ("Flujo de atención para validaciones fallidas"), el Líder Técnico diseña el procedimiento de derivación operativa:

```mermaid
flowchart TD
    A[Afiliado Inicia Flujo Digital] --> B{¿Validación Exitosa?}
    B -->|Sí| C[Actualización Directa en BD & Notificación]
    B -->|No - Intento 1 ó 2| D[Ofrecer Contingencia OTP Email/Preguntas]
    B -->|No - Intento 3 Fallido| E[Bloqueo Preventivo 24h & Generación TAP]
    E --> F[Crear Ticket Pre-diligenciado en Mesa de Servicio]
    E --> G[Emitir Código QR / Cita Prioritaria al Correo/SMS]
    G --> H[Atención Agilizada en Sucursal Presencial / Contact Center]
```

### Operatoria del Hand-off:
1. **Generación de Token de Atención Prioritaria (TAP):** Cuando el afiliado alcanza el límite de 3 intentos fallidos de validación de identidad en el portal, el sistema genera automáticamente un **Token TAP** con código QR único.
2. **Pre-Diligenciamiento de Ticket:** El sistema envía un webhook a la plataforma de Mesa de Servicio creando un ticket pre-diligenciado en estado `PENDING_PRESENTIAL_VERIFICATION` con los logs de los intentos fallidos (sin datos biométricos).
3. **Atención Agilizada:** El afiliado recibe en su correo electrónico secundario registrado o vía SMS el código TAP. Al presentarse en la sucursal física o comunicarse con el Contact Center, el agente escanea el código TAP o valida el documento, visualizando el ticket pre-cargado y completando la verificación presencial en menos de 2 minutos.

---

## 4. Presupuesto de Latencia (Latency Budget) y Expiración OTP

Para garantizar el cumplimiento de la restricción del **doc `14_Restricciones_KPIs.md` (Flujo total < 3 minutos)** evitando la expiración prematura de códigos (`INC-003`), el Líder Técnico establece el **Presupuesto de Latencia por Etapas**:

```mermaid
pie title Presupuesto de Latencia por Etapa (Budget Total: 180s = 3 min)
    "Carga UI & Identificación (15s)" : 15
    "Validación Biométrica SaaS (30s)" : 30
    "Envío y Recepción SMS/Email (30s)" : 30
    "Digitación OTP por el Afiliado (105s)" : 105
```

### Breakdown del Presupuesto de Latencia:
- **Etapa 1 (Carga UI & Autenticación):** 15 segundos máximo.
- **Etapa 2 (Validación Biométrica Facial):** 30 segundos máximo.
- **Etapa 3 (Envío y Latencia de Red SMS/Email):** 30 segundos máximo.
- **Etapa 4 (Digitación OTP por el Afiliado):** **105 segundos** asignados dentro del presupuesto de flujo, con contador visual descendente en PortalX 7.4.
- **Resultado Total:** 15 + 30 + 30 + 105 = **180 segundos = 3 minutos exactos**, cumpliendo la restricción del doc `14_Restricciones_KPIs.md` (**flujo total < 3 min**).

> **Nota sobre la holgura del OTP (`INC-003`):** el código OTP se **emite con una expiración de 120 segundos** (superior a los 105s presupuestados para digitación), creando un margen de seguridad de 15s que previene la expiración prematura del código antes de que el afiliado lo reciba y lo ingrese (causa raíz de `INC-003`). El presupuesto de flujo (105s) siempre es menor que la vigencia del OTP (120s).

---

## 5. Gobierno Operativo de Costos (FinOps Governance)

- **Throttling y Límite Diario:** Configuración en IntegrationHub Cloud para permitir máximo **3 intentos biométricos por afiliado en un periodo de 24 horas**.
- **Regla de Bloqueo Preventivo:** Al tercer intento biométrico fallido, se activa el protocolo Hand-off TAP descrito anteriormente, protegiendo el presupuesto de licencias SaaS.

---

## 6. Transferencia a Operaciones (Handover) y Mesa de Servicio (HelpDesk)

### A. Runbook de Diagnóstico para HelpDesk Nivel 1 y Nivel 2

| Código de Respuesta | Diagnóstico Técnico | Acción Sugerida HelpDesk |
|---|---|---|
| `HTTP 200 / STATUS_OK` | Actualización exitosa en BD core. | Indicar al afiliado que intente su trámite digital principal. |
| `ERR_BIOMETRY_FAILED` | Fallo de validación facial en proveedor SaaS. | Indicar uso de opción de contingencia (OTP a correo/celular secundario). |
| `ERR_OTP_EXPIRED` | Código de verificación expirado (> 120 s). | Solicitar al afiliado generar un nuevo código en el portal. |
| `ERR_MAX_ATTEMPTS` | Superado límite de 3 intentos fallidos por día. | Indicar uso del código TAP emitido para atención prioritaria en sucursal. |

### B. Período de Hipercuidado (Hypercare)
- **Duración:** **48h de Hypercare (2 días hábiles)**.
- **Disponibilidad:** Equipo de ingeniería (LT, Dev FE, Dev BE, DevOps) en guardia activa para soporte Nivel 3.
