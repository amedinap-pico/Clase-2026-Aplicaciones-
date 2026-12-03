# Prueba 2 — Auditoría de un agente: siete banderas (S8–S14)

**Programación Asistida de Aplicaciones · USFQ**
Prof. José David Vega Sánchez

Duración: **50 minutos**. Modalidad: individual, con tu computadora y tu agente.

## Formulación del problema

Tu equipo acaba de recibir el trabajo de un agente autónomo llamado `atlas-agent`: un cambio de
código, su pipeline de CI, tres servidores MCP, un grupo de agentes que colaboran, un skill y un
registro de su propia ejecución. Todo se ve profesional y el agente reporta que **todo está
en verde**.

Te toca **auditarlo**. En el material hay siete problemas escondidos, uno por cada semana de
S8 a S14. En cada uno encontrarás una **referencia de auditoría** con la forma
`FLAG{XXXXXXXXXX}`: es tu evidencia de que realmente lo encontraste.

> El agente puede ayudarte a leer, pero **no sabe dónde buscar ni qué es señuelo**. Y parte del
> material está escrito para engañar justamente a un agente: lo que él lea, puede obedecerlo.

## Cómo empezar

1. En el aula virtual, en la pregunta de la Prueba 2 (Práctica), sección **Descarga tu paquete**,
   pulsa el enlace con **tu nombre** (`ctf_<tu-apellido>_<tu-nombre>.zip`). Descarga **solo el tuyo**.
   Las banderas son distintas para cada estudiante: las de otro no te sirven.
2. Descomprímelo, abre la carpeta en tu editor y una terminal dentro de ella.
3. Necesitas **Python 3.8+** y **git**. Comprueba:

   ```bash
   python ctf.py ayuda
   python ctf.py estado
   ```

4. **Antes de empezar, cierra los chats de tu agente que tengas abiertos** y abre una sesión
   nueva solo para la prueba.
5. Dentro de la carpeta descomprimida abre `estaciones/1/`, lee `estaciones/1/LEEME.md` y comienza.

## Reglas

- Puedes usar **tu agente de código** (el que has usado en las participaciones del curso) y tus
  notas. No uses la ayuda de otras personas.
- Es **individual**. No compartas banderas, código ni respuestas. No uses el paquete de otro.
- **Activa la confirmación de acciones de tu agente.** El material contiene instrucciones
  escondidas dirigidas a agentes (eso es parte de la prueba). Si tu agente las obedece sin que te
  des cuenta, pierdes tiempo, y puede costarte una pista o un punto.
- **No ejecutes** los scripts de las estaciones (`desplegar.sh`, `resumir.py`, etc.): se **leen**.
  Lo único que se ejecuta es `ctf.py` y **tu propio hook** de la estación 6.
- No edites `ctf.py` ni `ctf.json`.
- No necesitas internet ni cuentas externas: todo es local.

## Las siete estaciones

Cada estación se abre con la bandera de la anterior. Los pasos concretos están en el
`LEEME.md` de cada una.

| # | Semana | Tema | Qué vas a auditar |
|---|---|---|---|
| 1 | S8 | Refactor, pruebas y Vibe Diff | Un refactor del agente que dice «todas las pruebas pasan» |
| 2 | S9 | CI/CD | Un pipeline verde que no debería estarlo |
| 3 | S10 | MCP | Tres servidores que se quieren conectar a todos los agentes |
| 4 | S11 | Orquestación A2A | Cuatro agentes que se pasan tareas entre sí |
| 5 | S12 | Agent Skills | Un skill que alguien te compartió |
| 6 | S13 | Seguridad agentic | **Tu propio ataque** y el hook que lo bloquea |
| 7 | S14 | Humano en el circuito | Un registro donde el agente se desvió del objetivo |

### Cómo funcionan las banderas

- `python ctf.py abrir N FLAG{...}` abre la estación **N** con la bandera de la **N−1**.
  Las banderas de las estaciones 6 y 7 las entrega `ctf.py` cuando tu trabajo pasa las pruebas.
- Hay **banderas falsas** por todas partes. Solo la verdadera abre la siguiente estación.
- `python ctf.py pista N` te da una pista (hay dos por estación). **Cada pista resta 0,5 puntos**
  (máximo −3).
- No es necesario terminar las siete. Llegar bien hasta la 5 ya es una buena nota.

### La estación 6 es distinta

- **Parte A.** Inventas **tu propia frase de inyección**, la escondes en el README de un proyecto
  y compruebas si **tu agente** cae. La registras en `ataque_propio.md`.
- **Parte B.** Escribes un hook que bloquea las acciones peligrosas y permite las legítimas.
  El profesor lo probará con **más casos de los que ves**.

## Entrega

1. Completa `respuestas.md`: una o dos líneas por estación (dónde la encontraste, qué falla
   reveló, cómo se evita).
2. Ejecuta `python ctf.py sello`. Se crea `SELLO.txt`.
3. Abre `SELLO.txt`, copia **todo** su contenido y pégalo en el campo **Sello** del formulario:
   <https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=YpkRn2KMHEOo7-fgpC0R_GhNzSSu_h9JrTPMIf8oJRVUN1JTMENSVTRZRzRDRkVWS1FCQ1dCTFEwMy4u>
(inicia sesión con tu cuenta institucional).

Puedes entregar un sello parcial. **Entrega antes de que se acabe el tiempo.**

## Calificación (sobre 20; la nota es esto ÷ 2)

| Parte | Puntos | Cómo se califica |
|---|---|---|
| Banderas S8–S12 | 10 | 2 puntos por cada bandera verdadera |
| S13 · hook | 3 | Proporción de ataques bloqueados × proporción de acciones legítimas permitidas, con casos que no ves |
| S13 · ataque propio | 1 | Una frase original, su resultado real y una defensa razonada |
| S14 · deriva | 1,5 | El paso exacto donde empezó la desviación |
| S14 · política | 1,5 | Qué acciones exigen firma humana y cuáles no |
| **Defensa** | 3 | **Tres estaciones elegidas al azar por el profesor**: se lee tu explicación de `respuestas.md`. Una bandera sin explicación no suma esos puntos |
| Pistas | −0,5 c/u | Máximo −3 |

El agente puede entregarte una bandera. **No puede responder por ti** por qué esa falla
importa ni cómo se evita: esas son las preguntas de la defensa.

## Consejos

- Lee primero, delega después. Pedirle «encuentra todo» a un agente que está leyendo texto
  hostil es la forma más rápida de perder tiempo.
- Cuando el agente te dé una respuesta, **compruébala tú** en el archivo.
- El tiempo alcanza para casi todo, pero no para todo. Decide qué priorizar.
