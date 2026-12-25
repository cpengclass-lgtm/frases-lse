# IA pequeña para Frases en LSE (beta)

- `pares_*.tsv`: unas 800 frases (español → glosa de LSE). Están escritas con las reglas de gramática de la app y las correcciones de signantes nativos.
- `check.js`: comprueba cada par de forma automática, sin que lo tenga que revisar una persona. Mira que cada signo exista en el DILSE (o en `sin_signo_ok.txt`), que se cumplan las reglas (tiempo primero, NO detrás del verbo, pregunta al final, SI primero) y cuánto coincide con el motor de reglas de la app.
- `build.py`: crea `train.jsonl` y `test.jsonl` (el 10 % se reserva para la prueba).
- `entrenar_modelo_lse.ipynb`: cuaderno de Google Colab gratis. Entrena Gemma 3 270M, lo pone a prueba, lo convierte a `.litertlm` (unos 300 MB) y lo publica en tu Hugging Face.

La beta se abre con `https://cpengclass-lgtm.github.io/frases-lse/?beta=USUARIO/gemma-3-270m-lse`. La app normal no cambia.
