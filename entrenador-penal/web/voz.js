"use strict";
// ---------- Micrófono, cámara y transcripción ----------
const HZ = 16000;
function aWav(partes) {
  const n = partes.reduce((a, p) => a + p.length, 0), b = new ArrayBuffer(44 + n * 2), v = new DataView(b);
  const t = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
  t(0, "RIFF"); v.setUint32(4, 36 + n * 2, true); t(8, "WAVEfmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
  v.setUint32(24, HZ, true); v.setUint32(28, HZ * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); t(36, "data"); v.setUint32(40, n * 2, true);
  let o = 44; for (const p of partes) for (let i = 0; i < p.length; i++, o += 2) v.setInt16(o, Math.max(-1, Math.min(1, p[i])) * 32767, true);
  return new Blob([b], { type: "audio/wav" });
}
class Grabador {
  // o: { video, guardar, transcribir(blob, inicio, vista) -> {texto}. Con vista: adelanto rápido; sin vista: texto definitivo, alTexto(texto, pendiente), alNivel(0..1), alSegundo(s), alError(msg) }
  constructor(o) { this.o = o; this.tramos = []; this.grupo = null; this.fuerte = 0; this.buf = []; this.n = 0; this.inicio = 0; this.muestras = 0; this.silencio = 0; this.habla = 0; this.cola = Promise.resolve(); this.cola2 = Promise.resolve(); this.pend = 0; this.pausado = false; this.trozos = []; }
  async empezar() {
    const audio = { channelCount: 1, echoCancellation: true, noiseSuppression: true, autoGainControl: true };
    if (opc.micro) audio.deviceId = { ideal: opc.micro };
    const video = this.o.video ? { width: { ideal: 1280 }, height: { ideal: 720 }, ...(opc.camara ? { deviceId: { ideal: opc.camara } } : {}) } : false;
    try { this.flujo = await navigator.mediaDevices.getUserMedia({ audio, video }); }
    catch (e) {
      throw new Error(e.name === "NotAllowedError" ? "El navegador no tiene permiso para usar el micrófono. Hacé clic en el ícono a la izquierda de la dirección y permitilo."
        : e.name === "NotFoundError" ? (this.o.video ? "No encontré un micrófono o una cámara. Conectalos o grabá solo audio." : "No encontré un micrófono conectado.")
          : "Otro programa está usando el micrófono o la cámara. Cerralo y probá de nuevo.");
    }
    try {
      this.ctx = new AudioContext({ sampleRate: HZ }); await this.ctx.audioWorklet.addModule("pcm.js");
      const f = this.ctx.createMediaStreamSource(this.flujo); this.nodo = new AudioWorkletNode(this.ctx, "pcm");
      f.connect(this.nodo); this.nodo.port.onmessage = e => this.bloque(e.data);
    } catch (e) { this.soltar(); throw new Error("Este navegador no permite procesar el audio. Usá Microsoft Edge o Google Chrome."); }
    if (this.o.guardar) {
      const tipos = this.o.video ? ["video/webm;codecs=vp8,opus", "video/webm", "video/mp4"] : ["audio/webm;codecs=opus", "audio/webm", "audio/mp4"];
      this.mime = tipos.find(t => MediaRecorder.isTypeSupported(t)) || "";
      this.rec = new MediaRecorder(this.flujo, this.mime ? { mimeType: this.mime, videoBitsPerSecond: 1200000, audioBitsPerSecond: 64000 } : {});
      this.rec.ondataavailable = e => e.data.size && this.trozos.push(e.data); this.rec.start(1000);
    }
    if (opc.oido === "navegador") this.reconocer();
  }
  get segundos() { return this.muestras / HZ; }
  bloque(b) {
    if (this.pausado || this.fin) return;
    let s = 0; for (const x of b) s += x * x; const rms = Math.sqrt(s / b.length);
    this.piso = this.piso === undefined ? Math.min(rms, .01) : rms < this.piso ? rms : this.piso * .995 + Math.min(rms, .02) * .005;
    const habla = rms > Math.max(.008, this.piso * 2.6);
    this.o.alNivel?.(Math.min(1, rms * 7)); this.muestras += b.length;
    if (Math.floor(this.segundos) !== this.ult) { this.ult = Math.floor(this.segundos); this.o.alSegundo?.(this.ult); }
    if (opc.oido === "navegador") return;
    this.buf.push(b); this.n += b.length; this.silencio = habla ? 0 : this.silencio + b.length; if (habla) { this.habla += b.length; this.fuerte = Math.max(rms, this.fuerte * .999); }
    const d = this.n / HZ;
    if (!this.habla && d > 3) { const q = this.buf.splice(0, this.buf.length - 5).reduce((a, x) => a + x.length, 0); this.n -= q; this.inicio += q / HZ; }  // solo silencio: no se manda
    else if (d >= 8 && this.silencio >= HZ * .6 || d >= 25) this.cortar();
  }
  cortar() {
    if (!this.habla || !this.n) { this.inicio += this.n / HZ; this.buf = []; this.n = 0; return; }
    const w = aWav(this.buf), t = { texto: "" }, g = this.grupo ||= { ini: this.inicio, partes: [], n: 0, t: [] }; this.tramos.push(t);
    const ini = this.inicio, hueco = Math.round((ini - g.ini) * HZ) - g.n; if (hueco > 0) { g.partes.push(new Float32Array(hueco)); g.n += hueco; }
    g.partes.push(...this.buf); g.n += this.n; g.t.push(t);
    this.inicio += this.n / HZ; this.buf = []; this.n = 0; this.habla = 0; this.silencio = 0; this.pend++; this.avisar();
    this.cola = this.cola.then(async () => { try { if (!t.listo && !this.fin) { const x = (await this.o.transcribir(w, ini, true)).texto; if (!t.listo) t.texto = x; } } catch (e) { this.o.alError?.(e.message); } this.pend--; this.avisar(); });
    if (g.n >= HZ * 20) this.definir();
  }
  definir() {  // el modelo preciso reescribe los tramos juntos: con más contexto se equivoca menos
    const g = this.grupo; if (!g) return; this.grupo = null; const w = aWav(g.partes); g.partes = [];
    this.cola2 = this.cola2.then(async () => { try { const x = (await this.o.transcribir(w, g.ini)).texto; g.t.forEach((t, i) => { t.listo = true; t.texto = i ? "" : x; }); } catch (e) { this.o.alError?.(e.message); } this.avisar(); });
  }
  avisar() { this.o.alTexto?.(this.texto, this.pend); }
  get texto() { return this.tramos.map(t => t.texto).filter(Boolean).join(" ") + (this.parcial ? " " + this.parcial : ""); }
  reconocer() {
    const R = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!R) { this.o.alError?.("Este navegador no tiene reconocimiento de voz propio. Usá Edge o Chrome, o cambiá a Whisper en Ajustes."); return; }
    const r = this.rn = new R(); r.lang = "es-AR"; r.continuous = true; r.interimResults = true;
    r.onresult = e => { this.parcial = ""; for (let i = e.resultIndex; i < e.results.length; i++) e.results[i].isFinal ? this.tramos.push({ texto: e.results[i][0].transcript.trim() }) : this.parcial = e.results[i][0].transcript; this.avisar(); };
    r.onerror = e => { if (!["no-speech", "aborted"].includes(e.error)) this.o.alError?.("El reconocimiento de voz del navegador falló: necesita internet."); };
    r.onend = () => { if (!this.fin && !this.pausado) try { r.start(); } catch { } }; r.start();
  }
  pausar() { this.pausado = !this.pausado; if (this.rec?.state === (this.pausado ? "recording" : "paused")) this.pausado ? this.rec.pause() : this.rec.resume(); if (this.rn) try { this.pausado ? this.rn.stop() : this.rn.start(); } catch { } if (this.pausado) { this.cortar(); this.o.alNivel?.(0); } return this.pausado; }
  soltar() { this.fin = true; this.flujo?.getTracks().forEach(t => t.stop()); this.ctx?.close().catch(() => { }); try { this.rn?.stop(); } catch { } }
  async terminar() {
    if (this.fin) return null;
    if (opc.oido !== "navegador") { this.cortar(); this.definir(); } this.fin = true;
    let blob = null;
    if (this.rec && this.rec.state !== "inactive") { await new Promise(r => { this.rec.onstop = r; this.rec.stop(); }); blob = new Blob(this.trozos, { type: this.rec.mimeType }); }
    if (this.rn) { this.rn.stop(); await new Promise(r => setTimeout(r, 900)); }
    this.soltar(); await this.cola2; await this.cola;
    return { texto: this.texto.trim(), segundos: this.segundos, blob };
  }
}
// ---------- Lectura en voz alta ----------
function voces() { return speechSynthesis.getVoices().filter(v => v.lang.toLowerCase().startsWith("es")); }
function callar() { try { speechSynthesis.cancel(); } catch { } }
function hablar(texto, fin) {
  callar(); if (!("speechSynthesis" in window)) return fin?.();
  const vs = voces(), v = vs.find(v => v.voiceURI === opc.voz) || vs.find(v => v.localService && v.lang === "es-AR") || vs.find(v => v.localService) || null;
  const fr = texto.replace(/\[\[.*?\]\]|[*#]/g, " ").match(/[^.!?\n]+[.!?]*/g)?.filter(f => /\p{L}/u.test(f)) || [];  // por frases: Chrome corta los textos largos
  fr.forEach((f, i) => { const u = new SpeechSynthesisUtterance(f.trim()); u.lang = v?.lang || "es-AR"; if (v) u.voice = v; u.rate = +opc.vozVel; if (i === fr.length - 1) u.onend = () => fin?.(); speechSynthesis.speak(u); });
}
if ("speechSynthesis" in window) speechSynthesis.getVoices();
