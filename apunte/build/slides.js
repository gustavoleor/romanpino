const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const OUT = path.join(__dirname, '..', 'slides');
const FOOT = 'Razonamiento y argumentación jurídica';

const css = `
*{box-sizing:border-box;margin:0;padding:0}
body{width:1600px;height:900px;background:#FBF8F1;font-family:'Liberation Sans','DejaVu Sans',Arial,sans-serif;color:#1F2A44;position:relative;overflow:hidden}
.band{position:absolute;left:0;top:0;width:100%;height:150px;background:#1F2A44;display:flex;align-items:center;padding:0 80px}
.band .kick{position:absolute;top:22px;left:80px;font-size:20px;letter-spacing:4px;color:#D9B26A;text-transform:uppercase}
.band h1{font-family:'Liberation Serif','DejaVu Serif',Georgia,serif;font-size:56px;color:#fff;font-weight:700;margin-top:26px;line-height:1.05}
.gold{position:absolute;left:0;top:150px;width:100%;height:8px;background:#B8893B}
.body{position:absolute;left:80px;right:80px;top:195px;bottom:90px;display:flex;flex-direction:column;gap:22px;font-size:30px;line-height:1.35}
.foot{position:absolute;left:80px;right:80px;bottom:28px;display:flex;justify-content:space-between;font-size:18px;color:#6B7287;border-top:2px solid #E3DCCB;padding-top:10px}
.row{display:flex;gap:26px;align-items:stretch}
.col{display:flex;flex-direction:column;gap:18px;flex:1}
.card{background:#fff;border:2px solid #E3DCCB;border-left:10px solid #2F6F73;border-radius:10px;padding:20px 26px;flex:1}
.card.g{border-left-color:#B8893B}.card.n{border-left-color:#1F2A44}.card.r{border-left-color:#A8433B}
.card h3{font-size:38px;margin-bottom:8px;color:#1F2A44;font-family:'Liberation Serif',serif}
.card p,.card li{font-size:31px;color:#33405C}
.card ul{padding-left:26px}
.small{font-size:29px!important}
.tiny{font-size:24px!important}
.arrow{align-self:center;font-size:54px;color:#B8893B;font-weight:700}
.pill{display:inline-block;background:#2F6F73;color:#fff;border-radius:30px;padding:4px 20px;font-size:23px;margin-right:8px}
.pill.g{background:#B8893B}.pill.n{background:#1F2A44}
table{border-collapse:collapse;width:100%;font-size:30px}
th{background:#1F2A44;color:#fff;text-align:left;padding:12px 16px;font-weight:700}
td{border:2px solid #E3DCCB;padding:11px 16px;background:#fff;vertical-align:top;color:#33405C}
td b{color:#1F2A44}
.note{font-size:25px;color:#6B7287;font-style:italic}
.q{font-family:'Liberation Serif',serif;font-style:italic;background:#F3ECDA;border-left:8px solid #B8893B;padding:18px 26px;font-size:31px;color:#1F2A44;border-radius:6px}
.big{font-size:46px;font-family:'Liberation Serif',serif;font-weight:700}
.center{align-items:center;justify-content:center;text-align:center}
.box{background:#fff;border:3px solid #1F2A44;border-radius:12px;padding:20px 24px;font-size:30px;text-align:center;color:#1F2A44}
.box.t{border-color:#2F6F73;background:#EAF3F3}.box.gd{border-color:#B8893B;background:#FBF1DC}.box.rd{border-color:#A8433B;background:#F8E9E7}
.lbl{font-size:21px;letter-spacing:2px;text-transform:uppercase;color:#6B7287;margin-bottom:6px;font-weight:700}
`;

const slides = [
// 1
{k:'Capítulo 1', t:'El mapa: razonar, argumentar, decidir', b:`
<div class="row" style="flex:1">
 <div class="card"><h3>1 · Razonar</h3><p>Pasar de unas premisas a una conclusión siguiendo reglas. Es una operación del pensamiento.</p><p class="small" style="margin-top:12px"><span class="pill">Capítulo 2</span></p></div>
 <div class="arrow">→</div>
 <div class="card g"><h3>2 · Argumentar</h3><p>Dar razones a otra persona para que acepte una conclusión. Es una práctica social y dialógica.</p><p class="small" style="margin-top:12px"><span class="pill g">Capítulos 3 y 4</span></p></div>
 <div class="arrow">→</div>
 <div class="card n"><h3>3 · Decidir</h3><p>Resolver un caso con una decisión razonablemente fundada. Es un deber del juez.</p><p class="small" style="margin-top:12px"><span class="pill n">Capítulos 5 a 8</span></p></div>
</div>
<div class="q">«El juez debe resolver los asuntos que sean sometidos a su jurisdicción mediante una decisión razonablemente fundada.» — Código Civil y Comercial, art. 3</div>`},
// 2
{k:'Capítulo 2 · El razonamiento', t:'¿Qué es razonar?', b:`
<div class="row" style="align-items:center">
 <div class="box" style="flex:1"><div class="lbl">Premisa 1 (regla general)</div>Quien conduce cruzando un semáforo en rojo crea un riesgo para terceros.</div>
 <div class="box" style="flex:1"><div class="lbl">Premisa 2 (hecho)</div>Pedro cruzó un semáforo en rojo.</div>
</div>
<div class="center" style="display:flex;font-size:60px;color:#B8893B;font-weight:700;height:50px">↓ inferencia ↓</div>
<div class="box gd" style="font-size:30px"><div class="lbl">Conclusión</div><b>Pedro creó un riesgo para terceros.</b></div>
<div class="row"><div class="card"><p><b>Premisas:</b> las razones de partida.</p></div><div class="card g"><p><b>Inferencia:</b> el paso que une premisas y conclusión.</p></div><div class="card n"><p><b>Conclusión:</b> lo que se afirma gracias a las razones.</p></div></div>`},
// 3
{k:'Capítulo 2 · El razonamiento', t:'Validez no es verdad', b:`
<table>
<tr><th style="width:24%"></th><th>Premisas verdaderas</th><th>Alguna premisa falsa</th></tr>
<tr><td><b>Argumento válido</b><br><span class="tiny">la conclusión se sigue de las premisas</span></td><td style="background:#EAF3F3"><b>Sólido.</b> Conclusión confiable.</td><td style="background:#FBF1DC"><b>Válido pero no sólido.</b> Lógica correcta con premisas fallidas (p. ej., un hecho no probado).</td></tr>
<tr><td><b>Argumento inválido</b><br><span class="tiny">la conclusión no se sigue</span></td><td style="background:#F8E9E7"><b>Falacia.</b> Premisas ciertas, pero no autorizan la conclusión.</td><td style="background:#F8E9E7"><b>Doble falla.</b> Ni premisas ni inferencia sostienen la conclusión.</td></tr>
</table>
<div class="q">Una sentencia puede ser lógicamente impecable y aun así injusta o errónea: si la premisa fáctica no fue probada o la premisa normativa es inaplicable, el silogismo es válido pero no sólido.</div>`},
// 4
{k:'Capítulo 2 · El razonamiento', t:'Tres formas de razonar', b:`
<div class="row" style="flex:1">
 <div class="card"><h3>Deducción</h3><p><b>De lo general a lo particular.</b> Si las premisas son verdaderas, la conclusión es necesaria.</p><p class="small" style="margin-top:10px"><b>En el proceso:</b> aplicar una norma a un caso (subsunción).</p></div>
 <div class="card g"><h3>Inducción</h3><p><b>De casos particulares a una regla.</b> La conclusión es probable, no necesaria.</p><p class="small" style="margin-top:10px"><b>En el proceso:</b> inferir una línea jurisprudencial a partir de varios fallos.</p></div>
 <div class="card n"><h3>Abducción</h3><p><b>De un efecto a la mejor explicación.</b> Genera hipótesis que luego se contrastan.</p><p class="small" style="margin-top:10px"><b>En el proceso:</b> reconstruir un hecho a partir de indicios.</p></div>
</div>
<div class="note">Un buen fundamento suele combinar las tres: abducción para plantear hipótesis, inducción para armar la regla y deducción para decidir.</div>`},
// 5
{k:'Capítulo 3 · La argumentación', t:'Anatomía de un argumento', b:`
<div class="row">
 <div class="card"><h3>Marcadores de conclusión</h3><p class="small">por lo tanto · en consecuencia · de ahí que · se concluye · corresponde</p></div>
 <div class="card g"><h3>Marcadores de premisa</h3><p class="small">porque · dado que · toda vez que · en razón de · considerando que</p></div>
</div>
<table>
<tr><th>Elemento</th><th>Pregunta de control</th></tr>
<tr><td><b>Tesis</b></td><td>¿Qué afirmo, exactamente, en una oración?</td></tr>
<tr><td><b>Razones</b></td><td>¿Por qué debe creérseme? ¿Cada razón apoya la tesis?</td></tr>
<tr><td><b>Pruebas</b></td><td>¿Qué elemento del expediente sostiene cada hecho?</td></tr>
<tr><td><b>Objeciones</b></td><td>¿Qué dirá la contraparte? ¿Ya respondí?</td></tr>
</table>`},
// 6
{k:'Capítulo 3 · La argumentación', t:'El modelo de Toulmin', b:`
<div class="row" style="align-items:center">
 <div class="box t" style="flex:1.1"><div class="lbl">Datos</div>El demandado manejaba un vehículo que embistió a la actora.</div>
 <div class="arrow">→</div>
 <div class="box gd" style="flex:.8"><div class="lbl">Calificador</div>«en principio»</div>
 <div class="arrow">→</div>
 <div class="box" style="flex:1.1"><div class="lbl">Conclusión</div>El demandado debe responder por el daño.</div>
</div>
<div class="row" style="align-items:flex-start;margin-top:4px">
 <div class="box" style="flex:1"><div class="lbl">Garantía (por qué los datos permiten concluir)</div>Quien causa daño con una cosa riesgosa responde objetivamente.</div>
 <div class="box t" style="flex:1"><div class="lbl">Respaldo</div>Art. 1757 del Código Civil y Comercial.</div>
 <div class="box rd" style="flex:1"><div class="lbl">Refutación</div>Salvo que se acredite una causa ajena que corte el nexo causal.</div>
</div>
<div class="note">Ejemplo hipotético. Fuente del modelo: S. Toulmin, <i>The Uses of Argument</i> (1958).</div>`},
// 7
{k:'Capítulo 3 · La argumentación', t:'Falacias frecuentes en el foro', b:`
<table style="font-size:27px">
<tr><th style="width:26%">Falacia</th><th>Cómo suena en un escrito o audiencia</th></tr>
<tr><td><b>Ataque a la persona</b></td><td>«El perito es un improvisado; su informe no vale.» (sin rebatir el informe)</td></tr>
<tr><td><b>Falsa autoridad</b></td><td>«Lo dijo un conocido autor; no hace falta más.»</td></tr>
<tr><td><b>Falsa causa</b></td><td>«Después de la reunión se despidió: fue por la reunión.»</td></tr>
<tr><td><b>Pendiente resbaladiza</b></td><td>«Si admitimos este reclamo, se inundarán los tribunales.»</td></tr>
<tr><td><b>Hombre de paja</b></td><td>Refutar una versión deformada de lo que sostuvo la contraria.</td></tr>
<tr><td><b>Falso dilema</b></td><td>«O se rechaza la demanda o se destruye la empresa.»</td></tr>
<tr><td><b>Petición de principio</b></td><td>«Es culpable porque cometió el hecho.» (se da por probado lo que se discute)</td></tr>
<tr><td><b>Apelación a la emoción</b></td><td>Pesar o indignación en lugar de razones y prueba.</td></tr>
</table>`},
// 8
{k:'Capítulo 4 · Teorías', t:'Cinco teorías para argumentar mejor', b:`
<table style="font-size:24px">
<tr><th style="width:14%">Autor</th><th style="width:40%">Idea central</th><th>Obra de referencia</th></tr>
<tr><td><b>Perelman</b></td><td>Argumentar es persuadir a un auditorio; importa el auditorio universal.</td><td>Tratado de la argumentación (con Olbrechts-Tyteca, 1958)</td></tr>
<tr><td><b>Toulmin</b></td><td>Todo argumento tiene datos, garantía, respaldo, calificador y refutación.</td><td>The Uses of Argument (1958)</td></tr>
<tr><td><b>MacCormick</b></td><td>Justificación deductiva más justificación de segundo orden: consistencia, coherencia y consecuencias.</td><td>Legal Reasoning and Legal Theory (1978)</td></tr>
<tr><td><b>Alexy</b></td><td>El discurso jurídico es un caso especial del discurso práctico, con reglas y formas de argumento.</td><td>Teoría de la argumentación jurídica (1978)</td></tr>
<tr><td><b>Atienza</b></td><td>Concepción pragmática: formal, material y pragmática de la argumentación.</td><td>Las razones del Derecho (1991)</td></tr>
</table>
<div class="note">Detalle de ediciones y traducciones en la bibliografía del apunte.</div>`},
// 9
{k:'Capítulo 4 · Teorías', t:'Descubrir una decisión no es justificarla', b:`
<div class="row" style="flex:1">
 <div class="card g"><h3>Contexto de descubrimiento</h3><p>Cómo llegó el juez (o el abogado) a su convicción: intuiciones, experiencia, valores, presiones.</p><p class="small" style="margin-top:12px"><b>No se evalúa jurídicamente.</b></p></div>
 <div class="arrow">≠</div>
 <div class="card"><h3>Contexto de justificación</h3><p>Las razones que se dan a las partes y a la sociedad para sostener la decisión.</p><p class="small" style="margin-top:12px"><b>Es lo que se controla: la sentencia debe estar fundada.</b></p></div>
</div>
<div class="q">La distinción procede de H. Reichenbach, <i>Experience and Prediction</i> (1938), y es usada por la teoría de la argumentación jurídica para separar la psicología de la decisión de su control racional.</div>`},
// 10
{k:'Capítulo 5 · Razonamiento judicial', t:'El silogismo judicial', b:`
<div class="box t"><div class="lbl">Premisa normativa (mayor)</div>«Toda persona responde por el daño causado por el riesgo o vicio de las cosas» — art. 1757 CCyC</div>
<div class="box gd"><div class="lbl">Premisa fáctica (menor)</div>El vehículo del demandado, cosa riesgosa, causó el daño a la actora (hecho probado).</div>
<div class="center" style="display:flex;font-size:50px;color:#B8893B;font-weight:700;height:40px">↓</div>
<div class="box"><div class="lbl">Conclusión (fallo)</div><b>El demandado debe reparar el daño.</b></div>
<div class="note">Ejemplo hipotético. El silogismo es el esqueleto, no el cuerpo: la dificultad está en justificar cada premisa.</div>`},
// 11
{k:'Capítulo 5 · Razonamiento judicial', t:'Justificación interna y externa', b:`
<div class="row" style="flex:1">
 <div class="card n"><h3>Justificación interna</h3><p>¿La conclusión se sigue lógicamente de las premisas?</p><ul class="small"><li>Coherencia del razonamiento</li><li>Sin saltos ni contradicciones</li><li>Conclusión congruente con lo pedido</li></ul></div>
 <div class="card g"><h3>Justificación externa</h3><p>¿Son correctas las premisas?</p><ul class="small"><li><b>Normativa:</b> la norma es válida, aplicable y bien interpretada</li><li><b>Fáctica:</b> los hechos están probados con prueba válida y bien valorada</li></ul></div>
</div>
<div class="note">Distinción de J. Wróblewski y R. Alexy. La mayor parte de las impugnaciones apunta a la justificación externa.</div>`},
// 12
{k:'Capítulo 5 · Razonamiento judicial', t:'Tres problemas de todo caso', b:`
<div class="row" style="flex:1">
 <div class="card"><h3>1 · Los hechos</h3><p>¿Qué ocurrió y cómo se prueba?</p><p class="small">Admisión, valoración y suficiencia de la prueba.</p></div>
 <div class="card g"><h3>2 · La norma</h3><p>¿Qué dice el derecho aplicable?</p><p class="small">Selección, vigencia e interpretación.</p></div>
 <div class="card n"><h3>3 · La calificación</h3><p>¿Los hechos encajan en la norma?</p><p class="small">Subsunción y consecuencias.</p></div>
</div>
<div class="row">
 <div class="box t" style="flex:1"><b>Caso fácil</b><br><span class="small">Hechos claros + norma clara: alcanza la deducción.</span></div>
 <div class="box rd" style="flex:1"><b>Caso difícil</b><br><span class="small">Hechos dudosos, norma ambigua, laguna o conflicto de principios.</span></div>
</div>`},
// 13
{k:'Capítulo 5 · Razonamiento judicial', t:'Interpretar: arts. 1, 2 y 3 del CCyC', b:`
<div class="row" style="flex:1">
 <div class="card"><h3>Art. 1 · Fuentes</h3><p class="small">Los casos «deben ser resueltos según las leyes que resulten aplicables, conforme con la Constitución Nacional y los tratados de derechos humanos»; se tiene en cuenta «la finalidad de la norma».</p></div>
 <div class="card g"><h3>Art. 2 · Interpretación</h3><p class="small">La ley se interpreta según sus <b>palabras</b>, <b>finalidades</b>, <b>leyes análogas</b>, tratados de derechos humanos, <b>principios y valores</b>, «de modo coherente con todo el ordenamiento».</p></div>
 <div class="card n"><h3>Art. 3 · Deber de resolver</h3><p class="small">«El juez debe resolver los asuntos que sean sometidos a su jurisdicción mediante una decisión razonablemente fundada.»</p></div>
</div>
<div class="note">Texto: Ley 26.994, Anexo I, Título Preliminar, Cap. 1 (verificado en JurisprudenciaARG / Infoleg).</div>`},
// 14
{k:'Capítulo 5 · Razonamiento judicial', t:'Cuando la norma no alcanza', b:`
<div class="row" style="flex:1">
 <div class="card"><h3>Antinomia</h3><p class="small">Dos normas incompatibles. Criterios: <b>jerárquico</b> (la superior), <b>cronológico</b> (la posterior) y de <b>especialidad</b> (la especial).</p></div>
 <div class="card g"><h3>Laguna</h3><p class="small">No hay norma para el caso. Se acude a <b>leyes análogas</b>, principios y valores (art. 2 CCyC).</p></div>
 <div class="card n"><h3>Indeterminación</h3><p class="small">Conceptos abiertos («buena fe», «razonable»). Se concretan con finalidad, contexto y precedentes.</p></div>
</div>
<div class="q">Las normas cambian: el art. 9 de la LCT fue sustituido por la Ley 27.802 (B.O. 6/3/2026). Verificar siempre el texto vigente a la fecha del hecho y a la fecha de la sentencia.</div>`},
// 15
{k:'Capítulo 5 · Razonamiento judicial', t:'Ponderar principios en conflicto', b:`
<div class="row" style="align-items:center">
 <div class="box t" style="flex:1"><div class="lbl">Principio A</div>Libertad de expresión</div>
 <div class="big" style="color:#B8893B">⚖</div>
 <div class="box rd" style="flex:1"><div class="lbl">Principio B</div>Honor e intimidad</div>
</div>
<table>
<tr><th style="width:26%">Paso</th><th>Pregunta</th></tr>
<tr><td><b>Idoneidad</b></td><td>¿La restricción sirve para proteger el principio que prevalece?</td></tr>
<tr><td><b>Necesidad</b></td><td>¿Hay una medida menos gravosa que logre lo mismo?</td></tr>
<tr><td><b>Proporcionalidad en sentido estricto</b></td><td>¿El beneficio para un principio justifica el costo para el otro?</td></tr>
</table>
<div class="note">Esquema de R. Alexy, <i>Teoría de los derechos fundamentales</i>. Ejemplo ilustrativo, sin caso concreto.</div>`},
// 16
{k:'Capítulo 6 · El deber de fundar', t:'El deber de fundar en Córdoba', b:`
<table style="font-size:28px">
<tr><th style="width:32%">Norma</th><th>Qué exige</th></tr>
<tr><td><b>CCyC, art. 3</b></td><td>Decisión «razonablemente fundada».</td></tr>
<tr><td><b>Const. de Córdoba, art. 155</b></td><td>Resolver «con fundamentación lógica y legal».</td></tr>
<tr><td><b>CPCC (ley 8465), art. 326</b></td><td>«Toda decisión definitiva deberá tener fundamentación lógica y legal, bajo pena de nulidad.»</td></tr>
<tr><td><b>CPCC, art. 327</b></td><td>Decisión expresa; prueba según <b>sana crítica</b>; se valoran las pruebas esenciales y decisivas.</td></tr>
<tr><td><b>CPP (ley 8123), art. 142</b></td><td>Fundamentar sentencias y autos, bajo pena de nulidad.</td></tr>
<tr><td><b>CPP, art. 408, incs. 2 y 3</b></td><td>Motivos de hecho y de derecho; hecho acreditado determinado con precisión.</td></tr>
</table>`},
// 17
{k:'Capítulo 6 · El deber de fundar', t:'La sentencia arbitraria', b:`
<div class="row" style="flex:1">
 <div class="card r"><h3>Fundamentación aparente</h3><p class="small">Frases dogmáticas que no explican el porqué. La CSJN calificó de «respuesta dogmática y meramente aparente» la de un superior tribunal provincial.</p></div>
 <div class="card g"><h3>Omisión de lo decisivo</h3><p class="small">Dejar sin tratar argumentos o pruebas conducentes para resolver.</p></div>
 <div class="card n"><h3>Incongruencia y contradicción</h3><p class="small">Resolver algo no pedido, o afirmar y negar lo mismo. En Córdoba, motivo de casación civil (CPCC, art. 383, inc. 1).</p></div>
</div>
<div class="note">Caso verificado: «S., J. C. s/ recurso extraordinario federal», CSJN, 23/09/2026 (CSJ 1315/2023/RH1), consid. 4°.</div>`},
// 18
{k:'Capítulo 6 · El deber de fundar', t:'Control de constitucionalidad de oficio', b:`
<div class="card" style="flex:none">
<h3>«Pace, Daniel Fernando c/ Deheza S.A. s/ despido»</h3>
<p class="small">CSJN, 10/12/2013 (P. 786. XLVII. RHE)</p>
<p style="margin-top:10px">Respecto de la atribución de los jueces de controlar de oficio la constitucionalidad de las normas, la Corte remitió a la doctrina de <b>«Rodríguez Pereyra, Jorge Luis y otra c/ Ejército Argentino»</b> (Fallos: 335:2333).</p>
</div>
<div class="row">
 <div class="card g"><h3>Qué implica</h3><p class="small">El juez no está atado a lo que las partes planteen en materia de constitucionalidad.</p></div>
 <div class="card n"><h3>Qué exige</h3><p class="small">Fundar con rigor: apartarse de una ley es una decisión que requiere razones explícitas.</p></div>
</div>`},
// 19
{k:'Capítulo 7 · Casos prácticos', t:'Caso 1 (hipotético): del hecho al fallo', b:`
<div class="row" style="align-items:center">
 <div class="box t" style="flex:1"><div class="lbl">1 Hecho</div>Choque en una esquina de Córdoba</div><div class="arrow">→</div>
 <div class="box gd" style="flex:1"><div class="lbl">2 Prueba</div>Pericia, testigos, croquis</div><div class="arrow">→</div>
 <div class="box" style="flex:1"><div class="lbl">3 Norma</div>Arts. 1757 y 1721 CCyC</div><div class="arrow">→</div>
 <div class="box rd" style="flex:1"><div class="lbl">4 Decisión</div>Responsabilidad y cuantía</div>
</div>
<div class="card" style="flex:none"><h3>Preguntas para fundar</h3><ul class="small"><li>¿Qué hechos están probados y con qué medio?</li><li>¿Cuál es el factor de atribución? (objetivo o subjetivo: art. 1721)</li><li>¿Qué eximentes se alegaron y qué prueba las sustenta?</li></ul></div>`},
// 20
{k:'Capítulo 7 · Casos prácticos', t:'Prueba, duda y sana crítica', b:`
<div class="row" style="flex:1">
 <div class="card"><h3>Duda en materia penal</h3><p class="small">CPP de Córdoba, art. 406: «En caso de duda sobre las cuestiones de hecho se estará a lo más favorable al imputado.»</p></div>
 <div class="card g"><h3>Sana crítica racional</h3><p class="small">El TSJ (Sala Penal) confirmó una condena por considerar que la motivación del tribunal de juicio respetó la sana crítica racional, con perspectiva de género.</p><p class="tiny" style="margin-top:6px">«González Salmentón», TSJ Córdoba, 15/04/2025 (CBA-89899).</p></div>
 <div class="card n"><h3>Debida diligencia reforzada</h3><p class="small">La CSJN dejó sin efecto una sentencia y recordó la «debida diligencia reforzada» exigible en hechos cometidos en un contexto de género.</p><p class="tiny" style="margin-top:6px">«Verón, Matías», CSJN, 07/05/2026 (CSJ 348/2023/RH1).</p></div>
</div>`},
// 21
{k:'Capítulo 8 · Guía práctica', t:'Checklist del buen fundamento', b:`
<div class="row" style="flex:1">
<div class="col">
 <div class="card"><p>☐ La tesis se enuncia en una oración.</p></div>
 <div class="card"><p>☐ Cada hecho tiene su prueba señalada.</p></div>
 <div class="card"><p>☐ La norma aplicada está vigente y citada con exactitud.</p></div>
 <div class="card"><p>☐ La interpretación explica el porqué (palabras, finalidad, sistema).</p></div>
</div>
<div class="col">
 <div class="card g"><p>☐ Se responden los argumentos decisivos de la contraria.</p></div>
 <div class="card g"><p>☐ No hay contradicciones ni saltos lógicos.</p></div>
 <div class="card g"><p>☐ La decisión es congruente con lo pedido.</p></div>
 <div class="card g"><p>☐ Las citas de jurisprudencia fueron leídas y verificadas.</p></div>
</div>
</div>`},
// 22
{k:'Capítulo 8 · Guía práctica', t:'Estructura de un escrito persuasivo', b:`
<div class="row" style="align-items:stretch">
 <div class="card"><h3>1 · Hechos</h3><p class="small">Relato breve, ordenado y verificable. Sin adjetivos.</p></div>
 <div class="card g"><h3>2 · Prueba</h3><p class="small">Qué hecho prueba cada elemento, y cuál es el más fuerte.</p></div>
 <div class="card n"><h3>3 · Derecho</h3><p class="small">Norma, interpretación y precedentes. Pocos, pero pertinentes.</p></div>
 <div class="card r"><h3>4 · Petitorio</h3><p class="small">Claro, completo y congruente con todo lo anterior.</p></div>
</div>
<div class="q">Regla práctica: primero la mejor razón, después la objeción más fuerte con su respuesta, y al final el pedido. Menos citas, más claridad argumentativa.</div>`},
// 23
{k:'Cierre', t:'Siete ideas para llevarse', b:`
<div class="row"><div class="col">
 <div class="card"><p><b>1.</b> Razonar es ir de premisas a conclusión; argumentar es dar razones a otro.</p></div>
 <div class="card"><p><b>2.</b> Validez lógica no garantiza verdad de las premisas.</p></div>
 <div class="card"><p><b>3.</b> Toda tesis necesita datos, garantía y respaldo.</p></div>
 <div class="card"><p><b>4.</b> Fundar es justificar interna y externamente.</p></div>
</div><div class="col">
 <div class="card g"><p><b>5.</b> El juez debe decidir con «decisión razonablemente fundada» (CCyC, art. 3).</p></div>
 <div class="card g"><p><b>6.</b> En Córdoba la fundamentación lógica y legal tiene rango constitucional (art. 155).</p></div>
 <div class="card g"><p><b>7.</b> La arbitrariedad se previene con claridad, prueba y coherencia.</p></div>
</div></div>`},
];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1.5 });
  for (let i = 0; i < slides.length; i++) {
    const s = slides[i];
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body>
      <div class="band"><div class="kick">${s.k}</div><h1>${s.t}</h1></div><div class="gold"></div>
      <div class="body">${s.b}</div>
      <div class="foot"><span>${FOOT}</span><span>Filmina ${i + 1}</span></div></body></html>`;
    await page.setContent(html);
    const file = path.join(OUT, `f${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: file });
    // overflow check
    const over = await page.evaluate(() => {
      const b = document.querySelector('.body'); const f = document.querySelector('.foot');
      let m=0; b.querySelectorAll('*').forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});
      return Math.round(m - f.getBoundingClientRect().top);
    });
    console.log(file, 'overflow', over);
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'count.txt'), String(slides.length));
})();
