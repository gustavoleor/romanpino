def build(b):
    # ---------------- CAPÍTULO 5
    b.h1('El razonamiento judicial', kicker='Capítulo 5')
    b.p('Juzgar es decidir con razones. Pero no se trata de cualquier decisión: es una decisión **institucional**, que debe resolver un caso concreto aplicando el derecho vigente, respetando las garantías del proceso y exponiendo sus fundamentos para que puedan ser controlados. Este capítulo recorre las etapas de ese razonamiento.')
    b.h2('5.1. El silogismo judicial')
    b.p('El modelo clásico describe la sentencia como un **silogismo**: una premisa mayor (la norma), una premisa menor (los hechos probados) y una conclusión (la decisión). La teoría moderna lo mantiene como **esqueleto lógico**, aunque advierte que no explica lo más difícil: cómo se justifica cada premisa.')
    b.slide(10, 'El silogismo judicial (ejemplo hipotético).')
    b.table(['Elemento', 'Contenido', 'Ejemplo hipotético'], [
        ['**Premisa normativa**', 'La regla de derecho aplicable, ya interpretada.', 'CCyC, art. 1757: la responsabilidad por el riesgo de las cosas es objetiva.'],
        ['**Premisa fáctica**', 'Los hechos que se tienen por probados.', 'El vehículo del demandado embistió a la actora; el daño está acreditado.'],
        ['**Conclusión**', 'La decisión que se sigue de ambas.', 'El demandado debe reparar el daño.'],
    ], [3.6, 5.6, 6.8])
    b.h2('5.2. Justificación interna y justificación externa')
    b.p('Jerzy Wróblewski y Robert Alexy distinguieron dos niveles de control de una decisión:')
    b.ul([
        '**Justificación interna:** ¿la conclusión se sigue lógicamente de las premisas? Controla la coherencia del razonamiento.',
        '**Justificación externa:** ¿las premisas son correctas? Controla que la norma sea válida y esté bien interpretada, y que los hechos estén probados con medios válidos y bien valorados.'
    ])
    b.slide(11, 'Justificación interna y justificación externa.')
    b.box('practico', 'Dónde se pierden los casos', [
        'En la práctica, los errores lógicos groseros son poco frecuentes. Casi todos los agravios exitosos atacan la **justificación externa**: una prueba decisiva no fue valorada, una norma fue mal interpretada, un hecho se tuvo por probado sin sustento suficiente.'
    ])
    b.h2('5.3. Los tres problemas de todo caso')
    b.p('Todo caso judicial plantea, en distinta proporción, tres cuestiones. Conviene identificarlas con claridad antes de redactar:')
    b.ol([
        '**Problema de hecho:** qué ocurrió y cómo se prueba.',
        '**Problema normativo:** qué norma rige, si está vigente y cómo debe interpretarse.',
        '**Problema de calificación (subsunción):** si los hechos probados encajan en el supuesto de la norma.'
    ])
    b.slide(12, 'Tres problemas de todo caso: hechos, norma y calificación.')
    b.p('Cuando los tres problemas son sencillos, estamos ante un **caso fácil**: alcanza con la deducción. Cuando alguno es discutible —hechos dudosos, norma ambigua, laguna o conflicto entre principios— estamos ante un **caso difícil**, que exige justificar las premisas con argumentos adicionales.')
    b.h2('5.4. Los hechos y la prueba')
    b.p('Los hechos no «están» en el expediente: se **reconstruyen** a partir de la prueba. Esa reconstrucción es una tarea de razonamiento con tres pasos: **admitir** la prueba (que sea legal y pertinente), **valorarla** (según el sistema de apreciación vigente) y **concluir** qué hechos se tienen por acreditados.')
    b.p('En el proceso civil cordobés, el Código Procesal Civil y Comercial (Ley 8465) establece que, salvo disposición legal en contrario, los tribunales **forman su convicción respecto de la prueba de conformidad con las reglas de la sana crítica**, y que no tienen el deber de expresar la valoración de todas las pruebas producidas, sino únicamente la de las que fueren **esenciales y decisivas** para el fallo (art. 327).')
    b.box('norma', 'CPCC de Córdoba, art. 327 (segundo párrafo)', [
        '*«Salvo disposición legal en contrario, los tribunales formarán su convicción respecto de la prueba, de conformidad con las reglas de la sana crítica. No tendrán el deber de expresar en la sentencia la valoración de todas las pruebas producidas, sino únicamente de las que fueren esenciales y decisivas para el fallo de la causa.»*',
        'Fuente: Ley 8465 de Córdoba, texto consultado en JurisprudenciaARG.'
    ])
    b.p('La **sana crítica racional** no es libertad para decidir según la intuición. Exige que la conclusión sobre los hechos pueda justificarse mediante la lógica, la experiencia y el conocimiento científico, y que el tribunal lo explique. En materia penal, el Código Procesal Penal de Córdoba (Ley 8123) agrega una regla de decisión frente a la incertidumbre:')
    b.box('norma', 'CPP de Córdoba, art. 406 (cuarto párrafo)', [
        '*«En caso de duda sobre las cuestiones de hecho se estará a lo más favorable al imputado.»*'
    ])
    b.h3('Indicios y presunciones')
    b.p('Cuando no existe prueba directa, el tribunal razona a partir de **indicios**: hechos probados de los que se infiere otro hecho. Es un razonamiento abductivo e inductivo que será tanto más fuerte cuanto más numerosos, graves, precisos y concordantes sean los indicios, y cuanto menos plausibles sean las explicaciones alternativas.')
    b.box('practico', 'Prueba indiciaria: cinco preguntas', [
        '- ¿Cada indicio está probado por un medio válido?',
        '- ¿Cada uno apunta, por sí solo, hacia la hipótesis?',
        '- ¿Se consideraron todos en conjunto y no uno por uno?',
        '- ¿Existe una explicación alternativa razonable?',
        '- ¿La sentencia la descartó con razones?'
    ])
    b.h3('Carga de la prueba y estándares de convicción')
    b.p('Todo razonamiento probatorio responde a dos preguntas: **¿quién debe probar?** y **¿cuánta prueba hace falta?** La primera se vincula con la **carga de la prueba**: quien afirma un hecho constitutivo de su pretensión debe acreditarlo, y quien opone un hecho extintivo, impeditivo o modificativo debe acreditar este último. La segunda se vincula con el **estándar de convicción**, que no es idéntico en todos los procesos.')
    b.table(['Ámbito', 'Idea general del estándar', 'Regla que lo expresa (Córdoba)'], [
        ['**Civil y comercial**', 'La conclusión debe ser la más razonable a la luz de la prueba, valorada según la sana crítica.', 'CPCC, art. 327: sana crítica; deber de valorar la prueba esencial y decisiva.'],
        ['**Penal**', 'Para condenar se requiere certeza sobre los hechos; la duda debe resolverse a favor del imputado.', 'CPP, art. 406: «En caso de duda sobre las cuestiones de hecho se estará a lo más favorable al imputado.»'],
    ], [3.4, 6.8, 5.8])
    b.p('Distinguir ambos planos es útil en la argumentación: una cosa es sostener que el hecho **no fue probado** (falta de prueba suficiente) y otra, muy distinta, que **fue desvirtuado** (existe prueba de que no ocurrió). El recurso exitoso suele identificar con precisión cuál de las dos afirma.')
    b.h2('5.5. La norma: elegir, interpretar y aplicar')
    b.p('Fijados los hechos, hay que determinar la norma. Esto supone **elegir** la norma aplicable (rama del derecho, jerarquía, vigencia temporal), **interpretarla** y **aplicarla** al caso. Los artículos 1, 2 y 3 del CCyC ofrecen una guía de gran utilidad práctica, que la doctrina suele extender, con la cautela debida, a otras ramas del derecho.')
    b.slide(13, 'Interpretar: arts. 1, 2 y 3 del Código Civil y Comercial.')
    b.box('norma', 'CCyC, arts. 1 y 2 (texto literal)', [
        '**Art. 1.** *«Los casos que este Código rige deben ser resueltos según las leyes que resulten aplicables, conforme con la Constitución Nacional y los tratados de derechos humanos en los que la República sea parte. A tal efecto, se tendrá en cuenta la finalidad de la norma. […]»*',
        '**Art. 2.** *«La ley debe ser interpretada teniendo en cuenta sus palabras, sus finalidades, las leyes análogas, las disposiciones que surgen de los tratados sobre derechos humanos, los principios y los valores jurídicos, de modo coherente con todo el ordenamiento.»*'
    ])
    b.p('Del artículo 2 surgen los métodos tradicionales, que conviene combinar en lugar de aplicarlos aisladamente:')
    b.table(['Método', 'Pregunta', 'Ejemplo ilustrativo'], [
        ['**Literal o gramatical** («sus palabras»)', '¿Qué dice el texto, en su sentido corriente o técnico?', 'Qué significa «plazo» o «cosa» en la norma.'],
        ['**Teleológico** («sus finalidades»)', '¿Para qué fue dictada la norma?', 'Qué problema quiso resolver el legislador.'],
        ['**Analógico** («leyes análogas»)', '¿Cómo se resuelven casos semejantes?', 'Aplicar por semejanza una solución prevista para un caso afín.'],
        ['**Sistemático** («coherente con todo el ordenamiento»)', '¿Cómo encaja con el resto del sistema?', 'Armonizar la norma con otras del mismo Código.'],
        ['**Conforme a la Constitución y a los tratados**', '¿Cuál de las lecturas posibles es compatible con los derechos fundamentales?', 'Preferir la interpretación que preserve un derecho constitucional.'],
        ['**Histórico**', '¿Qué dijeron los antecedentes y debates?', 'Fundamentos del proyecto de ley.'],
    ], [4.6, 5.6, 5.8])
    b.h3('Cuando la norma no alcanza')
    b.p('Existen tres situaciones en las que la sola lectura de la norma no basta:')
    b.ul([
        '**Antinomia:** dos normas incompatibles. Se resuelve con criterios de **jerarquía** (prevalece la superior), **temporalidad** (la posterior deroga a la anterior) y **especialidad** (la especial prevalece sobre la general).',
        '**Laguna:** no hay norma para el caso. Se acude a la analogía, a los principios y a los valores jurídicos (art. 2 del CCyC).',
        '**Indeterminación:** el texto usa conceptos abiertos (buena fe, razonabilidad, interés superior). Se concretan atendiendo a la finalidad, al contexto y a los precedentes.'
    ])
    b.slide(14, 'Cuando la norma no alcanza: antinomias, lagunas e indeterminación.')
    b.box('atencion', 'La norma cambia', [
        'El texto de las normas puede variar en el tiempo. A modo de ejemplo, el artículo 9 de la Ley de Contrato de Trabajo (principio de la norma más favorable) figura sustituido por el artículo 3 de la Ley 27.802 (B.O. 6/3/2026), según el texto consultado en JurisprudenciaARG. Verifique siempre qué texto rige para el hecho que juzga o litiga.'
    ])
    b.h2('5.6. Ponderar principios en conflicto')
    b.p('Cuando dos principios jurídicos —por ejemplo, la libertad de expresión y el derecho al honor— apuntan en direcciones opuestas, el razonamiento no es deductivo sino de **ponderación**. Alexy propone un método estructurado, llamado **test de proporcionalidad**, con tres pasos sucesivos:')
    b.ol([
        '**Idoneidad:** la medida que restringe un principio debe ser apta para favorecer al otro.',
        '**Necesidad:** no debe existir una alternativa menos gravosa que logre un resultado equivalente.',
        '**Proporcionalidad en sentido estricto:** el grado de afectación de un principio debe estar justificado por la importancia de satisfacer el otro.'
    ])
    b.slide(15, 'Ponderar principios en conflicto: el test de proporcionalidad.')
    b.box('ejemplo', 'Cómo se expresa una ponderación', [
        'Una buena ponderación **no dice** «prevalece X porque es más importante». **Dice**: (1) qué principios están en juego; (2) cuál es el grado de afectación de cada uno en el caso concreto; (3) qué razones sostienen que una restricción es idónea y necesaria; y (4) por qué el beneficio justifica el costo.',
        '*Ejemplo didáctico, sin referencia a un caso real.*'
    ])
    b.h2('5.7. Las consecuencias y la coherencia')
    b.p('En los casos difíciles, el juez puede apoyarse en argumentos **consecuencialistas** (qué ocurriría si la solución se generalizara) y **de coherencia** (cómo encaja con el resto del ordenamiento y con las decisiones anteriores). Estos argumentos son legítimos, pero deben usarse con cautela: la consecuencia invocada debe ser **probable, relevante y jurídicamente admisible**, y no sustituir a la norma.')
    b.h2('5.8. El precedente: seguir, distinguir y apartarse')
    b.p('Decidir como se decidió en casos anteriores satisface la exigencia de **universalidad** (tratar igual lo igual) y la seguridad jurídica. Pero un precedente no se aplica mecánicamente. Quien lo invoca debe mostrar **por qué el caso presente es relevantemente igual**; quien lo resiste puede **distinguirlo** (señalar una diferencia relevante) o, si su rango lo permite, **apartarse** de él con razones expresas.')
    b.table(['Operación', 'Qué requiere', 'Pregunta de control'], [
        ['**Seguir**', 'Identificar la razón de la decisión anterior y mostrar identidad relevante con el caso.', '¿Los hechos y la cuestión jurídica son equivalentes?'],
        ['**Distinguir**', 'Señalar una diferencia fáctica o jurídica que justifique otra solución.', '¿La diferencia es relevante o accidental?'],
        ['**Apartarse**', 'Exponer razones nuevas, más fuertes que las del precedente.', '¿Se responde a los fundamentos del fallo anterior?'],
    ], [3.2, 7.2, 5.6])
    b.p('La **uniformidad de la interpretación** tiene reflejo procesal en Córdoba: el recurso de casación civil procede si el fallo se funda en una interpretación de la ley contraria a la hecha, dentro de los cinco años anteriores, por el propio tribunal de la causa, por el Tribunal Superior de Justicia, un tribunal de apelación en lo civil y comercial u otro tribunal de apelación o de instancia única de la Provincia (CPCC, art. 383, inc. 3), o si contraría la última interpretación de la ley hecha por el Tribunal Superior de Justicia (art. 383, inc. 4). Quien invoque este motivo deberá acompañar copia de la resolución de la que surge la contradicción o citar con precisión la publicación donde fue reproducida (art. 385).')
    b.box('practico', 'Usar bien un precedente', [
        '- Léalo **completo**, no solo el sumario.',
        '- Identifique su **razón de decidir** y distíngala de los comentarios laterales.',
        '- Muestre la **analogía fáctica** con su caso, punto por punto.',
        '- Anticipe y responda las diferencias que la contraria señalará.',
        '- Cite fecha, tribunal y expediente: el lector debe poder encontrarlo.'
    ])
    b.h2('5.9. Cómo se escribe una buena sentencia')
    b.p('Escribir una sentencia es, ante todo, **explicar una decisión**. Aunque las estructuras varían según el fuero, un orden eficaz de exposición es el siguiente:')
    b.ol([
        '**Objeto del litigio:** qué se pide y por qué, en pocas líneas.',
        '**Hechos relevantes:** los controvertidos y los no controvertidos.',
        '**Cuestiones a resolver:** enunciadas de manera expresa, en el orden lógico de la decisión.',
        '**Análisis de cada cuestión:** hechos probados, derecho aplicable, interpretación y subsunción, con respuesta a los argumentos decisivos de las partes.',
        '**Decisión (parte dispositiva):** clara, completa y congruente con lo pedido y con lo considerado.'
    ])
    b.box('practico', 'Reglas de estilo', [
        '- Una idea por párrafo; oraciones cortas; verbos activos.',
        '- Definir los términos técnicos dudosos.',
        '- Evitar fórmulas de remisión vacías («atento a las constancias de autos»).',
        '- Citar solo lo necesario; transcribir solo lo decisivo.',
        '- Dar siempre la **razón** de cada conclusión.'
    ])

    # ---------------- CAPÍTULO 6
    b.h1('El deber de fundar y la arbitrariedad', kicker='Capítulo 6')
    b.p('El deber de fundar las decisiones judiciales tiene fuente constitucional, convencional y legal. Este capítulo se concentra en la normativa de la Provincia de Córdoba y en la jurisprudencia verificada sobre los vicios más frecuentes, para que el lector pueda **prevenirlos en sus escritos y detectarlos en los ajenos**.')
    b.h2('6.1. Marco normativo')
    b.slide(16, 'El deber de fundar en Córdoba: normas aplicables.')
    b.table(['Norma', 'Qué dispone (texto verificado)'], [
        ['**CCyC, art. 3**', '«El juez debe resolver los asuntos que sean sometidos a su jurisdicción mediante una decisión razonablemente fundada.»'],
        ['**Constitución de Córdoba, art. 155**', 'Los magistrados y funcionarios judiciales «deben resolver las causas dentro de los plazos fatales que las leyes procesales establezcan, con fundamentación lógica y legal».'],
        ['**CPCC (Ley 8465), art. 326**', '«Toda decisión definitiva deberá tener fundamentación lógica y legal, bajo pena de nulidad.»'],
        ['**CPCC, art. 327**', 'La sentencia debe contener decisión expresa conforme a la acción deducida; la prueba se valora según las reglas de la sana crítica; no es necesario expresar la valoración de todas las pruebas, sino de las esenciales y decisivas.'],
        ['**CPCC, art. 383, inc. 1**', 'El recurso de casación procede si la decisión se dictó «violando los principios de congruencia o de fundamentación lógica y legal», o con violación de las formas y solemnidades del procedimiento o de la sentencia.'],
        ['**CPP (Ley 8123), art. 142**', '«El Tribunal deberá fundamentar, bajo pena de nulidad, las sentencias y los autos.»'],
        ['**CPP, art. 408, incs. 2 y 3**', 'La sentencia debe contener el voto de los jueces sobre cada cuestión, «con exposición concisa de los motivos de hecho y de derecho en que se basen», y la «determinación precisa y circunstanciada del hecho que el Tribunal estime acreditado».'],
    ], [4.4, 11.6])
    b.p('A nivel nacional, la Constitución consagra la **inviolabilidad de la defensa en juicio** (art. 18: *«Es inviolable la defensa en juicio de la persona y de los derechos»*), de la que la jurisprudencia deduce el derecho a obtener una sentencia fundada. La Corte Suprema ha vinculado expresamente la falta de fundamentación idónea con una violación de la garantía del debido proceso del artículo 18.')
    b.h2('6.2. Qué significa «fundamentación lógica y legal»')
    b.p('La fórmula tradicional de los códigos cordobeses reúne dos exigencias:')
    b.ul([
        '**Fundamentación lógica:** el razonamiento debe ser coherente. No puede contradecirse, saltar pasos ni extraer conclusiones que no se siguen de las premisas. Es la **justificación interna** de la que habló el Capítulo 5.',
        '**Fundamentación legal:** la decisión debe apoyarse en derecho vigente y aplicable, correctamente interpretado, y en hechos efectivamente probados. Es la **justificación externa**.'
    ])
    b.p('A ellas se suma la **congruencia**: la sentencia debe decidir sobre lo que se pidió, ni más (*ultra petita*), ni algo distinto (*extra petita*), ni menos (*citra petita*).')
    b.h2('6.3. La sentencia arbitraria')
    b.p('La doctrina de la **arbitrariedad de sentencias**, elaborada por la Corte Suprema de Justicia de la Nación, permite revisar por vía extraordinaria las decisiones que carecen de fundamentación mínima. No es una instancia ordinaria más: procede en casos excepcionales, cuando la sentencia no es una derivación razonada del derecho vigente con aplicación a las circunstancias comprobadas de la causa.')
    b.slide(17, 'La sentencia arbitraria: modalidades frecuentes.')
    b.p('Entre las modalidades habituales que describe la doctrina y la práctica judicial se encuentran:')
    b.table(['Modalidad', 'Descripción', 'Ejemplo'], [
        ['**Fundamentación aparente**', 'La sentencia contiene afirmaciones dogmáticas, fórmulas genéricas o remisiones vacías que no explican el porqué.', '«Surge de las constancias de autos que corresponde…» sin indicar cuáles.'],
        ['**Omisión de lo decisivo**', 'No se tratan argumentos o pruebas conducentes para resolver.', 'Se resuelve sin considerar una pericia que contradice la tesis adoptada.'],
        ['**Incongruencia**', 'Se resuelve algo distinto de lo pedido, o se omite resolver algo pedido.', 'Se condena por un concepto no reclamado.'],
        ['**Contradicción**', 'La sentencia afirma y niega lo mismo, o sus fundamentos son incompatibles con la parte dispositiva.', 'Se tiene por probado un hecho en un considerando y se lo niega en otro.'],
        ['**Apartamiento de las constancias**', 'Se afirma como probado lo que no surge del expediente, o se niega lo que sí surge.', 'Se tiene por inexistente un documento agregado.'],
    ], [3.8, 6.8, 5.4])
    b.box('fallo', 'CSJN, «S., J. C. s/ recurso extraordinario federal», 23/09/2026 (CSJ 1315/2023/RH1)', [
        'La Corte hizo lugar a la queja y dejó sin efecto la sentencia de un superior tribunal provincial que había declarado inadmisible un recurso de casación de la querella contra una absolución. Expresó:',
        '*«… la corte provincial, al no habilitar su instancia para tratar el recurso de casación que planteaba fundadamente la arbitrariedad de la absolución dictada por el Tribunal de Impugnación, brindó una respuesta dogmática y meramente aparente por la que eludió examinar en forma efectiva si —como planteó el recurrente— mediaba dicha cuestión federal …»* (consid. 4°).',
        'Y agregó que, aunque las decisiones que declaran improcedentes los recursos locales no justifican en principio la apelación extraordinaria, cabe hacer excepción *«cuando la sentencia frustra la vía utilizada por el justiciable sin fundamentación idónea o suficiente, lo que se traduce en una violación de la garantía del debido proceso consagrada en el artículo 18 de la Constitución Nacional»* (consid. 3°).',
        'Texto literal consultado en JurisprudenciaARG. Ficha: https://jurisprudenciaarg.com/fallos/1477459-s-j-c-s-recurso-extraordinario-federal'
    ])
    b.p('**Lección práctica:** una respuesta que enuncia fórmulas («se cumplió con la revisión amplia exigible», «el recurso no permite valorar prueba») sin examinar efectivamente el agravio planteado equivale, para la Corte, a **no responder**. Quien recurre debe plantear el agravio de manera concreta y fundada; quien resuelve debe **hacerse cargo** de él.')
    b.h2('6.4. Congruencia y casación civil en Córdoba')
    b.p('El Código Procesal Civil y Comercial de Córdoba permite recurrir en casación una decisión dictada «violando los principios de congruencia o de fundamentación lógica y legal» (art. 383, inc. 1). El escrito de interposición debe contener, bajo sanción de inadmisibilidad, **el motivo en que se basa y los argumentos sustentadores de cada motivo** (art. 385). Esto significa que el agravio no puede limitarse a afirmar que la sentencia carece de fundamentación: debe **demostrar dónde**.')
    b.box('practico', 'Cómo plantear un agravio por falta de fundamentación', [
        '- **Ubicar** el pasaje exacto de la sentencia que se impugna.',
        '- **Calificar** el vicio (aparente, omisión de prueba decisiva, incongruencia, contradicción).',
        '- **Mostrar** qué prueba, argumento o norma se omitió, y por qué era decisivo.',
        '- **Explicar** cómo habría cambiado la solución de haberse considerado.',
        '- **Citar** la norma procesal aplicable (CPCC, art. 383, inc. 1) y, en su caso, el precedente.'
    ])
    b.h2('6.5. El control de constitucionalidad de oficio')
    b.p('Otro aspecto del razonamiento judicial es el control de **constitucionalidad y convencionalidad**: la posibilidad de que el juez deje de aplicar una norma por ser incompatible con la Constitución o con los tratados de derechos humanos. El artículo 1 del CCyC ya exige resolver los casos «conforme con la Constitución Nacional y los tratados de derechos humanos en los que la República sea parte».')
    b.slide(18, 'Control de constitucionalidad de oficio: «Pace c/ Deheza».')
    b.box('fallo', 'CSJN, «Pace, Daniel Fernando c/ Deheza S.A. s/ despido», 10/12/2013 (P. 786. XLVII. RHE)', [
        'En un recurso de queja por denegación del recurso extraordinario, la Corte consideró, respecto de los planteos relativos a la atribución de los jueces de controlar de oficio la constitucionalidad de las normas:',
        '*«… resulta de aplicación la doctrina establecida en el precedente “Rodríguez Pereyra, Jorge Luis y otra c/ Ejército Argentino” (Fallos: 335:2333), a cuyos fundamentos y conclusiones cabe remitir, en lo pertinente, por razones de brevedad.»*',
        'Texto literal consultado en JurisprudenciaARG. Ficha: https://jurisprudenciaarg.com/fallos/1507752-pace-daniel-fernando-c-deheza-s-a-s-despido',
        '*Nota:* esta sentencia remite a «Rodríguez Pereyra» pero no reproduce su contenido. Para conocer los requisitos y límites de esa doctrina, lea el fallo remitido antes de invocarlo.'
    ])
    b.p('El deber de fundar adquiere aquí su máxima exigencia: apartarse de una ley por inconstitucional es una decisión grave, que requiere **razones explícitas** sobre el conflicto normativo, la imposibilidad de una interpretación conforme y el perjuicio concreto al derecho invocado.')
    b.h2('6.6. Sentencia penal: motivación, duda y perspectiva de género')
    b.p('En materia penal, el Código Procesal Penal de Córdoba exige fundamentar sentencias y autos bajo pena de nulidad (art. 142) y detalla el contenido de la sentencia (art. 408). Dos precedentes verificados muestran cómo se articulan estas exigencias con la valoración de la prueba:')
    b.box('fallo', 'TSJ de Córdoba, Sala Penal, «González Salmentón, Mauricio p.s.a. lesiones leves calificadas, etc. – Recurso de casación», 15/04/2025 (CBA-89899)', [
        'La Sala Penal rechazó el recurso de casación de la defensa. Según el sumario de la sentencia, la valoración probatoria y la motivación del tribunal de juicio fueron conformes a la **sana crítica racional**, con **perspectiva de género**, al tratar la retractación de la víctima en el debate y afirmar la credibilidad de su primera declaración.',
        'Ficha: https://jurisprudenciaarg.com/fallos/1739411-gonzalez-salmenton-mauricio-p-s-a-lesiones-leves-calificadas-etc-recurso-de-casacion',
        '*Esta síntesis no es cita textual. Para citar literalmente, consulte el texto íntegro del fallo.*'
    ])
    b.box('fallo', 'CSJN, «Verón, Matías s/ impugnación extraordinaria», 07/05/2026 (CSJ 348/2023/RH1)', [
        'La mayoría hizo lugar a la queja, declaró procedente el recurso extraordinario y dejó sin efecto la sentencia. Consideró que el caso imponía *«verificar la debida diligencia reforzada que caber observarse en hechos cometidos en un contexto de género»*, que incluye una instancia de revisión por arbitrariedad. Hubo disidencia de la Presidencia y la Vicepresidencia, por falta de fundamentación autónoma del recurso extraordinario (art. 15, ley 48).',
        'Texto literal consultado en JurisprudenciaARG. Ficha: https://jurisprudenciaarg.com/fallos/1478371-veron-matias-s-impugnacion-extraordinaria'
    ])
    b.p('Ambos pronunciamientos muestran que la **motivación** no es un requisito formal: exige explicar cómo se valoró la prueba, qué se descartó y por qué, y que en ciertos contextos (violencia de género) se refuerza el deber de diligencia y el escrutinio posterior.')

    b.h2('6.7. Método de lectura de una sentencia en siete pasos')
    b.p('Para detectar vicios de fundamentación conviene leer una sentencia con método, y no de corrido. Siete pasos ordenados:')
    b.ol([
        '**Identificar la decisión:** ¿qué se resolvió, exactamente? (parte dispositiva).',
        '**Identificar las cuestiones:** ¿qué preguntas debía responder el tribunal?',
        '**Subrayar los hechos que se tuvieron por probados** y señalar con qué prueba se sostuvo cada uno.',
        '**Identificar la norma aplicada** y verificar su vigencia y su correcta cita.',
        '**Revisar la interpretación:** ¿se explicó el porqué de la lectura elegida?',
        '**Buscar los argumentos de las partes** que fueron decisivos y comprobar que la sentencia los trató.',
        '**Verificar la congruencia** entre lo pedido, lo considerado y lo resuelto.'
    ])
    b.box('practico', 'Resultado del método', [
        'Si en alguno de los pasos 3 a 7 falta algo, ahí está el agravio. La clave es **formularlo con precisión**: indicar el pasaje, el vicio, lo que se omitió y por qué era decisivo (plantilla del Capítulo 8).'
    ])
