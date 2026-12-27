# IA pequeña para Frases en LSE (beta)

- `pares_*.tsv`: unas 800 frases (español → glosa de LSE). Están escritas con las reglas de gramática de la app y las correcciones de signantes nativos.
- `check.js`: comprueba cada par de forma automática, sin que lo tenga que revisar una persona. Mira que cada signo exista en el DILSE (o en `sin_signo_ok.txt`), que se cumplan las reglas (tiempo primero, NO detrás del verbo, pregunta al final, SI primero) y cuánto coincide con el motor de reglas de la app.
- `build.py`: crea `train.jsonl` y `test.jsonl` (el 10 % se reserva para la prueba).
- `entrenar_cpu.py`: el entrenamiento que se usó para el modelo de la app (en un ordenador sin tarjeta gráfica, unos 25-45 minutos). Pasos en el propio archivo.
- `entrenar_modelo_lse.ipynb`: lo mismo en Google Colab, publicando el modelo en Hugging Face (opcional).

El modelo entrenado está en `data/ia/` (partes de menos de 100 MB, porque GitHub Pages no acepta archivos más grandes) con sus avisos de Gemma.
La beta se abre con `https://cpengclass-lgtm.github.io/frases-lse/?beta`. Con `?beta=USUARIO/MODELO` carga uno de Hugging Face. La app normal no cambia.

Gemma is provided under and subject to the Gemma Terms of Use found at ai.google.dev/gemma/terms

`entrenar_rapido.py` hace el mismo entrenamiento en CPU unas 4 veces más rápido que `entrenar_cpu.py` (así se entrenó la v5). `generar_votos.py` genera `pares_votos.tsv`, frases con la misma forma que las que votó Cal.
