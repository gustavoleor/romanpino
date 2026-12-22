// Se carga antes de dibujar la página para que no parpadee el tema.
const OPC_DEF = { tema: "auto", color: "petroleo", letra: "100", leer: "si", vozVel: "1", voz: "", oido: "whisper", video: "no", camara: "", micro: "", ancho: "normal" };
const opc = (() => { try { return { ...OPC_DEF, ...JSON.parse(localStorage.getItem("estrado") || "{}") }; } catch { return { ...OPC_DEF }; } })();
function aplicarTema() {
  const r = document.documentElement, osc = opc.tema === "oscuro" || (opc.tema === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
  r.dataset.tema = osc ? "oscuro" : opc.tema === "sepia" ? "sepia" : "claro";
  r.dataset.color = opc.color; r.dataset.ancho = opc.ancho; r.style.fontSize = opc.letra + "%";
}
function ponerOpc(k, v) { opc[k] = v; try { localStorage.setItem("estrado", JSON.stringify(opc)); } catch { } aplicarTema(); }
matchMedia("(prefers-color-scheme: dark)").addEventListener("change", aplicarTema);
aplicarTema();
