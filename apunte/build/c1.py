def build(b):
    # ---------------- CAPÍTULO 1
    b.h1('Por qué razonar y argumentar', kicker='Capítulo 1')
    b.p('Todo conflicto jurídico termina, tarde o temprano, en una pregunta sencilla: **¿por qué?** ¿Por qué corresponde pagar? ¿Por qué se rechaza el reclamo? ¿Por qué se condena, se absuelve o se manda a cumplir? Quien litiga responde esa pregunta con razones para convencer; quien juzga la responde con razones para justificar. En ambos casos, el derecho no se agota en conocer las normas: exige **usarlas con razones**.')
    b.p('Este apunte propone un recorrido práctico y ordenado. Parte de lo más básico —qué es razonar— y llega a lo que más importa en la tarea diaria de los tribunales y de los estudios jurídicos: cómo se construye, se controla y se impugna una decisión fundada. Los conceptos se acompañan con ejemplos, esquemas, casos resueltos paso a paso y veintitrés filminas que resumen cada tema.')
    b.h2('1.1. Tres planos que conviene no confundir')
    b.p('Con frecuencia se usan como sinónimos tres palabras que designan cosas distintas:')
    b.ul([
        '**Razonar** es una operación del pensamiento: partir de ciertas afirmaciones (premisas) y llegar a otra (conclusión) mediante una inferencia. Puede hacerse en silencio y a solas.',
        '**Argumentar** es una práctica social: ofrecer razones a otra persona —el juez, la contraparte, el tribunal de alzada— para que acepte una conclusión o para responder a una objeción. Supone un auditorio.',
        '**Razonar judicialmente** es justificar una decisión que obliga a las partes. A diferencia del razonamiento privado, aquí hay un **deber jurídico** de fundar y un **control** posterior de esa fundamentación.'
    ])
    b.slide(1, 'El mapa del apunte: razonar, argumentar y decidir.')
    b.h2('1.2. El deber de fundar: el punto de partida')
    b.p('La obligación de fundar las decisiones judiciales no es una cortesía profesional. Está en la ley. El artículo 3 del Código Civil y Comercial de la Nación (CCyC) establece:')
    b.quote('«El juez debe resolver los asuntos que sean sometidos a su jurisdicción mediante una decisión razonablemente fundada.»', 'CCyC (Ley 26.994), art. 3 — texto verificado en JurisprudenciaARG / Infoleg')
    b.p('La Constitución de la Provincia de Córdoba va en la misma dirección. Su artículo 155 dispone que los magistrados y funcionarios judiciales **«deben resolver las causas dentro de los plazos fatales que las leyes procesales establezcan, con fundamentación lógica y legal»**. Y los códigos procesales cordobeses sancionan con **nulidad** la falta de fundamentación (CPCC, art. 326; CPP, art. 142), como se verá en el Capítulo 6.')
    b.p('De allí una consecuencia práctica: quien conoce cómo se construye una buena fundamentación puede **escribir mejores sentencias, mejores demandas y mejores recursos**, y puede detectar con rapidez los vicios que hacen caer una decisión.')
    b.h2('1.3. Un ejemplo para empezar')
    b.box('caso', 'La sentencia que dice mucho y explica poco', [
        'Una demanda por daños reclama la reparación de un choque. La sentencia concluye: *«Atento a las constancias de autos y a la prueba rendida, corresponde hacer lugar a la demanda»*. No indica qué prueba, qué hechos tuvo por acreditados ni qué norma aplicó.',
        '**¿Qué falla?** La conclusión puede ser acertada, pero el lector no puede saber **por qué**. Ni la parte vencida puede criticarla con precisión, ni el tribunal superior puede controlarla. Es el modelo típico de una fundamentación aparente (Capítulo 6).',
        '*Este ejemplo es hipotético y está pensado para fines didácticos.*'
    ])
    b.h2('1.4. Cómo está organizado este apunte')
    b.table(['Capítulo', 'Contenido', 'Para qué sirve'], [
        ['2. El razonamiento', 'Lógica básica: deducción, inducción, abducción, validez.', 'Entender la estructura de cualquier razón.'],
        ['3. La argumentación', 'Anatomía del argumento, Toulmin, objeciones y falacias.', 'Armar y evaluar argumentos.'],
        ['4. Las teorías', 'Perelman, Toulmin, MacCormick, Alexy, Dworkin, Atienza.', 'Contar con un marco para casos complejos.'],
        ['5. El razonamiento judicial', 'Silogismo judicial, hechos, interpretación, ponderación.', 'Comprender cómo decide (y cómo debe justificar) un juez.'],
        ['6. El deber de fundar', 'Normas de Córdoba, arbitrariedad, control de oficio.', 'Prevenir y atacar vicios de fundamentación.'],
        ['7. Casos prácticos', 'Ocho casos hipotéticos resueltos paso a paso.', 'Aplicar todo lo anterior.'],
        ['8. Guía práctica', 'Listas de control, plantillas y errores frecuentes.', 'Uso profesional inmediato.'],
    ], [3.6, 7.0, 5.4])
    b.box('atencion', 'Cómo leer este apunte', [
        '- Los **casos hipotéticos** están rotulados como tales; no corresponden a expedientes reales.',
        '- Las **normas** y los **fallos** citados fueron consultados en JurisprudenciaARG (normativa nacional, de Córdoba y jurisprudencia de fuentes oficiales). Las citas entre comillas reproducen el texto verificado. El detalle está en el Anexo.',
        '- La **doctrina** se cita por obras clásicas, sin transcripciones. Antes de citar a un autor en un escrito, verifique la edición y la paginación.',
        '- Las normas se modifican. Compruebe siempre su vigencia a la fecha del hecho y a la fecha de la sentencia.'
    ])

    # ---------------- CAPÍTULO 2
    b.h1('El razonamiento', kicker='Capítulo 2')
    b.p('La lógica no es un lujo académico. Es la herramienta con la que se comprueba si una razón realmente sostiene lo que dice sostener. Este capítulo presenta, sin tecnicismos innecesarios, las ideas mínimas que todo operador jurídico debería manejar.')
    b.h2('2.1. Enunciados, premisas y conclusiones')
    b.p('Un **enunciado** es una oración que afirma algo. Un **argumento** es un conjunto de enunciados en el que uno —la **conclusión**— se presenta como apoyado por los otros —las **premisas**—. El paso de unas a otra es la **inferencia**.')
    b.slide(2, '¿Qué es razonar? Premisas, inferencia y conclusión.')
    b.p('En derecho conviene distinguir dos clases de enunciados, porque se justifican de modo diferente:')
    b.table(['Clase', 'Qué hace', 'Ejemplo', 'Cómo se justifica'], [
        ['**Descriptivo**', 'Afirma cómo son los hechos.', '«El demandado cruzó con semáforo en rojo.»', 'Con prueba.'],
        ['**Prescriptivo (normativo)**', 'Ordena, prohíbe o permite.', '«Toda persona responde por el daño causado por el riesgo o vicio de las cosas.»', 'Con una norma válida e interpretada.'],
        ['**Valorativo**', 'Califica algo como bueno, justo o razonable.', '«La conducta fue negligente.»', 'Con criterios explícitos.'],
    ], [3.2, 3.8, 5.6, 3.4])
    b.p('Una sentencia combina las tres clases. De allí que se la pueda criticar por tres flancos: **los hechos** (prueba), **las normas** (interpretación) y **las valoraciones** (razonabilidad).')
    b.h2('2.2. Deducción: de lo general a lo particular')
    b.p('En un argumento **deductivo** la conclusión se sigue necesariamente de las premisas: si estas son verdaderas, aquella no puede ser falsa. Es el esquema clásico de la aplicación de la ley.')
    b.box('ejemplo', 'Deducción judicial elemental', [
        '**Premisa 1 (norma):** *«Toda persona responde por el daño causado por el riesgo o vicio de las cosas»* (CCyC, art. 1757).',
        '**Premisa 2 (hecho):** Un automotor en movimiento es una cosa riesgosa, y el vehículo del demandado causó el daño.',
        '**Conclusión:** El demandado responde por el daño.'
    ])
    b.p('Las **formas válidas** más usadas son tres:')
    b.ul([
        '***Modus ponens*** (afirmar el antecedente): *Si A, entonces B. Ocurre A. Luego, B.* Ejemplo: si se acredita el daño y el factor de atribución, hay deber de reparar; se acreditaron ambos; hay deber de reparar.',
        '***Modus tollens*** (negar el consecuente): *Si A, entonces B. No B. Luego, no A.* Ejemplo: si hubiera habido notificación válida, constaría la cédula diligenciada; no consta; luego, no hubo notificación válida.',
        '**Silogismo hipotético**: *Si A, entonces B. Si B, entonces C. Luego, si A, entonces C.* Permite encadenar consecuencias jurídicas.'
    ])
    b.p('Y existen dos **formas inválidas** que se cuelan con frecuencia en los escritos:')
    b.table(['Falacia formal', 'Esquema', 'Por qué falla'], [
        ['**Afirmación del consecuente**', 'Si A, entonces B. Ocurre B. Luego, A.', 'B puede tener otras causas. «Si hubo despido injustificado, hay reclamo; hay reclamo; luego, hubo despido injustificado.»'],
        ['**Negación del antecedente**', 'Si A, entonces B. No A. Luego, no B.', 'B puede ocurrir por otra vía. «Si hubo contrato, hay deuda; no hubo contrato; luego, no hay deuda» (podría haber deuda por otra causa).'],
    ], [4.0, 5.2, 6.8])
    b.h2('2.3. Validez y solidez')
    b.p('Un argumento es **válido** cuando la conclusión se sigue de las premisas, aunque estas sean falsas. Es **sólido** cuando, además de válido, tiene premisas verdaderas. Esta distinción es decisiva en el proceso: una sentencia puede ser formalmente impecable y estar equivocada porque la premisa fáctica carece de prueba o porque la norma elegida no era aplicable.')
    b.slide(3, 'Validez no es verdad: cuatro combinaciones posibles.')
    b.box('practico', 'Aplicación al recurso', [
        'Cuando se impugna una sentencia, conviene identificar **dónde** está la falla: en la **lógica** (la conclusión no se sigue), en la **norma** (error de derecho) o en los **hechos** (premisa fáctica sin sustento o con valoración errónea). Cada falla exige un tipo de agravio diferente.'
    ])
    b.h2('2.4. Inducción: de los casos a la regla')
    b.p('En el razonamiento **inductivo** se pasa de casos particulares a una generalización. La conclusión no es necesaria, sino **probable**: cuantos más casos relevantes y variados la respalden, más fuerte será.')
    b.box('ejemplo', 'Inducción jurisprudencial', [
        'Un letrado reúne diez sentencias de una misma Cámara que, ante hechos semejantes, adoptan el mismo criterio de cuantificación. Infiere que existe una **línea jurisprudencial**. La inferencia es razonable, pero no infalible: basta un precedente posterior que se aparte, o una diferencia relevante entre los casos, para debilitarla.'
    ])
    b.p('Para que una inducción sea fuerte, conviene preguntarse: ¿los casos son suficientes?, ¿son representativos?, ¿hay casos contrarios que se hayan ignorado?, ¿las semejanzas son relevantes o meramente accidentales?')
    b.h2('2.5. Abducción: la mejor explicación')
    b.p('La **abducción** (o inferencia a la mejor explicación) parte de un efecto observado y propone la hipótesis que mejor lo explica. Fue sistematizada por el filósofo estadounidense Charles S. Peirce. Es el razonamiento propio de la investigación: del hecho conocido (el resultado) hacia el hecho desconocido (la causa).')
    b.box('ejemplo', 'Abducción en la prueba indiciaria', [
        'Se conoce que un trabajador dejó de recibir tareas, que su puesto fue ocupado por otra persona y que nunca se le comunicó formalmente su desvinculación. La hipótesis que mejor explica esos tres indicios es que el empleador resolvió prescindir de sus servicios. La conclusión es una **hipótesis**: debe contrastarse con el resto de la prueba y puede ser refutada.',
        '*Ejemplo hipotético.*'
    ])
    b.slide(4, 'Tres formas de razonar: deducción, inducción y abducción.')
    b.p('Las tres formas se complementan. Un buen razonamiento forense suele comenzar con una **abducción** (planteo de la hipótesis de los hechos), continuar con una **inducción** (búsqueda de reglas y precedentes) y terminar con una **deducción** (aplicación de la regla a los hechos probados).')
    b.h2('2.6. La analogía y otros argumentos jurídicos clásicos')
    b.p('El derecho utiliza, además, modos de argumentar propios de la tradición jurídica:')
    b.table(['Argumento', 'Idea', 'Ejemplo ilustrativo'], [
        ['**Por analogía** (*a simili*)', 'Se extiende la solución de un caso regulado a otro no regulado, por semejanza relevante.', 'Si la ley regula la responsabilidad por el edificio ruinoso, se evalúa si una situación semejante merece igual tratamiento.'],
        ['***A contrario***', 'Si la norma prevé una consecuencia para un supuesto, se infiere que no rige para los demás.', '«Solo los mayores de edad pueden otorgar el acto»: los menores no pueden.'],
        ['***A fortiori***', 'Si vale para lo menos, con más razón vale para lo más (o al revés).', 'Si se prohíbe lo menos grave, con más razón se prohíbe lo más grave.'],
        ['**Por el absurdo**', 'Se rechaza una interpretación porque conduce a resultados inadmisibles.', 'Una lectura de la cláusula que dejaría sin contenido el contrato.'],
        ['**De autoridad**', 'Se apoya en lo dicho por una fuente reconocida (ley, precedente, doctrina).', 'Cita de un fallo del tribunal superior de la provincia.'],
    ], [3.8, 6.2, 6.0])
    b.p('El Código Civil y Comercial reconoce expresamente la **analogía** como pauta de interpretación: el artículo 2 manda tener en cuenta, entre otros elementos, «las leyes análogas». Pero la analogía tiene límites en materias donde rige la legalidad estricta, como el derecho penal.')
    b.h2('2.7. Razonar sobre normas: el razonamiento práctico')
    b.p('El razonamiento jurídico no solo concluye que *algo es* de cierta manera, sino que *algo debe hacerse*. Ese salto del «es» al «debe» exige al menos una premisa normativa: de enunciados puramente descriptivos no se sigue, por vía lógica, una conclusión prescriptiva. Por eso, toda decisión judicial necesita **una norma** (explícita o implícita) que conecte los hechos con la consecuencia.')
    b.box('practico', 'Prueba rápida', [
        'Antes de firmar un escrito o una sentencia, subraye la conclusión que contiene un *«debe»*, *«corresponde»* o *«se condena»*. Luego busque la norma que la autoriza. Si no la encuentra escrita, el razonamiento tiene un **eslabón faltante**.'
    ])
    b.h2('2.8. Ejercicios')
    b.ol([
        'Identifique premisas y conclusión: *«El contrato no fue firmado por la demandada y la demandada no ejecutó prestación alguna; por lo tanto, no existió contrato»*. ¿El argumento es válido? ¿Falta alguna premisa?',
        'Diga qué forma tiene este razonamiento y si es válido: *«Si hubiera habido dolo, la pericia lo habría revelado. La pericia no lo reveló. Luego, no hubo dolo»*.',
        'Reescriba como *modus ponens* un razonamiento propio de sus expedientes.',
        'Construya una abducción con tres indicios y proponga una hipótesis alternativa que también los explique.'
    ])
    b.p('*Pistas:* (1) falta la premisa de que la forma escrita es requisito de existencia; (2) *modus tollens*, válido solo si la premisa «la pericia lo habría revelado» es verdadera.', size=10, italic=True)
