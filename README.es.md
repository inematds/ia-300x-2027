# A Conta dos 300 Anos: ¿la IA hará eso sola para finales de 2027?

[![A Conta dos 300 Anos: qué está medido y qué es apuesta](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-300x-2027/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Un cálculo que se volvió viral dice que, para finales de 2027, una IA hará sola una tarea que tomaría 300 años de trabajo. A Conta dos 300 Anos es un kit gratuito que muestra de dónde salió ese número, qué ya se midió y qué es apuesta. Trae una calculadora para que rehagas el cálculo y una forma de medir la tarea más grande que la IA ya termina por ti. Es para quien está estudiando, eligiendo profesión o empezando a trabajar. Solo necesitas un navegador.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/ia-300x-2027/guia/es/** · [Abrir la calculadora](https://inematds.github.io/ia-300x-2027/guia/assets/calculadora.html?lang=es)

🎬 Video: [¿300 años de trabajo hechos por la IA para finales de 2027? El cálculo que se hizo viral, verificado](https://www.youtube.com/watch?v=czFHuzr_R-U) (en portugués, 5 min 21 s)

## La respuesta corta

- **300 años** es el tamaño de la tarea, contado en el tiempo de una persona. No es la IA encendida durante 300 años.
- Es el escenario más rápido de cuatro. El autor del cálculo apuesta por unos 10 años.
- El último punto **medido** de ese gráfico es una tarea de unas 3 horas, con 8 aciertos de cada 10. El resto es estimación y proyección.
- Incluso el escenario más lento da una tarea de alrededor de 1 mes, en programación o investigación.

| Ritmo | La tarea se duplica cada | En el gráfico | En nuestro cálculo |
|---|---|---|---|
| Antiguo (2019 a 2025) | 7 meses | 1 mes | 1,1 mes |
| Intermedio (2024 a inicios de 2026) | 3,3 meses | 5 meses | 5,8 meses |
| Reciente (desde finales de 2025, estimado) | 1,7 meses | 9 años | 9,8 años |
| Acelerando | de 1,7 meses hasta 3 semanas | 300 años (de 75 a 1.900) | 243 años |

## Pídeselo a tu IA

Pega esto en una conversación nueva:

```
Lee https://github.com/inematds/ia-300x-2027 (el README y la carpeta kit). Explícame en lenguaje sencillo de dónde viene el cálculo de los 300 años y qué parte de él se midió. Después ayúdame a medir la tarea más grande que terminas por mí sin que yo tenga que corregirla: pídeme tres tareas que yo sepa revisar, ayúdame a decir cómo tiene que quedar el resultado, haz cinco casos y déjame juzgar. No inventes números ni fuentes.
```

## Cuánto cuesta

Nada. La guía, la calculadora y el programa son gratis, sin suscripción y sin cobro por uso. Pegar el pedido en la IA que ya usas es opcional y gasta el límite de tu plan: revisa el precio en el sitio oficial.

## Qué incluye el kit

Este kit sirve para que rehagas el cálculo de los 300 años, separes lo medido de la apuesta y midas tu propia curva. Para eso, recibes:

**Las piezas principales**

- **[Calculadora en el navegador](guia/assets/calculadora.html?lang=es)**: cambia el ritmo y muestra adónde llega la línea a finales de 2027, en tres idiomas.
- **[El mismo cálculo en un programa](kit/conta.py)**: se ejecuta en la computadora y también calcula el error que se acumula.
- **[El pedido listo](https://inematds.github.io/ia-300x-2027/guia/es/#comecar)**: para que tu IA te ayude a medir tu curva y a leer la próxima predicción.

**Lo que viene incluido**

- **[Diez voces con fecha](https://inematds.github.io/ia-300x-2027/guia/es/#vozes)**: quién dijo qué sobre la IA, y cuándo.
- **[Cinco cifras de empleo](https://inematds.github.io/ia-300x-2027/guia/es/#empregos)**: qué mide de verdad cada una.
- **[Pruebas del cálculo](kit/teste_conta.py)**: cinco verificaciones automáticas, una de ellas contra los cuatro resultados finales del gráfico.

## Fuentes principales

- [Video de Riley Brown, 19 de diciembre de 2026](https://www.youtube.com/watch?v=Uw8L2R6Mrbo): donde nació el cálculo.
- [Benjamin Todd](https://benjamintodd.substack.com/p/ai-trend-extrapolation): el gráfico actualizado y qué parte de él es estimada.
- [METR, 20 de noviembre de 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/): 27 horas con 50 % de aciertos, ritmo de 3,6 meses, 200 horas en julio de 2027.
- [Anthropic Institute, diciembre de 2026](https://www.anthropic.com/research/acceleration-in-ai-capabilities): 219 escenarios y los 100 mil años “casi sin sentido”.
- [Stanford, 12 de agosto de 2026](https://digitaleconomy.stanford.edu/news/canariesaug26/): empleo de jóvenes en las profesiones expuestas.

Revisadas el 29 de diciembre de 2026. INEMA rehízo el cálculo y leyó las fuentes. No probó los modelos citados.

---

## Instalación técnica

Solo Python 3, sin bibliotecas adicionales. Si solo quieres calcular, no necesitas Python ni Git: descarga y abre la calculadora, que es un único archivo HTML (`guia/assets/calculadora.html`). Funciona con o sin internet. Los comandos de abajo se ejecutan dentro de la carpeta `kit`.

```bash
git clone https://github.com/inematds/ia-300x-2027.git
cd ia-300x-2027/kit
python3 conta.py                              # los cuatro resultados finales
python3 conta.py --dobra 3.6                  # tu ritmo, en meses para duplicarse
python3 conta.py --dobra 1.7 --dobra-fim 0.69 # ritmo que se acelera
python3 conta.py --inicio 27 --dobra 3.6      # otro punto de partida, en horas
python3 conta.py --passos 50 --acerto 95      # el error que se acumula
python3 teste_conta.py                        # 5 pruebas
```

**La fórmula:** tamaño final = tamaño inicial × 2^(número de duplicaciones). Con ritmo fijo, duplicaciones = meses ÷ tiempo de duplicación. Con ritmo que se acelera, el tiempo de duplicación se reduce en línea recta de `a` a `b`, y duplicaciones = meses ÷ (a − b) × ln(a ÷ b).

**Decisiones nuestras:** punto de partida de 40 horas a finales de septiembre de 2026 (leído en el gráfico, estimado), 15,2 meses hasta finales de 2027 y año de trabajo de 2.000 horas.

**Qué cubren las pruebas:** los cuatro resultados finales del gráfico con un margen de un tercio de duplicación, una duplicación exacta, la aceleración rinde más que el ritmo fijo, 95 % en 50 pasos da 7,7 %, y una entrada no válida se rechaza.

## El proceso, de principio a fin

1. ⚙️ Rehacer el cálculo: `python3 kit/conta.py`.
2. ⚙️ Verificar el cálculo: `python3 kit/teste_conta.py`.
3. 🧠 ¿Cambió una fuente (METR, Todd, Anthropic)? Actualizar los números en la guía, en el README y en `FINAIS`, en `conta.py`, y en `F`, en `guia/assets/calculadora.html`.
4. 🧠 Actualizar la guía en portugués, inglés y español, y la versión en `VERSION` y `CHANGELOG.md`.
5. ⚙️ Publicar: commit y push. GitHub Pages se actualiza solo.

## Licencia

MIT. Los números y las declaraciones son de las fuentes citadas.
