"use strict";
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const P = $("#principal");
const esc = t => String(t ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const ROL = { fiscal: "Fiscal", defensor: "Defensor/a" };
const NOMBRES = { problema: "El caso", clase: "Clase", teoria: "Teoría del caso", oral: "Exposición", replica: "Réplica", audiencia: "Audiencia", devolucion: "Devolución" };
let EST = null, grab = null, gira = 0;
const seg = s => `${Math.floor(Math.abs(s) / 60)}:${String(Math.floor(Math.abs(s) % 60)).padStart(2, "0")}`;
const fecha = f => new Date(f).toLocaleDateString("es-AR", { day: "numeric", month: "short", year: "numeric" });
const num = (n, d = 0) => n == null ? "s/d" : Number(n).toLocaleString("es-AR", { maximumFractionDigits: d });

async function api(ruta, datos, o = {}) {
  let r; try {
    r = await fetch("/api/" + ruta, datos === undefined ? o : { method: "POST", body: datos instanceof Blob ? datos : JSON.stringify(datos), ...o });
  } catch { throw new Error("La app no responde. Fijate que la ventana negra de Estrado siga abierta."); }
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || "Algo falló. Probá de nuevo."); return j;
}
function aviso(t) { const d = document.createElement("div"); d.textContent = t; $("#avisos").append(d); setTimeout(() => d.remove(), 8000); }
/** Ejecuta una acción con el botón bloqueado y muestra el error si falla. */
async function con(boton, texto, f) {
  const antes = boton?.innerHTML; if (boton) { boton.disabled = true; if (texto) boton.textContent = texto; }
  try { return await f(); } catch (e) { aviso(e.message); } finally { if (boton?.isConnected) { boton.disabled = false; if (texto) boton.innerHTML = antes; } }
}
const citaBtn = r => `<span class="cita" role="button" tabindex="0" data-cita="${esc(r)}">${esc(REF[r]?.corto || REF[r]?.titulo || r.split(":")[1])}</span>`;
let REF = {};
function marcar(t) {
  const linea = l => esc(l).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/\[\[([^\]]+)\]\]/g, (_, r) => citaBtn(r));
  return t.split(/\n{2,}/).map(b => {
    const ls = b.split("\n"); let h = "";
    if (ls[0].startsWith("## ")) h = `<h2>${linea(ls.shift().slice(3))}</h2>`;
    let li = [], p = []; const v = () => { if (p.length) h += `<p>${p.map(linea).join("<br>")}</p>`; if (li.length) h += `<ul>${li.map(x => `<li>${linea(x)}</li>`).join("")}</ul>`; p = []; li = []; };
    for (const l of ls) if (/^[-*] /.test(l)) { if (p.length) v(); li.push(l.slice(2)); } else { if (li.length) v(); if (l.trim()) p.push(l); } v(); return h;
  }).join("");
}
const enlacesF = f => [f.url && `<a href="${esc(f.url)}" target="_blank" rel="noopener noreferrer">Ver en la fuente</a>`, f.url2 && `<a href="${esc(f.url2)}" target="_blank" rel="noopener noreferrer">Texto completo</a>`].filter(Boolean).join(" ");
const fuenteH = (f, ab) => `<details class="fuente"${ab ? " open" : ""}><summary>${esc(f.titulo)}</summary><p class="tenue chico">${esc(f.sub)}</p><div class="ley">${esc(f.texto)}</div><div class="fila chico">${enlacesF(f)}</div></details>`;
function ficha(h) { $("#ficha-cuerpo").innerHTML = h + `<button data-cerrar>Cerrar</button>`; $("#ficha").showModal(); }
document.addEventListener("click", e => {
  const c = e.target.closest("[data-cita]"); if (c && REF[c.dataset.cita]) { const f = REF[c.dataset.cita]; ficha(`<h2>${esc(f.titulo)}</h2><p class="tenue">${esc(f.sub)}</p><div class="ley">${esc(f.texto)}</div><div class="fila">${enlacesF(f)}</div>`); }
  if (e.target.closest("[data-cerrar]") || e.target.id === "ficha") $("#ficha").close();
  const l = e.target.closest("[data-leer]"); if (l) { if (l.dataset.on) { callar(); delete l.dataset.on; l.textContent = "Escuchar"; } else { l.dataset.on = 1; l.textContent = "Detener lectura"; hablar($(l.dataset.leer)?.innerText || "", () => { delete l.dataset.on; l.textContent = "Escuchar"; }); } }
});

document.addEventListener("keydown", e => { if (["Enter", " "].includes(e.key) && e.target.matches?.("[data-cita]")) { e.preventDefault(); e.target.click(); } });

// ---------- navegación ----------
const SECC = [["", "Hoy"], ["oratoria", "Hablar mejor"], ["audiencias", "Audiencias"], ["casos", "Mis casos"], ["biblioteca", "Biblioteca"], ["progreso", "Progreso"], ["ajustes", "Ajustes"]];
async function verEstado() {
  try { EST = await api("estado"); } catch { return; }
  if (!EST.voz.lista && opc.oido === "whisper") EST.sinVoz = true;
  const v = EST.voz, tv = opc.oido === "navegador" ? "Voz: navegador (necesita internet)" : !v.lista ? "Falta instalar la transcripción" : v.cargando ? "Preparando la transcripción…" : v.error ? v.error : "Transcripción lista";
  $("#estado").innerHTML = `<div class="${EST.ia.lista ? "si" : ""}"><i></i><span>${EST.ia.lista ? (EST.config.ia === "nube" ? "IA en la nube lista" : "IA local lista") : esc(EST.ia.motivo)}</span></div><div class="${opc.oido === "navegador" || v.lista && !v.cargando && !v.error ? "si" : ""}"><i></i><span>${esc(tv)}</span></div>`;
}
const VISTAS = { "": inicio, oratoria, audiencias, casos, biblioteca, progreso, ajustes, sesion };
let dejar = null;
async function ir() {
  const n = ++gira; callar(); if (grab) { grab.soltar(); grab = null; } dejar?.(); dejar = null; $("#ficha").open && $("#ficha").close();
  const [v, id] = location.hash.replace(/^#\/?/, "").split("/");
  $("#enlaces").innerHTML = SECC.map(([k, t]) => `<a href="#/${k}"${k === v ? ' aria-current="page"' : ""}>${t}</a>`).join("");
  try { await (VISTAS[v] || inicio)(id, () => n === gira); } catch (e) { if (n === gira) P.innerHTML = `<div class="cab"><h1>No se pudo abrir esta sección</h1><p>${esc(e.message)}</p></div><button id="otra">Probar de nuevo</button>`, $("#otra").onclick = ir; }
  if (n === gira) { scrollTo(0, 0); P.focus({ preventScroll: true }); }
}
addEventListener("hashchange", ir);
addEventListener("beforeunload", e => { if (grab && !grab.fin) e.preventDefault(); });
async function abrir(tipo, ref, rol, b) { await con(b, "Preparando…", async () => { const s = await api("sesion", { tipo, ref, rol }); location.hash = "#/sesion/" + s.id; }); }
P.addEventListener("click", e => { const b = e.target.closest("[data-abrir]"); if (b) abrir(b.dataset.abrir, b.dataset.ref, b.dataset.rol, b); });

// ---------- hoy ----------
async function inicio(_, vivo) {
  const d = await api("inicio"); if (!vivo()) return; const s = d.siguiente;
  const otro = s.rol === "fiscal" ? "defensor" : "fiscal";
  P.innerHTML = `<div class="cab"><h1>${d.nombre ? `${esc(d.nombre)}, hoy` : "Hoy"} te toca ${s.modo === "retomar" ? "terminar lo que empezaste" : s.modo === "repaso" ? "volver sobre un caso" : `actuar como ${ROL[s.rol].toLowerCase()}`}</h1><p>${esc(s.motivo)}</p></div>
  <div class="pila g">
  <section class="hoy"><div><div class="fila"><span class="marca-parte ${s.rol}">${ROL[s.rol]}</span><span class="marca-parte">Parte ${esc(s.parte)}</span></div>
    <h2>${esc(s.titulo)}</h2><p class="tenue">${esc(s.pieza)}. ${esc(s.delito)}.</p>
    <div class="fila" style="margin-top:1.4rem">${s.modo === "retomar" ? `<a class="boton prin" href="#/sesion/${s.sesion}">Continuar la sesión</a>` : `<button class="prin" data-abrir="caso" data-ref="${s.ref}" data-rol="${s.rol}">Empezar la sesión</button><button class="liso" data-abrir="caso" data-ref="${s.ref}" data-rol="${otro}">Hacerlo como ${ROL[otro].toLowerCase()}</button>`}</div></div>
    <div class="reloj">${s.minutos}:00<small>de exposición oral</small></div></section>
  <div class="dos"><section><h2>En qué concentrarte</h2><p>${d.foco ? esc(d.foco.texto) : "Todavía no hay prácticas. Cuando termines la primera, acá vas a ver qué conviene corregir."}</p></section>
  <section><h2>Entrada en calor</h2><p><strong>${esc(d.ejercicio.titulo)}.</strong> ${esc(d.ejercicio.area)}, ${d.ejercicio.minutos} min.</p><div><button data-abrir="oratoria" data-ref="${d.ejercicio.id}">Hacer el ejercicio</button></div></section></div>
  <section class="pila"><div class="fila" style="justify-content:space-between"><h2>Tu programa</h2><span class="tenue">${d.hechos} de ${d.total} casos${d.racha > 1 ? `. ${d.racha} días seguidos` : ""}</span></div>
  <ol class="lista prog">${d.programa.map((c, i) => `<li class="${c.veces ? "hecho" : ""}"><span class="num">${c.veces ? "✓" : i + 1}</span><div><h3>${esc(c.titulo)}</h3><p>Parte ${c.parte}. ${esc(c.pieza)}. ${ROL[c.rol]}.${c.veces ? ` Mejor puntaje: ${c.mejor || "sin puntuar"}.` : ""}</p></div><button data-abrir="caso" data-ref="${c.id}" data-rol="${c.veces % 2 ? (c.rol === "fiscal" ? "defensor" : "fiscal") : c.rol}">${c.veces ? "Repetir" : "Practicar"}</button></li>`).join("")}</ol></section></div>`;
}

// ---------- hablar mejor / audiencias ----------
async function oratoria(_, vivo) {
  const d = await api("practica"); if (!vivo()) return;
  P.innerHTML = `<div class="cab"><h1>Hablar mejor, de a poco</h1><p>Ejercicios de uno a tres minutos para la vida diaria y para el tribunal. Uno por día alcanza.</p></div>
  <section class="hoy" style="margin-bottom:2.4rem"><div><h2 style="margin-top:0">Práctica libre</h2><p class="tenue">Hablá de lo que quieras o subí una grabación tuya: un alegato, una reunión, un ensayo. La app la transcribe y la corrige.</p></div><button class="prin" data-abrir="oratoria" data-ref="libre">Grabar o subir audio</button></section>
  <ul class="lista">${d.oratoria.map(o => `<li><div><h3>${esc(o.titulo)}</h3><p>${esc(o.area)}. ${o.minutos} min.</p></div><button data-abrir="oratoria" data-ref="${o.id}">Practicar</button></li>`).join("")}</ul>`;
}
async function audiencias(_, vivo) {
  const d = await api("practica"); if (!vivo()) return;
  P.innerHTML = `<div class="cab"><h1>Audiencias simuladas</h1><p>Hablás por turnos y la IA contesta como juez, testigo o contraparte. Quince minutos como máximo.</p></div>
  ${EST && !EST.ia.lista ? `<p class="nota" style="margin-bottom:1.5rem">${esc(EST.ia.motivo)} Sin la IA no se puede simular la audiencia.</p>` : ""}
  <ul class="lista">${d.audiencias.map(a => `<li><div><h3>${esc(a.titulo)}</h3><p>${esc(a.pieza)}</p></div><div class="fila">${a.roles.map(r => `<button data-abrir="audiencia" data-ref="${a.id}" data-rol="${r}">Como ${ROL[r].toLowerCase()}</button>`).join("")}</div></li>`).join("")}</ul>
  <p class="nota" style="margin-top:2rem"><strong>Sobre el contraexamen en Córdoba.</strong> Los manuales de litigación enseñan a contraexaminar con preguntas sugestivas. El artículo 132 del Código Procesal Penal de Córdoba prohíbe las preguntas «indicativas, capciosas ni sugestivas» y el 396 manda rechazar las inadmisibles, sin distinguir quién interroga. Por eso el simulador las objeta. Verificá la práctica de cada tribunal.</p>`;
}

// ---------- mis casos ----------
async function casos(_, vivo) {
  const d = await api("practica"); if (!vivo()) return; const nube = EST?.config.ia === "nube";
  const comunes = pre => `<div class="dos" style="gap:1.2rem"><label>Tu rol<select name="rol"><option value="fiscal">Fiscal</option><option value="defensor">Defensor/a</option></select></label><label>Qué vas a exponer<select name="pieza">${Object.entries(d.piezas).map(([k, v]) => `<option value="${k}"${k === "alegato_clausura" ? " selected" : ""}>${esc(v)}</option>`).join("")}</select></label></div>`;
  P.innerHTML = `<div class="cab"><h1>Mis casos</h1><p>Practicá con un caso tuyo o pedile uno nuevo a la IA.</p></div>
  <div class="dos"><section><h2>Traer un caso mío</h2><form id="propio" class="pila"><label>Contá el caso<small>${nube ? "Usás IA en la nube: el texto sale de tu computadora. Quitá nombres y datos personales." : "Se procesa en tu computadora. Igual conviene no poner nombres reales."}</small><textarea name="relato" rows="9" required></textarea></label>
    <div class="fila"><button type="button" class="dictar" data-dictar="[name=relato]">Dictar</button><label class="boton dictar" tabindex="0">Subir audio<input type="file" accept="audio/*,video/*,.m4a,.opus" hidden data-audio="[name=relato]"></label></div>
    <label>Artículos del Código Penal<small>Opcional. Por ejemplo: 164, 167, 42</small><input name="articulos" maxlength="120"></label>${comunes()}<button class="prin">Crear mi caso</button></form></section>
  <section><h2>Pedir un caso nuevo</h2><form id="nuevo" class="pila"><label>Tema<select name="tema">${["General", "Especial"].map(p => `<optgroup label="Parte ${p}">${d.temas.filter(t => t.parte === p).map(t => `<option value="${t.id}">${esc(t.titulo)}</option>`).join("")}</optgroup>`).join("")}</select></label>${comunes()}<button class="prin">Crear caso nuevo</button><p class="tenue chico">La IA local puede tardar varios minutos. Los artículos salen de la biblioteca, pero el desarrollo lo escribe la IA: leelo con espíritu crítico.</p></form></section></div>
  <section class="pila" style="margin-top:2.6rem"><h2>Guardados</h2>${d.propios.length ? `<ul class="lista">${d.propios.map(c => `<li><div><h3>${esc(c.titulo)}</h3><p>${esc(c.delito)}. ${fecha(c.fecha)}.</p></div><button data-abrir="caso" data-ref="${c.id}" data-rol="${c.rol}">Practicar</button></li>`).join("")}</ul>` : `<p class="tenue">Los casos que crees van a quedar acá.</p>`}</section>`;
  dictados(P);
  for (const f of ["#propio", "#nuevo"]) $(f).onsubmit = e => { e.preventDefault(); const b = $("button.prin", e.target); con(b, "Creando el caso… puede tardar unos minutos", async () => { const r = await api("caso", Object.fromEntries(new FormData(e.target))); if (vivo()) await abrir("caso", r.id, new FormData(e.target).get("rol")); else aviso("Tu caso nuevo ya está en «Mis casos»."); }); };
}
/** Botones «Dictar» y «Subir audio» que escriben en un cuadro de texto. */
function dictados(r) {
  $$("[data-dictar]", r).forEach(b => b.onclick = async () => {
    const c = $(b.dataset.dictar, r);
    if (b.g) { const g = b.g; b.g = null; b.disabled = true; b.textContent = "Transcribiendo…"; const x = await g.terminar(); grab = null; b.disabled = false; b.classList.remove("on"); b.textContent = "Dictar"; if (x) { c.value = (b.base + " " + x.texto).trim(); if (!x.texto) aviso("No se escuchó ninguna palabra."); } return; }
    if (grab) return aviso("Ya hay una grabación en curso.");
    b.base = c.value.trim();
    const g = new Grabador({ transcribir: (w, i, vista) => api(`transcribir?inicio=${i}${vista ? "&vista=1" : ""}`, w), alTexto: t => { c.value = (b.base + " " + t).trim(); }, alSegundo: s => { if (b.g) b.textContent = `Terminar dictado ${seg(s)}`; }, alError: aviso });
    grab = g; try { await g.empezar(); if (g.fin) return; b.g = g; b.classList.add("on"); b.textContent = "Terminar dictado 0:00"; } catch (e) { grab = null; aviso(e.message); }
  });
  $$("[data-audio]", r).forEach(i => { i.parentElement.onkeydown = e => { if (["Enter", " "].includes(e.key)) { e.preventDefault(); i.click(); } }; i.onchange = async () => { const f = i.files[0]; if (!f) return; const l = i.parentElement.firstChild; l.textContent = "Transcribiendo…"; try { const x = await api("transcribir", f); const c = $(i.dataset.audio, r); c.value = (c.value + " " + x.texto).trim(); } catch (e) { aviso(e.message); } l.textContent = "Subir audio"; i.value = ""; }; });
}

// ---------- sesión ----------
async function sesion(id, vivo) { const s = await api("sesion/" + id); if (vivo()) pintar(s); }
function pintar(s) {
  callar(); if (grab) { grab.soltar(); grab = null; }
  REF = {}; for (const f of [...(s.clase?.fuentes || []), ...(s.fuentes || [])]) REF[f.ref] = f;
  const et = `<ol class="etapas">${s.etapas.map((e, i) => `<li class="${i < s.paso ? "ya" : ""}"${i === s.paso ? ' aria-current="step"' : ""}>${NOMBRES[e]}</li>`).join("")}</ol>`;
  const cab = `<div class="cab" style="margin-bottom:1.4rem"><div class="fila">${s.rol ? `<span class="marca-parte ${s.rol}">${ROL[s.rol]}</span>` : ""}${s.caso?.parte ? `<span class="marca-parte">${esc(/^(General|Especial)$/.test(s.caso.parte) ? "Parte " + s.caso.parte : s.caso.parte)}</span>` : ""}${s.caso?.generado ? `<span class="marca-parte">Hecho con IA</span>` : ""}</div><h1>${esc(s.titulo)}</h1></div>`;
  const caso = s.caso && `<div class="hechos">${esc(s.caso.hechos)}</div><h3>Prueba disponible</h3><ul>${s.caso.prueba.map(p => `<li>${esc(p)}</li>`).join("")}</ul>`;
  const lado = s.caso ? `<aside class="exped"><details open><summary>Expediente</summary><div class="pila" style="margin-top:.8rem">${caso.replace('class="hechos"', 'style="white-space:pre-line"')}</div></details>${s.paso > 1 ? `<details><summary>Fuentes de la clase</summary>${s.clase.fuentes.map(f => `<p>${citaBtn(f.ref)}</p>`).join("")}</details>` : ""}</aside>` : "";
  const marco = (h, una) => P.innerHTML = cab + et + `<div class="sesion${una || !lado ? " una" : ""}"><div class="pila g">${h}</div>${una ? "" : lado}</div>`;
  ({ problema, clase, teoria, oral: exponer, replica: exponer, audiencia, devolucion })[s.etapa](s, marco, caso);
  scrollTo(0, 0);
}
async function pasar(s, b, datos, texto = "Guardando…") { await con(b, texto, async () => { const n = await api(`sesion/${s.id}/avanzar`, { etapa: s.etapa, ...datos }); if (location.hash.endsWith(s.id)) pintar(n); }); }

function problema(s, marco, caso) {
  marco(`<section class="pila">${caso}</section>
  <section class="pila"><div class="consigna"><strong>Tu primera consigna</strong>¿Cuál es el problema jurídico central de este caso? Contestá con lo que sabés hoy.</div>
  <p class="tenue">La clase aparece después de tu respuesta. No hay nota en este paso.</p>
  <label>Tu respuesta<textarea id="txt" rows="6"></textarea></label><button class="dictar" data-dictar="#txt">Dictar</button>
  <div class="fila"><button class="prin" id="sig">Responder y abrir la clase</button></div></section>`, true);
  dictados(P); $("#sig").onclick = e => pasar(s, e.target, { texto: $("#txt").value });
}
function clase(s, marco) {
  const c = s.clase, n = (c.texto + c.fuentes.map(f => f.texto).join(" ")).split(/\s+/).length;
  marco(`<section class="pila"><div class="consigna"><strong>El problema jurídico central</strong>${esc(c.pregunta)}</div><details><summary>Comparar con lo que respondí</summary><p style="margin-top:.6rem">${esc(s.respuestas.problema)}</p></details></section>
  ${s.caso.generado ? `<p class="nota">${s.caso.fija ? (s.caso.propio ? "La app no escribe dogmática sobre tu caso." : "La IA inventó los hechos y la prueba, no el derecho.") + " Las normas de abajo son texto literal: controlá que sean las que corresponden." : `Clase escrita con ayuda de la IA. El texto de los artículos es literal; el desarrollo hay que controlarlo.${c.avisos.length ? ` <strong>Citas que no pude verificar:</strong> ${c.avisos.map(a => esc(a.cita)).join("; ")}.` : ""}`}</p>` : ""}
  <article class="lectura"><div><div class="fila no-imp" style="justify-content:space-between;margin-bottom:1.6rem"><span class="tenue chico">Lectura de ${Math.max(3, Math.round(n / 200))} minutos</span><button class="dictar" data-leer="#cuerpo">Escuchar</button></div><div id="cuerpo">${marcar(c.texto)}</div>
  <h2>Fuentes</h2><p class="tenue chico">Normas con texto literal y síntesis de fallos hechas para esta app. No se cita doctrina porque no se pudo verificar. Antes de usar una norma en un escrito, controlá su vigencia.</p>${c.fuentes.map(f => fuenteH(f, true)).join("")}</div></article>
  <div class="fila"><button class="prin" id="sig">Terminé de estudiar</button><button id="imp">Imprimir o guardar en PDF</button></div>`);
  $("#sig").onclick = e => pasar(s, e.target, {}); $("#imp").onclick = () => print();
}
function teoria(s, marco) {
  const c = (k, t, d) => `<div class="pila" style="gap:.5rem"><label>${t}<small>${d}</small><textarea id="${k}" rows="4"></textarea></label><button class="dictar" data-dictar="#${k}">Dictar</button></div>`;
  marco(`<section class="pila g"><div class="consigna"><strong>Armá tu teoría del caso</strong>Sos ${ROL[s.rol].toLowerCase()}. Tres ideas breves: no escribas el discurso.</div>
  ${c("hecho", "El hecho", "¿Qué versión de lo ocurrido vas a sostener?")}${c("derecho", "El derecho", "¿Qué norma aplicás y qué consecuencia pedís?")}${c("prueba", "La prueba", "¿Con qué elementos la sostenés y cuál es tu punto débil?")}
  <div class="fila"><button class="prin" id="sig">Pasar a exponer</button></div></section>`);
  dictados(P); $("#sig").onclick = e => pasar(s, e.target, { hecho: $("#hecho").value, derecho: $("#derecho").value, prueba: $("#prueba").value });
}

function onda(cv) {
  const N = 64, v = Array(N).fill(0), c = cv.getContext("2d"); let viva = true;
  const dib = () => { if (!viva || !cv.isConnected) return; const e = devicePixelRatio || 1, w = cv.clientWidth, h = cv.clientHeight; if (cv.width !== w * e) { cv.width = w * e; cv.height = h * e; } c.setTransform(e, 0, 0, e, 0, 0); c.clearRect(0, 0, w, h); const a = w / N; c.fillStyle = getComputedStyle(cv).color; v.forEach((x, i) => { const t = Math.max(4, x * h); c.beginPath(); c.roundRect(i * a + 1, (h - t) / 2, Math.max(2, a - 3), t, 3); c.fill(); }); };
  dib(); addEventListener("resize", dib); return { poner(x) { v.push(x); v.shift(); dib(); }, fin() { viva = false; removeEventListener("resize", dib); } };
}
/** Estrado: reloj, onda, transcripción en vivo, texto editable y envío. */
function estrado(el, s, o) {
  const tope = o.tope, meta = o.minutos * 60; let total = 0, texto = "", ocupado = false;
  el.innerHTML = `<div class="estrado"><video hidden muted playsinline></video><div class="cabina"><div class="crono" role="timer" aria-label="Tiempo restante">${seg(meta)}</div><canvas class="onda" style="color:var(--voz)" aria-hidden="true"></canvas></div>
   <div class="mandos"><button class="rojo" data-g>${o.boton}</button><button data-p hidden>Pausar</button><label class="linea" data-cam><input type="checkbox"${opc.video === "si" ? " checked" : ""}> Grabar también video</label><label class="boton" data-sub tabindex="0">Subir audio o video<input type="file" accept="audio/*,video/*,.m4a,.opus" hidden></label></div>
   <div class="vivo"><p class="tenue" data-v>${o.vacio || "Lo que digas va a aparecer acá mientras hablás."}</p><div data-ed hidden class="pila"><label>Transcripción<small>Corregí lo que la app haya entendido mal. No mejores tu discurso: se evalúa lo que dijiste.</small><textarea rows="${o.filas || 9}"></textarea></label></div></div></div>
   <div class="fila" data-pie style="margin-top:1.2rem"><button class="prin" data-env hidden>${o.enviar}</button><button class="liso" data-esc>Prefiero escribir</button><button class="liso" data-otra hidden>Grabar de nuevo</button></div>`;
  const q = x => $(x, el), cr = q(".crono"), ed = q("[data-ed]"), ta = $("textarea", ed), v = q("[data-v]"), on = onda(q("canvas")), caja = q(".estrado"), vid = q("video");
  const cola = `sesion=${s.id}&etapa=${s.etapa}`;
  const editar = t => { ed.hidden = false; v.hidden = true; ta.value = t; for (const x of ["[data-env]"]) q(x).hidden = false; q("[data-esc]").hidden = true; };
  const reloj = n => { total = n; const r = meta - n; cr.textContent = (r < 0 ? "+" : "") + seg(r); cr.classList.toggle("poco", r <= 60 && r > 0 && meta > 90); cr.classList.toggle("fin", r <= 0); };
  const verVivo = (t, p) => { v.classList.remove("tenue"); v.textContent = (t || "") + (p ? " …" : ""); q(".vivo").scrollTop = 1e6; };
  const cam = $("input", q("[data-cam]")); cam.onchange = () => ponerOpc("video", cam.checked ? "si" : "no");
  async function parar(motivo) {
    if (!grab || ocupado) return; ocupado = true; const g = grab, b = q("[data-g]"); b.disabled = true; b.textContent = "Escribiendo la versión precisa…"; q("[data-p]").hidden = true; if (motivo) aviso(motivo);
    const x = await g.terminar(); grab = null; vid.hidden = true; vid.srcObject = null; caja.classList.remove("grabando"); on.poner(0); ocupado = false; b.disabled = false; if (!x || !el.isConnected) return;
    if (x.blob?.size) api(`sesion/${s.id}/grabacion?etapa=${s.etapa}&video=${g.o.video ? 1 : 0}&nombre=x.${x.blob.type.includes("mp4") ? "mp4" : "webm"}`, x.blob).catch(e => aviso("No se guardó la grabación: " + e.message));
    total = x.segundos; texto = x.texto; b.hidden = true; q("[data-otra]").hidden = false;
    if (o.directo && texto) return enviar(); editar(texto); if (!texto) aviso("No se escuchó ninguna palabra. Revisá el micrófono en Ajustes o escribí tu exposición.");
  }
  async function empezar() {
    callar(); const b = q("[data-g]"); if (grab) return parar();
    b.disabled = true; b.textContent = "Abriendo el micrófono…"; const conV = cam.checked;
    const g = new Grabador({ video: conV, guardar: true, transcribir: (w, i, vista) => api(`transcribir?${cola}&inicio=${i.toFixed(2)}${vista ? "&vista=1" : ""}`, w), alTexto: verVivo, alNivel: x => on.poner(x), alSegundo: n => { reloj(n); if (n >= tope) parar("Se cumplió el tiempo máximo."); }, alError: aviso });
    grab = g; try { if (!o.directo) await api(`sesion/${s.id}/reiniciar-voz`, { etapa: s.etapa }); await g.empezar(); } catch (e) { g.soltar(); grab = null; b.disabled = false; b.textContent = o.boton; return aviso(e.message); }
    if (!el.isConnected) return g.soltar();
    if (conV) { vid.srcObject = g.flujo; vid.hidden = false; vid.play().catch(() => { }); }
    caja.classList.add("grabando"); b.disabled = false; b.textContent = o.fin || "Terminar"; q("[data-p]").hidden = false; q("[data-cam]").hidden = q("[data-sub]").hidden = q("[data-esc]").hidden = true; v.textContent = "Te escucho. Empezá cuando quieras.";
  }
  const enviar = () => o.alEnviar({ texto: ed.hidden ? texto : ta.value, segundos: total }, q("[data-env]"));
  q("[data-g]").onclick = empezar; q("[data-p]").onclick = e => { if (grab) e.target.textContent = grab.pausar() ? "Seguir" : "Pausar"; };
  q("[data-esc]").onclick = () => { total = 0; editar(""); q("[data-g]").hidden = true; q("[data-otra]").hidden = false; ta.focus(); };
  q("[data-otra]").onclick = () => { on.fin(); estrado(el, s, o); }; q("[data-env]").onclick = enviar;
  const sub = q("[data-sub]"), fi = $("input", sub); sub.onkeydown = e => { if (["Enter", " "].includes(e.key)) { e.preventDefault(); fi.click(); } };
  fi.onchange = async () => { const f = fi.files[0]; if (!f) return; const b = q("[data-g]"); b.disabled = true; sub.firstChild.textContent = "Transcribiendo… puede tardar"; try { await api(`sesion/${s.id}/reiniciar-voz`, { etapa: s.etapa }); const x = await api(`transcribir?${cola}`, f); reloj(x.duracion); total = x.duracion; api(`sesion/${s.id}/grabacion?etapa=${s.etapa}&video=${f.type.startsWith("video") ? 1 : 0}&nombre=${encodeURIComponent(f.name)}`, f).catch(e => aviso(e.message)); b.hidden = true; q("[data-cam]").hidden = true; sub.hidden = true; q("[data-otra]").hidden = false; editar(x.texto); } catch (e) { aviso(e.message); b.disabled = false; sub.firstChild.textContent = "Subir audio o video"; } };
}
function exponer(s, marco) {
  const rep = s.etapa === "replica", ej = s.ejercicio;
  const intro = rep ? `<div class="consigna"><strong>El tribunal pregunta</strong><span id="preg">${esc(s.pregunta_tribunal)}</span></div><div id="contra">${s.contraparte ? `<div class="consigna"><strong>La contraparte responde</strong>${esc(s.contraparte)}</div>` : EST?.ia.lista ? `<button id="pedir">Escuchar también a la contraparte</button>` : ""}</div><p class="tenue">Tenés dos minutos. Contestá en la primera frase y después fundá.</p>`
    : ej ? `<div class="consigna"><strong>${esc(ej.area)}</strong><span id="preg">${esc(ej.consigna)}</span></div><p class="tenue">${esc(ej.tip)}</p>`
      : `<div class="consigna"><strong>${esc(s.pieza.nombre)}</strong>${esc(s.pieza.para)} Primero te escucho. Las correcciones llegan al final.</div><details class="guia"><summary>Ver una estructura posible</summary><ol>${s.pieza.pasos.map(p => `<li>${esc(p)}</li>`).join("")}</ol></details>${s.foco ? `<p><strong>Tu foco de hoy.</strong> ${esc(s.foco.texto)}</p>` : ""}`;
  marco(`<section class="pila">${intro}<div id="es"></div>${rep ? `<div><button class="liso" id="salt">Pasar sin responder</button></div>` : ""}</section>`);
  estrado($("#es"), s, { minutos: rep ? 2 : s.minutos, tope: rep ? 120 : ej ? Math.min(900, s.minutos * 60 + (ej.id === "libre" ? 0 : 60)) : 780, boton: rep ? "Responder" : "Empezar a hablar", enviar: rep || ej ? "Enviar y ver la devolución" : "Enviar mi exposición", alEnviar: (d, b) => pasar(s, b, d) });
  if (rep && opc.leer === "si") hablar(s.pregunta_tribunal);
  if (rep) { $("#salt").onclick = e => pasar(s, e.target, { saltear: true }); const p = $("#pedir"); if (p) p.onclick = () => con(p, "La contraparte está pensando…", async () => { const n = await api(`sesion/${s.id}/contraparte`, {}); if ($("#contra")) { $("#contra").innerHTML = `<div class="consigna"><strong>La contraparte responde</strong>${esc(n.contraparte)}</div>`; if (opc.leer === "si" && !grab) hablar(n.contraparte); } }); }
}
function audiencia(s, marco) {
  const e = s.escenario, queda = Math.max(0, s.limite - s.usados);
  marco(`<details ${s.turnos.length < 3 ? "open" : ""}><summary><strong>El caso y tu objetivo</strong></summary><div class="pila" style="margin-top:.8rem"><p class="hechos">${esc(e.hechos)}</p><p class="tenue">${esc(s.pieza.para)}</p><div class="fila chico">${s.fuentes.map(f => citaBtn(f.ref)).join(" ")}</div></div></details>
  <div class="sala" aria-live="polite">${s.turnos.map(t => `<div class="${t.de === "yo" ? "yo" : ""}"><b>${t.de === "yo" ? "Vos" : esc(t.quien || e.voz)}</b>${esc(t.texto)}</div>`).join("")}<div id="pensando" hidden>Pensando la respuesta…</div></div>
  <section class="pila"><p class="tenue">${queda ? `Quedan ${seg(queda)} de audiencia.` : "Se cumplieron los quince minutos."}</p><div id="es"${queda ? "" : " hidden"}></div><div><button id="cerrar">Cerrar la audiencia y ver la devolución</button></div></section>`);
  const u = s.turnos.at(-1); if (u.de !== "yo" && opc.leer === "si") hablar(u.texto);
  estrado($("#es"), s, { minutos: queda / 60, tope: Math.max(10, Math.min(queda, 300)), boton: "Hablar", fin: "Terminé de hablar", enviar: "Enviar intervención", directo: true, filas: 4, vacio: "Tu intervención va a aparecer acá.", alEnviar: async (d, b) => { $("#pensando").hidden = false; $("#cerrar").disabled = true; const ok = await con(b, "Esperando respuesta…", async () => { const n = await api(`sesion/${s.id}/turno`, d); if (location.hash.endsWith(s.id)) { pintar(n); $("#es").scrollIntoView({ block: "end" }); } return true; }); if (!ok && $("#pensando")) { $("#pensando").hidden = true; $("#cerrar").disabled = false; const x = $("#es [data-ed]"); if (x?.hidden) { x.hidden = false; $("textarea", x).value = d.texto; $("#es [data-v]").hidden = true; $("#es [data-env]").hidden = false; } } } });
  $("#cerrar").onclick = ev => pasar(s, ev.target, {});
}

function resaltar(t, m) { let h = esc(t); const ks = Object.keys(m.muletillas).map(k => k.split(" / ")).flat().map(k => k.replace(/[…¿?]/g, "").trim()).filter(k => k.length > 1 && k !== "no").sort((a, b) => b.length - a.length); if (ks.length) h = h.replace(new RegExp(`(?<![\\p{L}&;])(${ks.map(k => k === "este" ? "este(?=\\s*(?:,|\\.{2,}|…))" : k === "eh" ? "e+h+" : k === "em" ? "e+m+" : k === "nada" ? "nada(?=\\s*,)" : k === "bueno" ? "bueno(?=\\s*[,.…])" : k).join("|")})(?!\\p{L})`, "giu"), "<mark>$1</mark>"); return h; }
function devolucion(s, marco) {
  const ev = s.evaluacion || {}, d = s.devolucion;
  if (ev.estado !== "lista" || !d) {
    if (ev.estado === "error") { marco(`<p class="nota mal">${esc(ev.error)}</p><div><button class="prin" id="re">Evaluar de nuevo</button></div>`, true); $("#re").onclick = e => con(e.target, "Evaluando…", async () => pintar(await api(`sesion/${s.id}/evaluar`, {}))); return; }
    marco(`<div class="espera"><h2>Estoy revisando tu exposición</h2><p id="paso">${esc(ev.paso || "")}</p><div class="pulso"><i></i></div><p class="tenue">Con la IA local puede tardar entre uno y varios minutos, según tu computadora. Podés salir de esta pantalla: la devolución queda guardada en Progreso.</p></div>`, true);
    let t; const mirar = async () => { try { const n = await api("sesion/" + s.id); if (!location.hash.endsWith(s.id)) return; if (n.evaluacion?.estado !== "trabajando") return pintar(n); if ($("#paso")) $("#paso").textContent = n.evaluacion.paso; } catch { } t = setTimeout(mirar, 2000); }; t = setTimeout(mirar, 1200); dejar = () => clearTimeout(t); return;
  }
  const m = d.metricas, auto = d.puntos.length && (!d.con_ia || s.corregir), falta = d.puntos.some(p => p.estado === null);
  const E = { si: "Lo dijiste", parcial: "A medias", no: "Faltó" }, sec = (t, h) => h ? `<section class="pila"><h2>${t}</h2>${h}</section>` : "";
  const texto = s.turnos ? s.turnos.map(t => (t.de === "yo" ? "Vos: " : (t.quien || s.escenario.voz) + ": ") + t.texto).join("\n\n") : s.respuestas.oral.texto + (s.respuestas.replica?.texto ? "\n\nRespuesta al tribunal:\n" + s.respuestas.replica.texto : "");
  const citas = d.citas.map(c => `<li><strong>${esc(c.cita)}.</strong> ${c.estado === "ok" ? "Verificada. " : c.estado === "no" ? "⚠ No verificada. " : ""}${esc(c.detalle)}</li>`).join("");
  marco(`<div class="nota-final"><div class="n">${d.puntaje ?? "–"}<small> / 100</small></div><div class="pila" style="gap:.6rem"><h2>${d.consejo ? "Para la próxima" : falta ? "Falta tu autoevaluación" : "Resultado"}</h2><p>${esc(d.consejo) || (falta ? "Marcá abajo qué puntos desarrollaste y vas a ver el puntaje." : "Mirá las mediciones y elegí un solo aspecto para mejorar.")}</p></div></div>
  ${d.aviso ? `<p class="nota">${esc(d.aviso)}</p>` : ""}
  ${s.grabaciones.map(g => { const u = `/api/sesion/${s.id}/grabacion/${g.archivo}`; return `<div class="no-imp pila" style="gap:.5rem">${g.video ? `<video controls preload="metadata" src="${u}" style="width:100%;max-height:26rem;background:#000"></video>` : `<audio controls preload="metadata" src="${u}" style="width:100%"></audio>`}<a class="chico" download="${esc(s.titulo)} ${g.archivo}" href="${u}">Guardar una copia de ${{ replica: "la réplica", audiencia: "la intervención" }[g.etapa] || "la exposición"}</a></div>`; }).join("")}
  ${sec("Los puntos que decidían el caso", d.puntos.length ? `<p class="tenue">${auto ? "Sé honesto: marcá solo lo que desarrollaste." : (s.caso?.fija ? "Los puntos son una guía general de alegato, no una solución de este caso." : s.caso?.generado ? "Los puntos los escribió la IA y no están controlados." : "Los puntos son los del caso.") + " La IA busca si los dijiste y puede pasar alguno por alto."}</p><div>${d.puntos.map((p, i) => `<div class="punto">${auto ? `<select data-pt="${i}" aria-label="${esc(p.punto)}"><option value="">Elegir</option>${Object.entries(E).map(([k, v]) => `<option value="${k}"${p.estado === k ? " selected" : ""}>${v}</option>`).join("")}</select>` : `<span class="est ${p.estado}">${E[p.estado]}</span>`}<div><p>${esc(p.punto)}</p>${p.cita ? `<p class="tenue chico">Dijiste: «${esc(p.cita)}»</p>` : ""}</div></div>`).join("")}</div>${auto ? `<div><button class="prin" id="auto">Calcular puntaje</button></div>` : `<div><button id="corr">Corregir a la IA</button></div>`}` : "")}
  ${sec("Errores para corregir", d.errores.length && `<p class="tenue">Errores típicos de este caso que parecen estar en tu exposición. Cada uno resta cinco puntos.</p>` + d.errores.map((e, i) => `<div class="nota mal"><p><strong>${esc(e.problema)}</strong></p>${e.dijo ? `<p>Dijiste: «${esc(e.dijo)}»</p>` : "<p>No lo encontré en tu exposición.</p>"}${s.corregir ? `<label class="linea"><input type="checkbox" data-err="${i}"> No cometí este error</label>` : ""}</div>`).join(""))}
  ${sec("Decilo mejor", d.reformulaciones.map(r => `<div class="cambio"><div><b>Dijiste</b>${esc(r.dijo)}</div><div><b>Probá así</b>${esc(r.mejor)}</div></div>`).join(""))}
  ${sec("Cómo lo expresaste", d.criterios.length ? `<p class="tenue">Comentarios de la IA sobre la forma. No opina sobre derecho: eso sale de los puntos del caso.</p><div>${d.criterios.map(c => `<div class="crit"><b>${esc(c.criterio)}</b><b>${c.puntaje}/10</b><div class="barra"><i style="width:${c.puntaje * 10}%"></i></div><p>${esc(c.comentario)}</p></div>`).join("")}</div>` : "")}
  ${sec("Cómo hablaste", `<div class="medidas"><div><b>${m.ppm ?? "–"}</b><span>palabras por minuto. Rango orientativo: 115 a 160</span></div><div><b>${m.muletillas_total}</b><span>muletillas${m.muletillas_por_minuto != null ? `, ${num(m.muletillas_por_minuto, 1)} por minuto` : ""}</span></div><div><b>${m.pausas.length}</b><span>pausas de más de un segundo y medio</span></div><div><b>${num(m.palabras_por_frase, 1)}</b><span>palabras por frase. Hasta 25 se sigue bien</span></div></div>
   ${m.muletillas_total ? `<p>Las que más usaste: ${Object.entries(m.muletillas).slice(0, 4).map(([k, v]) => `«${esc(k)}» (${v})`).join(", ")}.</p>` : ""}${m.repeticiones.length ? `<p>Palabras repetidas: ${m.repeticiones.map(r => `«${esc(r.palabra)}» (${r.veces})`).join(", ")}.</p>` : ""}${m.pausas.length ? `<p class="tenue">La pausa más larga duró ${num(m.pausas.reduce((a, p) => Math.max(a, p.dura), 0), 1)} segundos. Una pausa después de una idea fuerte suma; en medio de una frase, resta.</p>` : ""}`)}
  ${sec("Lo que hiciste bien", d.aciertos.length ? `<ul>${d.aciertos.map(a => `<li>${esc(a)}</li>`).join("")}</ul>` : "")}
  ${sec("Tu primera intuición", s.clase && `<div class="cambio"><div><b>Antes de estudiar dijiste</b>${esc(s.respuestas.problema)}</div><div><b>El problema central era</b>${esc(s.clase.pregunta)}</div></div>`)}
  ${sec("Control de citas", citas && `<ul>${citas}</ul>`)}${d.citas_ia?.length ? `<p class="nota">En sus comentarios, la IA mencionó algo que no pude verificar: ${d.citas_ia.map(c => esc(c.cita)).join("; ")}. No lo uses sin controlarlo.</p>` : ""}
  ${s.cierre ? sec("Una apertura posible", s.cierre.guion && `<div class="consigna">${esc(s.cierre.guion)}</div>`) + sec("Lo que iba a decir la otra parte", `<ul>${s.cierre.contraparte.map(x => `<li>${esc(x)}</li>`).join("")}</ul>`) + sec("Errores frecuentes en este caso", `<ul>${s.cierre.errores.map(x => `<li>${esc(x)}</li>`).join("")}</ul>`) : ""}
  <details><summary><strong>Transcripción completa</strong></summary><p class="trans" style="margin-top:1rem">${resaltar(texto, m)}</p></details>
  <div class="fila no-imp"><a class="boton prin" href="#/">Volver a Hoy</a><button data-abrir="${s.tipo}" data-ref="${s.ref}" data-rol="${s.rol || ""}">Repetir</button><button id="imp">Guardar en PDF</button><button class="liso" id="re">Volver a evaluar</button></div>`, true);
  $("#imp").onclick = () => { $$("details", P).forEach(x => x.open = true); print(); };
  $("#re").onclick = e => con(e.target, "Evaluando…", async () => pintar(await api(`sesion/${s.id}/evaluar`, {})));
  const a = $("#auto"); if (a) a.onclick = () => { const es = $$("[data-pt]").map(x => x.value); if (es.includes("")) return aviso("Marcá una opción en cada punto."); con(a, "Calculando…", async () => pintar(await api(`sesion/${s.id}/autoevaluar`, { estados: es, errores: d.errores.map((_, i) => i).filter(i => !$(`[data-err="${i}"]`)?.checked) }))); };
}

// ---------- biblioteca ----------
async function biblioteca(_, vivo) {
  const pinta = async q => {
    const d = await api("biblioteca?q=" + encodeURIComponent(q || "")); if (!vivo()) return;
    $("#res").innerHTML = q ? (d.resultados.length ? d.resultados.map(f => fuenteH(f)).join("") : `<p class="tenue">No encontré nada con esas palabras. Probá con el número de artículo o con otro término.</p>`)
      : `<h2>Jurisprudencia cargada</h2><p class="tenue">Todos son fallos de la Corte Suprema. No hay fallos del Tribunal Superior de Justicia de Córdoba: no tuve acceso a una fuente verificable. Podés sumarlos como material propio.</p>${d.fallos.map(f => fuenteH(f)).join("")}
         <h2 style="margin-top:2rem">Normas</h2><ul class="lista">${d.normas.map(n => `<li><div><h3>${esc(n.nombre)}</h3><p>${n.arts} artículos. ${esc(n.origen)}</p></div><a href="${esc(n.url)}" target="_blank" rel="noopener noreferrer">Ver en la fuente</a></li>`).join("")}</ul>`;
    $("#mat").innerHTML = d.materiales.length ? d.materiales.map(m => `<li><div><h3>${esc(m.titulo)}</h3><p>${num(m.palabras)} palabras. ${fecha(m.fecha)}</p></div><button data-borrar="${m.id}">Quitar</button></li>`).join("") : `<li><p class="tenue">Todavía no cargaste nada.</p></li>`;
  };
  P.innerHTML = `<div class="cab"><h1>Biblioteca</h1><p>Lo único que la app cita. Si una fuente no está acá, te lo dice.</p></div>
  <form id="bus" class="fila" style="flex-wrap:nowrap"><input id="q" type="search" placeholder="Artículo, delito o palabra" aria-label="Buscar en la biblioteca"><button class="prin">Buscar</button></form>
  <div class="sesion" style="margin-top:2rem"><div id="res" class="pila" style="gap:.4rem"></div><aside class="pila g"><section class="pila"><h2>Preguntarle al profe</h2><textarea id="preg" rows="4" aria-label="Tu pregunta" placeholder="¿Qué diferencia hay entre exceso y legítima defensa?"></textarea><button id="pre">Preguntar</button><div id="rta" aria-live="polite"></div></section>
  <section class="pila"><h2>Mi material</h2><p class="tenue chico">Sumá apuntes, doctrina o fallos en PDF o TXT. Aparecen en la búsqueda y en las respuestas del profe.</p><input type="file" id="arch" accept=".pdf,.txt,.md" aria-label="Agregar material"><ul class="lista" id="mat"></ul></section></aside></div>`;
  await pinta(""); if (!vivo()) return;
  $("#bus").onsubmit = e => { e.preventDefault(); pinta($("#q").value.trim()).catch(e => aviso(e.message)); };
  $("#arch").onchange = async e => { const f = e.target.files[0]; if (!f) return; try { await api("material?nombre=" + encodeURIComponent(f.name), f); aviso("Material agregado."); await pinta($("#q").value.trim()); } catch (x) { aviso(x.message); } e.target.value = ""; };
  $("#mat").onclick = e => { const b = e.target.closest("[data-borrar]"); if (b && confirm("¿Quitar este material de la biblioteca?")) con(b, "", async () => { await api("material/" + b.dataset.borrar, undefined, { method: "DELETE" }); await pinta(""); }); };
  $("#pre").onclick = e => con(e.target, "Pensando…", async () => { const r = await api("profe", { pregunta: $("#preg").value }); if (!vivo()) return; r.fuentes.forEach(f => REF[f.ref] = f); $("#rta").innerHTML = `<div class="pila">${marcar(r.respuesta)}${r.citas.length ? `<p class="nota">No pude verificar: ${r.citas.map(c => esc(c.cita)).join("; ")}.</p>` : ""}<p class="chico tenue">Respuesta escrita por la IA: puede equivocarse. Controlala con el texto de las fuentes: ${r.fuentes.map(f => citaBtn(f.ref)).join(", ")}</p></div>`; });
}

// ---------- progreso ----------
async function progreso(_, vivo) {
  const h = await api("historial"); if (!vivo()) return; const TIPO = { caso: "Caso", oratoria: "Expresión", audiencia: "Audiencia" };
  const MED = { puntaje: ["Puntaje", 0, 100, 0], ppm: ["Palabras por minuto", 60, 220, 0], mul: ["Muletillas por minuto", 0, null, 1] };
  P.innerHTML = `<div class="cab"><h1>Progreso</h1><p>${h.length ? "Todo lo que practicaste, con sus grabaciones." : "Todavía no hay prácticas. Empezá por la sesión de hoy."}</p></div>${h.length ? `<div class="pila g"><section class="pila"><div class="segm" role="group" aria-label="Medida del gráfico">${Object.entries(MED).map(([k, v], i) => `<button data-m="${k}" aria-pressed="${!i}">${v[0]}</button>`).join("")}</div><div class="grafico" id="gr"></div></section>
  <div class="tabla"><table><thead><tr><th>Fecha</th><th>Práctica</th><th>Rol</th><th class="d">Puntaje</th><th class="d">Pal./min</th><th class="d">Mulet./min</th><th></th></tr></thead><tbody>${h.map(s => `<tr><td>${fecha(s.fecha)}</td><td><a href="#/sesion/${s.id}">${esc(s.titulo)}</a><br><span class="tenue chico">${TIPO[s.tipo]}${s.terminada ? "" : ", sin terminar"}</span></td><td>${ROL[s.rol] || ""}</td><td class="d">${s.puntaje ?? "–"}</td><td class="d">${s.ppm ?? "–"}</td><td class="d">${s.mul == null ? "–" : num(s.mul, 1)}</td><td class="d"><button class="liso" data-bor="${s.id}">Borrar</button></td></tr>`).join("")}</tbody></table></div></div>` : `<a class="boton prin" href="#/">Ir a Hoy</a>`}`;
  if (!h.length) return;
  const dib = k => {
    const [nom, lo, hi0, dec] = MED[k], ds = h.filter(s => s.terminada && s[k] != null).reverse().slice(-30), g = $("#gr");
    if (ds.length < 2) return g.innerHTML = `<p class="tenue">Con dos prácticas terminadas vas a ver tu evolución.</p>`;
    const W = 900, H = 260, L = 38, R = 46, T = 16, B = 30, hi = hi0 || Math.max(6, Math.ceil(Math.max(...ds.map(d => d[k])) / 2) * 2), lim = v => Math.max(lo, Math.min(hi, v));
    const X = i => L + i * (W - L - R) / (ds.length - 1), Y = v => T + (1 - (lim(v) - lo) / (hi - lo)) * (H - T - B), ej = [0, .25, .5, .75, 1].map(f => lo + f * (hi - lo));
    g.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${nom} en tus últimas ${ds.length} prácticas. Los valores están en la tabla.">${ej.map(v => `<line x1="${L}" x2="${W - R}" y1="${Y(v)}" y2="${Y(v)}" stroke="var(--linea)"/><text x="${L - 8}" y="${Y(v) + 4}" text-anchor="end">${num(v, 1)}</text>`).join("")}
    <polyline points="${ds.map((d, i) => X(i) + "," + Y(d[k])).join(" ")}" fill="none" stroke="var(--p)" stroke-width="2" stroke-linejoin="round"/>${ds.map((d, i) => `<circle cx="${X(i)}" cy="${Y(d[k])}" r="4.5" fill="var(--p)" stroke="var(--hoja)" stroke-width="2"/>`).join("")}
    <text x="${X(ds.length - 1) + 10}" y="${Y(ds.at(-1)[k]) + 4}" style="font-weight:700;fill:var(--tinta)">${num(ds.at(-1)[k], dec)}</text><text x="${L}" y="${H - 6}">${fecha(ds[0].fecha)}</text><text x="${W - R}" y="${H - 6}" text-anchor="end">${fecha(ds.at(-1).fecha)}</text><line id="mira" y1="${T}" y2="${H - B}" stroke="var(--tenue)" stroke-dasharray="3 3" visibility="hidden"/></svg><div class="globo" hidden></div>`;
    const sv = $("svg", g), gl = $(".globo", g), mi = $("#mira", g);
    sv.onpointermove = e => { const r = sv.getBoundingClientRect(), i = Math.max(0, Math.min(ds.length - 1, Math.round(((e.clientX - r.left) / r.width * W - L) / (W - L - R) * (ds.length - 1)))), d = ds[i], es = r.width / W; mi.setAttribute("x1", X(i)); mi.setAttribute("x2", X(i)); mi.setAttribute("visibility", "visible"); gl.hidden = false; gl.innerHTML = `<strong>${num(d[k], dec)}</strong><br>${esc(d.titulo)}<br>${fecha(d.fecha)}`; const x = (r.left - g.getBoundingClientRect().left) + X(i) * es, w = gl.offsetWidth / 2; gl.style.left = Math.max(w + 4, Math.min(g.clientWidth - w - 4, x)) + "px"; gl.style.top = (r.top - g.getBoundingClientRect().top + Math.max(Y(d[k]), 74) * es) + "px"; };
    sv.onpointerleave = () => { gl.hidden = true; mi.setAttribute("visibility", "hidden"); };
  };
  dib("puntaje"); $(".segm").onclick = e => { const b = e.target.closest("[data-m]"); if (!b) return; $$(".segm button").forEach(x => x.setAttribute("aria-pressed", x === b)); dib(b.dataset.m); };
  $("tbody").onclick = e => { const b = e.target.closest("[data-bor]"); if (b && confirm("¿Borrar esta práctica y sus grabaciones? No se puede deshacer.")) con(b, "", async () => { await api("sesion/" + b.dataset.bor, undefined, { method: "DELETE" }); ir(); }); };
}

// ---------- ajustes ----------
async function ajustes(_, vivo) {
  await verEstado(); if (!vivo()) return; if (!EST) throw new Error("La app no responde.");
  const c = EST.config, seg_ = (k, os) => `<div class="segm" role="group" data-o="${k}">${os.map(([v, t]) => `<button data-v="${v}" aria-pressed="${opc[k] === v}">${t}</button>`).join("")}</div>`, fila = (t, d, h) => `<div class="ajuste"><div><strong>${t}</strong>${d ? `<p>${d}</p>` : ""}</div><div>${h}</div></div>`, sel = (n, os, v) => `<select name="${n}" aria-label="${n}">${os.map(([a, b]) => `<option value="${esc(a)}"${a === v ? " selected" : ""}>${esc(b)}</option>`).join("")}</select>`;
  const ms = [...new Set([...(EST.ia.modelos || []), c.modelo])];
  P.innerHTML = `<div class="cab"><h1>Ajustes</h1></div><div class="pila g">
  <section><h2>Apariencia</h2>${fila("Tema", "", seg_("tema", [["auto", "Automático"], ["claro", "Claro"], ["sepia", "Sepia"], ["oscuro", "Oscuro"]]))}${fila("Color", "", seg_("color", [["petroleo", "Petróleo"], ["indigo", "Índigo"], ["lapacho", "Lapacho"], ["monte", "Monte"]]))}${fila("Tamaño de letra", "Se aplica a toda la app.", seg_("letra", [["90", "Chica"], ["100", "Normal"], ["115", "Grande"], ["130", "Muy grande"]]))}${fila("Ancho de lectura", "", seg_("ancho", [["normal", "Cómodo"], ["ancho", "Todo el ancho"]]))}</section>
  <section><h2>Voz y grabación</h2>${fila("Quién transcribe", "Whisper trabaja en tu computadora. El reconocimiento del navegador es más rápido, pero envía el audio a Google o Microsoft.", seg_("oido", [["whisper", "Whisper local"], ["navegador", "Navegador"]]))}
   ${fila("Leer en voz alta", "El juez, el testigo y las preguntas del tribunal.", seg_("leer", [["si", "Sí"], ["no", "No"]]))}${fila("Voz", "", `<div class="fila" style="flex-wrap:nowrap"><select id="vz" aria-label="Voz"></select><button id="pv">Probar</button></div>`)}${fila("Velocidad de la voz", "", seg_("vozVel", [["0.85", "Lenta"], ["1", "Normal"], ["1.15", "Rápida"]]))}
   ${fila("Micrófono", "", `<select id="mi" aria-label="Micrófono"></select>`)}${fila("Probar el micrófono", "Leé en voz alta: «El imputado se presentó ante el tribunal a las nueve y cuarto». Dura siete segundos.", `<div class="pila" style="gap:.6rem"><button id="pm">Probar</button><p id="pmr" role="status"></p></div>`)}${fila("Cámara", "", `<div class="fila"><select id="ca" aria-label="Cámara"></select><button id="de">Buscar micrófonos y cámaras</button></div>`)}</section>
  <form id="fc"><h2>Inteligencia artificial</h2>${fila("Tu nombre", "Para el saludo. Queda en esta computadora.", `<input name="nombre" maxlength="60" value="${esc(c.nombre)}" aria-label="Tu nombre">`)}${fila("Motor", "", sel("ia", [["ollama", "Ollama, en mi computadora"], ["nube", "Servicio en la nube, con clave propia"], ["ninguna", "Sin IA"]], c.ia))}
   <div data-si="ollama">${fila("Modelo", EST.ia.modelos?.length ? "Los que tenés descargados." : "Abrí Ollama para ver los modelos descargados.", sel("modelo", ms.map(m => [m, m]), c.modelo))}${fila("Memoria de trabajo", "Más alta: admite exposiciones más largas, pero es más lenta.", sel("contexto", [["4096", "Baja"], ["8192", "Normal"], ["16384", "Alta"]], String(c.contexto)))}</div>
   <div data-si="nube"><p class="nota" style="margin-top:1rem">En este modo, el caso, tu transcripción y tus respuestas se envían al servicio que elijas. No lo uses con datos de clientes. El audio y el video no se envían.</p>${fila("Dirección", "Cualquier servicio compatible con la API de OpenAI. La de Gemini ya viene puesta.", `<input name="nube_url" value="${esc(c.nube_url)}" aria-label="Dirección">`)}${fila("Modelo en la nube", "El nombre que indica el servicio.", `<input name="nube_modelo" value="${esc(c.nube_modelo)}" aria-label="Modelo en la nube">`)}${fila("Clave", c.tiene_clave ? "Hay una clave guardada. Escribí otra para reemplazarla." : "Se guarda en tu computadora.", `<input name="nube_clave" type="password" autocomplete="off" aria-label="Clave">`)}</div>
   ${fila("Precisión de la transcripción", "Mientras hablás ves un adelanto rápido; después se reescribe con esta precisión. La primera vez que elegís una opción, se descarga de internet.", sel("voz_final", [["small", "Básica, para una PC lenta"], ["medium", "Buena, más lenta"], ["large-v3-turbo", "Máxima (recomendada)"]], c.voz_final))}
   <div class="fila" style="margin-top:1.4rem"><button class="prin">Guardar cambios</button><button type="button" id="prb">Probar la IA</button></div></form></div>`;
  P.onclick = null; $$("[data-o]").forEach(g => g.onclick = e => { const b = e.target.closest("[data-v]"); if (!b) return; ponerOpc(g.dataset.o, b.dataset.v); $$("button", g).forEach(x => x.setAttribute("aria-pressed", x === b)); verEstado(); });
  const f = $("#fc"), ver = () => $$("[data-si]", f).forEach(x => x.hidden = x.dataset.si !== f.ia.value); f.ia.onchange = ver; ver();
  f.onsubmit = e => { e.preventDefault(); con($("button.prin", f), "Guardando…", async () => { await api("config", Object.fromEntries(new FormData(f))); aviso("Cambios guardados."); ajustes(_, vivo); }); };
  $("#prb").onclick = e => con(e.target, "Probando…", async () => { const r = await api("profe", { pregunta: "¿Qué exige la legítima defensa?" }); ficha(`<h2>La IA funciona</h2><p>${esc(r.respuesta)}</p>`); });
  const vz = () => { const v = $("#vz"); if (v) v.innerHTML = `<option value="">Automática</option>` + voces().map(x => `<option value="${esc(x.voiceURI)}"${x.voiceURI === opc.voz ? " selected" : ""}>${esc(x.name)}${x.localService ? "" : " (usa internet)"}</option>`).join(""); }; vz(); if ("speechSynthesis" in window) speechSynthesis.onvoiceschanged = vz;
  $("#vz").onchange = e => ponerOpc("voz", e.target.value); $("#pv").onclick = () => hablar("Buenos días. Se abre la audiencia. Tiene la palabra la defensa.");
  const dis = async () => { const l = await navigator.mediaDevices?.enumerateDevices().catch(() => []) || []; for (const [id, k, o] of [["#mi", "audioinput", "micro"], ["#ca", "videoinput", "camara"]]) if ($(id)) { $(id).innerHTML = `<option value="">Predeterminado</option>` + l.filter(d => d.kind === k && d.deviceId && d.label).map(d => `<option value="${esc(d.deviceId)}"${d.deviceId === opc[o] ? " selected" : ""}>${esc(d.label)}</option>`).join(""); $(id).onchange = e => ponerOpc(o, e.target.value); } }; dis();
  $("#pm").onclick = e => con(e.target, "Hablá ahora…", async () => {
    if (grab) throw new Error("Ya hay una grabación en curso."); const r = $("#pmr"), g = grab = new Grabador({ transcribir: (w, i, vista) => vista ? Promise.resolve({ texto: "" }) : api("transcribir", w), alNivel: x => { r.textContent = "▮".repeat(Math.max(1, Math.round(x * 20))); }, alError: aviso });
    try { await g.empezar(); await new Promise(z => setTimeout(z, 7000)); e.target.textContent = "Transcribiendo…"; const x = await g.terminar(), f = g.fuerte || 0, ru = g.piso || 0;
      const cons = !x?.texto ? "No escuché ninguna palabra. Elegí otro micrófono arriba y probá de nuevo." : f < .03 ? "Se te escucha bajo. Acercate a unos 20 cm o subí el volumen del micrófono en Windows." : ru > f / 8 ? "Hay bastante ruido de fondo. Acercate al micrófono o usá auriculares con micrófono." : "El sonido llega bien.";
      if (r.isConnected) r.innerHTML = `${x?.texto ? `Entendí: «${esc(x.texto)}»<br>` : ""}<strong>${cons}</strong>`;
    } finally { g.soltar(); grab = null; }
  });
  $("#de").onclick = e => con(e.target, "Buscando…", async () => { let m; try { m = await navigator.mediaDevices.getUserMedia({ audio: true, video: true }); } catch { try { m = await navigator.mediaDevices.getUserMedia({ audio: true }); } catch { throw new Error("El navegador no dio permiso o no hay micrófono."); } } await dis(); m.getTracks().forEach(t => t.stop()); });
}

verEstado(); setInterval(() => { if (!document.hidden) verEstado(); }, 20000); ir();
