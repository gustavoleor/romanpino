class Pcm extends AudioWorkletProcessor {
  constructor() { super(); this.b = new Float32Array(1600); this.n = 0; }
  process(e) {
    const c = e[0][0];
    if (c) for (let i = 0; i < c.length; i++) { this.b[this.n++] = c[i]; if (this.n === 1600) { this.port.postMessage(this.b.slice()); this.n = 0; } }
    return true;
  }
}
registerProcessor("pcm", Pcm);
