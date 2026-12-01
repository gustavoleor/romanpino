def build(b):
    # ---------------- CAPÍTULO 3
    b.h1('La argumentación', kicker='Capítulo 3')
    b.p('Razonar es construir una inferencia; **argumentar es sostenerla frente a alguien**. El abogado argumenta para persuadir al juez y para anticipar las objeciones de la contraria; el juez argumenta para que sus razones sean aceptables para las partes, para los tribunales superiores y para la comunidad jurídica. Esa dimensión social y dialógica cambia las reglas del juego: ya no basta con que el razonamiento sea correcto, hace falta que sea **comprensible, completo y capaz de resistir críticas**.')
    b.h2('3.1. Anatomía de un argumento')
    b.p('Todo argumento bien formado tiene cuatro elementos reconocibles:')
    b.ol([
        '**Tesis:** lo que se afirma (la conclusión que se quiere sostener).',
        '**Razones:** las premisas que la apoyan.',
        '**Prueba o respaldo:** el elemento que sostiene cada premisa (un documento, una norma, un precedente).',
        '**Respuesta a objeciones:** el tratamiento de lo que la otra parte (o el juez) podría oponer.'
    ])
    b.slide(5, 'Anatomía de un argumento: marcadores y preguntas de control.')
    b.p('El lenguaje ofrece señales para identificarlos. Las **conclusiones** suelen anunciarse con expresiones como *por lo tanto*, *en consecuencia*, *de ello se sigue*, *corresponde*. Las **premisas**, con *porque*, *dado que*, *toda vez que*, *en razón de*, *considerando que*. Reconocer esos marcadores ayuda a desarmar un escrito ajeno y a revisar el propio.')
    b.box('practico', 'La regla de la oración única', [
        'Antes de redactar cualquier escrito importante, formule su tesis en **una sola oración**. Si no puede, el argumento todavía no está maduro. Si puede, esa oración debería poder leerse al principio, repetirse en la conclusión y reconocerse en cada párrafo intermedio.'
    ])
    b.h2('3.2. El modelo de Toulmin')
    b.p('El filósofo británico Stephen Toulmin (*The Uses of Argument*, 1958) propuso un esquema que se ajusta muy bien al razonamiento forense, porque no exige que todo argumento sea un silogismo. Sus componentes son:')
    b.table(['Elemento', 'Función', 'Pregunta que responde'], [
        ['**Datos** (*grounds*)', 'Los hechos de los que se parte.', '¿En qué me baso?'],
        ['**Garantía** (*warrant*)', 'La regla general que autoriza el paso de los datos a la conclusión.', '¿Por qué esos datos permiten esa conclusión?'],
        ['**Respaldo** (*backing*)', 'El fundamento de la garantía (una ley, un precedente, doctrina).', '¿Qué sostiene a la garantía?'],
        ['**Calificador** (*qualifier*)', 'El grado de fuerza de la conclusión: «necesariamente», «en principio», «presumiblemente».', '¿Con qué grado de certeza lo afirmo?'],
        ['**Refutación** (*rebuttal*)', 'Las condiciones que podrían desvirtuar la conclusión.', '¿Cuándo no valdría?'],
        ['**Conclusión** (*claim*)', 'La tesis que se defiende.', '¿Qué sostengo?'],
    ], [3.4, 7.0, 5.6])
    b.slide(6, 'El modelo de Toulmin aplicado a un caso de daños (ejemplo hipotético).')
    b.box('caso', 'Toulmin en un reclamo por daños', [
        '**Datos:** el demandado conducía un vehículo que embistió a la actora; la pericia mecánica concluye que no hubo falla previa.',
        '**Garantía:** quien causa un daño con una cosa riesgosa responde de modo objetivo.',
        '**Respaldo:** CCyC, art. 1757: *«La responsabilidad es objetiva»*; no son eximentes la autorización administrativa ni el cumplimiento de técnicas de prevención.',
        '**Calificador:** «en principio».',
        '**Refutación:** salvo que se acredite una causa ajena que interrumpa el nexo causal.',
        '**Conclusión:** el demandado debe reparar el daño.'
    ])
    b.p('La gran virtud del esquema es que **obliga a mostrar la garantía**, es decir, esa regla que muchas veces se da por sobreentendida. Allí suele estar el punto débil del argumento. Y la refutación anticipada, lejos de debilitar la tesis, la fortalece: muestra que se han considerado las posibles objeciones.')
    b.h2('3.3. Objeciones, réplicas y carga de la argumentación')
    b.p('En el proceso, argumentar es siempre un intercambio. Quien afirma un hecho o un derecho **asume la carga de sostenerlo**; quien lo cuestiona asume la carga de mostrar por qué el argumento falla. Las objeciones pueden dirigirse a distintos puntos:')
    b.table(['Objeción contra…', 'Qué dice', 'Ejemplo'], [
        ['**Las premisas**', 'Una premisa es falsa o no está probada.', '«No hay prueba de que el vehículo circulara a esa velocidad.»'],
        ['**La inferencia**', 'Las premisas, aun ciertas, no llevan a esa conclusión.', '«Haber llegado tarde no prueba la injuria laboral.»'],
        ['**La garantía**', 'La regla general invocada no existe, no se aplica o tiene excepciones.', '«El artículo citado fue modificado y no rige para este hecho.»'],
        ['**La conclusión**', 'Aun aceptando lo anterior, lo concluido es desproporcionado o excesivo.', '«El monto reclamado excede el daño probado.»'],
    ], [3.8, 6.4, 5.8])
    b.box('practico', 'Estrategia', [
        'Un escrito sólido anticipa **la mejor objeción de la contraria** y la responde. Un recurso eficaz identifica **cuál de los cuatro puntos** de la tabla anterior es el que falla en la sentencia, y concentra allí sus esfuerzos.'
    ])
    b.h2('3.4. Falacias frecuentes en el foro')
    b.p('Una **falacia** es un argumento que parece correcto pero no lo es. Algunas persuaden por su apariencia, pero no resisten una lectura atenta. Las siguientes aparecen con frecuencia en escritos, audiencias y también en sentencias:')
    b.slide(7, 'Falacias frecuentes en el foro, con ejemplos.')
    b.table(['Falacia', 'Descripción', 'Cómo responderla'], [
        ['**Ataque a la persona** (*ad hominem*)', 'Se descalifica a quien sostiene el argumento, no al argumento.', 'Volver al contenido: «aun si fuera cierto lo que se dice del perito, ¿qué defecto tiene su informe?»'],
        ['**Falsa autoridad**', 'Se invoca a una persona de prestigio fuera de su campo, o se cita una opinión como si zanjara la discusión.', 'Preguntar por las razones de la autoridad, no por su nombre.'],
        ['**Falsa causa** (*post hoc*)', 'Se afirma que, porque B ocurrió después de A, A causó B.', 'Exigir un nexo causal acreditado.'],
        ['**Pendiente resbaladiza**', 'Se anuncian consecuencias catastróficas sin demostrar su encadenamiento.', 'Mostrar que cada paso intermedio no es necesario.'],
        ['**Hombre de paja**', 'Se refuta una versión deformada de lo que dijo la otra parte.', 'Restablecer la tesis real.'],
        ['**Falso dilema**', 'Se presentan solo dos opciones cuando hay más.', 'Señalar las alternativas omitidas.'],
        ['**Petición de principio**', 'Se da por cierto lo que se debe probar.', 'Señalar que la premisa es la propia conclusión.'],
        ['**Apelación a la emoción**', 'Se reemplazan las razones por compasión, indignación o miedo.', 'Reconocer la emoción, pero devolver el debate a la prueba y a la norma.'],
    ], [3.6, 6.2, 6.2])
    b.h2('3.5. Claridad: ambigüedad, vaguedad y definiciones')
    b.p('Muchas discusiones jurídicas son, en realidad, discusiones sobre el significado de las palabras. Conviene distinguir:')
    b.ul([
        '**Ambigüedad:** una palabra o expresión admite varios significados distintos. «Responsable» puede significar «obligado a responder» o «prudente».',
        '**Vaguedad:** los límites de un concepto son difusos. ¿A partir de cuántos minutos hay «demora» o «razonable»?',
        '**Carga emotiva:** términos que, además de describir, valoran. «Abandono», «fraude» o «arbitrario» suelen ser más conclusiones que descripciones.'
    ])
    b.p('La técnica más útil es **definir** los términos clave cuando de ellos depende la solución, y mantenerlos con el mismo sentido a lo largo del escrito. Cambiar el sentido de una palabra en medio de un razonamiento es una falacia llamada *equivocación*.')
    b.h2('3.6. Ejercicios')
    b.ol([
        'Descomponga en datos, garantía, respaldo, calificador, refutación y conclusión un argumento que haya usado en un escrito reciente.',
        'Identifique la falacia: *«Si el tribunal acoge este reclamo, todos los trabajadores del país demandarán a sus empleadores»*.',
        'Redacte la objeción más fuerte contra su propia tesis y escriba la réplica en tres líneas.'
    ])

    # ---------------- CAPÍTULO 4
    b.h1('Las teorías de la argumentación jurídica', kicker='Capítulo 4')
    b.p('A partir de la segunda mitad del siglo XX, la filosofía del derecho se ocupó con particular intensidad de explicar cómo razonan los juristas. Aquí se resumen, en lenguaje llano, las propuestas más influyentes. Todas buscan lo mismo: **distinguir una decisión fundada de una decisión arbitraria**.')
    b.box('doctrina', 'Nota de método', ['Las ideas se exponen de manera resumida y sin transcripciones. Para citar a un autor en un escrito, consulte la obra y verifique edición y paginación; las referencias figuran en la bibliografía.'])
    b.h2('4.1. Perelman y la «nueva retórica»')
    b.p('Chaïm Perelman, junto con Lucie Olbrechts-Tyteca, publicó en 1958 el *Tratado de la argumentación. La nueva retórica*. Su idea central es que, en los campos en que no hay demostración lógica posible —el derecho, la ética, la política— argumentar consiste en **lograr la adhesión de un auditorio**. Distingue entre:')
    b.ul([
        '**Auditorio particular:** un destinatario concreto (este juez, esta Cámara).',
        '**Auditorio universal:** el conjunto de personas razonables a las que se dirigiría un argumento que aspire a validez general. Un argumento es mejor cuanto más pueda ser aceptado por ese auditorio.'
    ])
    b.p('Para Perelman, **persuadir** es obtener la adhesión de un auditorio particular y **convencer** es obtenerla de un auditorio universal. En el foro, la mejor argumentación es la que logra ambas cosas: gana al juez y resulta sostenible ante cualquier tribunal razonable.')
    b.h2('4.2. Toulmin: los argumentos como prácticas')
    b.p('Ya presentado en el Capítulo 3, el modelo de Toulmin parte de una idea simple: los argumentos de la vida real **no son silogismos**, sino pasos desde datos hacia conclusiones autorizados por reglas, y su fuerza depende del campo en que se usan. Un buen argumento jurídico respeta los estándares propios del derecho: la norma, la prueba, el precedente.')
    b.h2('4.3. MacCormick: la justificación en dos niveles')
    b.p('Neil MacCormick (*Legal Reasoning and Legal Theory*, 1978; trad. al castellano *Razonamiento jurídico y teoría del derecho*) sostiene que la justificación de una decisión judicial opera en dos niveles:')
    b.ul([
        '**Justificación deductiva (de primer orden):** en los casos fáciles, alcanza con mostrar que la decisión se sigue de una norma aplicable a los hechos probados.',
        '**Justificación de segundo orden:** en los casos difíciles, hay que justificar la premisa misma. Para ello se recurre a criterios como la **universalidad** (decidir como se decidiría ante cualquier caso igual), la **consistencia** (no contradecir normas válidas), la **coherencia** (encaje con los principios del ordenamiento) y los **argumentos consecuencialistas** (evaluar las consecuencias de las alternativas).'
    ])
    b.h2('4.4. Alexy y el discurso racional')
    b.p('Robert Alexy (*Theorie der juristischen Argumentation*, 1978; trad. *Teoría de la argumentación jurídica*) concibe el discurso jurídico como un **caso especial del discurso práctico general**, con la particularidad de que está sometido a limitaciones: la ley, el precedente y la dogmática jurídica. Sus aportes más difundidos son:')
    b.ul([
        '**Justificación interna y externa.** La interna controla que la decisión se siga lógicamente de las premisas; la externa, que las premisas sean correctas (normas válidas, hechos probados, interpretaciones justificadas).',
        '**Reglas del discurso racional.** Entre otras: no contradecirse, afirmar solo lo que se cree, y tratar igual los casos iguales en todos los aspectos relevantes (universalidad).',
        '**Formas de argumento.** Los cánones de interpretación (literal o semántico, genético o histórico, sistemático, comparativo y teleológico) más los argumentos dogmáticos, de precedente, prácticos generales y empíricos.',
        '**Ponderación de principios.** En *Teoría de los derechos fundamentales* (1985), propone una «ley de la ponderación»: cuanto mayor es el grado de afectación de un principio, tanto mayor debe ser la importancia de satisfacer el principio contrario. Se estructura en tres pasos: idoneidad, necesidad y proporcionalidad en sentido estricto.'
    ])
    b.h2('4.5. Dworkin y Hart: reglas, principios y casos difíciles')
    b.p('Herbert Hart (*El concepto de derecho*, 1961) explicó que las normas tienen un **núcleo** de significado claro y una **zona de penumbra** (la «textura abierta» del lenguaje), donde el juez debe decidir con cierta discreción. Ronald Dworkin (*Los derechos en serio*, 1977) respondió que, aun en los casos difíciles, el juez no actúa discrecionalmente: decide aplicando **principios** que forman parte del derecho y que se distinguen de las reglas porque no se aplican «todo o nada», sino con diferente peso.')
    b.box('doctrina', 'Reglas y principios', [
        '- **Regla:** se cumple o no se cumple. *Ejemplo:* el plazo para interponer un recurso.',
        '- **Principio:** ordena realizar algo en la mayor medida posible. *Ejemplo:* la buena fe, la protección de la confianza, la tutela judicial efectiva.',
        'Un conflicto entre reglas se resuelve declarando inválida una de ellas o creando una excepción. Un conflicto entre principios se resuelve **ponderando**.'
    ])
    b.h2('4.6. Atienza: tres concepciones de la argumentación')
    b.p('Manuel Atienza (*Las razones del Derecho*, 1991; *El Derecho como argumentación*, 2006) distingue tres perspectivas complementarias:')
    b.table(['Concepción', 'Mira…', 'Se pregunta…'], [
        ['**Formal**', 'La estructura lógica: premisas e inferencias.', '¿Es válido el paso de las premisas a la conclusión?'],
        ['**Material**', 'El contenido de las premisas.', '¿Son verdaderas, justas o correctas?'],
        ['**Pragmática**', 'La interacción entre quienes argumentan.', '¿Persuade? ¿Respeta las reglas del diálogo?'],
    ], [3.2, 6.0, 6.8])
    b.p('Esta clasificación es especialmente útil para los operadores jurídicos: un buen escrito (o una buena sentencia) debe satisfacer las tres exigencias a la vez: **ser lógico, ser correcto y ser convincente**.')
    b.slide(8, 'Cinco teorías para argumentar mejor.')
    b.h2('4.7. Descubrimiento y justificación')
    b.p('Una distinción atraviesa todas las teorías: la que separa el **contexto de descubrimiento** del **contexto de justificación** (Hans Reichenbach, *Experience and Prediction*, 1938). El primero se refiere a **cómo se llegó** a una decisión (intuiciones, experiencia, valores, presiones, información). El segundo, a las **razones que la sostienen** frente a los demás.')
    b.slide(9, 'Descubrir una decisión no es justificarla.')
    b.p('Al derecho le interesa, sobre todo, el segundo. Poco importa cómo se formó la convicción del juez; lo que importa es si las razones expuestas son suficientes, pertinentes y coherentes. Por eso la obligación de fundar se concentra en la sentencia: allí es donde la decisión se vuelve **controlable**.')
    b.box('practico', 'Qué llevarse de estas teorías', [
        '- De **Perelman**: pensar en el auditorio y buscar razones que cualquier persona razonable pueda aceptar.',
        '- De **Toulmin**: mostrar la garantía y anticipar la refutación.',
        '- De **MacCormick**: tratar igual los casos iguales y evaluar la coherencia y las consecuencias.',
        '- De **Alexy**: distinguir lo lógico de lo sustantivo; ponderar con el test de proporcionalidad.',
        '- De **Dworkin**: ante la duda, buscar el principio que mejor justifique el conjunto del derecho.',
        '- De **Atienza**: revisar el argumento desde lo formal, lo material y lo pragmático.'
    ])
