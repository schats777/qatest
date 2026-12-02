// Drone dolly animation over a single still frame.
// 2.5D camera (depth-weighted push-in + pitch down) + procedural river mist, in WebGL.

const IMAGE_URL = 'assets/scene.png';
const RENDER_W = 1920;
const RENDER_H = 1080;

const state = {
  duration: 12,      // seconds, one direction of the shot
  speed: 1,          // playback multiplier
  mode: 'pingpong',  // 'pingpong' | 'once'
  mist: 1,           // mist intensity multiplier
  playing: true,
  time: 0,           // accumulated shot time (already scaled by speed)
  uiHidden: false,
  exporting: false,
};

const canvas = document.getElementById('scene');
const statusEl = document.getElementById('status');
const exportBtn = document.getElementById('btn-export');
const progressEl = document.getElementById('export-progress');

let gl = null;
let program = null;
let uniforms = {};
let lastZ = 0;
let recStart = 0;
let recDuration = 0;

/* ------------------------------------------------------------------ boot */

function setStatus(text, visible) {
  statusEl.textContent = text;
  statusEl.style.opacity = visible ? '1' : '0';
}

function compile(type, src) {
  const sh = gl.createShader(type);
  gl.shaderSource(sh, src);
  gl.compileShader(sh);
  if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
    throw new Error('Shader compile error:\n' + gl.getShaderInfoLog(sh));
  }
  return sh;
}

async function loadShaders() {
  const [vert, frag] = await Promise.all([
    fetch('src/shaders/vert.glsl').then((r) => r.text()),
    fetch('src/shaders/frag.glsl').then((r) => r.text()),
  ]);
  return { vert, frag };
}

function loadImage(url) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = () => reject(new Error('Не удалось загрузить изображение ' + url));
    img.src = url;
  });
}

async function boot() {
  gl = canvas.getContext('webgl', {
    antialias: false,
    alpha: false,
    depth: false,
    stencil: false,
    preserveDrawingBuffer: true,
    powerPreference: 'high-performance',
  });
  if (!gl) {
    setStatus('WebGL недоступен в этом браузере', true);
    return;
  }
  canvas.width = RENDER_W;
  canvas.height = RENDER_H;

  setStatus('Загрузка сцены…', true);
  const [{ vert, frag }, img] = await Promise.all([loadShaders(), loadImage(IMAGE_URL)]);

  program = gl.createProgram();
  gl.attachShader(program, compile(gl.VERTEX_SHADER, vert));
  gl.attachShader(program, compile(gl.FRAGMENT_SHADER, frag));
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
    throw new Error('Program link error:\n' + gl.getProgramInfoLog(program));
  }
  gl.useProgram(program);

  // full-screen triangle
  const buf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(program, 'aPos');
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

  ['uTex', 'uRes', 'uTexSize', 'uTime', 'uZ', 'uMist', 'uBlur', 'uDir'].forEach((n) => {
    uniforms[n] = gl.getUniformLocation(program, n);
  });

  const tex = gl.createTexture();
  gl.bindTexture(gl.TEXTURE_2D, tex);
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);

  gl.uniform1i(uniforms.uTex, 0);
  gl.uniform2f(uniforms.uRes, RENDER_W, RENDER_H);
  gl.uniform2f(uniforms.uTexSize, img.width / img.height, 1);

  setStatus('', false);
  bindUI();
  requestAnimationFrame(frame);
}

/* -------------------------------------------------------------- timeline */

function ease(u) {
  // mostly linear with a soft ease in/out -> reads like a real drone move
  return u * 0.35 + (u * u * (3.0 - 2.0 * u)) * 0.65;
}

function resetTime() {
  state.time = 0;
  lastZ = 0;
}

function shotProgress() {
  const D = state.duration;
  if (state.mode === 'once') {
    return ease(Math.min(state.time, D) / D);
  }
  const ph = state.time % (2 * D);
  const u = ph <= D ? ph / D : (2 * D - ph) / D;
  return ease(u);
}

/* ----------------------------------------------------------------- render */

function render() {
  if (!gl) return;
  const z = shotProgress();
  const dz = z - lastZ;
  lastZ = z;

  gl.viewport(0, 0, RENDER_W, RENDER_H);
  gl.uniform1f(uniforms.uTime, state.time);
  gl.uniform1f(uniforms.uZ, z);
  gl.uniform1f(uniforms.uMist, state.mist);
  gl.uniform1f(uniforms.uBlur, Math.min(Math.abs(dz) * 9.0, 0.05));
  gl.uniform1f(uniforms.uDir, dz >= 0 ? 1 : -1);
  gl.drawArrays(gl.TRIANGLES, 0, 3);
}

let lastFrame = performance.now();

function frame(now) {
  const dt = Math.min((now - lastFrame) / 1000, 0.05);
  lastFrame = now;

  if (state.playing) state.time += dt * state.speed;
  render();
  updateExportUI();
  requestAnimationFrame(frame);
}

/* -------------------------------------------------------------- recording */

function pickMime() {
  const candidates = [
    'video/webm;codecs=vp9',
    'video/webm;codecs=vp8',
    'video/webm',
    'video/mp4;codecs=avc1.42E01E',
    'video/mp4',
  ];
  return candidates.find((m) => window.MediaRecorder && MediaRecorder.isTypeSupported(m)) || '';
}

function download(blob, filename) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 4000);
}

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

async function exportVideo() {
  if (state.exporting || !gl) return;
  if (!window.MediaRecorder || !canvas.captureStream) {
    setStatus('Запись видео не поддерживается этим браузером', true);
    setTimeout(() => setStatus('', false), 3000);
    return;
  }

  state.exporting = true;
  exportBtn.disabled = true;
  exportBtn.dataset.label = exportBtn.textContent;
  const prev = { mode: state.mode, time: state.time, speed: state.speed, playing: state.playing };
  state.mode = 'once';
  state.speed = 1;
  state.playing = true;
  resetTime();

  const mime = pickMime();
  const stream = canvas.captureStream(60);
  const rec = new MediaRecorder(stream, {
    mimeType: mime || undefined,
    videoBitsPerSecond: 24_000_000,
  });
  const chunks = [];
  rec.ondataavailable = (e) => {
    if (e.data && e.data.size) chunks.push(e.data);
  };
  const stopped = new Promise((res) => (rec.onstop = res));

  recStart = performance.now();
  recDuration = state.duration * 1000;
  progressEl.style.opacity = '1';
  rec.start(200);

  await wait(recDuration + 150);
  rec.stop();
  await stopped;

  const ext = mime.includes('mp4') ? 'mp4' : 'webm';
  download(new Blob(chunks, { type: mime || 'video/webm' }),
    `drone-dolly-${RENDER_W}x${RENDER_H}.${ext}`);

  progressEl.style.opacity = '0';
  progressEl.style.width = '0%';
  exportBtn.textContent = exportBtn.dataset.label || '⬇ Видео 1080p';
  state.mode = prev.mode;
  state.speed = prev.speed;
  state.playing = prev.playing;
  state.time = prev.time;
  lastZ = shotProgress();
  state.exporting = false;
  exportBtn.disabled = false;
}

function updateExportUI() {
  if (!state.exporting) return;
  const p = Math.min((performance.now() - recStart) / recDuration, 1);
  exportBtn.textContent = `Запись… ${Math.round(p * 100)}%`;
  progressEl.style.width = `${p * 100}%`;
}

function exportFrame() {
  if (!gl) return;
  render();
  canvas.toBlob((blob) => blob && download(blob, 'drone-dolly-frame.png'), 'image/png');
}

/* --------------------------------------------------------------------- ui */

function bindUI() {
  const playBtn = document.getElementById('btn-play');
  const restartBtn = document.getElementById('btn-restart');
  const modeBtn = document.getElementById('btn-mode');
  const mistRange = document.getElementById('mist');
  const speedSel = document.getElementById('speed');
  const durSel = document.getElementById('duration');
  const hideBtn = document.getElementById('btn-hide');
  const fsBtn = document.getElementById('btn-fullscreen');

  const syncPlay = () => {
    playBtn.textContent = state.playing ? '⏸ Пауза' : '▶ Играть';
  };
  const syncMode = () => {
    modeBtn.textContent = state.mode === 'pingpong' ? '⟲ Туда-обратно' : '→ Один раз';
  };

  playBtn.addEventListener('click', () => {
    state.playing = !state.playing;
    syncPlay();
  });
  restartBtn.addEventListener('click', () => {
    resetTime();
    state.playing = true;
    syncPlay();
  });
  modeBtn.addEventListener('click', () => {
    state.mode = state.mode === 'pingpong' ? 'once' : 'pingpong';
    syncMode();
  });
  mistRange.addEventListener('input', () => {
    state.mist = parseFloat(mistRange.value);
  });
  speedSel.addEventListener('change', () => {
    state.speed = parseFloat(speedSel.value);
  });
  durSel.addEventListener('change', () => {
    state.duration = parseFloat(durSel.value);
    resetTime();
  });
  hideBtn.addEventListener('click', () => {
    state.uiHidden = !state.uiHidden;
    document.body.classList.toggle('ui-hidden', state.uiHidden);
  });
  fsBtn.addEventListener('click', () => {
    const el = document.getElementById('stage');
    if (!document.fullscreenElement) el.requestFullscreen?.();
    else document.exitFullscreen?.();
  });
  exportBtn.addEventListener('click', exportVideo);
  document.getElementById('btn-frame').addEventListener('click', exportFrame);

  canvas.addEventListener('click', () => {
    if (state.exporting) return;
    state.playing = !state.playing;
    syncPlay();
  });

  window.addEventListener('keydown', (e) => {
    if (e.code === 'Space') {
      e.preventDefault();
      state.playing = !state.playing;
      syncPlay();
    } else if (e.key === 'r' || e.key === 'R' || e.key === 'к' || e.key === 'К') {
      resetTime();
    } else if (e.key === 'h' || e.key === 'H' || e.key === 'р' || e.key === 'Р') {
      state.uiHidden = !state.uiHidden;
      document.body.classList.toggle('ui-hidden', state.uiHidden);
    } else if (e.key === 'f' || e.key === 'F' || e.key === 'а' || e.key === 'А') {
      const el = document.getElementById('stage');
      if (!document.fullscreenElement) el.requestFullscreen?.();
      else document.exitFullscreen?.();
    }
  });

  // show the cursor / panel again on mouse move
  let idleTimer = 0;
  window.addEventListener('mousemove', () => {
    if (state.uiHidden) return;
    document.body.classList.remove('idle');
    clearTimeout(idleTimer);
    idleTimer = setTimeout(() => document.body.classList.add('idle'), 2600);
  });

  syncPlay();
  syncMode();
}

boot().catch((err) => {
  console.error(err);
  setStatus('Ошибка: ' + err.message, true);
});
