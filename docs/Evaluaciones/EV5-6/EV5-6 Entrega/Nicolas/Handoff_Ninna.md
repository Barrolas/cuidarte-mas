# Handoff a Ninna (EP5 §5–6)

Completar antes de la fecha de cierre del informe. Adjuntar paths relativos a esta carpeta.

---

## 1. Bitácora

- Archivo: [`Bitacora_Ejecucion.md`](./Bitacora_Ejecucion.md)  
- Última fecha de retest: 29-11-2026

---

## 2. Tabla INC (Nicolás)

- Archivo: [`Tabla_INC_Nicolas.md`](./Tabla_INC_Nicolas.md)  
- % INC P0 cerrados: 6 / 6

---

## 3. Selenium KPI

Informes legibles (priorizar para lectura y PDF):

- `Evidencias/Selenium/EV56-11-REPORTE_DETALLADO.md`
- `Evidencias/Selenium/INFORME_SELENIUM_AUTO.html`
- `Informe_Seccion5_2_Selenium_Gherkin.md` (texto §5.2)

Fuente numérica: `Evidencias/Selenium/EV56-11-report.json`

| Métrica | Valor |
|---------|-------|
| Escenarios | 17 |
| Aprobados | 17 |
| Fallidos | 0 |
| Duración total | 2.38 minutos |
| HTML | `Evidencias/Selenium/EV56-11-report.html` |

Texto listo §5.2: [`Informe_Seccion5_2_Selenium_Gherkin.md`](./Informe_Seccion5_2_Selenium_Gherkin.md)

---

## 4. SQLMap (párrafo §5)

> Retest EV56-12 con SQLMap contra POST `/autenticacion/login` local (JSON). Resultado: **no inyectable** (todos los parámetros probados). Log: `Evidencias/SQLMap/EV56-12-sqlmap-output.txt`. Complemento: login inválido responde 401 sin fuga de stack.

---

## 5. Wireshark (párrafo §5 / §6)

> Captura EV56-16: tshark no disponible en el host; quedó nota en `Evidencias/Wireshark/EV56-16-nota.txt`. Implicancia: lab sin TLS → tráfico legible; producción debe usar HTTPS.

---

## 6. Frases §6 mitigación

Usar o adaptar [`Informe_Seccion6_Remediaciones.md`](./Informe_Seccion6_Remediaciones.md).

---

## 7. Checklist envío

- [x] Todas las carpetas `Evidencias/INC-*` con al menos 1 captura o log  
- [x] Selenium report.html autocontenido  
- [x] Sin secretos reales en capturas públicas del informe  
- [x] Coordinación con Ari si INC-01 afectó credenciales JMeter  
