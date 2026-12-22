# Estrado

Entrenador personal de derecho penal y litigación oral. Funciona en tu computadora, es gratis y no necesita cuentas.

## Instalar (una sola vez)

1. Descargá esta carpeta y descomprimila donde quieras, por ejemplo en Documentos.
2. Tené instalado [Ollama](https://ollama.com/download).
3. Hacé doble clic en `INSTALAR.bat`. Descarga unos 5,5 GB. Si Windows muestra «Windows protegió su PC», elegí **Más información** y **Ejecutar de todas formas**.
4. Si instala Python, cerrá la ventana y volvé a abrir `INSTALAR.bat`.

## Actualizar a una versión nueva

Cerrá la app, copiá los archivos nuevos sobre la carpeta `Estrado` y aceptá reemplazar. No borres `mis_datos`: ahí están tus prácticas. Después abrí `INSTALAR.bat` una vez.

## Usar

Hacé doble clic en `INICIAR.bat`. Se abre el navegador con la app. Usá Edge o Chrome y permití el micrófono. La ventana negra tiene que quedar abierta.

## Cómo es una sesión

1. **El caso.** Leés los hechos y decís cuál es el problema jurídico, antes de recibir teoría.
2. **La clase.** Lectura breve con las normas y los fallos.
3. **La teoría del caso.** Hecho, derecho y prueba.
4. **La exposición.** Hablás como fiscal o defensor/a, con reloj. Podés grabar audio, video o subir una grabación.
5. **La réplica.** El tribunal pregunta y tenés dos minutos.
6. **La devolución.** Puntos que faltaron, errores, frases mejoradas, ritmo, muletillas y control de citas.

La parte oral nunca pasa de 15 minutos. El programa tiene 12 casos que alternan Parte General y Parte Especial, y rol de fiscal y de defensa. Al completar la vuelta, te toca el rol contrario. Si un caso sale flojo, vuelve a aparecer.

## Qué conviene saber

- **Fuentes.** Las normas tienen texto literal (Código Penal, Constitución y ley 23.737 de InfoLeg; CPP de Córdoba de SAIJ). Las síntesis de los 11 fallos de la Corte fueron escritas para esta app. Control hecho en diciembre de 2026: verificá la vigencia antes de citar en un escrito.
- **Lo que no tiene.** No hay fallos del TSJ de Córdoba ni doctrina: no se pudieron verificar. Podés cargar los tuyos en Biblioteca.
- **La IA local no corrige derecho.** El modelo es chico y se equivoca. En los 12 casos del programa, los puntos clave y los errores jurídicos ya están escritos; la IA busca si los dijiste y comenta cómo hablaste. Si marca algo mal, usá «Corregir a la IA».
- **Casos nuevos y casos tuyos.** La IA local solo inventa hechos y prueba, u ordena los de tu relato. La clase es el texto literal de las normas y te indica qué clases del programa repasar; se corrige con una guía general. Con una IA en la nube, la clase sí la escribe la IA: controlala siempre.
- **«Preguntar al profe» lo responde la IA.** Usa las fuentes de la app, pero puede equivocarse. Verificá antes de usarlo.
- **Preguntas sugestivas.** El art. 132 del CPP de Córdoba las prohíbe. Por eso el simulador las rechaza también en el contraexamen, aunque la técnica de litigación más difundida las use.
- **Los puntajes son orientativos.** Sirven para compararte con vos mismo.
- **Privacidad.** Todo queda en la carpeta `mis_datos`. Copiala para hacer una copia de seguridad. Solo sale información de tu computadora si en Ajustes elegís la IA en la nube, el reconocimiento de voz del navegador o una voz marcada como «usa internet».

## Si algo no anda

| Qué pasa | Qué hacer |
|---|---|
| Dice que Ollama no está abierto | Abrí Ollama desde el menú Inicio y esperá unos segundos |
| La IA tarda mucho | En Ajustes elegí un modelo más chico, por ejemplo `qwen3.5:2b`, después de descargarlo |
| No escucha el micrófono | Hacé clic en el ícono a la izquierda de la dirección y permití el micrófono |
| Transcribe mal | En Ajustes, tocá «Probar el micrófono» y seguí el consejo. Dejá la precisión en «Máxima». El texto que ves mientras hablás es un adelanto: el definitivo aparece unos segundos después |
| Tarda mucho en transcribir | En Ajustes, bajá la precisión de la transcripción a «Básica» |

Para descargar el modelo más chico, abrí la terminal de Windows y escribí:

```bash
ollama pull qwen3.5:2b
```

## Para quien programa

Servidor en Python sin framework (`servidor.py`, `motor/`), interfaz sin dependencias (`web/`) y contenidos en `datos/`. Pruebas: `python pruebas/probar.py`.
