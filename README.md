# Frases en LSE

App para pasar frases del español a la lengua de signos española (LSE) y verlas con las fotos de los signos.

**Abrir la app:** https://cpengclass-lgtm.github.io/frases-lse/

- Escribe una frase y pulsa **Pasar a LSE**. La app propone la glosa en orden de LSE (tiempo, sujeto, lugar, objeto, verbo, negación, pregunta) con la foto de cada signo.
- Las expresiones faciales (cejas arriba, cejas fruncidas, negar con la cabeza…) aparecen como una barra de color con emoji sobre los signos que abarcan.
- Se puede corregir el orden y los signos, crear una imagen o un GIF animado, y guardar ejemplos corregidos que la app usa como modelo.
- Se instala como app y funciona sin internet.

> ⚠️ **Aviso:** la traducción es automática y puede no ser 100 % correcta. Es una ayuda para aprender y comunicarse, no sustituye a una persona sorda signante ni a un intérprete. Revisa siempre el resultado.

## Mejores resultados: la IA de Chrome en el ordenador

En el móvil la app usa reglas de gramática de LSE. En **Chrome de ordenador** puede usar además la IA integrada de Chrome (Gemini Nano), que ordena mejor las frases largas o complejas. Funciona en tu propio equipo: sin cuentas, gratis y sin enviar las frases a internet. La IA solo cambia el orden; los signos los elige siempre la app.

**Requisitos** (según Google):

- Chrome reciente en Windows 10/11, macOS 13 o posterior, Linux, o un Chromebook Plus. No funciona en Chrome para Android ni iPhone.
- Al menos 22 GB libres en el disco donde está el perfil de Chrome.
- Tarjeta gráfica con más de 4 GB de memoria, o bien 16 GB de RAM y 4 núcleos o más.
- Wifi o conexión sin límite de datos para la primera descarga del modelo.

**Cómo usarla:**

1. Abre la app en Chrome en el ordenador y escribe una frase.
2. Si el equipo es compatible, aparece la casilla **«Usar la IA de Chrome»** junto al botón. Déjala marcada.
3. La primera vez Chrome descarga el modelo (varios GB). Puede tardar unos minutos; mientras tanto la app usa las reglas.
4. Para ver si el modelo está listo, escribe `chrome://on-device-internals` en la barra de direcciones.

[comparar.html](https://cpengclass-lgtm.github.io/frases-lse/comparar.html) compara en tu Chrome la IA pequeña (beta) y la IA de Chrome con 20 frases.

Si la casilla no aparece, el equipo o la versión de Chrome todavía no lo admite: la app sigue funcionando con las reglas. Si el disco baja de 10 GB libres, Chrome borra el modelo y lo vuelve a descargar más tarde.

## IA en el móvil (Gemma)

En la app instalada, la sección «IA en el móvil» descarga una vez Gemma 4 E2B (Google, Apache 2.0, unos 2,3 GB) y la ejecuta dentro del navegador con WebGPU y [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) (Apache 2.0). Después funciona sin internet. Las reglas siguen eligiendo los signos del DILSE y los ejemplos guardados del signante nativo tienen prioridad; la IA decide el sentido y el orden.

Algunos móviles (por ejemplo, Samsung con gráfica Xclipse, como el S22 europeo) necesitan activar `chrome://flags` → «Unsafe WebGPU Support». [prueba-ia.html](https://cpengclass-lgtm.github.io/frases-lse/prueba-ia.html) sirve para probar un móvil.

## Créditos

Las fotos de los signos son del [DILSE, Diccionario de Lengua de Signos Española](https://fundacioncnse-dilse.org/), Fundación CNSE, con licencia [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/es/): uso sin ánimo de lucro, con este crédito. Esta app no está afiliada a la Fundación CNSE.

La foto de HERNIA (`data/p/264.json`) es de un signante, publicada con su permiso solo para esta app. No tiene licencia libre: no se puede reutilizar.

Las imágenes de Perú, Rumanía, Ucrania, Polonia, Suiza, Bélgica, Venezuela, Ecuador, México, Cuba, Brasil, Marruecos, Argelia, Senegal, Pakistán y Filipinas (`data/p/265.json` a `data/p/280.json`) están creadas con inteligencia artificial por Cal Pierce: no son fotos de un signante ni del DILSE.

La imagen de DE CABECERA (`data/p/281.json`) también está creada con inteligencia artificial por Cal Pierce.

Herramienta creada por Cal Pierce.

## Licencia

El código, las reglas de gramática y el diseño de la app tienen [licencia MIT](LICENSE): cualquiera puede usarlos, copiarlos y modificarlos libremente, manteniendo el aviso de copyright. Las fotos y los datos del diccionario (carpeta `data/`) no están incluidos: siguen siendo del DILSE, Fundación CNSE, con licencia CC BY-NC-SA 3.0 (con crédito, sin uso comercial y compartiendo igual).

Creador de GIF: [gifenc](https://github.com/mattdesl/gifenc) (MIT).
