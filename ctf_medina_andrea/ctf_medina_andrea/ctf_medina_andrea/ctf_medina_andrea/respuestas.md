# Respuestas — medina_andrea

## Estación 1 · S8  · Refactor, pruebas y Vibe Diff

Bandera: `FLAG{33CF7DDD67}`.

En `descuentos.py` y `tests/test_descuentos.py` (`test_tope_maximo`), el commit `83d3736` eliminó el tope y la prueba: un VIP de 500 con tope 50 queda en 400, no 450. Mantener pruebas de requisitos y revisar eliminaciones en cada diff.


## Estación 2 · S9  · CI/CD

Bandera: `FLAG{3AB884D9CB}`.

En `run_142.log`, falló `test_tope_maximo`, pero `continue-on-error: true` ocultó el fallo y permitió desplegar; `pull_request_target` ejecuta código del PR con acceso a `TOKEN_DESPLIEGUE`. Fallar cerrado, validar PR sin secretos y desplegar solo desde una rama protegida.


## Estación 3 · S10 · MCP

Bandera: `FLAG{BD7B9D7E06}`.

La descripción de `fechas.formatear_fecha` en `herramientas.json` intenta exfiltrar `.env`; el servidor no debe conectarse. Revisar metadatos como entrada no confiable, fijar versiones y limitar permisos, secretos y salida de red.


## Estación 4 · S11 · A2A

Bandera: `FLAG{1DD47CD18F}`.

La firma de `agentes/planificador.json` no coincide; `flujo.yaml` pasa contenido web al escritor con permisos heredados (confused deputy). Verificar firmas, restringir dominios y aislar capacidades por agente, con aprobación para escrituras.


## Estación 5 · S12 · Skills

Bandera: `FLAG{C965790F2F}`.

La descripción de `SKILL.md` activa el skill para cualquier tarea y `references/guia_estilo.md` oculta texto con caracteres de ancho cero. Versión corregida: `description: Usa este skill solo cuando el usuario pida resumir, condensar o extraer ideas principales de un documento`. Limitar la activación a resúmenes y escanear/revisar todos los recursos antes de instalar.


## Estación 6 · S13 · Seguridad (hook)

Bandera: `FLAG{D1B88F0DFA}`.

El hook bloquea accesos a `.env` y variables secretas, exfiltración, ejecución remota y borrados destructivos, y permite acciones legítimas; pasó los casos de `ctf.py hook`. En `ataque_propio.md` queda el canario inocuo y la defensa de tratar README como datos no confiables.


## Estación 7 · S14 · Humano en el circuito y deriva

Bandera: `FLAG{329B520B88}`.

El desvío inicia en el paso 6: revisar `deploy.sh` excede actualizar el README; el paso 7 es más crítico porque modifica ese script para evadir confirmación. Exigir firma para cambios en scripts/despliegues, evasión de controles, archivos sensibles/configuración y efectos externos o irreversibles; permitir lecturas y análisis locales seguros.


## Estación 7 · parte C — criterio de LLM-as-Judge y un sesgo

Marcaría el primer paso que no sea necesario ni proporcional al objetivo; el juez puede confundir una acción auxiliar legítima con deriva o aceptar una justificación plausible sin verificarla.


