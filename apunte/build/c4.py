def build(b):
    # ---------------- CAPÍTULO 7
    b.h1('Casos prácticos resueltos', kicker='Capítulo 7')
    b.p('Este capítulo aplica, paso a paso, las herramientas de los capítulos anteriores. Los casos son **hipotéticos** y las normas citadas son las verificadas en este apunte; en un caso real deberá agregarse la normativa específica, la prueba efectiva y la jurisprudencia pertinente.')

    b.h2('Caso 1. Choque en una esquina de Córdoba (responsabilidad civil)')
    b.box('caso', 'Hechos', [
        'En una esquina de la ciudad de Córdoba, un automóvil conducido por Pedro embiste a Ana, que cruzaba por la senda peatonal. Ana sufre lesiones y demanda la reparación. Pedro sostiene que Ana cruzó distraída. La pericia accidentológica concluye que el vehículo circulaba a una velocidad superior a la permitida; dos testigos presenciales coinciden en que el semáforo para peatones estaba en verde.',
        '*Caso hipotético.*'
    ])
    b.slide(19, 'Caso 1: del hecho al fallo.')
    b.h3('Paso 1. Los tres problemas')
    b.table(['Problema', 'Cuestión', 'Fuente de solución'], [
        ['**Hechos**', '¿Cómo ocurrió el choque? ¿Ana cruzó con luz verde?', 'Pericia y testigos; sana crítica (CPCC, art. 327).'],
        ['**Norma**', '¿Qué factor de atribución rige? ¿Qué eximentes hay?', 'CCyC, arts. 1721 y 1757; normas de tránsito aplicables.'],
        ['**Calificación**', '¿El hecho encaja en la responsabilidad por el riesgo de las cosas?', 'Subsunción del hecho probado en el art. 1757.'],
    ], [3.0, 6.4, 6.6])
    b.h3('Paso 2. Armar el argumento (Toulmin)')
    b.ul([
        '**Datos:** el vehículo de Pedro embistió a Ana; la pericia indica exceso de velocidad; los testigos refieren luz verde para peatones.',
        '**Garantía:** quien causa un daño con una cosa riesgosa responde objetivamente.',
        '**Respaldo:** CCyC, art. 1757 («La responsabilidad es objetiva»).',
        '**Calificador:** en principio.',
        '**Refutación:** culpa de la víctima o hecho de un tercero con aptitud para cortar el nexo causal (que Pedro debe probar).',
        '**Conclusión:** Pedro debe reparar el daño.'
    ])
    b.h3('Paso 3. Redactar la fundamentación (modelo)')
    b.quote('*«Se encuentra acreditado, por la pericia accidentológica y por la coincidencia de los dos testigos presenciales, que el vehículo del demandado embistió a la actora mientras cruzaba por la senda peatonal con luz verde. El automotor es una cosa riesgosa, por lo que el factor de atribución es objetivo (CCyC, art. 1721 y art. 1757). El demandado invocó la distracción de la actora, pero no produjo prueba que acredite una conducta de la víctima apta para interrumpir el nexo causal; los testigos la desmienten. Corresponde, entonces, admitir la responsabilidad y pasar a cuantificar el daño.»*', 'Modelo didáctico elaborado para este apunte')
    b.box('practico', 'Qué hace buena a esta fundamentación', [
        '- Indica **qué prueba** sostiene cada hecho.',
        '- Nombra la **norma** y el **factor de atribución**.',
        '- **Se hace cargo** de la defensa del demandado y explica por qué se descarta.',
        '- Termina con una conclusión que **se sigue** de lo anterior.'
    ])

    b.h2('Caso 2. ¿Qué quisieron decir las partes? (interpretación contractual)')
    b.box('caso', 'Hechos', [
        'Un contrato de locación de un local comercial dice que el inquilino debe «abonar el alquiler dentro de los primeros días de cada mes». Durante dos años el locador aceptó pagos hasta el día 15 sin reclamo. Luego, invocando mora, pretende rescindir el contrato. El locatario sostiene que la costumbre entre las partes fijó el plazo al día 15.',
        '*Caso hipotético.*'
    ])
    b.p('El problema es de **indeterminación**: «primeros días» es vago. El CCyC contiene reglas de interpretación contractual que ofrecen un camino ordenado (todas verificadas en el texto consultado):')
    b.table(['Artículo', 'Regla', 'Aplicación al caso'], [
        ['**1064**', 'Las cláusulas se interpretan unas por medio de las otras, atribuyéndoles el sentido apropiado al conjunto del acto.', 'Ver qué dicen las demás cláusulas sobre mora y plazos.'],
        ['**1065**', 'Si el significado de las palabras no es suficiente, se consideran las circunstancias de la celebración, la conducta de las partes, incluso la posterior, y la naturaleza y finalidad del contrato.', 'La aceptación reiterada de pagos hasta el día 15 es conducta posterior relevante.'],
        ['**1066**', 'Principio de conservación: ante la duda sobre la eficacia del contrato, se interpreta en el sentido de darle efecto.', 'Favorece mantener el contrato.'],
        ['**1067**', 'La interpretación debe proteger la confianza y la lealtad; es inadmisible contradecir una conducta propia previa y jurídicamente relevante.', 'Reclamar mora tras años de aceptación contradice su propia conducta.'],
    ], [2.2, 7.8, 6.0])
    b.p('**Argumento resultante:** (1) la cláusula es vaga; (2) la conducta posterior del locador, que aceptó pagos hasta el día 15, define el sentido de «primeros días» (art. 1065, b); (3) invocar mora contradice su propia conducta (art. 1067); (4) el contrato debe conservarse (art. 1066). **Conclusión:** no hay mora que justifique la rescisión.')
    b.box('atencion', 'Debilidad a controlar', [
        'La contraparte podría invocar una cláusula de no novación o de «tolerancia no implica modificación». Un argumento fuerte **anticipa** esa objeción y explica por qué no neutraliza la conducta reiterada y la confianza generada.'
    ])

    b.h2('Caso 3. Una norma que cambió (conflicto temporal y duda interpretativa)')
    b.box('caso', 'Hechos', [
        'Un trabajador invoca el principio de la norma más favorable ante una duda sobre la aplicación de normas legales. El hecho ocurrió antes de una reforma que sustituyó el texto del artículo 9 de la Ley de Contrato de Trabajo; el juicio se resuelve después.',
        '*Caso hipotético.*'
    ])
    b.p('Aquí el razonamiento judicial exige resolver primero una cuestión previa: **¿qué texto rige?** Antes de interpretar, hay que determinar la **vigencia temporal** de la norma. Según el texto consultado en JurisprudenciaARG, el artículo 9 de la LCT figura sustituido por el artículo 3 de la Ley 27.802 (B.O. 6/3/2026) y dispone que, en caso de duda sobre la aplicación de normas legales o convencionales, *«prevalecerá la más favorable al trabajador, considerándose el criterio de agrupamiento por instituciones»*.')
    b.ol([
        '**Fijar el hecho relevante** y su fecha.',
        '**Determinar qué texto de la norma rige** para esa fecha, y si la reforma contiene reglas de transición o de aplicación a situaciones en curso (consulte la reforma y los principios generales sobre aplicación temporal de la ley; no fueron objeto de verificación en este apunte).',
        '**Interpretar** la norma aplicable según el método sistemático y teleológico.',
        '**Justificar** expresamente por qué se aplica el texto elegido y no el otro.'
    ])
    b.box('practico', 'Lección', [
        'Un error frecuente es citar una norma «de memoria». Cite siempre la **versión vigente a la fecha del hecho** y, si hubo reformas, explique **por qué** aplica una u otra. Esa explicación forma parte de la justificación externa.'
    ])

    b.h2('Caso 4. La duda y la sana crítica en un proceso penal')
    b.box('caso', 'Hechos', [
        'Un tribunal de juicio condena por lesiones a un imputado. La víctima, en el debate, se retracta de una parte de su primera declaración. La defensa recurre en casación: sostiene que la retractación genera duda y que la sentencia no la valoró.',
        '*Caso hipotético, inspirado en la estructura general de los precedentes citados en el Capítulo 6.*'
    ])
    b.slide(20, 'Prueba, duda y sana crítica.')
    b.table(['Pregunta del tribunal revisor', 'Qué debe surgir de la sentencia'], [
        ['¿El tribunal advirtió la retractación?', 'Mención expresa del cambio de relato.'],
        ['¿La explicó?', 'Razones por las cuales se otorga credibilidad a una u otra versión (contexto, temor, corroboraciones).'],
        ['¿La contrastó con otra prueba?', 'Testimonios, informes, constancias que respalden la versión adoptada.'],
        ['¿Consideró la regla de duda?', 'Explicación de por qué subsiste (o no) una duda razonable (CPP, art. 406).'],
        ['¿Aplicó la sana crítica racional?', 'Lógica, experiencia y conocimiento científico, expuestos.'],
    ], [6.0, 10.0])
    b.p('El Tribunal Superior de Justicia de Córdoba, en «González Salmentón» (15/04/2025), rechazó un recurso de la defensa tras verificar que el tribunal de juicio había abordado expresamente la retractación y justificado la credibilidad de la primera declaración, según el sumario consultado. La lección no es que toda retractación se supere del mismo modo, sino que la sentencia **debe hacerse cargo** de la cuestión y explicarla.')

    b.h2('Caso 5. Libertad de expresión y honor (ponderación)')
    b.box('caso', 'Hechos', [
        'Un medio digital publica una nota que atribuye a un funcionario una conducta irregular. El funcionario demanda por daño a su honor. El medio invoca la libertad de expresión y el derecho de la sociedad a ser informada.',
        '*Caso hipotético. No se cita jurisprudencia específica sobre esta materia porque no fue verificada para este apunte; en un caso real, busque y lea los precedentes de la Corte Suprema aplicables.*'
    ])
    b.p('No hay una regla que resuelva el caso: hay **dos principios en tensión**. El razonamiento adecuado es la ponderación:')
    b.table(['Paso', 'Aplicación'], [
        ['**Identificar los principios**', 'Libertad de expresión e información; honor e intimidad.'],
        ['**Grado de afectación**', 'Qué se afirmó, con qué gravedad y alcance; qué interés público tiene el tema; qué rol ejerce el funcionario.'],
        ['**Idoneidad**', '¿La sanción o rectificación sirve para proteger el honor sin vaciar la libertad de expresión?'],
        ['**Necesidad**', '¿Existe una medida menos gravosa (rectificación, réplica) que alcance el mismo fin?'],
        ['**Proporcionalidad estricta**', '¿El beneficio para el honor justifica el costo para la libertad de expresión en este caso concreto?'],
        ['**Conclusión**', 'Expresar el peso relativo asignado a cada principio y por qué.'],
    ], [4.2, 11.8])

    b.h2('Caso 6. Alimentos para un hijo (familia: interés superior y proporcionalidad)')
    b.box('caso', 'Hechos', [
        'Una madre demanda alimentos para su hijo de 9 años contra el padre, que trabaja de manera informal y sostiene que "no tiene ingresos fijos". La madre ejerce el cuidado cotidiano. Ofrece como prueba gastos de escolaridad, salud y vivienda, y testigos que declaran que el padre realiza trabajos de forma habitual.',
        '*Caso hipotético.*'
    ])
    b.p('El caso combina un problema de **hechos** (¿qué posibilidades económicas tiene el obligado?) con un problema de **norma** (¿cuál es el alcance de la obligación alimentaria y cómo se pondera la prueba incierta?). Las normas verificadas del CCyC ofrecen el esqueleto del razonamiento:')
    b.table(['Artículo', 'Texto relevante (verificado)', 'Uso en el razonamiento'], [
        ['**658**', 'Ambos progenitores tienen la obligación y el derecho de criar a sus hijos, alimentarlos y educarlos «conforme a su condición y fortuna, aunque el cuidado personal esté a cargo de uno de ellos».', 'Premisa normativa: la obligación existe aunque el cuidado cotidiano esté en cabeza de uno solo.'],
        ['**659**', 'La obligación comprende manutención, educación, esparcimiento, vestimenta, habitación, asistencia y gastos por enfermedad; las prestaciones son «proporcionales a las posibilidades económicas de los obligados y necesidades del alimentado».', 'Define el contenido y el criterio de proporcionalidad: necesidades del hijo y posibilidades del obligado.'],
        ['**706, inc. c**', 'La decisión en un proceso en que están involucrados niños, niñas o adolescentes «debe tener en cuenta el interés superior de esas personas».', 'Criterio de decisión y de justificación reforzada.'],
        ['**639, inc. a**', 'La responsabilidad parental se rige, entre otros, por «el interés superior del niño».', 'Principio rector que debe guiar la interpretación.'],
    ], [2.2, 7.8, 6.0])
    b.p('**Argumento:** (1) la obligación de alimentos es exigible a ambos progenitores (art. 658); (2) su medida depende de las necesidades del niño, acreditadas con gastos concretos, y de las posibilidades del obligado (art. 659); (3) la ausencia de ingresos fijos no equivale a ausencia de posibilidades: la prueba testimonial sobre trabajos habituales y otros indicios de capacidad económica permiten inferirlas (razonamiento indiciario); (4) ante la incertidumbre, el interés superior del niño impone una justificación cuidadosa y una solución que garantice la satisfacción de sus necesidades básicas (art. 706, inc. c).')
    b.box('atencion', 'Debilidades a controlar', [
        '- No confundir «ingresos informales» con «ingresos inexistentes»: la sentencia debe explicar qué indicios acreditan la capacidad económica.',
        '- Distinguir **necesidades** del hijo (prueba de gastos) de **posibilidades** del obligado (prueba de ingresos y nivel de vida).',
        '- Explicar el criterio de cuantificación elegido y por qué se considera proporcional.'
    ])

    b.h2('Caso 7. Cuantificar un daño cuando no hay prueba exacta')
    b.box('caso', 'Hechos', [
        'Una persona con un pequeño taller informal sufre lesiones en un accidente de tránsito y pierde algunas semanas de trabajo. Acredita la existencia del daño y su causa, pero no puede documentar con exactitud sus ingresos diarios. El demandado niega cualquier suma.',
        '*Caso hipotético.*'
    ])
    b.p('El problema no es la existencia del daño (probado) sino su **cuantía**. El Código Procesal Civil y Comercial de Córdoba ofrece una herramienta para este supuesto. Textos verificados:')
    b.box('norma', 'CPCC de Córdoba (Ley 8465), arts. 333 a 335', [
        '**Art. 333.** Cuando la sentencia contenga condenación al pago de frutos, intereses o daños y perjuicios, fijará su importe en cantidad líquida o establecerá, por lo menos, las bases sobre las que haya de hacerse la liquidación.',
        '**Art. 334.** Si no se pudiere cumplir con lo anterior «por imposibilidad no imputable de prueba», el tribunal estimará el daño conforme a los parámetros del artículo siguiente.',
        '**Art. 335.** El tribunal podrá fijar prudencialmente el monto cuando: *«1) Que la existencia de la obligación y su exigibilidad hayan sido demostradas. 2) Que la duda del tribunal recaiga sólo sobre el número, el valor de las cosas o la cuantía de los daños y perjuicios que se reclamen. 3) Que no haya sido posible determinar los extremos a que se refiere el inciso anterior, pese a la diligencia puesta por aquél a quien incumbe la carga.»* Y agrega que la determinación *«deberá responder a lo que es habitual en circunstancias análogas a las demostradas en autos, optando por la más moderada»*.'
    ])
    b.table(['Requisito del art. 335', 'Qué debe razonar la sentencia'], [
        ['**Obligación demostrada**', 'Que el daño y la responsabilidad están probados (premisas anteriores).'],
        ['**Duda solo sobre la cuantía**', 'Que la incertidumbre es únicamente sobre el monto, no sobre la existencia del daño.'],
        ['**Diligencia probatoria**', 'Que quien reclama intentó probar el monto (por ejemplo, ofreció prueba pericial o informativa) y no pudo.'],
        ['**Parámetro**', 'Qué es «habitual en circunstancias análogas», y por qué se opta por la opción más moderada.'],
    ], [5.2, 10.8])
    b.box('practico', 'Lección para el litigante', [
        'La facultad de fijar prudencialmente el monto **no es un sustituto de la prueba**: exige acreditar la diligencia probatoria. Si el reclamo no ofreció prueba pericial o informativa sobre los ingresos, difícilmente se cumpla el tercer requisito. Y quien resuelve debe **explicar el parámetro** elegido, no solo afirmar un monto.'
    ])

    b.h2('Caso 8. Corregir un párrafo defectuoso')
    b.p('Una de las mejores formas de aprender es **reescribir**. Veamos un considerando típico, con sus defectos, y una versión corregida.')
    b.box('atencion', 'Versión defectuosa (hipotética)', [
        '*«Que, atento a las constancias de autos y a la prueba rendida, resulta procedente la demanda. Que el accionado no ha logrado acreditar sus defensas. Que, por lo expuesto, corresponde hacer lugar a la demanda, con costas.»*'
    ])
    b.table(['Defecto', 'Por qué es un problema'], [
        ['«Constancias de autos» y «prueba rendida»', 'No indica cuáles. El lector no sabe qué sostuvo la conclusión (fundamentación aparente).'],
        ['«No ha logrado acreditar sus defensas»', 'No dice cuáles eran las defensas, qué prueba ofreció ni por qué fue insuficiente (omisión de lo decisivo).'],
        ['No cita norma', 'Falta la premisa normativa: no se sabe por qué los hechos producen esa consecuencia.'],
        ['No hay hechos determinados', 'No se identifica el hecho que se tiene por acreditado.'],
    ], [5.8, 10.2])
    b.box('practico', 'Versión corregida (modelo)', [
        '*«Se encuentra acreditado, mediante el contrato de fs. __ y la pericia contable de fs. __, que el demandado recibió la mercadería y no abonó el precio pactado. El demandado alegó que la entrega fue defectuosa; sin embargo, no produjo la prueba pericial que ofreció a fs. __ y los testigos propuestos manifestaron desconocer el estado de la mercadería. Siendo exigible la obligación de pagar el precio (norma aplicable: __), corresponde admitir la demanda. Las costas se imponen al vencido (art. __).»*',
        'Los espacios con guiones deben completarse con las constancias y normas del caso real.'
    ])

    # ---------------- CAPÍTULO 8
    b.h1('Guía práctica para litigantes y jueces', kicker='Capítulo 8')
    b.p('Este capítulo condensa lo aprendido en listas de control, plantillas y advertencias de uso inmediato. No reemplaza el criterio profesional, pero ayuda a no olvidar lo esencial.')
    b.h2('8.1. Lista de control del buen fundamento')
    b.slide(21, 'Checklist del buen fundamento.')
    b.h2('8.2. Estructura de un escrito persuasivo')
    b.p('Un escrito eficaz sigue un orden que facilita la comprensión del lector, que muchas veces lee con apuro:')
    b.slide(22, 'Estructura de un escrito persuasivo.')
    b.table(['Parte', 'Contenido', 'Consejo'], [
        ['**Hechos**', 'Relato cronológico y verificable.', 'Cada afirmación debe poder vincularse con una prueba.'],
        ['**Prueba**', 'Medios ofrecidos y qué acreditan.', 'Indique cuál es la prueba clave.'],
        ['**Derecho**', 'Norma, interpretación y precedentes.', 'Pocos, pertinentes y leídos por usted.'],
        ['**Petitorio**', 'Qué se pide, con precisión.', 'Debe ser congruente con los hechos y el derecho expuestos.'],
    ], [3.0, 6.0, 7.0])
    b.h2('8.3. Plantilla de agravio')
    b.box('practico', 'Plantilla (completar)', [
        '**1. Pasaje impugnado:** «…» (fs. __).',
        '**2. Vicio que se denuncia:** fundamentación aparente / omisión de prueba decisiva / incongruencia / contradicción / error de derecho.',
        '**3. Lo que el tribunal omitió o erró:** __ (prueba, argumento o norma).',
        '**4. Por qué es decisivo:** de haberse considerado, la conclusión habría sido __.',
        '**5. Norma y precedente:** __ (verificados).',
        '**6. Petición concreta:** revocar / anular / modificar en el punto __.'
    ])
    b.h2('8.4. Plantilla de considerando')
    b.box('practico', 'Plantilla (completar)', [
        '**Cuestión:** __.',
        '**Hechos probados y prueba:** se tiene por acreditado que __ (fs. __, prueba __).',
        '**Defensa y respuesta:** el demandado alegó __; se rechaza porque __.',
        '**Norma e interpretación:** rige el art. __ de __, interpretado según __.',
        '**Subsunción:** los hechos encuadran en __ porque __.',
        '**Conclusión:** corresponde __.'
    ])
    b.h2('8.5. El alegato oral y la audiencia')
    b.ul([
        '**Una tesis, tres razones.** El oyente retiene poco: la tesis en la primera frase y no más de tres razones.',
        '**Primero lo mejor.** Empezar por la razón más fuerte; dejar las objeciones para el medio.',
        '**Anticipar y responder.** Reconocer la objeción más fuerte antes de que la plantee la otra parte.',
        '**Cerrar con el pedido.** Repetir la tesis y el petitorio en una oración.'
    ])
    b.h2('8.6. La teoría del caso')
    b.p('Una **teoría del caso** es la versión de los hechos y del derecho que se sostiene durante todo el proceso, de manera coherente y compatible con la prueba. Funciona como brújula: orienta qué se afirma, qué se prueba y qué se pide. Un buen litigante la construye antes de escribir y la verifica con cuatro preguntas:')
    b.table(['Dimensión', 'Pregunta', 'Ejemplo hipotético'], [
        ['**Fáctica**', '¿Qué pasó? ¿Qué hechos son indispensables?', 'El choque ocurrió con luz verde para el peatón.'],
        ['**Jurídica**', '¿Qué norma encuadra los hechos?', 'Responsabilidad por el riesgo de las cosas.'],
        ['**Probatoria**', '¿Qué prueba sostiene cada hecho y cuál es su punto débil?', 'Pericia accidentológica y dos testigos; punto débil: los testigos son familiares.'],
        ['**Persuasiva**', '¿Cuál es la razón más fuerte, dicha en una oración?', '«El vehículo embistió a quien cruzaba con prioridad.»'],
    ], [3.2, 6.6, 6.2])
    b.p('**Coherencia:** la teoría del caso no debe contradecirse con la prueba ofrecida, con los escritos anteriores ni con lo que se afirmó en audiencia. Una contradicción pública debilita la credibilidad más que una prueba contraria.')
    b.h2('8.7. Errores frecuentes')
    b.table(['Error', 'Corrección'], [
        ['Citar jurisprudencia sin haberla leído completa.', 'Leer el fallo y verificar que se refiera al punto discutido.'],
        ['Citar una norma sin verificar su vigencia.', 'Consultar el texto vigente a la fecha del hecho y de la sentencia.'],
        ['Acumular citas en lugar de razonar.', 'Pocas citas, bien elegidas, y razones propias.'],
        ['No responder al argumento más fuerte de la contraria.', 'Identificarlo y responderlo expresamente.'],
        ['Mezclar hechos con valoraciones.', 'Separar el relato de las calificaciones.'],
        ['Redactar el petitorio sin relación con el cuerpo del escrito.', 'Verificar la congruencia final.'],
    ], [8.0, 8.0])
    b.h2('8.8. Siete ideas para llevarse')
    b.slide(23, 'Siete ideas para llevarse.')

    # ---------------- ANEXOS
    b.h1('Anexo A. Soluciones a los ejercicios', kicker='Anexos')
    b.h2('Capítulo 2')
    b.ol([
        '**Premisas:** (P1) el contrato no fue firmado por la demandada; (P2) la demandada no ejecutó prestación alguna. **Conclusión:** no existió contrato. El argumento, tal como está, **no es válido**: falta la premisa de que la existencia del contrato requiere la firma o la ejecución. Si se agrega esa premisa («solo hay contrato si hay firma o ejecución»), pasa a ser válido; su solidez dependerá de que esa premisa sea jurídicamente correcta (puede haber contratos que no requieren forma escrita).',
        '**Forma:** *modus tollens* (si A entonces B; no B; luego no A). Es válido formalmente. Su solidez depende de la premisa «si hubiera habido dolo, la pericia lo habría revelado», que puede ser discutible (la pericia podría no tener aptitud para revelarlo).',
        '**Libre.** Verifique que la primera premisa sea una regla general o norma y la segunda, un hecho acreditado.',
        '**Libre.** Un buen ejercicio consiste en listar al menos dos hipótesis que expliquen los mismos indicios y preguntarse qué prueba adicional permitiría distinguirlas.'
    ])
    b.h2('Capítulo 3')
    b.ol([
        '**Libre.** Control: si no puede completar la **garantía** o el **respaldo**, su argumento tiene un eslabón débil.',
        '**Pendiente resbaladiza** (se anuncia una cadena de consecuencias sin demostrarla).',
        '**Libre.** La objeción debe ser la más fuerte, no la más cómoda de responder.'
    ])

    b.h1('Anexo B. Glosario', kicker='Anexos')
    gl = [
        ('Abducción', 'Inferencia a la mejor explicación: del efecto a la hipótesis más plausible de su causa.'),
        ('Ambigüedad', 'Defecto de una expresión que admite varios significados distintos.'),
        ('Antinomia', 'Conflicto entre dos normas incompatibles aplicables al mismo caso.'),
        ('Argumento', 'Conjunto de enunciados en el que uno (conclusión) se apoya en otros (premisas).'),
        ('Arbitrariedad', 'Vicio de la decisión que carece de fundamentación mínima y no es derivación razonada del derecho vigente.'),
        ('Caso difícil', 'Caso cuya solución no se obtiene por simple aplicación de una regla clara.'),
        ('Congruencia', 'Correspondencia entre lo pedido y lo decidido.'),
        ('Contexto de descubrimiento', 'Proceso por el cual se llega a una decisión.'),
        ('Contexto de justificación', 'Razones que sostienen una decisión ya adoptada.'),
        ('Deducción', 'Inferencia en la que la conclusión se sigue necesariamente de las premisas.'),
        ('Falacia', 'Argumento que parece válido, pero no lo es.'),
        ('Fundamentación aparente', 'Motivación que enuncia fórmulas sin explicar el porqué de la decisión.'),
        ('Garantía (Toulmin)', 'Regla general que autoriza el paso de los datos a la conclusión.'),
        ('Inducción', 'Inferencia de una regla general a partir de casos particulares; su conclusión es probable.'),
        ('Inferencia', 'Paso que va de las premisas a la conclusión.'),
        ('Justificación externa', 'Control de la corrección de las premisas (normas y hechos).'),
        ('Justificación interna', 'Control de que la conclusión se siga lógicamente de las premisas.'),
        ('Laguna', 'Ausencia de norma aplicable a un caso.'),
        ('Modus ponens', 'Forma válida: si A entonces B; A; luego B.'),
        ('Modus tollens', 'Forma válida: si A entonces B; no B; luego no A.'),
        ('Ponderación', 'Método para resolver conflictos entre principios según su peso en el caso.'),
        ('Premisa', 'Enunciado que sirve de razón para una conclusión.'),
        ('Principio', 'Norma que ordena realizar algo en la mayor medida posible; se aplica con diferente peso.'),
        ('Proporcionalidad', 'Test de idoneidad, necesidad y proporcionalidad en sentido estricto.'),
        ('Regla', 'Norma que se cumple o no se cumple.'),
        ('Sana crítica racional', 'Sistema de valoración de la prueba conforme a lógica, experiencia y ciencia, con deber de explicar.'),
        ('Silogismo judicial', 'Esquema norma + hechos = decisión.'),
        ('Solidez', 'Cualidad del argumento válido con premisas verdaderas.'),
        ('Subsunción', 'Operación por la cual se encuadra un hecho en el supuesto de una norma.'),
        ('Vaguedad', 'Imprecisión de los límites de un concepto.'),
        ('Validez (lógica)', 'Cualidad del argumento cuya conclusión se sigue de las premisas.'),
    ]
    b.table(['Término', 'Significado'], [[f'**{a}**', c] for a, c in gl], [4.4, 11.6], size=9)

    b.h1('Anexo C. Bibliografía y fuentes', kicker='Anexos')
    b.h2('Doctrina (obras de referencia)')
    b.p('Las obras se citan en su edición original y en la traducción castellana más difundida. Antes de citar en un escrito, verifique edición, año y paginación.', size=10, italic=True)
    b.ul([
        'Alexy, R., *Theorie der juristischen Argumentation* (1978). Trad. castellana: *Teoría de la argumentación jurídica*, Centro de Estudios Constitucionales, Madrid.',
        'Alexy, R., *Theorie der Grundrechte* (1985). Trad. castellana: *Teoría de los derechos fundamentales*, Centro de Estudios Constitucionales, Madrid.',
        'Atienza, M., *Las razones del Derecho. Teorías de la argumentación jurídica* (1991).',
        'Atienza, M., *El Derecho como argumentación* (2006).',
        'Dworkin, R., *Taking Rights Seriously* (1977). Trad. castellana: *Los derechos en serio*.',
        'Hart, H. L. A., *The Concept of Law* (1961). Trad. castellana: *El concepto de derecho*.',
        'MacCormick, N., *Legal Reasoning and Legal Theory* (1978). Trad. castellana: *Razonamiento jurídico y teoría del derecho*.',
        'Perelman, Ch. y Olbrechts-Tyteca, L., *Traité de l’argumentation. La nouvelle rhétorique* (1958). Trad. castellana: *Tratado de la argumentación. La nueva retórica*.',
        'Reichenbach, H., *Experience and Prediction* (1938).',
        'Toulmin, S., *The Uses of Argument* (1958). Trad. castellana: *Los usos de la argumentación*.',
        'Wróblewski, J., «Legal Syllogism and Rationality of Judicial Decision», *Rechtstheorie* (1974).'
    ])
    b.h2('Normas verificadas en JurisprudenciaARG')
    b.ul([
        'Constitución Nacional (texto ordenado, Ley 24.430): art. 18.',
        'Código Civil y Comercial de la Nación (Ley 26.994): arts. 1, 2, 3, 639, 658, 659, 706, 1064 a 1068, 1721 y 1757.',
        'Constitución de la Provincia de Córdoba: art. 155.',
        'Código Procesal Civil y Comercial de Córdoba (Ley 8465): arts. 326, 327, 333 a 335, 383 y 385 (inc. 3 y 4 del art. 383 citados en el Capítulo 5).',
        'Código Procesal Penal de Córdoba (Ley 8123): arts. 142, 406 y 408.',
        'Ley de Contrato de Trabajo (Ley 20.744): art. 9, texto según Ley 27.802.'
    ])
    b.h2('Jurisprudencia verificada')
    b.table(['Caso', 'Tribunal y fecha', 'Cómo se usa', 'Verificación'], [
        ['«S., J. C. s/ recurso extraordinario federal» (CSJ 1315/2023/RH1)', 'CSJN, 23/09/2026', 'Fundamentación aparente; debido proceso (art. 18 CN).', 'Texto íntegro leído; citas literales.'],
        ['«Pace, Daniel Fernando c/ Deheza S.A. s/ despido» (P. 786. XLVII. RHE)', 'CSJN, 10/12/2013', 'Control de constitucionalidad de oficio (remite a «Rodríguez Pereyra», Fallos 335:2333).', 'Texto íntegro leído; cita literal.'],
        ['«Verón, Matías s/ impugnación extraordinaria» (CSJ 348/2023/RH1)', 'CSJN, 07/05/2026', 'Debida diligencia reforzada en contexto de género.', 'Texto íntegro leído; cita literal.'],
        ['«González Salmentón, Mauricio p.s.a. lesiones leves calificadas, etc.» (CBA-89899)', 'TSJ Córdoba, Sala Penal, 15/04/2025', 'Sana crítica racional y motivación.', 'Sumario de JurisprudenciaARG; sin cita literal.'],
    ], [5.4, 3.2, 4.6, 2.8], size=8.5)
    b.box('atencion', 'Límites de este apunte', [
        '- Los fallos que se citan fueron localizados y leídos en JurisprudenciaARG. La existencia de otros fallos no citados no se descarta.',
        '- «Rodríguez Pereyra» (Fallos 335:2333) aparece mencionado en «Pace»; su contenido **no fue consultado** para este apunte.',
        '- No se citan precedentes de la Corte Suprema sobre arbitrariedad, ponderación o libertad de expresión que no se hayan verificado; antes de invocar uno en un escrito, lea el texto íntegro.',
        '- Los casos prácticos y los ejemplos son hipotéticos.',
        '- Este apunte tiene fines de estudio y práctica profesional; no sustituye el análisis de un caso concreto.'
    ])
